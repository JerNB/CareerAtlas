from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
CURATED_DATA_DIR = PROJECT_ROOT / "data" / "curated"

DUKE_COURSES_PATH = CURATED_DATA_DIR / "duke_courses.csv"
COURSE_SKILL_MAP_PATH = CURATED_DATA_DIR / "course_skill_map.csv"
COURSE_CAREER_PATH_MAP_PATH = CURATED_DATA_DIR / "course_career_path_map.csv"
CAREER_PATH_SKILL_REQUIREMENTS_PATH = CURATED_DATA_DIR / "career_path_skill_requirements.csv"

KNOWN_CAREER_PATHS = {
    "Software Engineering",
    "Data Science / Analytics",
    "Machine Learning / AI",
    "Quant / Trading",
    "Finance / Investment",
    "Consulting / Strategy",
    "Product / Business Analytics",
    "Healthcare / Biostatistics",
    "Academia / Research",
    "Graduate Study",
    "Public Sector / Policy",
}


def _load_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def load_duke_courses() -> pd.DataFrame:
    return _load_csv(DUKE_COURSES_PATH)


def load_course_skill_map() -> pd.DataFrame:
    return _load_csv(COURSE_SKILL_MAP_PATH)


def load_course_career_path_map() -> pd.DataFrame:
    return _load_csv(COURSE_CAREER_PATH_MAP_PATH)


def load_career_path_skill_requirements() -> pd.DataFrame:
    return _load_csv(CAREER_PATH_SKILL_REQUIREMENTS_PATH)


def courses_for_career_path(career_path: str) -> pd.DataFrame:
    career_map = load_course_career_path_map()
    courses = load_duke_courses()
    matches = career_map[career_map["career_path"] == career_path].copy()
    if matches.empty:
        return pd.DataFrame(columns=list(courses.columns) + list(career_map.columns))
    return (
        matches.merge(courses, on="course_code", how="left")
        .sort_values(["relevance_score", "course_code"], ascending=[False, True])
        .reset_index(drop=True)
    )


def skills_for_course(course_code: str) -> pd.DataFrame:
    skills = load_course_skill_map()
    matches = skills[skills["course_code"] == course_code].copy()
    if matches.empty:
        return pd.DataFrame(columns=skills.columns)
    return matches.sort_values(["confidence_score", "skill"], ascending=[False, True]).reset_index(drop=True)


def skill_gap_for_path(student_skills: list[str] | set[str] | tuple[str, ...], career_path: str) -> pd.DataFrame:
    requirements = load_career_path_skill_requirements()
    path_requirements = requirements[requirements["career_path"] == career_path].copy()
    if path_requirements.empty:
        return pd.DataFrame(columns=list(requirements.columns) + ["matched"])

    normalized_student_skills = {str(skill).strip().casefold() for skill in student_skills}
    path_requirements["matched"] = path_requirements["skill"].map(
        lambda skill: str(skill).strip().casefold() in normalized_student_skills
    )
    missing = path_requirements[~path_requirements["matched"]].copy()
    missing["_requirement_order"] = missing["requirement_level"].map(
        {"required": 0, "recommended": 1, "nice_to_have": 2}
    )
    return missing.sort_values(
        ["_requirement_order", "priority_score", "skill"],
        ascending=[True, False, True],
    ).drop(columns=["_requirement_order"]).reset_index(drop=True)
