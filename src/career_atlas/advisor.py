from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Iterable

import pandas as pd

from career_atlas.config import CAREER_PATH_SCORECARDS_PATH
from career_atlas.course_data import (
    KNOWN_CAREER_PATHS,
    load_career_path_skill_requirements,
    load_course_career_path_map,
    load_course_skill_map,
    load_duke_courses,
)
from career_atlas.decision import guidance_for_path


@dataclass
class StudentProfile:
    academic_year: str = "freshman"
    interests: list[str] = field(default_factory=list)
    current_skills: list[str] = field(default_factory=list)
    completed_courses: list[str] = field(default_factory=list)
    preferred_career_paths: list[str] = field(default_factory=list)
    goals: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class AdvisorData:
    duke_courses: pd.DataFrame
    course_skill_map: pd.DataFrame
    course_career_path_map: pd.DataFrame
    career_path_skill_requirements: pd.DataFrame
    career_path_scorecards: pd.DataFrame


@lru_cache(maxsize=1)
def load_advisor_data() -> AdvisorData:
    scorecards_path = Path(CAREER_PATH_SCORECARDS_PATH)
    scorecards = pd.read_csv(scorecards_path) if scorecards_path.exists() else pd.DataFrame()
    return AdvisorData(
        duke_courses=load_duke_courses(),
        course_skill_map=load_course_skill_map(),
        course_career_path_map=load_course_career_path_map(),
        career_path_skill_requirements=load_career_path_skill_requirements(),
        career_path_scorecards=scorecards,
    )


INTEREST_TO_PATHS = {
    "ai": ["Machine Learning / AI", "Data Science / Analytics", "Software Engineering"],
    "artificial intelligence": ["Machine Learning / AI", "Data Science / Analytics", "Software Engineering"],
    "machine learning": ["Machine Learning / AI", "Data Science / Analytics"],
    "finance": ["Quant / Trading", "Finance / Investment", "Data Science / Analytics"],
    "quant": ["Quant / Trading", "Finance / Investment"],
    "software": ["Software Engineering", "Machine Learning / AI"],
    "computer science": ["Software Engineering", "Machine Learning / AI", "Data Science / Analytics"],
    "data science": ["Data Science / Analytics", "Machine Learning / AI", "Product / Business Analytics"],
    "analytics": ["Data Science / Analytics", "Product / Business Analytics", "Consulting / Strategy"],
    "statistics": ["Data Science / Analytics", "Quant / Trading", "Healthcare / Biostatistics", "Academia / Research"],
    "consulting": ["Consulting / Strategy", "Product / Business Analytics"],
    "strategy": ["Consulting / Strategy", "Product / Business Analytics"],
    "product": ["Product / Business Analytics", "Software Engineering", "Data Science / Analytics"],
    "healthcare": ["Healthcare / Biostatistics", "Data Science / Analytics"],
    "biostatistics": ["Healthcare / Biostatistics", "Academia / Research"],
    "research": ["Academia / Research", "Graduate Study", "Machine Learning / AI"],
    "policy": ["Public Sector / Policy", "Consulting / Strategy"],
}

SKILL_ALIASES = {
    "python": "Programming",
    "r": "Programming",
    "java": "Programming",
    "c++": "Programming",
    "sql": "Databases / SQL",
    "database": "Databases / SQL",
    "databases": "Databases / SQL",
    "stats": "Statistics",
    "statistical": "Statistics",
    "statistics": "Statistics",
    "probability": "Probability",
    "ml": "Machine Learning / AI",
    "machine learning": "Machine Learning / AI",
    "ai": "Machine Learning / AI",
    "artificial intelligence": "Machine Learning / AI",
    "deep learning": "Deep Learning",
    "nlp": "Natural Language Processing",
    "natural language processing": "Natural Language Processing",
    "visualization": "Data Visualization",
    "data visualization": "Data Visualization",
    "communication": "Communication",
    "algorithms": "Algorithms / Data Structures",
    "data structures": "Algorithms / Data Structures",
    "software engineering": "Software Engineering",
    "optimization": "Optimization",
    "causal inference": "Statistical Inference",
    "inference": "Statistical Inference",
    "regression": "Regression / Modeling",
}

