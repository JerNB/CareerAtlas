import pandas as pd

from career_atlas.summarize import top_companies, top_roles, top_skills, value_counts_table


def markdown_table(df: pd.DataFrame, max_rows: int | None = None) -> str:
    if max_rows is not None:
        df = df.head(max_rows)
    if df.empty:
        return "_No records._"
    text_df = df.copy().astype(str)
    headers = list(text_df.columns)
    rows = text_df.values.tolist()
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for row in rows:
        escaped = [cell.replace("|", "\\|").replace("\n", " ") for cell in row]
        lines.append("| " + " | ".join(escaped) + " |")
    return "\n".join(lines)


def write_summary_csvs(clean_df: pd.DataFrame, reports_dir) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    reports_dir.mkdir(parents=True, exist_ok=True)
    companies = top_companies(clean_df)
    roles = top_roles(clean_df)
    skills = top_skills(clean_df)
    companies.to_csv(reports_dir / "top_companies.csv", index=False)
    roles.to_csv(reports_dir / "top_roles.csv", index=False)
    skills.to_csv(reports_dir / "top_skills.csv", index=False)
    return companies, roles, skills


def write_review_csvs(clean_df: pd.DataFrame, review_dir) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    review_dir.mkdir(parents=True, exist_ok=True)
    record_columns = [
        "alumni_id",
        "program_level",
        "grad_year",
        "current_company_raw",
        "current_company_clean",
        "company_issue_type",
        "current_role_raw",
        "current_role_clean",
        "role_issue_type",
        "role_confidence_score",
        "role_category",
        "career_path",
        "career_path_confidence",
        "industry_raw",
        "industry_clean",
        "industry_source",
        "data_quality_score",
        "career_relevance_score",
        "freshman_actionability_score",
        "notes",
    ]
    suspicious_records = clean_df[
        clean_df["company_is_suspicious"]
        | clean_df["role_is_suspicious"]
        | (clean_df["data_quality_score"] < 70)
    ][record_columns].copy()

    suspicious_companies = (
        clean_df[clean_df["company_is_suspicious"]]
        .groupby(["current_company_clean", "company_issue_type"], dropna=False)
        .agg(
            count=("alumni_id", "count"),
            example_roles=("current_role_clean", lambda values: "; ".join([v for v in values.astype(str).unique()[:5] if v])),
            main_industries=("industry_clean", lambda values: "; ".join(values.astype(str).value_counts().head(3).index)),
        )
        .reset_index()
        .rename(columns={"current_company_clean": "company"})
        .sort_values(["count", "company_issue_type", "company"], ascending=[False, True, True])
    )

    suspicious_roles = (
        clean_df[clean_df["role_is_suspicious"]]
        .groupby(["current_role_clean", "role_issue_type", "role_category"], dropna=False)
        .agg(
            count=("alumni_id", "count"),
            example_companies=("current_company_clean", lambda values: "; ".join([v for v in values.astype(str).unique()[:5] if v])),
            main_industries=("industry_clean", lambda values: "; ".join(values.astype(str).value_counts().head(3).index)),
        )
        .reset_index()
        .rename(columns={"current_role_clean": "role"})
        .sort_values(["count", "role_issue_type", "role"], ascending=[False, True, True])
    )

    suspicious_records.to_csv(review_dir / "suspicious_records.csv", index=False)
    suspicious_companies.to_csv(review_dir / "suspicious_companies.csv", index=False)
    suspicious_roles.to_csv(review_dir / "suspicious_roles.csv", index=False)
    return suspicious_records, suspicious_companies, suspicious_roles


def pct(count: int, total: int) -> str:
    if total == 0:
        return "0.0%"
    return f"{count / total * 100:.1f}%"


def quality_metrics(clean_df: pd.DataFrame) -> pd.DataFrame:
    recent_undergrads = clean_df[clean_df["is_recent_grad"] & clean_df["is_undergraduate"]]
    rows = []
    for label, frame in [("All alumni", clean_df), ("Recent undergraduates", recent_undergrads)]:
        total = len(frame)
        unknown_industry = int((frame["industry_clean"] == "Unknown").sum())
        other_industry = int((frame["industry_clean"] == "Other").sum())
        unknown_other = int(frame["industry_clean"].isin(["Unknown", "Other"]).sum())
        known_path = int((~frame["career_path"].isin(["Unknown", "Other"])).sum())
        high_conf_path = int((frame["career_path_confidence"] >= 80).sum())
        suspicious_company = int(frame["company_is_suspicious"].sum())
        suspicious_role = int(frame["role_is_suspicious"].sum())
        rows.extend(
            [
                {"cohort": label, "metric": "Unknown industry", "count": unknown_industry, "percent": pct(unknown_industry, total)},
                {"cohort": label, "metric": "Other industry", "count": other_industry, "percent": pct(other_industry, total)},
                {"cohort": label, "metric": "Unknown + Other industry", "count": unknown_other, "percent": pct(unknown_other, total)},
                {"cohort": label, "metric": "Known career_path", "count": known_path, "percent": pct(known_path, total)},
                {"cohort": label, "metric": "High-confidence career_path", "count": high_conf_path, "percent": pct(high_conf_path, total)},
                {"cohort": label, "metric": "Suspicious company", "count": suspicious_company, "percent": pct(suspicious_company, total)},
                {"cohort": label, "metric": "Suspicious role", "count": suspicious_role, "percent": pct(suspicious_role, total)},
            ]
        )
    return pd.DataFrame(rows)


