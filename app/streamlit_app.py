import sys
from pathlib import Path

import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from career_atlas.advisor import build_advisor_report, build_career_path_details, build_course_plan  # noqa: E402
from career_atlas.course_data import KNOWN_CAREER_PATHS  # noqa: E402
from profile_forms import profile_form  # noqa: E402
from ui_components import (  # noqa: E402
    apply_global_styles,
    page_header,
    profile_chips,
    render_admin_data_review,
    render_advisor_report,
    render_course_plan,
    render_page_nav,
    render_path_details,
)


DATA_DIR = PROJECT_ROOT / "data"
PROCESSED_DIR = DATA_DIR / "processed"
REVIEW_DIR = DATA_DIR / "review"

EXCLUDED_PATH = PROCESSED_DIR / "recent_undergrad_excluded.csv"
SUSPICIOUS_COMPANIES_PATH = REVIEW_DIR / "suspicious_companies.csv"
SUSPICIOUS_ROLES_PATH = REVIEW_DIR / "suspicious_roles.csv"
PAGES = ["Advisor", "Course Plan", "Path Details", "Admin / Data Review"]


st.set_page_config(page_title="Duke Career Atlas", layout="wide")
apply_global_styles()


@st.cache_data
def load_csv(path: Path) -> pd.DataFrame:
    if not path.exists():
        return pd.DataFrame()
    return pd.read_csv(path)


if "page" not in st.session_state:
    st.session_state.page = "Advisor"

selected_page = render_page_nav(st.session_state.page, PAGES)
if selected_page != st.session_state.page:
    st.session_state.page = selected_page
    st.rerun()
page = st.session_state.page

if page == "Advisor":
    page_header(
        "Advisor",
        "Student Career Advisor",
        "Build a Duke-specific career plan from your interests, skills, courses, and alumni evidence.",
    )
    st.markdown('<div class="atlas-workspace"></div>', unsafe_allow_html=True)
    left, right = st.columns([0.9, 1.35], gap="large")
    with left:
        submitted, use_example, profile = profile_form("advisor_intake", two_column=False)
    with right:
        if submitted or use_example:
            st.session_state.selected_profile = profile
            profile_chips(profile)
            selected_path = render_advisor_report(build_advisor_report(profile, limit=3))
            if selected_path:
                st.session_state.selected_profile = profile
                st.session_state.selected_path = selected_path
                st.session_state.page = "Course Plan"
                st.session_state.page_nav = "Course Plan"
                st.rerun()
        else:
            st.markdown(
                """
                <div class="advisor-empty">
                    <strong>Enter profile details, then build your plan.</strong><br>
                    Recommendations will show fit, missing skills, Duke courses, a first project, and the next 30 days.
                </div>
                """,
                unsafe_allow_html=True,
            )

elif page == "Course Plan":
    saved_profile = st.session_state.get("selected_profile")
    saved_path = st.session_state.get("selected_path", "Machine Learning / AI")
    page_header(
        "Course plan",
        "Course Plan Roadmap",
        "Use the selected Advisor profile to turn one target path into courses, skills, projects, and actions.",
    )
    st.markdown('<div class="atlas-workspace"></div>', unsafe_allow_html=True)
    career_paths = sorted(KNOWN_CAREER_PATHS)
    career_path = st.selectbox(
        "Career path",
        career_paths,
        index=career_paths.index(saved_path) if saved_path in career_paths else career_paths.index("Machine Learning / AI"),
    )
    if saved_profile is not None:
        st.session_state.selected_path = career_path
        st.markdown(
            """
            <div class="advisor-callout">
                <strong>Using your Advisor profile.</strong><br>
                Change the career path above to compare roadmaps without re-entering your profile.
            </div>
            """,
            unsafe_allow_html=True,
        )
        render_course_plan(build_course_plan(saved_profile, career_path), saved_profile)
        if st.button("Enter a different profile", key="course_plan_clear_profile"):
            st.session_state.pop("selected_profile", None)
            st.session_state.pop("selected_path", None)
            st.rerun()
    else:
        submitted, use_example, profile = profile_form(
            "course_plan_intake",
            submit_label="Build roadmap",
            two_column=False,
            example_default=True,
        )
        if submitted or use_example:
            st.session_state.selected_profile = profile
            st.session_state.selected_path = career_path
            render_course_plan(build_course_plan(profile, career_path), profile)
        else:
            st.markdown(
                """
                <div class="advisor-empty">
                    <strong>Select a path and build the roadmap.</strong><br>
                    The plan maps immediate courses, missing skills, projects, and actions.
                </div>
                """,
                unsafe_allow_html=True,
            )

elif page == "Path Details":
    selected_path = st.selectbox(
        "Career path",
        sorted(KNOWN_CAREER_PATHS),
        index=sorted(KNOWN_CAREER_PATHS).index("Data Science / Analytics"),
    )
    render_path_details(build_career_path_details(selected_path))

elif page == "Admin / Data Review":
    page_header(
        "Admin",
        "Admin / Data Review",
        "Functional maintainer view for product readiness, exclusions, and suspicious source values.",
    )
    missing_admin_files = [
        path
        for path in [EXCLUDED_PATH, SUSPICIOUS_COMPANIES_PATH, SUSPICIOUS_ROLES_PATH]
        if not path.exists()
    ]
    if missing_admin_files:
        st.error("Admin / Data Review requires processed review files. Run `python scripts/run_pipeline.py` first.")
        for path in missing_admin_files:
            st.write(f"- Missing: `{path}`")
    else:
        render_admin_data_review(
            excluded_df=load_csv(EXCLUDED_PATH),
            suspicious_companies=load_csv(SUSPICIOUS_COMPANIES_PATH),
            suspicious_roles=load_csv(SUSPICIOUS_ROLES_PATH),
        )