ACADEMIC_STAGE_PRIORITY = {
    "freshman": ["freshman_foundation", "exploratory", "sophomore_core", "junior_advanced", "senior_specialized", "graduate_level"],
    "sophomore": ["sophomore_core", "freshman_foundation", "junior_advanced", "exploratory", "senior_specialized", "graduate_level"],
    "junior": ["junior_advanced", "sophomore_core", "senior_specialized", "freshman_foundation", "graduate_level", "exploratory"],
    "senior": ["senior_specialized", "junior_advanced", "graduate_level", "sophomore_core", "freshman_foundation", "exploratory"],
}

LOWER_STAGE_BY_YEAR = {
    "freshman": {"freshman_foundation", "exploratory", "sophomore_core"},
}

FALLBACK_PROJECTS = {
    "Software Engineering": "Build and deploy a full-stack web app.",
    "Data Science / Analytics": "Build a reproducible analysis dashboard.",
    "Machine Learning / AI": "Train and evaluate a predictive model.",
    "Quant / Trading": "Build a simple backtesting notebook.",
    "Finance / Investment": "Build a market or company analysis notebook.",
    "Consulting / Strategy": "Write a structured market-entry case study.",
    "Product / Business Analytics": "Analyze a product funnel.",
    "Healthcare / Biostatistics": "Analyze a public health dataset.",
    "Academia / Research": "Replicate a published analysis.",
    "Graduate Study": "Complete a small independent research replication.",
    "Public Sector / Policy": "Build a civic-data policy brief.",
}

COURSE_PLAN_STAGES = [
    "freshman_fall",
    "freshman_spring",
    "freshman_summer",
    "sophomore_fall",
    "sophomore_spring",
    "sophomore_summer",
    "junior_fall",
    "junior_spring",
]

COURSE_STAGE_GROUPS = {
    "freshman_fall": ["freshman_foundation"],
    "freshman_spring": ["freshman_foundation", "exploratory"],
    "freshman_summer": ["exploratory", "freshman_foundation"],
    "sophomore_fall": ["sophomore_core", "exploratory"],
    "sophomore_spring": ["sophomore_core", "junior_advanced"],
    "sophomore_summer": ["exploratory", "junior_advanced"],
    "junior_fall": ["junior_advanced", "senior_specialized"],
    "junior_spring": ["junior_advanced", "senior_specialized", "graduate_level"],
}

COURSE_PLAN_START_STAGE = {
    "freshman": "freshman_fall",
    "sophomore": "sophomore_fall",
    "junior": "junior_fall",
    "senior": "junior_spring",
}


def normalize_text(value) -> str:
    if value is None:
        return ""
    if pd.isna(value):
        return ""
    return " ".join(str(value).strip().casefold().split())


def _normalize_course_code(value: str) -> str:
    return " ".join(str(value).upper().strip().split())


def _canonical_skill(value: str) -> str:
    normalized = normalize_text(value)
    return SKILL_ALIASES.get(normalized, str(value).strip())


def infer_skills_from_completed_courses(completed_courses: Iterable[str]) -> list[str]:
    completed = {_normalize_course_code(course) for course in completed_courses}
    if not completed:
        return []

    skills = load_advisor_data().course_skill_map
    course_skills = skills[skills["course_code"].map(_normalize_course_code).isin(completed)]
    inferred = set(course_skills["skill"].dropna().astype(str))
    inferred.update(course_skills["skill_category"].dropna().astype(str))
    return sorted(inferred)


def _expanded_student_skills(profile: StudentProfile) -> set[str]:
    raw_skills = set(profile.current_skills)
    raw_skills.update(infer_skills_from_completed_courses(profile.completed_courses))

    expanded = set()
    for skill in raw_skills:
        if not str(skill).strip():
            continue
        expanded.add(str(skill).strip())
        expanded.add(_canonical_skill(str(skill)))
    return {normalize_text(skill) for skill in expanded if normalize_text(skill)}


def _path_requirements(career_path: str) -> pd.DataFrame:
    requirements = load_advisor_data().career_path_skill_requirements
    return requirements[requirements["career_path"] == career_path].copy()


def _covered_requirement_skills(profile: StudentProfile, career_path: str, requirement_level: str) -> set[str]:
    student_skills = _expanded_student_skills(profile)
    requirements = _path_requirements(career_path)
    path_skills = requirements[requirements["requirement_level"] == requirement_level]["skill"]
    return {skill for skill in path_skills if normalize_text(skill) in student_skills}


