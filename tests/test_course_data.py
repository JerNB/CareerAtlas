import pandas as pd

from career_atlas.course_data import (
    CAREER_PATH_SKILL_REQUIREMENTS_PATH,
    COURSE_CAREER_PATH_MAP_PATH,
    COURSE_SKILL_MAP_PATH,
    DUKE_COURSES_PATH,
    KNOWN_CAREER_PATHS,
    courses_for_career_path,
    skill_gap_for_path,
    skills_for_course,
)


REQUIRED_COURSE_COLUMNS = {
    "course_code",
    "subject",
    "course_number",
    "course_title",
    "department",
    "course_level",
    "description",
    "prerequisites",
    "typical_offered",
    "source_url",
    "source_type",
    "last_checked",
    "notes",
}

REQUIRED_SKILL_COLUMNS = {
    "course_code",
    "skill",
    "skill_category",
    "evidence_text",
    "evidence_type",
    "confidence_score",
    "notes",
}

REQUIRED_CAREER_COLUMNS = {
    "course_code",
    "career_path",
    "relevance_score",
    "relevance_level",
    "recommended_stage",
    "reason",
    "notes",
}

REQUIRED_REQUIREMENT_COLUMNS = {
    "career_path",
    "skill",
    "requirement_level",
    "priority_score",
    "why_it_matters",
    "starter_course_examples",
    "advanced_course_examples",
    "project_examples",
}


def test_required_course_data_files_exist():
    assert DUKE_COURSES_PATH.exists()
    assert COURSE_SKILL_MAP_PATH.exists()
    assert COURSE_CAREER_PATH_MAP_PATH.exists()
    assert CAREER_PATH_SKILL_REQUIREMENTS_PATH.exists()


def test_curated_csv_schemas_and_minimum_coverage():
    courses = pd.read_csv(DUKE_COURSES_PATH)
    skills = pd.read_csv(COURSE_SKILL_MAP_PATH)
    careers = pd.read_csv(COURSE_CAREER_PATH_MAP_PATH)
    requirements = pd.read_csv(CAREER_PATH_SKILL_REQUIREMENTS_PATH)

    assert REQUIRED_COURSE_COLUMNS.issubset(courses.columns)
    assert REQUIRED_SKILL_COLUMNS.issubset(skills.columns)
    assert REQUIRED_CAREER_COLUMNS.issubset(careers.columns)
    assert REQUIRED_REQUIREMENT_COLUMNS.issubset(requirements.columns)

    assert (courses["subject"] == "STA").sum() >= 25
    assert (courses["subject"] == "COMPSCI").sum() >= 25
    assert (courses["subject"] == "AI-DUKE").sum() >= 8

    for dataset in [courses, skills, careers]:
        assert dataset["course_code"].notna().all()
        assert dataset["course_code"].astype(str).str.strip().ne("").all()


def test_curated_course_references_are_valid():
    courses = pd.read_csv(DUKE_COURSES_PATH)
    skills = pd.read_csv(COURSE_SKILL_MAP_PATH)
    careers = pd.read_csv(COURSE_CAREER_PATH_MAP_PATH)
    requirements = pd.read_csv(CAREER_PATH_SKILL_REQUIREMENTS_PATH)

    course_codes = set(courses["course_code"])
    assert set(skills["course_code"]).issubset(course_codes)
    assert set(careers["course_code"]).issubset(course_codes)

    referenced_courses = set()
    for column in ["starter_course_examples", "advanced_course_examples"]:
        for value in requirements[column].fillna("").astype(str):
            referenced_courses.update(piece.strip() for piece in value.split(";") if piece.strip())
    assert referenced_courses.issubset(course_codes)