def top_by_path(clean_df: pd.DataFrame, value_column: str, label: str, max_per_path: int = 5) -> pd.DataFrame:
    df = clean_df[(clean_df["career_path"] != "") & (clean_df[value_column] != "")].copy()
    if value_column == "current_company_clean" and "company_is_suspicious" in df.columns:
        df = df[~df["company_is_suspicious"]]
    records = []
    for path, path_df in df.groupby("career_path"):
        counts = path_df[value_column].value_counts().head(max_per_path)
        records.append({"career_path": path, label: "; ".join([f"{idx} ({count})" for idx, count in counts.items()])})
    return pd.DataFrame(records).sort_values("career_path")


def top_skills_by_path(clean_df: pd.DataFrame, max_per_path: int = 5) -> pd.DataFrame:
    records = []
    for path, path_df in clean_df.groupby("career_path"):
        skills = []
        for value in path_df["skills_list"].fillna(""):
            skills.extend([skill.strip() for skill in str(value).split(";") if skill.strip()])
        counts = pd.Series(skills).value_counts().head(max_per_path) if skills else pd.Series(dtype=int)
        records.append({"career_path": path, "top_skills": "; ".join([f"{idx} ({count})" for idx, count in counts.items()])})
    return pd.DataFrame(records).sort_values("career_path")


def generate_data_quality_report(clean_df: pd.DataFrame, raw_df: pd.DataFrame) -> str:
    missing = clean_df.replace("", pd.NA).isna().sum().rename_axis("column").reset_index(name="missing_count")
    unique = clean_df.nunique(dropna=True).rename_axis("column").reset_index(name="unique_values")

    issue_rows = [
        {"issue": "Missing company", "count": int((~clean_df["has_company"]).sum())},
        {"issue": "Suspicious company", "count": int(clean_df["company_is_suspicious"].sum())},
        {"issue": "Missing role", "count": int((~clean_df["has_role"]).sum())},
        {"issue": "Suspicious role", "count": int(clean_df["role_is_suspicious"].sum())},
        {"issue": "Missing location", "count": int((~clean_df["has_location"]).sum())},
        {"issue": "Unknown industry", "count": int((clean_df["industry_clean"] == "Unknown").sum())},
        {"issue": "Unknown career category", "count": int((clean_df["career_category_clean"] == "Unknown").sum())},
        {"issue": "Low data quality score (<70)", "count": int((clean_df["data_quality_score"] < 70).sum())},
    ]
    issues = pd.DataFrame(issue_rows).sort_values("count", ascending=False)

    return "\n\n".join(
        [
            "# Data Quality Report",
            f"Total rows: {len(clean_df):,}",
            f"Total columns: {len(clean_df.columns):,}",
            "## Missing Values by Column\n\n" + markdown_table(missing),
            "## Unique Values by Column\n\n" + markdown_table(unique),
            "## Key Quality Counts\n\n" + markdown_table(pd.DataFrame(issue_rows)),
            "## Milestone 1.6 Quality Metrics\n\n" + markdown_table(quality_metrics(clean_df)),
            "## Top Suspected Data Issues\n\n" + markdown_table(issues),
            (
                "## Recommended Next Cleaning Steps\n\n"
                "- Manually review rows with missing company or role before surfacing them in product UI.\n"
                "- Use `data/review/suspicious_companies.csv` to correct company values that are roles, locations, departments, or internal labels.\n"
                "- Expand `data/manual/company_industry_overrides.csv` for valid companies still mapped to Other or Unknown.\n"
                "- Expand `data/manual/role_overrides.csv` for generic titles whose source employment text provides clear context.\n"
                "- Improve remaining `Other` and `Unknown` industry assignments using source employment text.\n"
                "- Add richer company alias normalization after reviewing duplicate employer spellings.\n"
                "- Review location extraction because the source location column is mostly missing.\n"
                "- Keep `source_name` out of public outputs and use only aggregated reports for exploration."
            ),
            f"Raw input columns validated: {len(raw_df.columns):,}",
        ]
    )


