from __future__ import annotations

import html

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from career_atlas.advisor import StudentProfile


DUKE_BLUE = "#012169"
ACTION_BLUE = "#005ea8"


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def apply_global_styles() -> None:
    st.markdown(
        f"""
        <style>
        :root {{
            --duke-blue: {DUKE_BLUE};
            --action-blue: {ACTION_BLUE};
            --ink: #172033;
            --muted: #5d6678;
            --line: #d9dde7;
            --surface: #f7f6f1;
            --panel: #ffffff;
        }}
        .stApp {{
            background: var(--surface);
            color: var(--ink);
            color-scheme: light;
        }}
        .block-container {{
            max-width: 1220px;
            padding: 4.5rem 2rem 2.5rem;
        }}
        section[data-testid="stSidebar"] {{
            display: none !important;
        }}
        div[data-testid="stSidebarCollapsedControl"] {{
            display: none !important;
        }}
        header[data-testid="stHeader"],
        .stAppHeader {{
            background: rgba(247, 246, 241, 0.98) !important;
            color: var(--ink) !important;
            box-shadow: 0 1px 0 rgba(217, 221, 231, 0.85);
        }}
        header[data-testid="stHeader"] *,
        .stAppHeader * {{
            color: var(--ink) !important;
        }}
        h1, h2, h3, p, li, label {{
            letter-spacing: 0;
        }}
        h1 {{
            font-size: clamp(2rem, 4vw, 3.15rem);
            line-height: 1.02;
            margin-bottom: 0.35rem;
            color: #111827;
        }}
        h2 {{
            font-size: 1.45rem;
            margin-top: 1.8rem;
        }}
        h3 {{
            font-size: 1.05rem;
        }}
        div[role="radiogroup"] label:has(input:checked) {{
            color: var(--duke-blue);
        }}
        .atlas-topbar {{
            display: flex;
            align-items: end;
            justify-content: space-between;
            gap: 1rem;
            border-bottom: 1px solid var(--line);
            padding-bottom: 0.85rem;
            margin-bottom: 1.75rem;
        }}
        .atlas-brand {{
            color: var(--duke-blue);
            font-size: 1.35rem;
            font-weight: 850;
            line-height: 1.05;
            letter-spacing: 0;
            white-space: nowrap;
        }}
        .atlas-nav-label {{
            color: var(--muted);
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            margin-bottom: 0.4rem;
        }}
        .atlas-topbar-rule {{
            border-bottom: 1px solid var(--line);
            margin: 0.35rem 0 1.75rem;
        }}
        div[data-testid="stRadio"] {{
            margin-bottom: 0;
        }}
        div[data-testid="stRadio"] > label {{
            display: none;
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.35rem 1rem;
            align-items: center;
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label {{
            min-height: 2.35rem;
            border-radius: 0;
            padding: 0.55rem 0.1rem 0.7rem;
            border-bottom: 2px solid transparent;
            background: transparent !important;
            color: #4f5b6f;
            font-weight: 700;
            transition: color 160ms ease, border-color 160ms ease;
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label > div:first-child {{
            display: none !important;
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label p,
        div[data-testid="stRadio"] div[role="radiogroup"] label span {{
            color: #4f5b6f !important;
            font-weight: 750 !important;
            opacity: 1 !important;
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {{
            color: var(--duke-blue) !important;
            border-bottom-color: var(--action-blue);
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) p,
        div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) span {{
            color: var(--duke-blue) !important;
            font-weight: 850 !important;
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label:hover {{
            color: var(--duke-blue);
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label:hover p,
        div[data-testid="stRadio"] div[role="radiogroup"] label:hover span {{
            color: var(--duke-blue) !important;
        }}
        .atlas-page-kicker {{
            color: var(--action-blue);
            font-weight: 700;
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 0.4rem;
        }}
        .atlas-subtitle {{
            max-width: 780px;
            color: var(--muted);
            font-size: 1.05rem;
            line-height: 1.55;
            margin-bottom: 1.2rem;
        }}
        .atlas-workspace {{
            border-top: 1px solid var(--line);
            padding-top: 1.25rem;
            margin-top: 1.25rem;
        }}
        .advisor-empty,
        .advisor-callout {{
            background: #ffffff;
            border: 1px dashed #c8cfdd;
            border-radius: 8px;
            padding: 1rem 1.1rem;
            color: var(--muted);
        }}
        .advisor-callout {{
            border-style: solid;
            border-left: 4px solid var(--action-blue);
            margin-bottom: 1rem;
        }}
        .profile-strip {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.55rem;
            margin: 0.55rem 0 1rem;
        }}
        .profile-chip {{
            border: 1px solid var(--line);
            border-radius: 999px;
            background: #ffffff;
            color: #263247;
            padding: 0.3rem 0.62rem;
            font-size: 0.86rem;
        }}
        .recommendation-shell {{
            background: #ffffff;
            border: 1px solid var(--line);
            border-left: 4px solid var(--action-blue);
            border-radius: 8px;
            padding: 1rem 1.05rem;
            margin-bottom: 1rem;
        }}
        .recommendation-kicker {{
            color: var(--action-blue);
            font-size: 0.76rem;
            font-weight: 800;
            letter-spacing: 0.08em;
            text-transform: uppercase;
        }}
        .recommendation-title {{
            margin: 0.15rem 0 0.55rem;
            font-size: clamp(1.35rem, 2.6vw, 1.9rem);
            line-height: 1.12;
            overflow-wrap: anywhere;
        }}
        .advice-grid {{
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.8rem 1.35rem;
            margin-top: 0.75rem;
        }}
        .advice-section h4 {{
            margin: 0 0 0.25rem;
            color: #263247;
            font-size: 0.9rem;
        }}
        .advice-section ul {{
            margin: 0;
            padding-left: 1.05rem;
        }}
        .advice-section li {{
            margin: 0 0 0.25rem;
            line-height: 1.4;
            color: #364256;
        }}
        .evidence-line {{
            margin-top: 0.8rem;
            padding-top: 0.7rem;
            border-top: 1px solid #e7e9ef;
            color: var(--muted);
            font-size: 0.9rem;
        }}
        .plan-focus {{
            background: #ffffff;
            border: 1px solid var(--line);
            border-left: 4px solid var(--action-blue);
            border-radius: 8px;
            padding: 1rem 1.05rem;
            margin: 1rem 0;
        }}
        .plain-section {{
            border-top: 1px solid var(--line);
            padding-top: 1.2rem;
            margin-top: 1.35rem;
        }}
        div[data-testid="stMetric"] {{
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: 8px;
            padding: 0.75rem 1rem;
        }}
        .stTextInput input,
        .stTextArea textarea,
        div[data-baseweb="select"],
        div[data-baseweb="select"] > div,
        div[data-baseweb="textarea"] textarea {{
            background: #ffffff !important;
            color: var(--ink) !important;
            border-color: #c8cfdd !important;
            border-radius: 7px !important;
        }}
        .stTextInput input::placeholder,
        .stTextArea textarea::placeholder,
        div[data-baseweb="select"] input::placeholder {{
            color: #667085 !important;
            opacity: 1 !important;
        }}
        div[data-baseweb="select"] div,
        div[data-baseweb="select"] svg,
        div[data-baseweb="select"] svg path,
        div[data-baseweb="select"] span,
        div[data-baseweb="select"] input,
        div[data-baseweb="select"] [role="button"],
        [role="listbox"],
        [role="listbox"] *,
        [role="option"],
        [role="option"] *,
        div[data-baseweb="popover"] li,
        div[data-baseweb="popover"] div,
        div[data-baseweb="popover"] span {{
            color: var(--ink) !important;
            fill: var(--ink) !important;
        }}
        [data-baseweb="tag"] {{
            background: #e8f1fb !important;
            color: var(--duke-blue) !important;
            border: 1px solid #b8cce5 !important;
            border-radius: 6px !important;
            max-width: 100%;
        }}
        [data-baseweb="tag"] span,
        [data-baseweb="tag"] svg,
        [data-baseweb="tag"] svg path {{
            color: var(--duke-blue) !important;
            fill: var(--duke-blue) !important;
            opacity: 1 !important;
        }}
        div[data-baseweb="popover"],
        div[data-baseweb="popover"] > div,
        div[data-baseweb="popover"] ul,
        [role="listbox"],
        div[data-baseweb="menu"],
        div[data-baseweb="menu"] ul {{
            background: #ffffff !important;
            color: var(--ink) !important;
            border-color: #c8cfdd !important;
        }}
        div[data-baseweb="menu"] li,
        div[data-baseweb="menu"] div,
        div[data-baseweb="menu"] span,
        [role="option"] {{
            color: var(--ink) !important;
            background: #ffffff !important;
        }}
        [role="option"]:hover,
        [role="option"][aria-selected="true"],
        div[data-baseweb="menu"] li:hover {{
            background: #e8f1fb !important;
            color: var(--duke-blue) !important;
        }}
        .stButton > button,
        .stFormSubmitButton > button {{
            min-height: 2.75rem;
            border-radius: 6px;
            background: var(--duke-blue);
            color: #ffffff !important;
            border: 1px solid var(--duke-blue);
            font-weight: 700;
            white-space: normal;
        }}
        .stButton > button *,
        .stFormSubmitButton > button * {{
            color: #ffffff !important;
            opacity: 1 !important;
        }}
        @media (max-width: 900px) {{
            .advice-grid {{
                grid-template-columns: 1fr;
            }}
            .atlas-topbar {{
                display: block;
            }}
            .atlas-brand {{
                margin-bottom: 0.8rem;
            }}
        }}
        @media (max-width: 760px) {{
            .block-container {{
                padding-top: 4.25rem;
                padding-left: 1rem;
                padding-right: 1rem;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(kicker: str, title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div class="atlas-page-kicker">{esc(kicker)}</div>
        <h1>{esc(title)}</h1>
        <p class="atlas-subtitle">{esc(subtitle)}</p>
        """,
        unsafe_allow_html=True,
    )


