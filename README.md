# Duke Career Atlas

Duke Career Atlas is a local Python advising product for Duke Statistical Science career planning. The main experience is: tell the app who you are, and it gives you a practical Duke-specific career plan using curated Duke courses, skill requirements, deterministic fit logic, and alumni evidence when available.

The project is intentionally local-first: raw data stays in `data/raw/`, public-facing exports remove `source_name`, and student-facing advisor pages can run from the curated course data even when alumni pipeline outputs have not been generated yet.

## What It Produces

The pipeline creates three kinds of outputs:

- Cleaned alumni records in `data/processed/alumni_clean.csv`
- Product-ready exploration datasets in `data/processed/`
- Markdown and CSV summaries in `reports/`

The Streamlit app provides four pages:

- `Advisor`: default student experience with intake, top recommendations, fit/readiness scores, missing skills, Duke courses, first project, 30-day plan, and alumni evidence summary.
- `Course Plan`: semester/stage roadmap for one target career path, including courses, skills, projects, and actions.
- `Path Details`: explanatory career-path reference with required skills, recommended skills, Duke courses, suggested projects, common roles/companies, and risks.
- `Admin / Data Review`: maintainer-only review of exclusions and suspicious values from the alumni pipeline.

## Data Flow

```text
data/raw/duke_alumni_all.csv
  -> src/career_atlas/load_data.py
  -> src/career_atlas/clean_data.py
  -> data/manual/*.csv correction rules
  -> taxonomy, scoring, and product-readiness logic
  -> data/processed/*.csv
  -> reports/*.md and reports/*.csv
  -> app/streamlit_app.py
```

The main workflow is:

1. Validate the raw CSV has the expected columns.
2. Clean company, role, industry, location, and skill fields.
3. Apply manual aliases, overrides, invalid-term rules, and career-path rules from `data/manual/`.
4. Score data quality, career relevance, and freshman actionability.
5. Export product-ready and excluded recent-undergraduate datasets.
6. Export decision-mode datasets for the dashboard.
7. Write review files and summary reports.

## Repository Structure

```text
career-atlas/
  app/
    streamlit_app.py              # Page routing
    profile_forms.py              # Student intake forms
    ui_components.py              # CSS and page render helpers
  data/
    raw/                          # Source CSV input
    manual/                       # Editable correction rules
    processed/                    # Generated pipeline outputs
    review/                       # Generated review queues
  reports/                        # Generated markdown and summary CSVs
  scripts/
    run_pipeline.py               # Pipeline entrypoint
  src/career_atlas/
    clean_data.py                 # Main cleaning orchestration
    taxonomy.py                   # Role/company/industry/skill rules
    scoring.py                    # Quality and relevance scoring
    product.py                    # Product-ready filters and exports
    decision.py                   # Career decision exports and guidance
    export_reports.py             # Report generation
  tests/                          # Unit and regression tests
```

## Setup

Use Python 3.11 or newer.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

On macOS or Linux, activate the virtual environment with:

```bash
source .venv/bin/activate
```

## Run the Pipeline

From the project root:

```bash
python scripts/run_pipeline.py
```

The command reads `data/raw/duke_alumni_all.csv` and writes:

- `data/processed/alumni_clean.csv`
- `data/processed/alumni_product_ready.csv`
- `data/processed/recent_undergrad_product_ready.csv`
- `data/processed/recent_undergrad_excluded.csv`
- `data/processed/path_comparison.csv`
- `data/processed/target_company_shortlist.csv`
- `data/processed/career_path_scorecards.csv`
- `data/review/suspicious_records.csv`
- `data/review/suspicious_companies.csv`
- `data/review/suspicious_roles.csv`
- `reports/data_quality_report.md`
- `reports/career_summary.md`
- `reports/recent_undergrad_summary.md`
- `reports/career_path_summary.md`
- `reports/top_companies.csv`
- `reports/top_roles.csv`
- `reports/top_skills.csv`

## Run the App

Start Streamlit:

```bash
streamlit run app/streamlit_app.py
```

The app opens on the Advisor page with an example freshman profile rendered by default. `Advisor`, `Course Plan`, and `Path Details` use `data/curated/` and can run before alumni pipeline outputs exist. Alumni evidence degrades to `not available` when `data/processed/career_path_scorecards.csv` is missing.

Run the pipeline first only when using `Admin / Data Review` or when you want alumni evidence summaries in the student pages.

