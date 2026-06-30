from career_atlas.taxonomy import (
    TARGET_INDUSTRIES,
    TARGET_ROLE_CATEGORIES,
    TARGET_SKILL_CATEGORIES,
    TARGET_SKILL_NAMES,
)
from career_atlas.values import safe_int


def present(value) -> bool:
    return value is not None and str(value).strip() not in {"", "<NA>", "nan", "NaN"}


def score_data_quality(row) -> int:
    score = 0
    if present(row.get("grad_year")):
        score += 15
    if present(row.get("program_level")) and row.get("program_level") != "Other":
        score += 15
    if present(row.get("current_company_clean")) and not bool(row.get("company_is_suspicious")):
        score += 20
    if present(row.get("current_role_clean")):
        score += 20
    if present(row.get("industry_clean")) and row.get("industry_clean") != "Unknown":
        score += 10
    if present(row.get("skills_list")):
        score += 10
    if present(row.get("source_project_raw")):
        score += 5
    if present(row.get("source_url")):
        score += 5
    return min(score, 100)


def score_career_relevance(row) -> int:
    score = 0
    if bool(row.get("is_undergraduate")):
        score += 15
    if bool(row.get("is_recent_grad")):
        score += 15
    if row.get("career_path") in {
        "Software Engineering",
        "Data Science / Analytics",
        "Machine Learning / AI",
        "Quant / Trading",
        "Finance / Investment",
        "Consulting / Strategy",
        "Product / Business Analytics",
        "Healthcare / Biostatistics",
        "Academia / Research",
    }:
        score += 25
    elif row.get("role_category") in TARGET_ROLE_CATEGORIES:
        score += 25
    if row.get("industry_clean") in TARGET_INDUSTRIES:
        score += 20

    skill_names = {piece.strip() for piece in str(row.get("skills_list", "")).split(";") if piece.strip()}
    skill_categories = {piece.strip() for piece in str(row.get("skill_categories", "")).split(";") if piece.strip()}
    if skill_names & TARGET_SKILL_NAMES or skill_categories & TARGET_SKILL_CATEGORIES:
        score += 15

    if present(row.get("current_company_clean")) and not bool(row.get("company_is_suspicious")):
        score += 10
    return min(score, 100)


def score_freshman_actionability(row) -> int:
    score = 0
    if bool(row.get("is_undergraduate")):
        score += 25
    if bool(row.get("is_recent_grad")):
        score += 25
    if row.get("career_path") in {
        "Software Engineering",
        "Data Science / Analytics",
        "Machine Learning / AI",
        "Quant / Trading",
        "Finance / Investment",
        "Consulting / Strategy",
        "Product / Business Analytics",
    }:
        score += 20
    elif row.get("role_category") in {
        "Software Engineering",
        "Data Science / Machine Learning",
        "Quant / Trading",
        "Finance / Banking",
        "Consulting / Strategy",
        "Product / Business",
    }:
        score += 20
    if row.get("industry_clean") in {"Technology", "Finance", "Consulting", "Healthcare / Biotech"}:
        score += 15
    if present(row.get("current_company_clean")) and not bool(row.get("company_is_suspicious")):
        score += 10
    if safe_int(row.get("data_quality_score")) >= 80:
        score += 5
    if safe_int(row.get("career_path_confidence")) >= 80:
        score += 5

    if row.get("program_level") in {"PhD", "Postdoc"} and not bool(row.get("is_recent_grad")):
        score -= 20
    if bool(row.get("company_is_suspicious")):
        score -= 10
    return max(0, min(score, 100))
