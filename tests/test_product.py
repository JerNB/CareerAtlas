import pandas as pd

from career_atlas.product import add_product_readiness, product_exclusion_reasons, write_product_exports


def test_product_ready_logic_accepts_high_confidence_recent_undergrad():
    row = {
        "program_level": "Undergraduate",
        "grad_year": 2023,
        "has_company": True,
        "has_role": True,
        "company_is_suspicious": False,
        "role_is_suspicious": False,
        "career_path": "Software Engineering",
        "industry_clean": "Technology",
        "data_quality_score": 95,
    }
    assert product_exclusion_reasons(row) == []


def test_product_exclusion_reasons_are_specific():
    row = {
        "program_level": "Master",
        "grad_year": 2023,
        "has_company": False,
        "has_role": False,
        "company_is_suspicious": True,
        "role_is_suspicious": True,
        "career_path": "Unknown",
        "industry_clean": "Other",
        "data_quality_score": 45,
    }
    reasons = product_exclusion_reasons(row)
    assert "not_recent_undergraduate" in reasons
    assert "missing_company" in reasons
    assert "missing_role" in reasons
    assert "suspicious_company" in reasons
    assert "suspicious_role" in reasons
    assert "unknown_career_path" in reasons
    assert "unknown_industry" in reasons
    assert "low_data_quality" in reasons


def test_product_exclusion_reasons_handles_missing_grad_year():
    row = {
        "program_level": "Undergraduate",
        "grad_year": pd.NA,
        "has_company": True,
        "has_role": True,
        "company_is_suspicious": False,
        "role_is_suspicious": False,
        "career_path": "Software Engineering",
        "industry_clean": "Technology",
        "data_quality_score": pd.NA,
    }
    reasons = product_exclusion_reasons(row)
    assert "not_recent_undergraduate" in reasons
    assert "low_data_quality" in reasons


def test_add_product_readiness_flags_dataframe():
    df = pd.DataFrame(
        [
            {
                "program_level": "Undergraduate",
                "grad_year": 2023,
                "has_company": True,
                "has_role": True,
                "company_is_suspicious": False,
                "role_is_suspicious": False,
                "career_path": "Data Science / Analytics",
                "industry_clean": "Technology",
                "data_quality_score": 90,
            }
        ]
    )
    ready = add_product_readiness(df)
    assert bool(ready.loc[0, "is_product_ready_record"])
    assert ready.loc[0, "product_exclusion_reason"] == ""


def test_product_export_files_use_expected_filters(tmp_path):
    df = add_product_readiness(
        pd.DataFrame(
            [
                {
                    "program_level": "Undergraduate",
                    "grad_year": 2023,
                    "has_company": True,
                    "has_role": True,
                    "company_is_suspicious": False,
                    "role_is_suspicious": False,
                    "career_path": "Software Engineering",
                    "industry_clean": "Technology",
                    "data_quality_score": 95,
                },
                {
                    "program_level": "Master",
                    "grad_year": 2023,
                    "has_company": True,
                    "has_role": True,
                    "company_is_suspicious": False,
                    "role_is_suspicious": False,
                    "career_path": "Software Engineering",
                    "industry_clean": "Technology",
                    "data_quality_score": 95,
                },
            ]
        )
    )

    _, product, excluded = write_product_exports(df, tmp_path)

    assert (tmp_path / "alumni_product_ready.csv").exists()
    assert (tmp_path / "recent_undergrad_product_ready.csv").exists()
    assert (tmp_path / "recent_undergrad_excluded.csv").exists()
    assert "source_name" not in product.columns
    assert (product["program_level"] == "Undergraduate").all()
    assert (product["grad_year"] >= 2018).all()
    assert (~product["career_path"].isin(["Unknown", "Other"])).all()
    assert (~product["industry_clean"].isin(["Unknown", "Other"])).all()
    assert product["is_product_ready_record"].all()
    assert excluded.empty