def _missing_requirement_skills(profile: StudentProfile, career_path: str, requirement_level: str) -> list[str]:
    student_skills = _expanded_student_skills(profile)
    requirements = _path_requirements(career_path)
    path_skills = requirements[requirements["requirement_level"] == requirement_level]["skill"]
    return [skill for skill in path_skills if normalize_text(skill) not in student_skills]


def _interest_paths(profile: StudentProfile) -> set[str]:
    paths = set()
    for interest in profile.interests:
        paths.update(INTEREST_TO_PATHS.get(normalize_text(interest), []))
    return paths


def _interest_score(profile: StudentProfile, career_path: str) -> int:
    matched_interests = [
        interest
        for interest in profile.interests
        if career_path in INTEREST_TO_PATHS.get(normalize_text(interest), [])
    ]
    if not profile.interests:
        return 0
    return min(30, len(matched_interests) * 15)


def _preferred_path_score(profile: StudentProfile, career_path: str) -> int:
    preferred = {normalize_text(path) for path in profile.preferred_career_paths}
    return 15 if normalize_text(career_path) in preferred else 0


def _skill_coverage_score(profile: StudentProfile, career_path: str, requirement_level: str, max_points: int) -> int:
    requirements = _path_requirements(career_path)
    path_skills = requirements[requirements["requirement_level"] == requirement_level]["skill"].tolist()
    if not path_skills:
        return 0
    covered = _covered_requirement_skills(profile, career_path, requirement_level)
    return round(len(covered) / len(path_skills) * max_points)


def _completed_course_score(profile: StudentProfile, career_path: str) -> int:
    completed = {_normalize_course_code(course) for course in profile.completed_courses}
    if not completed:
        return 0
    career_map = load_advisor_data().course_career_path_map
    relevant = career_map[
        (career_map["career_path"] == career_path)
        & (career_map["course_code"].map(_normalize_course_code).isin(completed))
    ]
    if relevant.empty:
        return 0
    return min(10, int(relevant["relevance_score"].clip(upper=5).sum()))


def _load_alumni_evidence() -> pd.DataFrame:
    return load_advisor_data().career_path_scorecards


def _alumni_evidence_for_path(career_path: str) -> dict[str, object]:
    evidence = _load_alumni_evidence()
    if evidence.empty or "career_path" not in evidence.columns:
        return {"record_count": 0, "top_companies": "not available", "top_roles": "not available", "top_skills": "not available"}
    match = evidence[evidence["career_path"] == career_path]
    if match.empty:
        return {"record_count": 0, "top_companies": "not available", "top_roles": "not available", "top_skills": "not available"}
    row = match.iloc[0]
    return {
        "record_count": int(row.get("record_count", 0)),
        "top_companies": str(row.get("top_companies", "")),
        "top_roles": str(row.get("top_roles", "")),
        "top_skills": str(row.get("top_skills", "")),
    }


def _alumni_evidence_score(career_path: str) -> int:
    count = int(_alumni_evidence_for_path(career_path)["record_count"])
    if count >= 10:
        return 10
    if count >= 5:
        return 7
    if count > 0:
        return 4
    return 0


def _fit_level(score: int) -> str:
    if score >= 70:
        return "high"
    if score >= 40:
        return "medium"
    return "low"


def _profile_has_signal(profile: StudentProfile) -> bool:
    fields = [
        profile.interests,
        profile.current_skills,
        profile.completed_courses,
        profile.preferred_career_paths,
        profile.goals,
    ]
    return any(any(str(value).strip() for value in values) for values in fields)


def _why_it_fits(profile: StudentProfile, career_path: str, score_parts: dict[str, int]) -> list[str]:
    reasons = []
    matched_interests = [
        interest
        for interest in profile.interests
        if career_path in INTEREST_TO_PATHS.get(normalize_text(interest), [])
    ]
    if matched_interests:
        reasons.append(f"Matches interests: {', '.join(matched_interests)}.")
    if score_parts["preferred_path"]:
        reasons.append("Listed as a preferred career path.")
    covered_required = sorted(_covered_requirement_skills(profile, career_path, "required"))
    if covered_required:
        reasons.append(f"Already covers required skills: {', '.join(covered_required)}.")
    if score_parts["completed_courses"]:
        reasons.append("Completed coursework already maps to this path.")
    evidence = _alumni_evidence_for_path(career_path)
    if evidence["record_count"]:
        reasons.append(f"Alumni evidence exists for this path with {evidence['record_count']} product-ready records.")
    if not reasons:
        reasons.append("Included as an exploratory option with available Duke course mappings.")
    return reasons


