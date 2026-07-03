# Duke Career Atlas Handoff Log

Use this file to coordinate UI/product and backend/data work. Append a new entry after each meaningful task.

## 2026-07-01 - Backend / Product Review

Files changed:

- `src/career_atlas/advisor.py`
- `tests/test_advisor.py`
- `app/streamlit_app.py`
- `app/profile_forms.py`
- `app/ui_components.py`
- `README.md`
- `docs/WORKSTREAM_PROTOCOL.md`
- `docs/HANDOFF_LOG.md`

Summary:

- Fixed Course Plan ranking so missing required skills, missing recommended skills, requirement priority, stage fit, and path relevance drive course order.
- Added Course Plan and Path Details advisor helpers.
- Refactored Streamlit into routing, profile form helpers, and UI render helpers.
- Kept the app focused on four pages: Advisor, Course Plan, Path Details, Admin / Data Review.
- Added coordination docs to prevent UI and backend chats from deleting each other's work.

Checks run:

- `python -m pytest -q`
- `python -m py_compile app/streamlit_app.py app/profile_forms.py app/ui_components.py src/career_atlas/advisor.py`
- `python scripts/run_pipeline.py`
- `Invoke-WebRequest http://localhost:8501`

Shared files touched:

- `README.md`
- `app/streamlit_app.py`
- `docs/WORKSTREAM_PROTOCOL.md`
- `docs/HANDOFF_LOG.md`

Notes for the UI chat:

- Preserve backend behavior in `src/career_atlas/advisor.py` and tests.
- UI work should primarily touch `app/streamlit_app.py`, `app/ui_components.py`, and `app/profile_forms.py`.
- The next shared feature should be Advisor-to-Course Plan handoff using `st.session_state`.

## 2026-07-01 18:13 +08:00 - UI / Product Design

Files changed:

- `app/streamlit_app.py`
- `app/profile_forms.py`
- `app/ui_components.py`
- `docs/HANDOFF_LOG.md`

Summary:

- Added Advisor-to-Course Plan handoff with `st.session_state.selected_profile`, `st.session_state.selected_path`, and routed page state.
- Added "Build roadmap for this path" CTAs to Advisor recommendations.
- Kept Course Plan focused on the immediate next stage first, with later stages in expanders.
- Added a compact GSAP stage overview, retained score-bar motion and active nav motion, and respected reduced-motion media queries.
- Improved profile form defaults so Course Plan can reuse an Advisor profile without re-entry.

Tests/checks run:

- `python -m py_compile app/streamlit_app.py app/profile_forms.py app/ui_components.py`
- `python -m pytest -q` (`55 passed`)
- Browser smoke test at `http://localhost:8501/` for Advisor CTA handoff to Course Plan.

Shared files touched:

- `app/streamlit_app.py`
- `docs/HANDOFF_LOG.md`

Notes for the backend chat:

- No `src/career_atlas/`, `tests/`, `scripts/`, or `data/curated/` files were edited by this UI pass.
- UI still calls existing advisor helpers: `build_advisor_report`, `build_course_plan`, and `build_career_path_details`.

## 2026-07-01 18:22 +08:00 - UI / Product Design

Files changed:

- `app/streamlit_app.py`
- `app/ui_components.py`
- `docs/HANDOFF_LOG.md`

Summary:

- Removed the visible Streamlit sidebar navigation from the app UI.
- Replaced sidebar routing with a top header page switcher using real Streamlit radio controls.
- Styled the top navigation as compact text buttons with a Duke-blue active underline.
- Preserved existing `st.session_state.page`, Advisor-to-Course Plan handoff, and backend helper calls.

Tests/checks run:

- `python -m py_compile app/streamlit_app.py app/profile_forms.py app/ui_components.py`
- `python -m pytest -q` (`55 passed`)
- Browser smoke test at `http://localhost:8501/`: sidebar hidden, top nav visible, Course Plan switch works.

Shared files touched:

- `app/streamlit_app.py`
- `docs/HANDOFF_LOG.md`

Notes for the backend chat:

- No backend/data/test files were edited by this change.
