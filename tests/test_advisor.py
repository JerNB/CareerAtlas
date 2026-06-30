import inspect

import career_atlas.advisor as advisor
from career_atlas.advisor import (
    StudentProfile,
    build_advisor_report,
    infer_skills_from_completed_courses,
    recommended_courses_for_path,
    score_path_fit,
)


def sample_profile() -> StudentProfile:
    return StudentProfile(
        academic_year="freshman",
        interests=["AI", "finance", "statistics"],
        current_skills=["Python", "Statistics"],
        completed_courses=["STA 199CCL"],
        preferred_career_paths=[],
        goals=["find freshman internship", "build portfolio"],
    )


def test_student_profile_can_be_created():
    profile = sample_profile()
    assert profile.academic_year == "freshman"
    assert "AI" in profile.interests
    assert "STA 199CCL" in profile.completed_courses


def test_completed_courses_infer_skills():
    skills = infer_skills_from_completed_courses(["STA 199CCL"])
    assert "Data Science" in skills
    assert "Statistics" in skills
    assert "Probability" in skills


def test_ai_finance_profile_recommends_expected_paths_near_top():
    report = build_advisor_report(sample_profile(), limit=4)
    top_paths = [row["career_path"] for row in report["recommendations"]]
    expected = {
        "Machine Learning / AI",
        "Quant / Trading",
        "Data Science / Analytics",
        "Finance / Investment",
    }
    assert expected.intersection(top_paths)
    assert top_paths[0] in expected


def test_missing_required_skills_are_returned():
    report = build_advisor_report(sample_profile(), limit=4)
    ml = next(row for row in report["recommendations"] if row["career_path"] == "Machine Learning / AI")
    assert "Machine Learning / AI" in ml["missing_required_skills"]


def test_completed_skills_are_not_listed_as_missing():
    report = build_advisor_report(sample_profile(), limit=4)
    data_science = next(row for row in report["recommendations"] if row["career_path"] == "Data Science / Analytics")
    assert "Statistics" not in data_science["missing_required_skills"]
    assert "Data Science" not in data_science["missing_required_skills"]


def test_recommended_courses_exclude_completed_courses():
    profile = StudentProfile(
        academic_year="freshman",
        interests=["data science"],
        current_skills=["Statistics"],
        completed_courses=["STA 199CCL", "COMPSCI 116"],
        preferred_career_paths=["Data Science / Analytics"],
        goals=["choose courses"],
    )
    courses = recommended_courses_for_path(profile, "Data Science / Analytics", limit=8)
    codes = {course["course_code"] for course in courses}
    assert "STA 199CCL" not in codes
    assert "COMPSCI 116" not in codes


def test_report_structure_contains_required_fields():
    report = build_advisor_report(sample_profile(), limit=2)
    assert set(report) == {"profile_summary", "recommendations"}
    assert report["recommendations"]

    required_fields = {
        "career_path",
        "fit_score",
        "fit_level",
        "interest_alignment_score",
        "readiness_score",
        "why_it_fits",
        "missing_required_skills",
        "missing_recommended_skills",
        "recommended_courses",
        "first_project",
        "next_30_days",
        "alumni_evidence",
    }
    recommendation = report["recommendations"][0]
    assert required_fields.issubset(recommendation)
    assert {"record_count", "top_companies", "top_roles", "top_skills"}.issubset(recommendation["alumni_evidence"])
    assert recommendation["recommended_courses"]
    assert recommendation["next_30_days"]


def test_fit_scores_are_between_zero_and_100():
    profile = sample_profile()
    report = build_advisor_report(profile, limit=6)
    for recommendation in report["recommendations"]:
        assert 0 <= recommendation["fit_score"] <= 100
        assert 0 <= recommendation["interest_alignment_score"] <= 100
        assert 0 <= recommendation["readiness_score"] <= 100
        assert recommendation["fit_level"] in {"high", "medium", "low"}
        assert 0 <= score_path_fit(profile, recommendation["career_path"]) <= 100


def test_unknown_interests_do_not_crash_advisor():
    profile = StudentProfile(
        academic_year="sophomore",
        interests=["underwater basket weaving"],
        current_skills=[],
        completed_courses=[],
        preferred_career_paths=[],
        goals=["explore paths"],
    )
    report = build_advisor_report(profile)
    assert len(report["recommendations"]) == 3
    assert all(0 <= row["fit_score"] <= 100 for row in report["recommendations"])


def test_data_science_database_gap_ranks_database_courses_first():
    profile = StudentProfile(
        academic_year="freshman",
        interests=["data science"],
        current_skills=["Statistics"],
        completed_courses=["STA 199CCL"],
        preferred_career_paths=["Data Science / Analytics"],
        goals=["choose courses"],
    )

    courses = recommended_courses_for_path(profile, "Data Science / Analytics", limit=8)
    codes = [course["course_code"] for course in courses]

    assert codes[0] in {"COMPSCI 316", "STA 504"}
    assert codes.index(codes[0]) < codes.index("STA 313L")


def test_blank_freshman_data_science_prioritizes_lower_stage_courses():
    profile = StudentProfile(
        academic_year="freshman",
        interests=[],
        current_skills=[],
        completed_courses=[],
        preferred_career_paths=[],
        goals=[],
    )

    courses = recommended_courses_for_path(profile, "Data Science / Analytics", limit=6)
    codes = [course["course_code"] for course in courses]

    assert any(code in codes[:4] for code in {"STA 199CCL", "COMPSCI 116", "STA 101L", "COMPSCI 316"})
    if "STA 440L" in codes:
        assert min(codes.index(code) for code in {"STA 199CCL", "COMPSCI 116", "STA 101L", "COMPSCI 316"} if code in codes) < codes.index("STA 440L")


def test_blank_profile_returns_low_confidence_exploratory_report():
    report = build_advisor_report(StudentProfile())

    assert report["profile_summary"]["profile_confidence"] == "low"
    assert report["profile_summary"]["needs_more_profile_data"] is True
    assert "report_note" in report
    assert report["recommendations"]
    assert all(row["fit_score"] == 0 for row in report["recommendations"])
    assert all("Exploratory placeholder" in row["why_it_fits"][0] for row in report["recommendations"])


def test_build_advisor_report_can_run_repeatedly():
    profile = sample_profile()
    for _ in range(5):
        report = build_advisor_report(profile)
        assert report["recommendations"]


def test_advisor_does_not_require_streamlit():
    source = inspect.getsource(advisor)
    assert "streamlit" not in source.casefold()