def render_page_nav(current_page: str, pages: list[str]) -> str:
    if "page_nav" not in st.session_state or st.session_state.page_nav not in pages:
        st.session_state.page_nav = current_page

    brand_col, nav_col = st.columns([0.85, 3.15], vertical_alignment="bottom")
    with brand_col:
        st.markdown('<div class="atlas-brand">Duke Career Atlas</div>', unsafe_allow_html=True)
    with nav_col:
        st.markdown('<div class="atlas-nav-label">Navigate</div>', unsafe_allow_html=True)
        selected_page = st.radio(
            "Navigate",
            pages,
            horizontal=True,
            index=pages.index(current_page) if current_page in pages else 0,
            key="page_nav",
            label_visibility="collapsed",
        )
    st.markdown('<div class="atlas-topbar-rule"></div>', unsafe_allow_html=True)
    return selected_page


def profile_chips(profile: StudentProfile) -> None:
    items = [
        ("Year", profile.academic_year.title()),
        ("Interests", ", ".join(profile.interests) or "Not specified"),
        ("Skills", ", ".join(profile.current_skills) or "Not specified"),
        ("Courses", ", ".join(profile.completed_courses) or "Not specified"),
        ("Goals", ", ".join(profile.goals) or "Not specified"),
    ]
    chips = "".join(
        f'<span class="profile-chip"><strong>{esc(label)}:</strong> {esc(value)}</span>'
        for label, value in items
    )
    st.markdown(f'<div class="profile-strip">{chips}</div>', unsafe_allow_html=True)