def _path_fit_details(profile: StudentProfile, career_path: str) -> dict[str, object]:
    score_parts = {
        "interest": _interest_score(profile, career_path),
        "preferred_path": _preferred_path_score(profile, career_path),
        "required_skills": _skill_coverage_score(profile, career_path, "required", 25),
        "recommended_skills": _skill_coverage_score(profile, career_path, "recommended", 10),
        "completed_courses": _completed_course_score(profile, career_path),
        "alumni_evidence": _alumni_evidence_score(career_path),
    }
    fit_score = max(0, min(100, sum(score_parts.values())))
    interest_alignment_score = round(
        min(100, (score_parts["interest"] + score_parts["preferred_path"]) / 45 * 100)
    )
    readiness_score = round(
        min(
            100,
            (
                score_parts["required_skills"]
                + score_parts["recommended_skills"]
                + score_parts["completed_courses"]
            )
            / 45
            * 100,
        )
    )
    return {
        "career_path": career_path,
        "fit_score": fit_score,
        "fit_level": _fit_level(fit_score),
        "interest_alignment_score": interest_alignment_score,
        "readiness_score": readiness_score,
        "score_parts": score_parts,
        "why_it_fits": _why_it_fits(profile, career_path, score_parts),
        "missing_required_skills": _missing_requirement_skills(profile, career_path, "required"),
        "missing_recommended_skills": _missing_requirement_skills(profile, career_path, "recommended"),
    }


def score_path_fit(profile: StudentProfile, career_path: str) -> int:
    if career_path not in KNOWN_CAREER_PATHS:
        return 0
    return int(_path_fit_details(profile, career_path)["fit_score"])


def recommend_career_paths(profile: StudentProfile, limit: int = 3) -> list[dict[str, object]]:
    candidates = set(KNOWN_CAREER_PATHS)
    candidates.update(_interest_paths(profile))
    candidates.update(path for path in profile.preferred_career_paths if path in KNOWN_CAREER_PATHS)
    scored = [_path_fit_details(profile, path) for path in sorted(candidates)]
    scored.sort(key=lambda row: (-int(row["fit_score"]), str(row["career_path"])))
    return scored[:limit]


def _stage_rank(academic_year: str, stage: str) -> int:
    priority = ACADEMIC_STAGE_PRIORITY.get(normalize_text(academic_year), ACADEMIC_STAGE_PRIORITY["freshman"])
    if stage in priority:
        return priority.index(stage)
    return len(priority)


def _stage_gate_rank(academic_year: str, stage: str, available_stages: set[str]) -> int:
    allowed = LOWER_STAGE_BY_YEAR.get(normalize_text(academic_year))
    if not allowed:
        return 0
    if not allowed & available_stages:
        return 0
    return 0 if stage in allowed else 1


