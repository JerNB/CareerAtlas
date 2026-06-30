from career_atlas.taxonomy import (
    assign_career_path,
    categorize_role,
    categorize_skill,
    classify_company_issue,
    infer_industry_with_source,
    normalize_company_with_metadata,
    normalize_industry,
    normalize_program_level,
    parse_skills,
)
from career_atlas.manual import load_manual_config


def test_program_level_mapping():
    assert normalize_program_level("Ugrad") == "Undergraduate"
    assert normalize_program_level("MSS-MSC") == "Master"
    assert normalize_program_level("PhD") == "PhD"
    assert normalize_program_level("Unexpected") == "Other"


def test_role_taxonomy():
    assert categorize_role("Software Engineer") == "Software Engineering"
    assert categorize_role("Senior Data Scientist") == "Data Science / Machine Learning"
    assert categorize_role("Quantitative Researcher") == "Quant / Trading"
    assert categorize_role("Investment Banking Analyst") == "Finance / Banking"
    assert categorize_role("Vice President, Head of Biometrics") == "Biostatistics / Healthcare Analytics"
    assert categorize_role("Assistant Professor") == "Academia / Research"
    assert categorize_role("Ph.D. Program, Statistical Science") == "Graduate Study"


def test_industry_taxonomy():
    assert normalize_industry("Healthcare/Biotech") == "Healthcare / Biotech"
    assert normalize_industry("Government/Public Sector") == "Government / Public Sector"
    assert normalize_industry("") == "Unknown"


def test_skill_parsing_and_category():
    assert parse_skills("Statistics; Machine Learning; Statistics") == ["Statistics", "Machine Learning"]
    assert categorize_skill("Quantitative Finance") == "Finance / Quant"


def test_company_issue_taxonomy():
    assert classify_company_issue("") == "missing"
    assert classify_company_issue("Austin") == "likely_location"
    assert classify_company_issue("Investment Banking Analyst") == "likely_role"
    assert classify_company_issue("Department of Statistics") == "likely_department"
    assert classify_company_issue("Statistics") == "likely_field_of_study"
    assert classify_company_issue("Duke Statistical Science") == "likely_internal_program"
    assert classify_company_issue("Google") == "valid_company"


def test_manual_company_aliases():
    manual = load_manual_config()
    assert normalize_company_with_metadata("BCG", manual)["company"] == "Boston Consulting Group"
    assert normalize_company_with_metadata("Blackrock", manual)["company"] == "BlackRock"
    assert normalize_company_with_metadata("Facebook", manual)["company"] == "Meta"
    assert normalize_company_with_metadata("Meta Platforms", manual)["company"] == "Meta"


def test_manual_company_industry_overrides():
    manual = load_manual_config()
    assert infer_industry_with_source("Other", "Capital One", "", "", manual)["industry"] == "Finance"
    assert infer_industry_with_source("Unknown", "McKinsey & Company", "", "", manual)["industry"] == "Consulting"
    assert infer_industry_with_source("Unknown", "Google", "", "", manual)["industry"] == "Technology"
    assert infer_industry_with_source("Unknown", "Duke University", "", "", manual)["industry"] == "Higher Education"
    assert infer_industry_with_source("Unknown", "Flatiron Health", "", "", manual)["industry"] == "Healthcare / Biotech"


def test_career_path_rules():
    manual = load_manual_config()
    assert assign_career_path("Software Engineer", manual_config=manual)["career_path"] == "Software Engineering"
    assert assign_career_path("Machine Learning Engineer", manual_config=manual)["career_path"] == "Machine Learning / AI"
    assert assign_career_path("Data Scientist", manual_config=manual)["career_path"] == "Data Science / Analytics"
    assert assign_career_path("Quantitative Analyst", manual_config=manual)["career_path"] == "Quant / Trading"
    assert assign_career_path("Investment Banking Analyst", manual_config=manual)["career_path"] == "Finance / Investment"
    assert assign_career_path("Assistant Professor", manual_config=manual)["career_path"] == "Academia / Research"
    assert assign_career_path("Ph.D. Program", manual_config=manual)["career_path"] == "Graduate Study"
