import pandas as pd

from career_atlas.decision import (
    DECISION_MODE_PATHS,
    build_career_path_scorecards,
    build_path_comparison,
    build_target_company_shortlist,
    career_decision_records,
    company_tier,
    freshman_action_plan,
)


def sample_product_df():
    return pd.DataFrame(
        [
            {
                "alumni_id": "A1",
                "career_path": "Software Engineering",
                "current_company_clean": "Google",
                "current_role_clean": "Software Engineer",
                "industry_clean": "Technology",
                "skills_list": "Statistics; Software Engineering",
                "career_relevance_score": 100,
                "freshman_actionability_score": 100,
                "data_quality_score": 95,
                "career_path_confidence": 90,
            },
            {
                "alumni_id": "A2",
                "career_path": "Academia / Research",
                "current_company_clean": "Duke University",
                "current_role_clean": "Research Assistant",
                "industry_clean": "Higher Education",
                "skills_list": "Statistics",
                "career_relevance_score": 80,
                "freshman_actionability_score": 60,
                "data_quality_score": 90,
                "career_path_confidence": 85,
            },
            {
                "alumni_id": "A3",
                "career_path": "Quant / Trading",
                "current_company_clean": "Jane Street",
                "current_role_clean": "Quantitative Analyst",
                "industry_clean": "Finance",
                "skills_list": "Statistics; Quantitative Finance",
                "career_relevance_score": 100,
                "freshman_actionability_score": 95,
                "data_quality_score": 92,
                "career_path_confidence": 90,
            },
        ]
    )


def test_career_decision_mode_filters_deprioritized_paths():
    filtered = career_decision_records(sample_product_df())
    assert set(filtered["career_path"]).issubset(DECISION_MODE_PATHS)
    assert "Academia / Research" not in set(filtered["career_path"])


def test_scorecard_generation():
    scorecards = build_career_path_scorecards(sample_product_df())
    row = scorecards[scorecards["career_path"] == "Software Engineering"].iloc[0]
    assert row["record_count"] == 1
    assert row["recommended_first_project"] == "Build and deploy a full-stack web app."
    assert row["freshman_accessibility_level"] == "High"


def test_path_comparison_generation():
    comparison = build_path_comparison(sample_product_df())
    assert "fit_for_cs" in comparison.columns
    assert "recommended_first_project" in comparison.columns
    assert "Quant / Trading" in set(comparison["career_path"])


def test_company_shortlist_tier_assignment():
    assert company_tier("Google", 1) == "Reach"
    assert company_tier("Capital One", 1) == "Strong Target"
    assert company_tier("Duke University", 1) == "Duke-Network / Local"
    assert company_tier("Flatiron Health", 1) == "Exploration"
    shortlist = build_target_company_shortlist(sample_product_df())
    assert "tier" in shortlist.columns
    assert shortlist[shortlist["company"] == "Google"].iloc[0]["tier"] == "Reach"


def test_freshman_action_plan_mapping():
    plan = freshman_action_plan(["Software Engineering", "Data Science / Analytics", "Quant / Trading"])
    assert len(plan) == 3
    assert "Build and deploy a full-stack web app." in set(plan["first_project_recommendation"])
    quant = plan[plan["career_path"] == "Quant / Trading"].iloc[0]
    assert "probability" in quant["fall_semester_actions"].lower()


def test_decision_mode_has_no_unknown_other():
    product = sample_product_df()
    decision = career_decision_records(product)
    assert not decision["career_path"].isin(["Unknown", "Other"]).any()
    assert set(decision["career_path"]).issubset(DECISION_MODE_PATHS)


def test_empty_decision_exports_have_expected_columns():
    product = pd.DataFrame()
    assert list(build_career_path_scorecards(product).columns) == [
        "career_path",
        "record_count",
        "share_of_product_ready_records",
        "top_companies",
        "top_roles",
        "top_skills",
        "typical_industries",
        "average_career_relevance_score",
        "average_freshman_actionability_score",
        "data_confidence_level",
        "freshman_accessibility_level",
        "technical_difficulty_level",
        "recommended_first_project",
        "recommended_freshman_actions",
    ]
    assert list(build_path_comparison(product).columns) == [
        "career_path",
        "record_count",
        "top_companies",
        "top_roles",
        "top_skills",
        "average_relevance_score",
        "average_actionability_score",
        "freshman_accessibility",
        "technical_difficulty",
        "fit_for_stats",
        "fit_for_cs",
        "fit_for_finance",
        "fit_for_ai",
        "recommended_first_project",
    ]
    assert list(build_target_company_shortlist(product).columns) == [
        "company",
        "tier",
        "record_count",
        "career_paths_represented",
        "common_roles",
        "common_skills",
        "why_relevant",
        "suggested_next_action",
    ]