def recommended_courses_for_path(profile: StudentProfile, career_path: str, limit: int = 5) -> list[dict[str, str]]:
    completed = {_normalize_course_code(course) for course in profile.completed_courses}
    missing_required_skills = set(_missing_requirement_skills(profile, career_path, "required"))
    missing_recommended_skills = set(_missing_requirement_skills(profile, career_path, "recommended"))
    missing_skills = missing_required_skills | missing_recommended_skills
    normalized_missing_required = {normalize_text(skill) for skill in missing_required_skills}
    normalized_missing_recommended = {normalize_text(skill) for skill in missing_recommended_skills}

    data = load_advisor_data()
    career_map = data.course_career_path_map
    courses = data.duke_courses
    skills = data.course_skill_map
    path_courses = career_map[career_map["career_path"] == career_path].copy()
    if path_courses.empty:
        return []

    course_skills = (
        skills.assign(
            normalized_course_code=skills["course_code"].map(_normalize_course_code),
            normalized_skill=skills["skill"].map(normalize_text),
            normalized_skill_category=skills["skill_category"].map(normalize_text),
        )
        .groupby("normalized_course_code")
        .agg(
            skill_categories=("skill_category", lambda values: sorted(set(values))),
            normalized_skill_values=("normalized_skill", lambda values: set(values)),
            normalized_category_values=("normalized_skill_category", lambda values: set(values)),
        )
        .reset_index()
    )
    recommendations = (
        path_courses.merge(courses, on="course_code", how="left")
        .assign(normalized_course_code=lambda df: df["course_code"].map(_normalize_course_code))
        .merge(course_skills, on="normalized_course_code", how="left")
    )
    recommendations = recommendations[~recommendations["normalized_course_code"].isin(completed)].copy()
    if recommendations.empty:
        return []

    available_stages = set(recommendations["recommended_stage"].dropna().astype(str))

    def matched_values(row) -> set[str]:
        skill_values = row.get("normalized_skill_values")
        category_values = row.get("normalized_category_values")
        values = set() if not isinstance(skill_values, set) else skill_values
        categories = set() if not isinstance(category_values, set) else category_values
        return values | categories

    recommendations["required_missing_match_count"] = recommendations.apply(
        lambda row: len(normalized_missing_required & matched_values(row)),
        axis=1,
    )
    recommendations["recommended_missing_match_count"] = recommendations.apply(
        lambda row: len(normalized_missing_recommended & matched_values(row)),
        axis=1,
    )
    recommendations["stage_rank"] = recommendations["recommended_stage"].map(
        lambda stage: _stage_rank(profile.academic_year, str(stage))
    )
    recommendations["stage_gate_rank"] = recommendations["recommended_stage"].map(
        lambda stage: _stage_gate_rank(profile.academic_year, str(stage), available_stages)
    )
    recommendations = recommendations.sort_values(
        [
            "stage_gate_rank",
            "required_missing_match_count",
            "recommended_missing_match_count",
            "stage_rank",
            "relevance_score",
            "course_code",
        ],
        ascending=[True, False, False, True, False, True],
    )

    rows = []
    for _, row in recommendations.head(limit).iterrows():
        categories = row.get("skill_categories")
        category_list = categories if isinstance(categories, list) else []
        taught_missing = [skill for skill in missing_skills if normalize_text(skill) in {normalize_text(item) for item in category_list}]
        if taught_missing:
            reason = f"Builds missing skills: {', '.join(sorted(taught_missing))}."
        else:
            reason = str(row.get("reason", f"Relevant to {career_path}."))
        rows.append(
            {
                "course_code": str(row["course_code"]),
                "course_title": str(row.get("course_title", "")),
                "reason": reason,
                "recommended_stage": str(row.get("recommended_stage", "")),
            }
        )
    return rows


def recommended_project_for_path(career_path: str) -> str:
    guidance = guidance_for_path(career_path)
    project = guidance.get("recommended_first_project")
    if project:
        return str(project)

    requirements = _path_requirements(career_path)
    if not requirements.empty:
        projects = [value for value in requirements["project_examples"].dropna().astype(str) if value]
        if projects:
            return projects[0]
    return FALLBACK_PROJECTS.get(career_path, "Build a small evidence-backed exploration project.")


def _project_examples_for_path(career_path: str) -> list[str]:
    requirements = _path_requirements(career_path)
    projects = []
    if not requirements.empty:
        for value in requirements["project_examples"].dropna().astype(str):
            for project in value.split(";"):
                project = project.strip()
                if project and project not in projects:
                    projects.append(project)
    first_project = recommended_project_for_path(career_path)
    if first_project not in projects:
        projects.insert(0, first_project)
    return projects


