# Duke Career Atlas Workstream Protocol

Use this protocol before any Codex chat edits the project. The goal is to let UI/product work and backend/data work happen in parallel without one chat deleting the other chat's progress.

## Required Start-of-Task Steps

1. Run `git status --short`.
2. Read this file.
3. Read `docs/HANDOFF_LOG.md`.
4. Inspect relevant diffs before editing files that are already modified.
5. Preserve changes from the other workstream unless the user explicitly asks to replace them.

## Workstream Ownership

### UI / Product Design Chat Owns

- `app/streamlit_app.py`
- `app/ui_components.py`
- `app/profile_forms.py`
- UI copy, layout, navigation, visual hierarchy, Streamlit rendering helpers
- GSAP or frontend interaction helpers embedded in Streamlit
- Product-flow docs and UI notes

### Backend / Data Chat Owns

- `src/career_atlas/`
- `tests/`
- `scripts/`
- `data/curated/`
- Data pipeline behavior
- Advisor scoring, course ranking, course-plan logic, path details logic
- Regression tests and backend verification

### Shared Files

- `README.md`
- `app/streamlit_app.py`
- `docs/WORKSTREAM_PROTOCOL.md`
- `docs/HANDOFF_LOG.md`

Shared files require extra care. Make the smallest possible change, preserve unrelated edits, and mention the file in the handoff log.

## Rules For Both Chats

- Do not delete files created by the other workstream.
- Do not revert modified files unless the user explicitly asks.
- Do not rewrite large files just to reorganize code.
- If a file contains changes you did not make, read the diff and edit around those changes.
- Prefer additive integration points over replacing another workstream's implementation.
- Keep final reports specific: files changed, tests run, shared files touched, and risks.

## Branch / Worktree Recommendation

Best setup:

- UI chat: `codex/ui-product-flow`
- Backend chat: `codex/backend-advisor-engine`

Even better, use separate git worktrees so each chat works in a separate folder, then merge intentionally.

## Required Handoff Entry

At the end of any meaningful task, append a short entry to `docs/HANDOFF_LOG.md` with:

- Date/time
- Workstream
- Files changed
- Summary
- Tests or checks run
- Shared files touched
- Notes for the other chat