def generate_career_summary(clean_df: pd.DataFrame, companies: pd.DataFrame, roles: pd.DataFrame, skills: pd.DataFrame) -> str:
    recent_undergrads = clean_df[clean_df["is_recent_grad"] & clean_df["is_undergraduate"]]
    recent_undergrad_companies = top_companies(recent_undergrads)
    recent_undergrad_roles = top_roles(recent_undergrads)
    known_industries = clean_df[clean_df["industry_clean"] != "Unknown"]
    target_industries = [
        "Technology",
        "Finance",
        "Consulting",
        "Healthcare / Biotech",
        "Higher Education",
        "Research",
    ]
    industry_share = (
        known_industries["industry_clean"]
        .value_counts(normalize=True)
        .mul(100)
        .reindex(target_industries)
        .fillna(0)
        .round(1)
        .rename_axis("industry")
        .reset_index(name="percent_of_known_outcomes")
    )

    most_relevant_columns = [
        "alumni_id",
        "program_level",
        "grad_year",
        "current_company_clean",
        "current_role_clean",
        "role_category",
        "career_path",
        "industry_clean",
        "industry_source",
        "skills_list",
        "career_relevance_score",
        "freshman_actionability_score",
    ]
    most_relevant = clean_df.sort_values(
        ["career_relevance_score", "data_quality_score", "grad_year"],
        ascending=[False, False, False],
    )[most_relevant_columns]

    observations = [
        "Technology, finance, consulting, healthcare/biotech, higher education, and research are the first industry groups to monitor for career planning.",
        "Recent undergraduate outcomes should be treated as the most directly relevant comparison group for internship planning.",
        "Rows with high relevance scores are strong candidates for future profile cards, but identities should remain anonymized.",
        "Rows with low quality scores need manual review before they influence product recommendations.",
    ]

    return "\n\n".join(
        [
            "# Career Summary",
            (
                "## Dataset Overview\n\n"
                f"- Total alumni records: {len(clean_df):,}\n"
                f"- Recent graduates (2018+): {int(clean_df['is_recent_grad'].sum()):,}\n"
                f"- Undergraduate records: {int(clean_df['is_undergraduate'].sum()):,}\n"
                f"- Recent undergraduate records: {len(recent_undergrads):,}"
            ),
            "## Program-Level Distribution\n\n" + markdown_table(value_counts_table(clean_df["program_level"])),
            "## Graduation-Year Distribution\n\n" + markdown_table(value_counts_table(clean_df["grad_year"]).sort_values("value")),
            "## Career-Category Distribution\n\n" + markdown_table(value_counts_table(clean_df["career_category_clean"])),
            "## Industry Distribution\n\n" + markdown_table(value_counts_table(clean_df["industry_clean"])),
            "## Percent of Known Outcomes in Key Industries\n\n" + markdown_table(industry_share),
            "## Top 20 Companies\n\n" + markdown_table(companies, max_rows=20),
            "## Top 20 Roles\n\n" + markdown_table(roles, max_rows=20),
            "## Top 20 Skills\n\n" + markdown_table(skills, max_rows=20),
            "## Top Companies Among Recent Undergraduates\n\n"
            + markdown_table(recent_undergrad_companies, max_rows=20),
            "## Top Roles Among Recent Undergraduates\n\n"
            + markdown_table(recent_undergrad_roles, max_rows=20),
            "## Top Industries Among Recent Undergraduates\n\n"
            + markdown_table(value_counts_table(recent_undergrads["industry_clean"]), max_rows=20),
            "## Most Relevant Records by Career Relevance Score\n\n" + markdown_table(most_relevant, max_rows=25),
            "## Initial Observations for Career Planning\n\n" + "\n".join([f"- {item}" for item in observations]),
        ]
    )


def cohort_frame(clean_df: pd.DataFrame, cohort: str) -> pd.DataFrame:
    if cohort == "recent_undergraduates":
        return clean_df[(clean_df["program_level"] == "Undergraduate") & (clean_df["grad_year"] >= 2018)]
    if cohort == "all_undergraduates":
        return clean_df[clean_df["program_level"] == "Undergraduate"]
    if cohort == "recent_masters":
        return clean_df[(clean_df["program_level"] == "Master") & (clean_df["grad_year"] >= 2018)]
    if cohort == "phd_academic_heavy":
        return clean_df[(clean_df["program_level"].isin(["PhD", "Postdoc"])) | (clean_df["role_category"] == "Academia / Research")]
    return clean_df