def evidence_text(evidence: dict[str, object]) -> str:
    if int(evidence.get("record_count", 0)) <= 0:
        return "Alumni evidence: not available."
    return (
        f"Alumni evidence: {evidence['record_count']} product-ready records. "
        f"Common companies: {evidence.get('top_companies') or 'not available'}. "
        f"Common roles: {evidence.get('top_roles') or 'not available'}."
    )


def _list_items(values: list[object], fallback: str) -> str:
    clean = [value for value in values if str(value).strip()]
    if not clean:
        clean = [fallback]
    return "".join(f"<li>{esc(value)}</li>" for value in clean)


def _score_motion(scores: dict[str, int], key: str) -> None:
    rows = "".join(
        f"""
        <div class="score-row">
            <div class="score-label"><span>{esc(label)}</span><strong data-score="{int(value)}">{int(value)}</strong></div>
            <div class="score-track"><div class="score-fill" data-score="{int(value)}" style="transform: scaleX({int(value) / 100});"></div></div>
        </div>
        """
        for label, value in scores.items()
    )
    components.html(
        f"""
        <!doctype html>
        <html>
        <head>
            <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
            <style>
                body {{ margin: 0; font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; color: #172033; }}
                .scores {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }}
                .score-label {{ display: flex; justify-content: space-between; gap: 8px; color: #4f5b6f; font-size: 12px; font-weight: 800; margin-bottom: 5px; }}
                .score-label strong {{ color: #172033; }}
                .score-label strong::after {{ content: "%"; }}
                .score-track {{ height: 7px; background: #edf0f5; border-radius: 999px; overflow: hidden; }}
                .score-fill {{ height: 100%; background: {ACTION_BLUE}; border-radius: 999px; transform-origin: left center; }}
                @media (max-width: 520px) {{ .scores {{ grid-template-columns: 1fr; }} }}
            </style>
        </head>
        <body>
            <div class="scores" id="{esc(key)}">{rows}</div>
            <script>
                const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
                if (!reduceMotion && window.gsap) {{
                    const root = document.getElementById("{esc(key)}");
                    gsap.fromTo(root.querySelectorAll(".score-fill"), {{ scaleX: 0 }}, {{ scaleX: (i, el) => Number(el.dataset.score || 0) / 100, duration: 0.42, stagger: 0.04, ease: "power2.out" }});
                    gsap.fromTo(root.querySelectorAll(".score-label strong"), {{ textContent: 0 }}, {{ textContent: (i, el) => Number(el.dataset.score || 0), duration: 0.42, snap: {{ textContent: 1 }}, ease: "power2.out" }});
                }}
            </script>
        </body>
        </html>
        """,
        height=72,
        scrolling=False,
    )


