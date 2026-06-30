# Duke Course-to-Career Data Sources

Last checked: 2026-06-30

This report documents the public sources used for the initial `data/curated/` Duke Course-to-Career data layer. No LinkedIn or restricted/private platform data was used.

## Sources Used

| Source URL | Data collected | Extraction method | Limitations and assumptions |
|---|---|---|---|
| https://stat.duke.edu/courses | Statistical Science course codes and titles, including statistics, inference, modeling, computing, data science, ML, health data science, and communication courses. | Directly read from the official public course listing; descriptions and mappings manually curated from titles and course/program context. | Listing-level data does not always include full descriptions, prerequisites, offering cadence, or current enrollment constraints. |
| https://stat.duke.edu/undergraduate/major | Statistical Science major requirements and core course context, including STA 199CCL, STA 221L, STA 240L, STA 323L, STA 332, STA 402L, STA 440L, and Data Science concentration electives. | Directly read for requirement context; course-career and course-skill mappings manually curated. | Requirements can vary by catalog year and student situation. The mapping should not replace official advising. |
| https://stat.duke.edu/undergraduate/major/pathways | Statistical Science pathway context for how students sequence courses and connect them to applied interests. | Consulted for pathway framing and manual curation. | Pathways are examples, not universal plans. |
| https://stat.duke.edu/undergraduate/degree-options | Statistical Science degree-option context. | Consulted for program context and limitations. | No row was directly extracted only from this page in the initial seed dataset. |
| https://cs.duke.edu/course-catalog | Computer Science course codes and titles, including foundations, software, systems, data, AI/ML, NLP, optimization, vision, and advanced algorithms. | Directly read from the official public course catalog; descriptions and mappings manually curated from titles and catalog context. | Catalog listings may not reflect every term's actual offerings or seat availability. |
| https://cs.duke.edu/undergraduate/degrees | Computer Science degree requirement context, including AI-related requirement options. | Consulted for requirement context; some AI-related notes in `duke_courses.csv` reference this page. | Degree requirements can change by catalog year. |
| https://cs.duke.edu/undergraduate/starting | Computer Science starting-course guidance for COMPSCI 94, COMPSCI 101L, and COMPSCI 201. | Directly read for starting-course notes and typical offering guidance. | Starting guidance depends on student preparation and placement. |
| https://ai.duke.edu/ai-resources/learn-with-ai/ | AI at Duke learning resources, AI Suite tooling, trainings, responsible-use resources, and AI-focused Code+ project examples. | Directly read from the public AI at Duke resource page; represented as `AI-DUKE` learning-resource rows rather than regular courses. | These are not transcript-bearing courses unless separately listed elsewhere; they are opportunities/resources for future advisor logic. |

## Manual Curation

The following fields are manually curated and should be treated as directional advising metadata:

- `description`
- `course_level`
- `prerequisites` when not explicitly available from the source page
- `typical_offered` when not explicitly available from the source page
- `skill`
- `skill_category`
- `evidence_type` when set to `inferred_from_course_topic` or `manually_curated`
- `confidence_score`
- `career_path`
- `relevance_score`
- `relevance_level`
- `recommended_stage`
- `reason`
- career-path skill requirements, project examples, and course examples

## Assumptions

- Course-career mappings are useful for exploration, not deterministic recommendations.
- A course can support multiple paths when its skills transfer across careers.
- Relevance scores use a 1-5 scale where 5 means strong relevance for that path and 1 means weak relevance.
- Confidence scores use a 0-1 scale and reflect evidence quality, not course quality.
- AI at Duke resources are modeled in `duke_courses.csv` because the future advisor should recommend learning opportunities as well as formal courses.
- The initial dataset prioritizes StatSci, CS, AI/ML, data systems, quant/probability, product analytics, consulting, and biostatistics relevance over exhaustive catalog coverage.

## Update Process

1. Re-check the official Duke source pages.
2. Update `scripts/seed_course_data.py` or the curated CSVs directly.
3. Refresh `last_checked` and source notes when source facts change.
4. Keep manual and inferred rows explicit with `evidence_type`.
5. Run `python scripts/seed_course_data.py` if updating the seed script.
6. Run `pytest`.
7. Run `python scripts/run_pipeline.py` to verify the existing alumni pipeline still works.