def _courses_for_path(profile: StudentProfile, career_path: str) -> pd.DataFrame:
    completed = {_normalize_course_code(course) for course in profile.completed_courses}
    missing_required_skills = set(_missing_requirement_skills(profile, career_path, "required"))
    missing_recommended_skills = set(_missing_requirement_skills(profile, career_path, "recommended"))
    normalized_missing_required = {normalize_text(skill) for skill in missing_required_skills}
    normalized_missing_recommended = {normalize_text(skill) for skill in missing_recommended_skills}
    data = load_advisor_data()
    path_courses = data.course_career_path_map[data.course_career_path_map["career_path"] == career_path].copy()
    if path_courses.empty:
        return pd.DataFrame()

    course_skills = (
        data.course_skill_map.assign(
            normalized_course_code=data.course_skill_map["course_code"].map(_normalize_course_code),
            normalized_skill=data.course_skill_map["skill"].map(normalize_text),
            normalized_skill_category=data.course_skill_map["skill_category"].map(normalize_text),
        )
        .groupby("normalized_course_code")
        .agg(
            skill_categories=("skill_category", lambda values: sorted(set(str(value) for value in values if str(value)))),
            normalized_skill_values=("normalized_skill", lambda values: set(values)),
            normalized_category_values=("normalized_skill_category", lambda values: set(values)),
        )
        .reset_index()
    )

    courses = (
        path_courses.merge(data.duke_courses, on="course_code", how="left")
        .assign(normalized_course_code=lambda df: df["course_code"].map(_normalize_course_code))
        .merge(course_skills, on="normalized_course_code", how="left")
    )
    courses = courses[~courses["normalized_course_code"].isin(completed)].copy()
    if courses.empty:
        return courses

    requirements = _path_requirements(career_path).assign(
        normalized_skill=lambda df: df["skill"].map(normalize_text)
    )
    priority_by_skill = requirements.set_index("normalized_skill")["priority_score"].to_dict()

    def matched_values(row) -> set[str]:
        skill_values = row.get("normalized_skill_values")
        category_values = row.get("normalized_category_values")
        values = set() if not isinstance(skill_values, set) else skill_values
        categories = set() if not isinstance(category_values, set) else category_values
        return values | categories

    def matched_requirement_priority(row) -> int:
        matched = (normalized_missing_required | normalized_missing_recommended) & matched_values(row)
        return int(sum(priority_by_skill.get(skill, 0) for skill in matched))

    courses["required_missing_match_count"] = courses.apply(
        lambda row: len(normalized_missing_required & matched_values(row)),
        axis=1,
    )
    courses["recommended_missing_match_count"] = courses.apply(
        lambda row: len(normalized_missing_recommended & matched_values(row)),
        axis=1,
    )
    courses["matched_requirement_priority_score"] = courses.apply(matched_requirement_priority, axis=1)
    courses["stage_rank"] = courses["recommended_stage"].map(
        lambda stage: _stage_rank(profile.academic_year, str(stage))
    )
    return courses.sort_values(
        [
            "required_missing_match_count",
            "recommended_missing_match_count",
            "matched_requirement_priority_score",
            "stage_rank",
            "relevance_score",
            "course_code",
        ],
        ascending=[False, False, False, True, False, True],
    ).reset_index(drop=True)


def _stage_action(stage: str, career_path: str) -> str:
    guidance = guidance_for_path(career_path)
    actions_by_stage = {
        "freshman_fall": guidance.get("fall_actions"),
        "freshman_spring": guidance.get("spring_actions"),
        "freshman_summer": guidance.get("internship_strategy"),
        "sophomore_fall": guidance.get("skills_to_learn"),
        "sophomore_spring": guidance.get("duke_opportunities"),
        "sophomore_summer": guidance.get("internship_strategy"),
        "junior_fall": guidance.get("networking_targets"),
        "junior_spring": guidance.get("spring_actions"),
    }
    action = actions_by_stage.get(stage)
    if action:
        return str(action)
    return f"Use this stage to build evidence for {career_path} through coursework, a project, and one focused outreach step."