def generate_recent_undergrad_summary(clean_df: pd.DataFrame) -> str:
    cohort = cohort_frame(clean_df, "recent_undergraduates")
    companies = top_companies(cohort)
    roles = top_roles(cohort)
    skills = top_skills(cohort)
    industries = value_counts_table(cohort["industry_clean"])
    paths = value_counts_table(cohort["career_path"])
    known_company = int((cohort["has_valid_company"]).sum())
    known_role = int((cohort["has_role"] & ~cohort["role_is_suspicious"]).sum())
    known_industry = int((~cohort["industry_clean"].isin(["Unknown", "Other"])).sum())
    baseline_unknown_other = 350
    after_unknown_other = int(cohort["industry_clean"].isin(["Unknown", "Other"]).sum())
    improvement_note = (
        f"Milestone 1.5 baseline Unknown + Other industry: {baseline_unknown_other} / {len(cohort):,}. "
        f"Milestone 1.6 after enrichment: {after_unknown_other} / {len(cohort):,}. "
    )
    if after_unknown_other / max(len(cohort), 1) >= 0.40:
        improvement_note += (
            "This remains above 40% because many recent undergraduate rows have both missing company and missing role, "
            "leaving no reliable structured signal for industry assignment."
        )
    top_records = cohort.sort_values(
        ["freshman_actionability_score", "career_relevance_score", "data_quality_score"],
        ascending=[False, False, False],
    )[
        [
            "alumni_id",
            "grad_year",
            "current_company_clean",
            "current_role_clean",
            "role_category",
            "career_path",
            "industry_clean",
            "industry_source",
            "career_relevance_score",
            "freshman_actionability_score",
        ]
    ]
    return "\n\n".join(
        [
            "# Recent Undergraduate Summary",
            (
                f"Records: {len(cohort):,}\n\n"
                f"- Known valid company: {known_company:,}; unknown/suspicious company: {len(cohort) - known_company:,}\n"
                f"- Known confident role: {known_role:,}; missing/suspicious role: {len(cohort) - known_role:,}\n"
                f"- Known enriched industry: {known_industry:,}; Unknown/Other industry: {after_unknown_other:,}\n"
                f"- {improvement_note}"
            ),
            "## Top Companies\n\n" + markdown_table(companies, max_rows=20),
            "## Top Roles\n\n" + markdown_table(roles, max_rows=20),
            "## Top Industries\n\n" + markdown_table(industries, max_rows=20),
            "## Career Path Distribution\n\n" + markdown_table(paths, max_rows=20),
            "## Top Companies by Career Path\n\n" + markdown_table(top_by_path(cohort, "current_company_clean", "top_companies"), max_rows=20),
            "## Top Roles by Career Path\n\n" + markdown_table(top_by_path(cohort, "current_role_clean", "top_roles"), max_rows=20),
            "## Top Skills by Career Path\n\n" + markdown_table(top_skills_by_path(cohort), max_rows=20),
            "## Top Skills\n\n" + markdown_table(skills, max_rows=20),
            "## Highest Actionability Records\n\n" + markdown_table(top_records, max_rows=25),
            (
                "## Remaining Data Quality Concerns\n\n"
                "- Missing company and role still prevent reliable industry enrichment for many rows.\n"
                "- Generic roles such as Analyst, Associate, Director, and Intern remain low confidence unless manually overridden.\n"
                "- Valid companies not yet present in manual override files may still map to Other."
            ),
        ]
    )


def generate_career_path_summary(clean_df: pd.DataFrame) -> str:
    sections = ["# Career Path Summary"]
    for path, cohort in clean_df.groupby("career_path", dropna=False):
        recent = cohort[cohort["is_recent_grad"] & cohort["is_undergraduate"]]
        actionable = "High" if recent["freshman_actionability_score"].mean() >= 70 else "Medium" if recent["freshman_actionability_score"].mean() >= 45 else "Low"
        path_summary = pd.DataFrame(
            [
                {"metric": "records", "value": len(cohort)},
                {"metric": "recent_undergraduate_records", "value": len(recent)},
                {"metric": "typical_industry", "value": cohort["industry_clean"].value_counts().index[0] if not cohort.empty else ""},
                {"metric": "average_career_relevance_score", "value": round(cohort["career_relevance_score"].mean(), 1)},
                {"metric": "average_freshman_actionability_score", "value": round(cohort["freshman_actionability_score"].mean(), 1)},
                {"metric": "freshman_actionability_note", "value": actionable},
            ]
        )
        sections.append(
            "\n\n".join(
                [
                    f"## {path}",
                    markdown_table(path_summary),
                    "### Top Companies\n\n" + markdown_table(top_companies(cohort), max_rows=10),
                    "### Top Roles\n\n" + markdown_table(top_roles(cohort), max_rows=10),
                    "### Top Skills\n\n" + markdown_table(top_skills(cohort), max_rows=10),
                ]
            )
        )
    return "\n\n".join(sections)
