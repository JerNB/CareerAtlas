import pandas as pd

from career_atlas.clean_data import clean_alumni_data


def test_clean_data_schema_privacy_and_flags():
    raw = pd.DataFrame(
        [
            {
                "major": "Statistical Science Undergraduate",
                "grad_year": 2021,
                "current_company": "Facebook",
                "current_role": "Software Engineer",
                "career_category": "Industry",
                "industry": "Technology",
                "location": "",
                "skills": "Statistics; Software Engineering",
                "source_name": "Private Name",
                "source_program": "Ugrad",
                "source_employment": "Software Engineer, Facebook",
                "source_project": "",
                "source_advisor": "",
                "source_url": "https://stat.duke.edu/alumni/alumni-lists-theses",
            }
        ]
    )

    cleaned = clean_alumni_data(raw)

    assert "source_name" not in cleaned.columns
    assert cleaned.loc[0, "alumni_id"] == "DukeStatSci_000001"
    assert cleaned.loc[0, "program_level"] == "Undergraduate"
    assert cleaned.loc[0, "current_company_clean"] == "Meta"
    assert bool(cleaned.loc[0, "company_alias_applied"])
    assert cleaned.loc[0, "company_confidence_score"] == 100
    assert cleaned.loc[0, "company_issue_type"] == "valid_company"
    assert not bool(cleaned.loc[0, "company_is_suspicious"])
    assert cleaned.loc[0, "role_category"] == "Software Engineering"
    assert cleaned.loc[0, "role_function"] == "Software Engineering"
    assert cleaned.loc[0, "role_issue_type"] == "valid_role"
    assert cleaned.loc[0, "career_path"] == "Software Engineering"
    assert cleaned.loc[0, "industry_source"] == "company_override"
    assert bool(cleaned.loc[0, "is_undergraduate"])
    assert bool(cleaned.loc[0, "is_recent_grad"])
    assert not bool(cleaned.loc[0, "has_location"])


def test_clean_data_flags_suspicious_company_values():
    raw = pd.DataFrame(
        [
            {
                "major": "Statistical Science Undergraduate",
                "grad_year": 2024,
                "current_company": "Investment Banking Analyst",
                "current_role": "Morgan Stanley",
                "career_category": "Industry",
                "industry": "Finance",
                "location": "",
                "skills": "Quantitative Finance",
                "source_name": "Private Name",
                "source_program": "Ugrad",
                "source_employment": "Investment Banking Analyst, Morgan Stanley",
                "source_project": "",
                "source_advisor": "",
                "source_url": "https://stat.duke.edu/alumni/alumni-lists-theses",
            },
            {
                "major": "Statistical Science Undergraduate",
                "grad_year": 2024,
                "current_company": "Austin",
                "current_role": "Data Scientist",
                "career_category": "Industry",
                "industry": "Technology",
                "location": "",
                "skills": "Data Science",
                "source_name": "Private Name 2",
                "source_program": "Ugrad",
                "source_employment": "Data Scientist, Austin",
                "source_project": "",
                "source_advisor": "",
                "source_url": "https://stat.duke.edu/alumni/alumni-lists-theses",
            },
        ]
    )

    cleaned = clean_alumni_data(raw)

    assert "source_name" not in cleaned.columns
    assert cleaned.loc[0, "company_issue_type"] == "likely_role"
    assert cleaned.loc[1, "company_issue_type"] == "likely_location"
    assert bool(cleaned.loc[0, "company_is_suspicious"])
    assert bool(cleaned.loc[1, "company_is_suspicious"])
    assert cleaned.loc[0, "career_path"] == "Finance / Investment"
    assert cleaned.loc[1, "career_path"] == "Data Science / Analytics"
    recent_undergrads = cleaned[(cleaned["program_level"] == "Undergraduate") & (cleaned["grad_year"] >= 2018)]
    assert len(recent_undergrads) == 2