def build_course_plan(profile: StudentProfile, career_path: str) -> dict[str, object]:
    courses = _courses_for_path(profile, career_path)
    missing_required = _missing_requirement_skills(profile, career_path, "required")
    missing_recommended = _missing_requirement_skills(profile, career_path, "recommended")
    skill_queue = missing_required + [skill for skill in missing_recommended if skill not in missing_required]
    projects = _project_examples_for_path(career_path)
    start_stage = COURSE_PLAN_START_STAGE.get(normalize_text(profile.academic_year), "freshman_fall")
    start_index = COURSE_PLAN_STAGES.index(start_stage)

    used_courses: set[str] = set()
    plan = []
    for index, stage in enumerate(COURSE_PLAN_STAGES):
        eligible = stage in COURSE_PLAN_STAGES[start_index:] or normalize_text(profile.academic_year) == "freshman"
        stage_groups = COURSE_STAGE_GROUPS[stage]
        stage_courses = []
        if eligible and not courses.empty:
            matches = courses[~courses["normalized_course_code"].isin(used_courses)].copy()
            matches["current_stage_fit"] = matches["recommended_stage"].astype(str).isin(stage_groups).astype(int)
            matches = matches.sort_values(
                [
                    "required_missing_match_count",
                    "recommended_missing_match_count",
                    "matched_requirement_priority_score",
                    "current_stage_fit",
                    "stage_rank",
                    "relevance_score",
                    "course_code",
                ],
                ascending=[False, False, False, False, True, False, True],
            )
            for _, row in matches.head(2).iterrows():
                used_courses.add(str(row["normalized_course_code"]))
                stage_courses.append(
                    {
                        "course_code": str(row["course_code"]),
                        "course_title": str(row.get("course_title", "")),
                        "recommended_stage": str(row.get("recommended_stage", "")),
                        "reason": str(row.get("reason", f"Relevant to {career_path}.")),
                    }
                )

        course_skill_categories = []
        if stage_courses:
            course_codes = {_normalize_course_code(course["course_code"]) for course in stage_courses}
            course_rows = courses[courses["normalized_course_code"].isin(course_codes)]
            for categories in course_rows["skill_categories"]:
                if isinstance(categories, list):
                    course_skill_categories.extend(categories)

        planned_skills = []
        for skill in skill_queue:
            if len(planned_skills) >= 3:
                break
            if course_skill_categories and normalize_text(skill) not in {
                normalize_text(category) for category in course_skill_categories
            }:
                continue
            planned_skills.append(skill)
        if not planned_skills:
            planned_skills = skill_queue[:2] or course_skill_categories[:2]

        project = projects[min(index, len(projects) - 1)] if projects else recommended_project_for_path(career_path)
        actions = [_stage_action(stage, career_path)]
        if stage_courses:
            actions.append("Use the recommended course work to produce a portfolio artifact or written reflection.")
        if stage in {"freshman_summer", "sophomore_summer"}:
            actions.append("Apply to Duke projects, research assistant roles, or exploratory internships tied to this path.")

        plan.append(
            {
                "stage": stage,
                "courses": stage_courses,
                "skills": planned_skills,
                "project": project,
                "actions": actions,
            }
        )

    return {"career_path": career_path, "plan": plan}


def build_career_path_details(career_path: str) -> dict[str, object]:
    requirements = _path_requirements(career_path)
    courses = _courses_for_path(StudentProfile(), career_path)
    evidence = _alumni_evidence_for_path(career_path)
    guidance = guidance_for_path(career_path)

    def requirement_rows(level: str) -> list[dict[str, object]]:
        rows = requirements[requirements["requirement_level"] == level].sort_values(
            ["priority_score", "skill"],
            ascending=[False, True],
        )
        return [
            {
                "skill": str(row["skill"]),
                "why_it_matters": str(row.get("why_it_matters", "")),
                "priority_score": int(row.get("priority_score", 0)),
            }
            for _, row in rows.iterrows()
        ]

    course_rows = []
    if not courses.empty:
        for _, row in courses.head(10).iterrows():
            course_rows.append(
                {
                    "course_code": str(row["course_code"]),
                    "course_title": str(row.get("course_title", "")),
                    "recommended_stage": str(row.get("recommended_stage", "")),
                    "reason": str(row.get("reason", "")),
                }
            )

    risks = [
        "Course mappings are directional planning guidance, not official degree audit advice.",
        "Alumni evidence is based on product-ready recent undergraduate records and should not be read as placement odds.",
    ]
    if evidence["record_count"] < 5:
        risks.insert(0, "Alumni sample size is small, so evidence for this path is lower confidence.")

    return {
        "career_path": career_path,
        "meaning": f"{career_path} is a Duke-specific planning path that combines relevant skills, courses, portfolio work, and alumni outcome evidence.",
        "required_skills": requirement_rows("required"),
        "recommended_skills": requirement_rows("recommended"),
        "duke_courses": course_rows,
        "suggested_projects": _project_examples_for_path(career_path),
        "common_companies": str(evidence["top_companies"]),
        "common_roles": str(evidence["top_roles"]),
        "top_alumni_skills": str(evidence["top_skills"]),
        "alumni_evidence": evidence,
        "guidance": {
            "freshman_accessibility": guidance.get("freshman_accessibility"),
            "technical_difficulty": guidance.get("technical_difficulty"),
            "duke_opportunities": guidance.get("duke_opportunities"),
            "internship_strategy": guidance.get("internship_strategy"),
            "networking_targets": guidance.get("networking_targets"),
        },
        "risks_limitations": risks,
    }


