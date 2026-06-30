from career_atlas.scoring import score_career_relevance, score_data_quality, score_freshman_actionability


def test_data_quality_score_complete_record():
    row = {
        "grad_year": 2022,
        "program_level": "Undergraduate",
        "current_company_clean": "Google",
        "current_role_clean": "Data Scientist",
        "industry_clean": "Technology",
        "skills_list": "Statistics; Machine Learning",
        "source_project_raw": "Project",
        "source_url": "https://example.com",
        "company_is_suspicious": False,
    }
    assert score_data_quality(row) == 100


def test_career_relevance_score_target_recent_undergrad():
    row = {
        "is_undergraduate": True,
        "is_recent_grad": True,
        "role_category": "Data Science / Machine Learning",
        "industry_clean": "Technology",
        "skills_list": "Statistics; Machine Learning",
        "skill_categories": "Statistics; Machine Learning / AI",
        "current_company_clean": "Google",
        "company_is_suspicious": False,
    }
    assert score_career_relevance(row) == 100


def test_career_relevance_score_caps_at_100():
    row = {
        "is_undergraduate": True,
        "is_recent_grad": True,
        "role_category": "Software Engineering",
        "industry_clean": "Finance",
        "skills_list": "Software Engineering; Quantitative Finance",
        "skill_categories": "Software Engineering; Finance / Quant",
        "current_company_clean": "Stripe",
        "company_is_suspicious": False,
    }
    assert score_career_relevance(row) == 100


def test_freshman_actionability_prioritizes_recent_undergrad():
    row = {
        "is_undergraduate": True,
        "is_recent_grad": True,
        "role_category": "Software Engineering",
        "industry_clean": "Technology",
        "current_company_clean": "Microsoft",
        "company_is_suspicious": False,
        "data_quality_score": 95,
        "program_level": "Undergraduate",
    }
    assert score_freshman_actionability(row) == 100


def test_freshman_actionability_penalizes_old_phd():
    row = {
        "is_undergraduate": False,
        "is_recent_grad": False,
        "role_category": "Data Science / Machine Learning",
        "industry_clean": "Technology",
        "current_company_clean": "Google",
        "company_is_suspicious": False,
        "data_quality_score": 95,
        "program_level": "PhD",
    }
    assert score_freshman_actionability(row) < 50