def render_advisor_report(report: dict[str, object]) -> str | None:
    summary = report["profile_summary"]
    if summary.get("needs_more_profile_data"):
        st.warning(report.get("report_note", "Add more profile data for personalized recommendations."))
    else:
        inferred = summary.get("inferred_skills", [])
        st.caption("Inferred skills from completed courses: " + ("; ".join(inferred) if inferred else "None yet"))

    selected_path = None
    st.markdown("### Recommended next paths")
    for index, recommendation in enumerate(report["recommendations"][:3], start=1):
        path = str(recommendation["career_path"])
        missing_skills = recommendation["missing_required_skills"] + recommendation["missing_recommended_skills"]
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="recommendation-kicker">Recommendation {index}</div>
                <h2 class="recommendation-title">{esc(path)}</h2>
                """,
                unsafe_allow_html=True,
            )
            _score_motion(
                {
                    "Fit": int(recommendation["fit_score"]),
                    "Interest": int(recommendation["interest_alignment_score"]),
                    "Readiness": int(recommendation["readiness_score"]),
                },
                key=f"score_{index}",
            )
            st.markdown(
                f"""
                    <div class="advice-grid">
                        <div class="advice-section">
                            <h4>Why this path fits</h4>
                            <ul>{_list_items(recommendation["why_it_fits"], "Use this as an exploratory option while adding more profile details.")}</ul>
                        </div>
                        <div class="advice-section">
                            <h4>Missing skills</h4>
                            <ul>{_list_items(missing_skills, "No major skill gaps identified.")}</ul>
                        </div>
                        <div class="advice-section">
                            <h4>Recommended courses</h4>
                            <ul>{_list_items([f"{course['course_code']} - {course['course_title']}" for course in recommendation["recommended_courses"][:4]], "No course recommendation available yet.")}</ul>
                        </div>
                        <div class="advice-section">
                            <h4>First project</h4>
                            <ul>{_list_items([recommendation["first_project"]], "Build one small evidence-backed project.")}</ul>
                            <h4>Next 30 days</h4>
                            <ul>{_list_items(recommendation["next_30_days"], "Pick one course, one skill, and one portfolio artifact to start.")}</ul>
                        </div>
                    </div>
                    <div class="evidence-line">{esc(evidence_text(recommendation["alumni_evidence"]))}</div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Build roadmap for this path", key=f"roadmap_cta_{index}_{path}", width="stretch"):
                selected_path = path
    return selected_path


DISPLAY_START_STAGE_BY_YEAR = {
    "freshman": "freshman_spring",
    "sophomore": "sophomore_fall",
    "junior": "junior_fall",
    "senior": "junior_spring",
}


def _stage_title(stage: str) -> str:
    return stage.replace("_", " ").title()


def _timeline_overview(stages: list[dict[str, object]]) -> None:
    items = "".join(
        f"""
        <div class="timeline-item">
            <span></span>
            <strong>{esc(_stage_title(str(stage["stage"])))}</strong>
        </div>
        """
        for stage in stages[:6]
    )
    components.html(
        f"""
        <!doctype html>
        <html>
        <head>
            <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
            <style>
                body {{ margin: 0; font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; color: #172033; }}
                .timeline {{ display: grid; gap: 8px; padding: 2px 0 8px; }}
                .timeline-item {{ display: grid; grid-template-columns: 14px 1fr; align-items: center; gap: 9px; min-height: 28px; }}
                .timeline-item span {{ width: 10px; height: 10px; border-radius: 50%; background: {ACTION_BLUE}; box-shadow: 0 0 0 4px #e8f1fb; }}
                .timeline-item strong {{ font-size: 13px; color: #263247; }}
            </style>
        </head>
        <body>
            <div class="timeline">{items}</div>
            <script>
                const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
                if (!reduceMotion && window.gsap) {{
                    gsap.fromTo(".timeline-item", {{ autoAlpha: 0, y: 8 }}, {{ autoAlpha: 1, y: 0, duration: 0.34, stagger: 0.05, ease: "power2.out" }});
                }}
            </script>
        </body>
        </html>
        """,
        height=max(52, min(len(stages[:6]) * 36, 220)),
        scrolling=False,
    )


