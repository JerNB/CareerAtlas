import pandas as pd

from career_atlas.manual import load_manual_config
from career_atlas.product import add_product_readiness
from career_atlas.scoring import score_career_relevance, score_data_quality, score_freshman_actionability
from career_atlas.taxonomy import (
    assign_career_path,
    classify_role_issue,
    classify_company_issue,
    clean_text,
    company_quality_flag,
    infer_industry_with_source,
    normalize_industry,
    normalize_career_category,
    normalize_company_with_metadata,
    normalize_location,
    normalize_program_level,
    normalize_role,
    parse_role,
    parse_skills,
    role_confidence_score,
    skill_categories,
)


def grad_decade(year) -> str:
    if pd.isna(year):
        return ""
    try:
        numeric_year = int(year)
    except (TypeError, ValueError):
        return ""
    return f"{numeric_year // 10 * 10}s"


def build_notes(row) -> str:
    notes = []
    if not row["has_company"]:
        notes.append("Missing company")
    elif row["company_is_suspicious"]:
        notes.append(f"Suspicious company: {row['company_issue_type']}")
    if not row["has_role"]:
        notes.append("Missing role")
    elif row["role_is_suspicious"]:
        notes.append(f"Suspicious role: {row['role_issue_type']}")
    if not row["has_location"]:
        notes.append("Missing location")
    if not row["has_known_industry"]:
        notes.append("Unknown industry")
    if row["career_category_clean"] == "Unknown":
        notes.append("Unknown career category")
    if not row["has_project"]:
        notes.append("Missing project")
    return "; ".join(notes)


