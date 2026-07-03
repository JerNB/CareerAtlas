from __future__ import annotations

import streamlit as st

from career_atlas.advisor import StudentProfile
from career_atlas.course_data import KNOWN_CAREER_PATHS


def parse_list_input(value: str) -> list[str]:
    return [piece.strip() for piece in value.replace(";", ",").split(",") if piece.strip()]


def profile_form(
    form_key: str,
    submit_label: str = "Build my plan",
    two_column: bool = True,
    initial_profile: StudentProfile | None = None,
    example_default: bool = True,
) -> tuple[bool, bool, StudentProfile]:
    interest_options = [
        "AI",
        "finance",
        "software",
        "data science",
        "statistics",
        "consulting",
        "product",
        "healthcare",
        "research",
        "policy",
    ]
    goal_options = [
        "explore paths",
        "find freshman internship",
        "build portfolio",
        "prepare for technical interviews",
        "prepare for research",
        "choose courses",
    ]
    use_example = st.toggle(
        "Use example profile",
        value=example_default if initial_profile is None else False,
        help="Prefills a realistic Duke freshman profile. Turn it off to start blank.",
        key=f"{form_key}_sample",
    )

    if initial_profile is not None and not use_example:
        default_year = initial_profile.academic_year
        default_interests = initial_profile.interests
        default_skills = ", ".join(initial_profile.current_skills)
        default_courses = ", ".join(initial_profile.completed_courses)
        default_paths = initial_profile.preferred_career_paths
        default_goals = initial_profile.goals
    else:
        default_year = "freshman"
        default_interests = ["AI", "finance", "statistics"] if use_example else []
        default_skills = "Python, Statistics" if use_example else ""
        default_courses = "STA 199CCL" if use_example else ""
        default_paths = []
        default_goals = ["find freshman internship", "build portfolio"] if use_example else []
    profile_mode = "example" if use_example else "custom"
    year_options = ["freshman", "sophomore", "junior", "senior"]

    with st.form(form_key):
        c1, c2 = st.columns(2) if two_column else (st.container(), st.container())
        with c1:
            academic_year = st.selectbox(
                "Academic year",
                year_options,
                index=year_options.index(default_year) if default_year in year_options else 0,
                key=f"{form_key}_{profile_mode}_year",
            )
            interests = st.multiselect(
                "Interests",
                interest_options,
                default=default_interests,
                key=f"{form_key}_{profile_mode}_interests",
            )
            preferred_paths = st.multiselect(
                "Preferred paths",
                sorted(KNOWN_CAREER_PATHS),
                default=[path for path in default_paths if path in KNOWN_CAREER_PATHS],
                key=f"{form_key}_{profile_mode}_paths",
            )
        with c2:
            current_skills_text = st.text_area(
                "Current skills",
                value=default_skills,
                placeholder="Python, Statistics, SQL",
                key=f"{form_key}_{profile_mode}_skills",
            )
            completed_courses_text = st.text_area(
                "Completed courses",
                value=default_courses,
                placeholder="STA 199CCL, COMPSCI 101L",
                key=f"{form_key}_{profile_mode}_courses",
            )
            goals = st.multiselect(
                "Goals",
                goal_options,
                default=default_goals,
                key=f"{form_key}_{profile_mode}_goals",
            )
        submitted = st.form_submit_button(submit_label, width="stretch")

    profile = StudentProfile(
        academic_year=academic_year,
        interests=interests,
        current_skills=parse_list_input(current_skills_text),
        completed_courses=[course.upper() for course in parse_list_input(completed_courses_text)],
        preferred_career_paths=preferred_paths,
        goals=goals,
    )
    return submitted, use_example, profile
