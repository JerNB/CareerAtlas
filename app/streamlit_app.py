import sys
from pathlib import Path

import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from career_atlas.decision import DECISION_MODE_PATHS, career_decision_records, freshman_action_plan
from career_atlas.advisor import StudentProfile, build_advisor_report
from career_atlas.course_data import KNOWN_CAREER_PATHS


DATA_DIR = PROJECT_ROOT / "data"
PROCESSED_DIR = DATA_DIR / "processed"
REVIEW_DIR = DATA_DIR / "review"

PRODUCT_READY_PATH = PROCESSED_DIR / "recent_undergrad_product_ready.csv"
EXCLUDED_PATH = PROCESSED_DIR / "recent_undergrad_excluded.csv"
CLEAN_PATH = PROCESSED_DIR / "alumni_clean.csv"
PATH_COMPARISON_PATH = PROCESSED_DIR / "path_comparison.csv"
TARGET_SHORTLIST_PATH = PROCESSED_DIR / "target_company_shortlist.csv"
SCORECARDS_PATH = PROCESSED_DIR / "career_path_scorecards.csv"


st.set_page_config(page_title="Duke Career Atlas", layout="wide")

st.markdown(
    """
    <style>
    .block-container {padding-top: 1.25rem; padding-bottom: 2rem;}
    div[data-testid="stMetric"] {background: #f7f7f5; border: 1px solid #e3e2dc; padding: 0.75rem 1rem;}
    h1, h2, h3 {letter-spacing: 0;}
    .trust-note {color: #555; font-size: 0.9rem; border-left: 3px solid #6b7280; padding-left: 0.75rem;}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_csv(path: Path) -> pd.DataFrame:
    if not path.exists():
        return pd.DataFrame()
    return pd.read_csv(path)


def split_skills(series: pd.Series) -> pd.Series:
    skills = []
    for value in series.fillna(""):
        skills.extend([skill.strip() for skill in str(value).split(";") if skill.strip()])
    return pd.Series(skills, dtype="object")


def top_counts(df: pd.DataFrame, column: str, n: int = 15) -> pd.DataFrame:
    if df.empty or column not in df:
        return pd.DataFrame(columns=[column, "count"])
    return df[column].replace("", pd.NA).dropna().value_counts().head(n).rename_axis(column).reset_index(name="count")


def score_table(df: pd.DataFrame) -> pd.DataFrame:
    columns = [
        "alumni_id",
        "grad_year",
        "current_company_clean",
        "current_role_clean",
        "industry_clean",
        "career_path",
        "skills_list",
        "career_relevance_score",
        "freshman_actionability_score",
        "data_quality_score",
    ]
    return df[[column for column in columns if column in df.columns]]


def trust_note() -> None:
    st.markdown(
        """
        <div class="trust-note">
        Defaults use product-ready recent undergraduate records. Product-ready records exclude missing or low-confidence
        company, role, industry, or career path fields. Use this as directional career exploration, not exact employment statistics.
        </div>
        """,
        unsafe_allow_html=True,
    )


def advisor_note() -> None:
    st.markdown(
        """
        <div class="trust-note">
        Advisor recommendations combine your profile with curated Duke course mappings and alumni outcome evidence.
        Treat this as planning guidance, not official academic advising or a guarantee of internship outcomes.
        </div>
        """,
        unsafe_allow_html=True,
    )


def parse_list_input(value: str) -> list[str]:
    return [piece.strip() for piece in value.replace(";", ",").split(",") if piece.strip()]


def render_advisor_report(report: dict[str, object]) -> None:
    summary = report["profile_summary"]

    if summary.get("needs_more_profile_data"):
        st.warning(report.get("report_note", "Add more profile data for personalized recommendations."))
    else:
        inferred = summary.get("inferred_skills", [])
        st.caption("Inferred skills: " + ("; ".join(inferred) if inferred else "none"))

    for recommendation in report["recommendations"]:
        with st.container(border=True):
            st.subheader(recommendation["career_path"])
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Fit", recommendation["fit_score"])
            m2.metric("Level", recommendation["fit_level"].title())
            m3.metric("Interest", recommendation["interest_alignment_score"])
            m4.metric("Readiness", recommendation["readiness_score"])

            left, right = st.columns([1, 1])
            with left:
                st.markdown("**Why it fits**")
                for reason in recommendation["why_it_fits"]:
                    st.write(f"- {reason}")
                st.markdown("**Missing skills**")
                required = recommendation["missing_required_skills"] or ["No required gaps identified"]
                recommended = recommendation["missing_recommended_skills"] or ["No recommended gaps identified"]
                st.write("Required: " + "; ".join(required))
                st.write("Recommended: " + "; ".join(recommended))
                st.markdown("**First project**")
                st.write(recommendation["first_project"])
            with right:
                st.markdown("**Recommended courses**")
                course_rows = recommendation["recommended_courses"]
                if course_rows:
                    st.dataframe(pd.DataFrame(course_rows), hide_index=True, use_container_width=True)
                else:
                    st.write("No course recommendations available.")
                st.markdown("**Next 30 days**")
                for action in recommendation["next_30_days"]:
                    st.write(f"- {action}")

            evidence = recommendation["alumni_evidence"]
            st.caption(
                f"Alumni evidence: {evidence['record_count']} records | "
                f"Companies: {evidence['top_companies']} | Roles: {evidence['top_roles']}"
            )


def outcome_cards(df: pd.DataFrame, limit: int = 6) -> None:
    show = df.sort_values(
        ["freshman_actionability_score", "career_relevance_score", "data_quality_score"],
        ascending=[False, False, False],
    ).head(limit)
    for _, row in show.iterrows():
        with st.container(border=True):
            st.subheader(f"{int(row['grad_year'])} - {row['current_company_clean']}")
            st.write(f"{row['current_role_clean']} - {row['industry_clean']} - {row['career_path']}")
            st.caption(row.get("skills_list", ""))
            c1, c2, c3 = st.columns(3)
            c1.metric("Relevance", int(row["career_relevance_score"]))
            c2.metric("Actionability", int(row["freshman_actionability_score"]))
            c3.metric("Quality", int(row["data_quality_score"]))


clean_df = load_csv(CLEAN_PATH)
product_df = load_csv(PRODUCT_READY_PATH)
excluded_df = load_csv(EXCLUDED_PATH)
path_comparison_df = load_csv(PATH_COMPARISON_PATH)
target_shortlist_df = load_csv(TARGET_SHORTLIST_PATH)
scorecards_df = load_csv(SCORECARDS_PATH)

if clean_df.empty or product_df.empty:
    st.title("Duke Career Atlas")
    st.error("Processed data is missing. Run `python scripts/run_pipeline.py` first.")
    st.stop()

st.sidebar.title("Duke Career Atlas")
mode = st.sidebar.radio(
    "Mode",
    ["All product-ready records", "Internship / career decision mode"],
)
decision_mode = mode == "Internship / career decision mode"
active_df = career_decision_records(product_df, hide_deprioritized=True) if decision_mode else product_df.copy()

page = st.sidebar.radio(
    "View",
    [
        "Student Career Advisor",
        "Overview",
        "Career Path Explorer",
        "Career Path Scorecards",
        "Path Comparison",
        "Target Company Shortlist",
        "Freshman Action Plan",
        "Company Explorer",
        "Personal Fit Ranking",
        "Data Review Queue",
    ],
)

recent_undergrads = clean_df[(clean_df["program_level"] == "Undergraduate") & (clean_df["grad_year"] >= 2018)]

if page == "Overview":
    st.title("Overview")
    trust_note()
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total records", len(clean_df))
    c2.metric("Recent undergrads", len(recent_undergrads))
    c3.metric("Product-ready", len(product_df))
    c4.metric("Decision-mode records", len(career_decision_records(product_df)))
    c5.metric("Ready share", f"{len(product_df) / max(len(recent_undergrads), 1) * 100:.1f}%")

    left, right = st.columns(2)
    with left:
        st.subheader("Career Paths")
        st.bar_chart(active_df["career_path"].value_counts())
        st.subheader("Top Companies")
        st.dataframe(top_counts(active_df, "current_company_clean", 20), hide_index=True, use_container_width=True)
    with right:
        st.subheader("Industries")
        st.bar_chart(active_df["industry_clean"].value_counts())
        st.subheader("Top Roles")
        st.dataframe(top_counts(active_df, "current_role_clean", 20), hide_index=True, use_container_width=True)

elif page == "Career Path Explorer":
    st.title("Career Path Explorer")
    trust_note()
    paths = sorted(active_df["career_path"].dropna().unique())
    selected_path = st.selectbox("Career path", paths)
    scoped = active_df[active_df["career_path"] == selected_path]
    c1, c2, c3 = st.columns(3)
    c1.metric("Records", len(scoped))
    c2.metric("Avg relevance", f"{scoped['career_relevance_score'].mean():.1f}")
    c3.metric("Avg actionability", f"{scoped['freshman_actionability_score'].mean():.1f}")
    a, b, c, d = st.columns(4)
    a.dataframe(top_counts(scoped, "current_company_clean", 10), hide_index=True, use_container_width=True)
    b.dataframe(top_counts(scoped, "current_role_clean", 10), hide_index=True, use_container_width=True)
    c.dataframe(top_counts(scoped, "industry_clean", 10), hide_index=True, use_container_width=True)
    d.dataframe(split_skills(scoped["skills_list"]).value_counts().head(10).rename_axis("skill").reset_index(name="count"), hide_index=True, use_container_width=True)
    st.subheader("Sample Outcomes")
    outcome_cards(scoped)

elif page == "Career Path Scorecards":
    st.title("Career Path Scorecards")
    trust_note()
    display = scorecards_df[scorecards_df["career_path"].isin(DECISION_MODE_PATHS)] if decision_mode else scorecards_df
    st.dataframe(display, hide_index=True, use_container_width=True)
    selected_path = st.selectbox("Scorecard detail", sorted(display["career_path"].unique()))
    row = display[display["career_path"] == selected_path].iloc[0]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Records", int(row["record_count"]))
    c2.metric("Share", f"{row['share_of_product_ready_records']}%")
    c3.metric("Avg actionability", row["average_freshman_actionability_score"])
    c4.metric("Data confidence", row["data_confidence_level"])
    st.write(f"First project: {row['recommended_first_project']}")
    st.write(f"Freshman actions: {row['recommended_freshman_actions']}")

elif page == "Path Comparison":
    st.title("Path Comparison")
    trust_note()
    display = path_comparison_df[path_comparison_df["career_path"].isin(DECISION_MODE_PATHS)] if decision_mode else path_comparison_df
    st.dataframe(display, hide_index=True, use_container_width=True)

elif page == "Target Company Shortlist":
    st.title("Target Company Shortlist")
    trust_note()
    display = target_shortlist_df.copy()
    if decision_mode:
        mask = display["career_paths_represented"].fillna("").str.contains("|".join(DECISION_MODE_PATHS), regex=True)
        display = display[mask]
    tiers = st.multiselect("Tier", sorted(display["tier"].unique()), default=sorted(display["tier"].unique()))
    if tiers:
        display = display[display["tier"].isin(tiers)]
    st.download_button(
        "Download shortlist CSV",
        display.to_csv(index=False),
        file_name="target_company_shortlist.csv",
        mime="text/csv",
    )
    st.dataframe(display, hide_index=True, use_container_width=True)

elif page == "Freshman Action Plan":
    st.title("Freshman Action Plan")
    trust_note()
    default_paths = ["Software Engineering", "Data Science / Analytics", "Quant / Trading"]
    paths = st.multiselect(
        "Career paths",
        sorted(product_df["career_path"].unique()),
        default=[path for path in default_paths if path in set(product_df["career_path"])],
    )
    plan = freshman_action_plan(paths)
    st.dataframe(plan, hide_index=True, use_container_width=True)

elif page == "Student Career Advisor":
    st.title("Student Career Advisor")
    advisor_note()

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
    sample_profile = st.checkbox(
        "Use example freshman profile",
        value=True,
        help="Prefills a realistic starting point so you can see how the advisor works.",
    )

    default_interests = ["AI", "finance", "statistics"] if sample_profile else []
    default_skills = "Python, Statistics" if sample_profile else ""
    default_courses = "STA 199CCL" if sample_profile else ""
    default_goals = ["find freshman internship", "build portfolio"] if sample_profile else []

    with st.form("advisor_intake"):
        c1, c2 = st.columns(2)
        with c1:
            academic_year = st.selectbox("Academic year", ["freshman", "sophomore", "junior", "senior"])
            interests = st.multiselect("Interests", interest_options, default=default_interests)
            preferred_paths = st.multiselect("Preferred career paths", sorted(KNOWN_CAREER_PATHS))
        with c2:
            current_skills_text = st.text_area(
                "Current skills",
                value=default_skills,
                placeholder="Python, Statistics, SQL",
            )
            completed_courses_text = st.text_area(
                "Completed courses",
                value=default_courses,
                placeholder="STA 199CCL, COMPSCI 101L",
            )
            goals = st.multiselect("Goals", goal_options, default=default_goals)
        submitted = st.form_submit_button("Build advisor report")

    if submitted or sample_profile:
        current_skills = parse_list_input(current_skills_text)
        completed_courses = [course.upper() for course in parse_list_input(completed_courses_text)]
        profile = StudentProfile(
            academic_year=academic_year,
            interests=interests,
            current_skills=current_skills,
            completed_courses=completed_courses,
            preferred_career_paths=preferred_paths,
            goals=goals,
        )
        report = build_advisor_report(profile)
        render_advisor_report(report)
    else:
        st.info("Enter a profile or enable the example profile to generate recommendations.")

elif page == "Company Explorer":
    st.title("Company Explorer")
    trust_note()
    companies = sorted(active_df["current_company_clean"].dropna().unique())
    query = st.text_input("Search company")
    options = [company for company in companies if query.lower() in company.lower()] if query else companies
    selected_company = st.selectbox("Company", options)
    scoped = active_df[active_df["current_company_clean"] == selected_company]
    st.metric("Records", len(scoped))
    left, middle, right = st.columns(3)
    left.dataframe(top_counts(scoped, "career_path", 10), hide_index=True, use_container_width=True)
    middle.dataframe(top_counts(scoped, "current_role_clean", 10), hide_index=True, use_container_width=True)
    right.dataframe(split_skills(scoped["skills_list"]).value_counts().head(10).rename_axis("skill").reset_index(name="count"), hide_index=True, use_container_width=True)
    st.subheader("Sample Records")
    st.dataframe(score_table(scoped), hide_index=True, use_container_width=True)

elif page == "Personal Fit Ranking":
    st.title("Personal Fit Ranking")
    trust_note()
    filtered = active_df.copy()
    with st.sidebar:
        st.subheader("Filters")
        career_paths = st.multiselect("Career path", sorted(active_df["career_path"].unique()))
        industries = st.multiselect("Industry", sorted(active_df["industry_clean"].unique()))
        companies = st.multiselect("Company", sorted(active_df["current_company_clean"].unique()))
        years = st.multiselect("Grad year", sorted(active_df["grad_year"].unique()))
        min_action = st.slider("Minimum actionability", 0, 100, 0)
        min_relevance = st.slider("Minimum relevance", 0, 100, 0)
    if career_paths:
        filtered = filtered[filtered["career_path"].isin(career_paths)]
    if industries:
        filtered = filtered[filtered["industry_clean"].isin(industries)]
    if companies:
        filtered = filtered[filtered["current_company_clean"].isin(companies)]
    if years:
        filtered = filtered[filtered["grad_year"].isin(years)]
    filtered = filtered[
        (filtered["freshman_actionability_score"] >= min_action)
        & (filtered["career_relevance_score"] >= min_relevance)
    ].sort_values(
        ["freshman_actionability_score", "career_relevance_score", "data_quality_score"],
        ascending=[False, False, False],
    )
    st.metric("Matching records", len(filtered))
    st.dataframe(score_table(filtered), hide_index=True, use_container_width=True)

elif page == "Data Review Queue":
    st.title("Data Review Queue")
    trust_note()
    st.subheader("Exclusion Reasons")
    reasons = excluded_df["product_exclusion_reason"].fillna("").str.split("; ").explode()
    st.dataframe(reasons.value_counts().rename_axis("reason").reset_index(name="count"), hide_index=True, use_container_width=True)
    suspicious_companies = load_csv(REVIEW_DIR / "suspicious_companies.csv")
    suspicious_roles = load_csv(REVIEW_DIR / "suspicious_roles.csv")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Suspicious Company Values")
        st.dataframe(suspicious_companies.head(50), hide_index=True, use_container_width=True)
    with c2:
        st.subheader("Suspicious Role Values")
        st.dataframe(suspicious_roles.head(50), hide_index=True, use_container_width=True)
    st.subheader("Sample Excluded Recent Undergraduate Records")
    st.dataframe(score_table(excluded_df.head(100)), hide_index=True, use_container_width=True)