## Run Tests

```bash
python -m pytest -q
```

The tests cover taxonomy mapping, data cleaning, scoring, product-readiness filtering, advisor recommendations, course planning, career-path details, and decision-mode exports. Unit tests are designed to run without requiring pre-generated CSV outputs.

## Duke Course-to-Career Data Layer

The project now includes an initial curated Duke Course-to-Career data layer under `data/curated/`. It is separate from the alumni pipeline and is intended to support future advising features such as course planning, skill-gap checks, and career-path exploration.

The curated files are:

- `data/curated/duke_courses.csv`: Duke Statistical Science, Computer Science, and AI at Duke learning-resource rows with source URLs and last-checked dates.
- `data/curated/course_skill_map.csv`: one row per course-skill relationship, with a skill category, evidence type, confidence score, and notes.
- `data/curated/course_career_path_map.csv`: one row per course-career relationship, with relevance score, relevance level, recommended stage, and rationale.
- `data/curated/career_path_skill_requirements.csv`: career-path skill requirements with priority scores, example courses, and project examples.

Data comes only from official/public Duke sources plus clearly documented manual curation. Course codes and titles are drawn from Duke Statistical Science courses, Duke Statistical Science major/pathway pages, Duke Computer Science course catalog and degree/starting pages, and AI at Duke learning resources. Descriptions, skill tags, career-path relevance, confidence scores, and project examples are manually curated from the public course/resource titles and program context.

Skill mappings use evidence labels to show how each row was created:

- `explicit_from_course_title`
- `explicit_from_description`
- `inferred_from_course_topic`
- `manually_curated`

Career mappings align with the existing project paths: Software Engineering, Data Science / Analytics, Machine Learning / AI, Quant / Trading, Finance / Investment, Consulting / Strategy, Product / Business Analytics, Healthcare / Biostatistics, Academia / Research, Graduate Study, and Public Sector / Policy.

These mappings are directional advising data, not objective truth. They should be reviewed by Duke students, faculty, advisors, and domain practitioners before being used for high-stakes recommendations. Course availability, prerequisites, titles, and degree requirements can change, so refresh `last_checked`, source URLs, and mapping notes when updating the data.

Use the loader API in `src/career_atlas/course_data.py`:

```python
from career_atlas.course_data import (
    courses_for_career_path,
    skills_for_course,
    skill_gap_for_path,
)

courses_for_career_path("Data Science / Analytics")
skills_for_course("STA 325L")
skill_gap_for_path({"Statistics", "Programming"}, "Machine Learning / AI")
```

The seed data can be regenerated with:

```bash
python scripts/seed_course_data.py
```

After updating the curated CSVs, run:

```bash
pytest
python scripts/run_pipeline.py
```

## Four-Page Product

The app is intentionally no longer a broad data dashboard. The product pages are designed around student decisions.

### Advisor

The Student Career Advisor is powered by deterministic Python logic in `src/career_atlas/advisor.py`. It does not use an LLM chatbot. It turns a short student profile into ranked career-path recommendations.

The advisor accepts:

- `academic_year`: `freshman`, `sophomore`, `junior`, or `senior`
- `interests`: examples include AI, finance, software, data science, statistics, consulting, product, healthcare, research, and policy
- `current_skills`: skills the student already has, such as Python, SQL, Statistics, or Machine Learning
- `completed_courses`: Duke course codes such as `STA 199CCL` or `COMPSCI 201`
- `preferred_career_paths`: optional explicit target paths
- `goals`: examples include explore paths, find freshman internship, build portfolio, prepare for technical interviews, prepare for research, and choose courses

The advisor returns a structured dictionary with:

- profile summary and inferred skills from completed courses
- top recommended career paths
- fit score and fit level
- interest alignment score, which separates interest/preference signal from readiness
- readiness score, which reflects current skill and completed-course preparation
- explainable reasons for each fit
- missing required and recommended skills
- recommended Duke courses
- first project recommendation
- 30-day action plan
- alumni evidence from processed scorecards when available

The Advisor page is the default app view and includes an example freshman profile so the workflow is visible immediately. Users can replace the example interests, skills, courses, preferred paths, and goals with their own profile and submit the form.

Scoring is intentionally simple and capped at 100 points:

- interest match: up to 30 points
- preferred career path match: up to 15 points
- required skill coverage: up to 25 points
- recommended skill coverage: up to 10 points
- completed relevant courses: up to 10 points
- alumni evidence / path availability: up to 10 points

Example usage:

```python
from career_atlas.advisor import StudentProfile, build_advisor_report

profile = StudentProfile(
    academic_year="freshman",
    interests=["AI", "finance", "statistics"],
    current_skills=["Python", "Statistics"],
    completed_courses=["STA 199CCL"],
    preferred_career_paths=[],
    goals=["find freshman internship", "build portfolio"],
)

report = build_advisor_report(profile)
```

The engine uses `data/curated/` course-skill and course-career mappings for skills, missing-skill analysis, and course recommendations. It uses `data/processed/career_path_scorecards.csv` for alumni evidence when the pipeline has been run. Recommendations remain directional and should not be treated as objective career assignment or official academic advising.

Course recommendations prioritize missing required skills before missing recommended skills. Course-plan ranking then uses requirement priority score, academic-stage fit, and course-career relevance score. This keeps plans focused on path-specific foundations before generic exploratory resources. The advisor data tables are cached in memory through `AdvisorData` so repeated report generation does not reload every CSV on each helper call.

### Course Plan

`build_course_plan(profile, career_path)` returns an explainable stage plan with:

- `freshman_fall`
- `freshman_spring`
- `freshman_summer`
- `sophomore_fall`
- `sophomore_spring`
- `sophomore_summer`
- `junior_fall`
- `junior_spring`

Each stage includes recommended courses, skills, a project, and action items. Completed courses are excluded from future recommendations.

### Path Details

`build_career_path_details(career_path)` returns an explanatory view of one path: what it means, required and recommended skills, Duke courses, suggested projects, alumni evidence, common companies/roles, top alumni skills, and limitations.

### Admin / Data Review

`Admin / Data Review` is for maintainers. It requires pipeline outputs in `data/processed/` and `data/review/`. Student-facing pages do not require those files.

After `pip install -e .`, package imports should work from the project root without setting `PYTHONPATH` manually:

```bash
python -c "from career_atlas.advisor import StudentProfile, build_advisor_report; print('ok')"
```

## Manual Correction Workflow

Use the CSVs in `data/manual/` before changing Python taxonomy logic:

- `company_aliases.csv`: normalize employer names such as `Facebook` -> `Meta`
- `company_industry_overrides.csv`: assign known companies to industries
- `invalid_company_terms.csv`: flag values that are locations, roles, departments, or internal labels instead of companies
- `known_locations.csv`: identify location strings that appear in company fields
- `role_overrides.csv`: override role category, function, seniority, career path, and confidence
- `career_path_rules.csv`: regex rules for career-path assignment

After editing manual CSVs, run:

```bash
python scripts/run_pipeline.py
pytest
```

Then inspect:

- `data/review/suspicious_companies.csv`
- `data/review/suspicious_roles.csv`
- `data/processed/recent_undergrad_excluded.csv`
- `reports/data_quality_report.md`

## Product-Ready Record Definition

A product-ready record is a recent undergraduate outcome with:

- Undergraduate program level
- Graduation year 2018 or later
- Valid company
- Valid role
- Known career path
- Known industry
- Data quality score of at least 70

Excluded recent undergraduate records are written to `data/processed/recent_undergrad_excluded.csv` with `product_exclusion_reason` values for review.

## Privacy

The cleaned public dataset does not expose `source_name`. Each record receives an anonymized `alumni_id` such as `DukeStatSci_000001`. The raw CSV is kept unchanged in `data/raw/`.

## Current Limitations

- Many raw rows still lack both company and role, which limits reliable industry and path inference.
- Taxonomy is heuristic and should be treated as directional, not authoritative.
- Manual CSV quality matters because aliases and overrides directly affect product-ready exports.
- The app is an MVP for local advising, not a deployed multi-user product.
- Scores are useful for prioritization but should not be interpreted as exact employment probabilities.
- Alumni evidence may be unavailable until `python scripts/run_pipeline.py` has been run.

## Recommended Next Improvements

- Add a small fixture-based pipeline integration test that writes all outputs into a temporary directory.
- Add validation for manual CSV schemas and malformed confidence scores.
- Track quality metrics over time so manual cleanup progress is visible.
- Add Admin / Data Review filters for confidence source and exclusion reason.
- Document source-data refresh steps once the raw data collection workflow is stable.
