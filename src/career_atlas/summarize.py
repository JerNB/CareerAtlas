from collections import Counter

import pandas as pd

from career_atlas.taxonomy import categorize_skill


RECENT_UNDERGRAD_MASK = lambda df: df["is_recent_grad"] & df["is_undergraduate"]


def join_top(values, limit: int = 3) -> str:
    clean_values = [value for value in values if isinstance(value, str) and value.strip()]
    if not clean_values:
        return ""
    return "; ".join([value for value, _ in Counter(clean_values).most_common(limit)])


def explode_skills(clean_df: pd.DataFrame) -> pd.DataFrame:
    records = []
    for _, row in clean_df.iterrows():
        for skill in str(row["skills_list"]).split(";"):
            skill = skill.strip()
            if skill:
                records.append(
                    {
                        "alumni_id": row["alumni_id"],
                        "skill": skill,
                        "is_recent_undergrad": bool(row["is_recent_grad"] and row["is_undergraduate"]),
                    }
                )
    return pd.DataFrame(records, columns=["alumni_id", "skill", "is_recent_undergrad"])


def top_companies(clean_df: pd.DataFrame) -> pd.DataFrame:
    df = clean_df[clean_df["current_company_clean"] != ""].copy()
    if "company_is_suspicious" in df.columns:
        df = df[~df["company_is_suspicious"]].copy()
    recent = RECENT_UNDERGRAD_MASK(df)
    summary = (
        df.groupby("current_company_clean")
        .agg(
            count=("alumni_id", "count"),
            count_recent_undergrad=("is_undergraduate", lambda values: int((recent.loc[values.index]).sum())),
            main_industries=("industry_clean", join_top),
            main_role_categories=("role_category", join_top),
        )
        .reset_index()
        .rename(columns={"current_company_clean": "company"})
        .sort_values(["count", "count_recent_undergrad", "company"], ascending=[False, False, True])
    )
    return summary


def top_roles(clean_df: pd.DataFrame) -> pd.DataFrame:
    df = clean_df[clean_df["current_role_clean"] != ""].copy()
    recent = RECENT_UNDERGRAD_MASK(df)
    summary = (
        df.groupby("current_role_clean")
        .agg(
            count=("alumni_id", "count"),
            count_recent_undergrad=("is_undergraduate", lambda values: int((recent.loc[values.index]).sum())),
            role_category=("role_category", lambda values: join_top(values, limit=1)),
            role_function=("role_function", lambda values: join_top(values, limit=1)),
            avg_role_confidence=("role_confidence_score", "mean"),
            suspicious_role_count=("role_is_suspicious", "sum"),
            main_industries=("industry_clean", join_top),
        )
        .reset_index()
        .rename(columns={"current_role_clean": "role"})
        .sort_values(["count", "count_recent_undergrad", "role"], ascending=[False, False, True])
    )
    summary["avg_role_confidence"] = summary["avg_role_confidence"].round(1)
    summary["suspicious_role_count"] = summary["suspicious_role_count"].astype(int)
    return summary


def top_skills(clean_df: pd.DataFrame) -> pd.DataFrame:
    skills_df = explode_skills(clean_df)
    if skills_df.empty:
        return pd.DataFrame(columns=["skill", "count", "count_recent_undergrad", "skill_category"])
    summary = (
        skills_df.groupby("skill")
        .agg(
            count=("alumni_id", "count"),
            count_recent_undergrad=("is_recent_undergrad", "sum"),
        )
        .reset_index()
    )
    summary["count_recent_undergrad"] = summary["count_recent_undergrad"].astype(int)
    summary["skill_category"] = summary["skill"].map(categorize_skill)
    return summary.sort_values(["count", "count_recent_undergrad", "skill"], ascending=[False, False, True])


def value_counts_table(series: pd.Series) -> pd.DataFrame:
    return (
        series.fillna("")
        .replace("", "Missing")
        .value_counts(dropna=False)
        .rename_axis("value")
        .reset_index(name="count")
    )