def clean_alumni_data(raw_df: pd.DataFrame, manual_config=None) -> pd.DataFrame:
    if manual_config is None:
        manual_config = load_manual_config()

    cleaned = pd.DataFrame(index=raw_df.index)

    cleaned["alumni_id"] = [f"DukeStatSci_{index + 1:06d}" for index in range(len(raw_df))]
    cleaned["school"] = "Duke University"
    cleaned["major_raw"] = raw_df["major"].map(clean_text)
    cleaned["program_level"] = raw_df["source_program"].map(normalize_program_level)
    cleaned["grad_year"] = pd.to_numeric(raw_df["grad_year"], errors="coerce").astype("Int64")
    cleaned["grad_decade"] = cleaned["grad_year"].map(grad_decade)
    cleaned["is_recent_grad"] = cleaned["grad_year"].fillna(0).astype(int) >= 2018
    cleaned["is_undergraduate"] = cleaned["program_level"] == "Undergraduate"

    cleaned["current_company_raw"] = raw_df["current_company"].map(clean_text)
    company_meta = raw_df["current_company"].map(lambda value: normalize_company_with_metadata(value, manual_config))
    cleaned["current_company_clean"] = company_meta.map(lambda value: value["company"])
    cleaned["company_alias_applied"] = company_meta.map(lambda value: bool(value["alias_applied"]))
    cleaned["company_confidence_score"] = company_meta.map(lambda value: int(value["confidence_score"]))
    cleaned["company_issue_type"] = cleaned["current_company_clean"].map(lambda value: classify_company_issue(value, manual_config))
    cleaned["company_quality_flag"] = cleaned["company_issue_type"].map(company_quality_flag)
    cleaned["company_is_suspicious"] = cleaned["company_issue_type"] != "valid_company"
    cleaned["current_role_raw"] = raw_df["current_role"].map(clean_text)
    cleaned["current_role_clean"] = raw_df["current_role"].map(normalize_role)
    role_parts = cleaned["current_role_clean"].map(lambda value: parse_role(value, manual_config))
    cleaned["role_seniority"] = role_parts.map(lambda value: value["role_seniority"])
    cleaned["role_function"] = role_parts.map(lambda value: value["role_function"])
    cleaned["role_category"] = role_parts.map(lambda value: value["role_category"])
    cleaned["role_issue_type"] = cleaned.apply(
        lambda row: classify_role_issue(row["current_role_clean"], row["current_company_clean"], manual_config),
        axis=1,
    )
    cleaned["role_is_suspicious"] = cleaned["role_issue_type"] != "valid_role"
    cleaned["role_confidence_score"] = cleaned.apply(
        lambda row: role_confidence_score(row["role_issue_type"], row["role_category"]),
        axis=1,
    )

    cleaned["career_category_raw"] = raw_df["career_category"].map(clean_text)
    cleaned["career_category_clean"] = raw_df["career_category"].map(normalize_career_category)
    cleaned["industry_raw"] = raw_df["industry"].map(clean_text)
    cleaned["industry_pre_enrichment"] = cleaned["industry_raw"].map(normalize_industry)
    cleaned["source_program_raw"] = raw_df["source_program"].map(clean_text)
    cleaned["source_employment_raw"] = raw_df["source_employment"].map(clean_text)
    cleaned["source_project_raw"] = raw_df["source_project"].map(clean_text)
    cleaned["source_advisor_raw"] = raw_df["source_advisor"].map(clean_text)
    cleaned["source_url"] = raw_df["source_url"].map(clean_text)

    industry_meta = cleaned.apply(
        lambda row: infer_industry_with_source(
            row["industry_raw"],
            row["current_company_clean"],
            row["current_role_clean"],
            row["source_employment_raw"],
            manual_config,
        ),
        axis=1,
    )
    cleaned["industry_clean"] = industry_meta.map(lambda value: value["industry"])
    cleaned["industry_source"] = industry_meta.map(lambda value: value["source"])
    cleaned["location_raw"] = raw_df["location"].map(clean_text)
    cleaned["location_clean"] = raw_df["location"].map(normalize_location)

    skill_lists = raw_df["skills"].map(parse_skills)
    cleaned["skills_raw"] = raw_df["skills"].map(clean_text)
    cleaned["skills_list"] = skill_lists.map(lambda values: "; ".join(values))
    cleaned["skill_categories"] = skill_lists.map(lambda values: "; ".join(skill_categories(values)))

    career_path_meta = cleaned.apply(
        lambda row: assign_career_path(
            row["current_role_clean"],
            row["role_category"],
            row["industry_clean"],
            row["current_company_clean"],
            manual_config,
        ),
        axis=1,
    )
    cleaned["career_path"] = career_path_meta.map(lambda value: value["career_path"])
    cleaned["career_path_confidence"] = career_path_meta.map(lambda value: int(value["confidence"]))
    cleaned["career_path_source"] = career_path_meta.map(lambda value: value["source"])

    cleaned["has_company"] = cleaned["current_company_clean"] != ""
    cleaned["has_valid_company"] = cleaned["has_company"] & ~cleaned["company_is_suspicious"]
    cleaned["has_role"] = cleaned["current_role_clean"] != ""
    cleaned["has_known_industry"] = cleaned["industry_clean"] != "Unknown"
    cleaned["has_location"] = cleaned["location_clean"] != ""
    cleaned["has_skills"] = cleaned["skills_list"] != ""
    cleaned["has_project"] = cleaned["source_project_raw"] != ""
    cleaned["is_complete_career_record"] = (
        cleaned["has_valid_company"]
        & cleaned["has_role"]
        & cleaned["has_known_industry"]
        & cleaned["has_skills"]
    )

    cleaned["data_quality_score"] = cleaned.apply(score_data_quality, axis=1)
    cleaned["career_relevance_score"] = cleaned.apply(score_career_relevance, axis=1)
    cleaned["freshman_actionability_score"] = cleaned.apply(score_freshman_actionability, axis=1)
    cleaned = add_product_readiness(cleaned)
    cleaned["notes"] = cleaned.apply(build_notes, axis=1)

    return cleaned.reset_index(drop=True)