def test_course_data_vocabularies_and_scores_are_valid():
    skills = pd.read_csv(COURSE_SKILL_MAP_PATH)
    careers = pd.read_csv(COURSE_CAREER_PATH_MAP_PATH)
    requirements = pd.read_csv(CAREER_PATH_SKILL_REQUIREMENTS_PATH)

    assert set(careers["career_path"]).issubset(KNOWN_CAREER_PATHS)
    assert set(requirements["career_path"]).issubset(KNOWN_CAREER_PATHS)
    assert set(skills["evidence_type"]).issubset(
        {
            "explicit_from_course_title",
            "explicit_from_description",
            "inferred_from_course_topic",
            "manually_curated",
        }
    )
    assert set(careers["relevance_level"]).issubset({"high", "medium", "low"})
    assert set(careers["recommended_stage"]).issubset(
        {
            "freshman_foundation",
            "sophomore_core",
            "junior_advanced",
            "senior_specialized",
            "graduate_level",
            "exploratory",
        }
    )
    assert set(requirements["requirement_level"]).issubset({"required", "recommended", "nice_to_have"})

    assert pd.to_numeric(skills["confidence_score"]).between(0, 1).all()
    assert pd.to_numeric(careers["relevance_score"]).between(1, 5).all()
    assert pd.to_numeric(requirements["priority_score"]).between(1, 5).all()


def test_course_skill_mapping_regressions():
    courses = pd.read_csv(DUKE_COURSES_PATH)
    skills = pd.read_csv(COURSE_SKILL_MAP_PATH)

    compsci_201_categories = set(skills.loc[skills["course_code"] == "COMPSCI 201", "skill_category"])
    assert "Algorithms / Data Structures" in compsci_201_categories
    assert "Data Science" not in compsci_201_categories

    compsci_316 = skills[skills["course_code"] == "COMPSCI 316"]
    compsci_316_categories = set(compsci_316["skill_category"])
    assert "Databases / SQL" in compsci_316_categories
    assert "Software Engineering" not in compsci_316_categories
    assert pd.to_numeric(
        compsci_316.loc[compsci_316["skill_category"] == "Databases / SQL", "confidence_score"]
    ).max() >= 0.95

    compsci_101_categories = set(skills.loc[skills["course_code"] == "COMPSCI 101L", "skill_category"])
    assert compsci_101_categories == {"Programming"}

    compsci_307_categories = set(skills.loc[skills["course_code"] == "COMPSCI 307D", "skill_category"])
    assert compsci_307_categories == {"Software Engineering"}

    course_descriptions = courses.set_index("course_code")["description"].to_dict()
    description_rows = skills[skills["evidence_type"] == "explicit_from_description"]
    assert not description_rows.empty
    for _, row in description_rows.iterrows():
        assert row["evidence_text"] == course_descriptions[row["course_code"]]


def test_each_career_path_has_skills_and_key_paths_have_courses():
    careers = pd.read_csv(COURSE_CAREER_PATH_MAP_PATH)
    requirements = pd.read_csv(CAREER_PATH_SKILL_REQUIREMENTS_PATH)

    assert KNOWN_CAREER_PATHS.issubset(set(requirements["career_path"]))
    assert (careers["career_path"] == "Data Science / Analytics").any()
    assert (careers["career_path"] == "Machine Learning / AI").any()
    assert (careers["career_path"] == "Quant / Trading").any()


def test_no_curated_dataset_mentions_linkedin():
    for path in [
        DUKE_COURSES_PATH,
        COURSE_SKILL_MAP_PATH,
        COURSE_CAREER_PATH_MAP_PATH,
        CAREER_PATH_SKILL_REQUIREMENTS_PATH,
    ]:
        text = path.read_text(encoding="utf-8").casefold()
        assert "linkedin" not in text


def test_course_data_loader_helpers():
    data_science_courses = courses_for_career_path("Data Science / Analytics")
    assert not data_science_courses.empty
    assert data_science_courses.iloc[0]["relevance_score"] >= data_science_courses.iloc[-1]["relevance_score"]

    sta_325_skills = skills_for_course("STA 325L")
    assert "Machine learning" in set(sta_325_skills["skill"])

    gap = skill_gap_for_path({"Programming", "Algorithms / Data Structures"}, "Software Engineering")
    assert not gap.empty
    assert "Programming" not in set(gap["skill"])
    assert "Algorithms / Data Structures" not in set(gap["skill"])