def build_30_day_action_plan(profile: StudentProfile, career_path: str) -> list[str]:
    missing_required = _missing_requirement_skills(profile, career_path, "required")
    missing_recommended = _missing_requirement_skills(profile, career_path, "recommended")
    courses = recommended_courses_for_path(profile, career_path, limit=2)
    guidance = guidance_for_path(career_path)
    project = recommended_project_for_path(career_path)

    actions = []
    if missing_required:
        actions.append(f"Spend week 1 on the highest-priority missing required skill: {missing_required[0]}.")
    elif missing_recommended:
        actions.append(f"Strengthen the next recommended skill: {missing_recommended[0]}.")
    else:
        actions.append("Use week 1 to deepen an existing strength with a small applied exercise.")

    if courses:
        course_text = "; ".join(f"{course['course_code']} {course['course_title']}" for course in courses)
        actions.append(f"Shortlist Duke course options for this path: {course_text}.")

    actions.append(f"Start the first portfolio project: {project}")

    duke_opportunities = guidance.get("duke_opportunities")
    if duke_opportunities:
        actions.append(f"Identify one Duke opportunity to contact or apply to: {duke_opportunities}")

    networking_targets = guidance.get("networking_targets")
    if networking_targets:
        actions.append(f"Schedule one informational conversation with: {networking_targets}")

    return actions[:5]


def build_advisor_report(profile: StudentProfile, limit: int = 3) -> dict[str, object]:
    if not _profile_has_signal(profile):
        exploratory_paths = [
            "Data Science / Analytics",
            "Software Engineering",
            "Machine Learning / AI",
        ][:limit]
        return {
            "profile_summary": {
                "academic_year": profile.academic_year,
                "interests": list(profile.interests),
                "current_skills": list(profile.current_skills),
                "completed_courses": list(profile.completed_courses),
                "preferred_career_paths": list(profile.preferred_career_paths),
                "goals": list(profile.goals),
                "inferred_skills": [],
                "profile_confidence": "low",
                "needs_more_profile_data": True,
            },
            "report_note": "Add interests, current skills, completed courses, goals, or preferred paths for personalized recommendations.",
            "recommendations": [
                {
                    "career_path": path,
                    "fit_score": 0,
                    "fit_level": "low",
                    "interest_alignment_score": 0,
                    "readiness_score": 0,
                    "why_it_fits": [
                        "Exploratory placeholder only; the profile does not include enough signal for a personalized recommendation."
                    ],
                    "missing_required_skills": [],
                    "missing_recommended_skills": [],
                    "recommended_courses": recommended_courses_for_path(profile, path, limit=3),
                    "first_project": recommended_project_for_path(path),
                    "next_30_days": [
                        "Add at least two interests and any completed Duke courses.",
                        "List current skills such as Python, statistics, SQL, writing, or research methods.",
                        "Choose one short-term goal, such as choosing courses or building a portfolio.",
                    ],
                    "alumni_evidence": _alumni_evidence_for_path(path),
                }
                for path in exploratory_paths
            ],
        }

    recommendations = []
    for recommendation in recommend_career_paths(profile, limit=limit):
        career_path = str(recommendation["career_path"])
        recommendations.append(
            {
                "career_path": career_path,
                "fit_score": recommendation["fit_score"],
                "fit_level": recommendation["fit_level"],
                "interest_alignment_score": recommendation["interest_alignment_score"],
                "readiness_score": recommendation["readiness_score"],
                "why_it_fits": recommendation["why_it_fits"],
                "missing_required_skills": recommendation["missing_required_skills"],
                "missing_recommended_skills": recommendation["missing_recommended_skills"],
                "recommended_courses": recommended_courses_for_path(profile, career_path),
                "first_project": recommended_project_for_path(career_path),
                "next_30_days": build_30_day_action_plan(profile, career_path),
                "alumni_evidence": _alumni_evidence_for_path(career_path),
            }
        )

    return {
        "profile_summary": {
            "academic_year": profile.academic_year,
            "interests": list(profile.interests),
            "current_skills": list(profile.current_skills),
            "completed_courses": list(profile.completed_courses),
            "preferred_career_paths": list(profile.preferred_career_paths),
            "goals": list(profile.goals),
            "inferred_skills": infer_skills_from_completed_courses(profile.completed_courses),
            "profile_confidence": "medium",
            "needs_more_profile_data": False,
        },
        "recommendations": recommendations,
    }