def _stage_markdown(stage: dict[str, object]) -> None:
    courses = stage["courses"]
    if courses:
        st.markdown("**Courses**")
        for course in courses:
            st.write(f"- **{course['course_code']}** {course['course_title']}")
            st.caption(course["reason"])
    else:
        st.write("Courses: no new mapped course for this stage.")
    st.markdown("**Skills gained**")
    for skill in stage["skills"] or ["Use this stage for exploration and portfolio evidence."]:
        st.write(f"- {skill}")
    st.markdown("**Project**")
    st.write(stage["project"])
    st.markdown("**Action items**")
    for action in stage["actions"]:
        st.write(f"- {action}")


def render_course_plan(plan: dict[str, object], profile: StudentProfile) -> None:
    st.subheader(plan["career_path"])
    profile_chips(profile)

    stages = list(plan["plan"])
    start_stage = DISPLAY_START_STAGE_BY_YEAR.get(profile.academic_year.casefold(), stages[0]["stage"] if stages else "")
    start_index = next((index for index, stage in enumerate(stages) if stage["stage"] == start_stage), 0)
    visible_stages = stages[start_index:] or stages
    immediate = visible_stages[0] if visible_stages else None
    later = visible_stages[1:]

    if visible_stages:
        _timeline_overview(visible_stages)

    if immediate:
        st.markdown(
            f"""
            <section class="plan-focus">
                <div class="recommendation-kicker">Immediate next step</div>
                <h2 class="recommendation-title">{esc(_stage_title(immediate["stage"]))}</h2>
            </section>
            """,
            unsafe_allow_html=True,
        )
        _stage_markdown(immediate)

    if later:
        st.markdown("### Later roadmap stages")
        for index, stage in enumerate(later, start=1):
            with st.expander(_stage_title(stage["stage"]), expanded=index == 1):
                _stage_markdown(stage)


def render_path_details(details: dict[str, object]) -> None:
    page_header(
        "Path details",
        details["career_path"],
        "Use this reference view after you have a candidate path or roadmap.",
    )
    st.write(details["meaning"])

    evidence = details["alumni_evidence"]
    c1, c2, c3 = st.columns(3)
    c1.metric("Alumni records", evidence["record_count"])
    c2.metric("Freshman accessibility", details["guidance"]["freshman_accessibility"])
    c3.metric("Technical difficulty", details["guidance"]["technical_difficulty"])

    left, right = st.columns([1, 1], gap="large")
    with left:
        st.subheader("Required skills")
        for row in details["required_skills"]:
            st.markdown(f"- **{row['skill']}**: {row['why_it_matters']}")
        st.subheader("Recommended skills")
        for row in details["recommended_skills"]:
            st.markdown(f"- **{row['skill']}**: {row['why_it_matters']}")
        st.subheader("Suggested projects")
        for project in details["suggested_projects"]:
            st.markdown(f"- {project}")

    with right:
        st.subheader("Duke courses")
        for course in details["duke_courses"]:
            st.markdown(f"- **{course['course_code']}** {course['course_title']}")
            st.caption(course["recommended_stage"])
        st.subheader("Alumni evidence")
        st.write(evidence_text(evidence))
        st.write(f"Top alumni skills: {details['top_alumni_skills'] or 'not available'}")

    st.subheader("Risks / limitations")
    for risk in details["risks_limitations"]:
        st.markdown(f"- {risk}")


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


def render_admin_data_review(excluded_df: pd.DataFrame, suspicious_companies: pd.DataFrame, suspicious_roles: pd.DataFrame) -> None:
    st.subheader("Exclusion reasons")
    reasons = excluded_df["product_exclusion_reason"].fillna("").str.split("; ").explode()
    st.dataframe(reasons.value_counts().rename_axis("reason").reset_index(name="count"), hide_index=True, width="stretch")

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Suspicious company values")
        st.dataframe(suspicious_companies.head(50), hide_index=True, width="stretch")
    with c2:
        st.subheader("Suspicious role values")
        st.dataframe(suspicious_roles.head(50), hide_index=True, width="stretch")

    st.subheader("Sample excluded recent undergraduate records")
    st.dataframe(score_table(excluded_df.head(100)), hide_index=True, width="stretch")
