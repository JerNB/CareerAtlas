# Data Quality Report

Total rows: 1,484

Total columns: 56

## Missing Values by Column

| column | missing_count |
| --- | --- |
| alumni_id | 0 |
| school | 0 |
| major_raw | 0 |
| program_level | 0 |
| grad_year | 0 |
| grad_decade | 0 |
| is_recent_grad | 0 |
| is_undergraduate | 0 |
| current_company_raw | 327 |
| current_company_clean | 327 |
| company_alias_applied | 0 |
| company_confidence_score | 0 |
| company_issue_type | 0 |
| company_quality_flag | 0 |
| company_is_suspicious | 0 |
| current_role_raw | 314 |
| current_role_clean | 314 |
| role_seniority | 0 |
| role_function | 0 |
| role_category | 0 |
| role_issue_type | 0 |
| role_is_suspicious | 0 |
| role_confidence_score | 0 |
| career_category_raw | 0 |
| career_category_clean | 0 |
| industry_raw | 0 |
| industry_pre_enrichment | 0 |
| source_program_raw | 0 |
| source_employment_raw | 303 |
| source_project_raw | 677 |
| source_advisor_raw | 847 |
| source_url | 0 |
| industry_clean | 0 |
| industry_source | 0 |
| location_raw | 1355 |
| location_clean | 1355 |
| skills_raw | 0 |
| skills_list | 0 |
| skill_categories | 0 |
| career_path | 0 |
| career_path_confidence | 0 |
| career_path_source | 0 |
| has_company | 0 |
| has_valid_company | 0 |
| has_role | 0 |
| has_known_industry | 0 |
| has_location | 0 |
| has_skills | 0 |
| has_project | 0 |
| is_complete_career_record | 0 |
| data_quality_score | 0 |
| career_relevance_score | 0 |
| freshman_actionability_score | 0 |
| product_exclusion_reason | 179 |
| is_product_ready_record | 0 |
| notes | 75 |

## Unique Values by Column

| column | unique_values |
| --- | --- |
| alumni_id | 1484 |
| school | 1 |
| major_raw | 4 |
| program_level | 4 |
| grad_year | 35 |
| grad_decade | 4 |
| is_recent_grad | 2 |
| is_undergraduate | 2 |
| current_company_raw | 727 |
| current_company_clean | 721 |
| company_alias_applied | 2 |
| company_confidence_score | 4 |
| company_issue_type | 8 |
| company_quality_flag | 2 |
| company_is_suspicious | 2 |
| current_role_raw | 569 |
| current_role_clean | 569 |
| role_seniority | 8 |
| role_function | 11 |
| role_category | 11 |
| role_issue_type | 6 |
| role_is_suspicious | 2 |
| role_confidence_score | 5 |
| career_category_raw | 8 |
| career_category_clean | 7 |
| industry_raw | 13 |
| industry_pre_enrichment | 12 |
| source_program_raw | 7 |
| source_employment_raw | 1055 |
| source_project_raw | 612 |
| source_advisor_raw | 81 |
| source_url | 1 |
| industry_clean | 12 |
| industry_source | 5 |
| location_raw | 51 |
| location_clean | 51 |
| skills_raw | 163 |
| skills_list | 163 |
| skill_categories | 69 |
| career_path | 13 |
| career_path_confidence | 9 |
| career_path_source | 6 |
| has_company | 2 |
| has_valid_company | 2 |
| has_role | 2 |
| has_known_industry | 2 |
| has_location | 2 |
| has_skills | 1 |
| has_project | 2 |
| is_complete_career_record | 2 |
| data_quality_score | 8 |
| career_relevance_score | 15 |
| freshman_actionability_score | 19 |
| product_exclusion_reason | 32 |
| is_product_ready_record | 2 |
| notes | 49 |

## Key Quality Counts

| issue | count |
| --- | --- |
| Missing company | 327 |
| Suspicious company | 483 |
| Missing role | 314 |
| Suspicious role | 385 |
| Missing location | 1355 |
| Unknown industry | 303 |
| Unknown career category | 303 |
| Low data quality score (<70) | 314 |

## Milestone 1.6 Quality Metrics

| cohort | metric | count | percent |
| --- | --- | --- | --- |
| All alumni | Unknown industry | 303 | 20.4% |
| All alumni | Other industry | 251 | 16.9% |
| All alumni | Unknown + Other industry | 554 | 37.3% |
| All alumni | Known career_path | 1002 | 67.5% |
| All alumni | High-confidence career_path | 832 | 56.1% |
| All alumni | Suspicious company | 483 | 32.5% |
| All alumni | Suspicious role | 385 | 25.9% |
| Recent undergraduates | Unknown industry | 260 | 49.2% |
| Recent undergraduates | Other industry | 29 | 5.5% |
| Recent undergraduates | Unknown + Other industry | 289 | 54.7% |
| Recent undergraduates | Known career_path | 217 | 41.1% |
| Recent undergraduates | High-confidence career_path | 163 | 30.9% |
| Recent undergraduates | Suspicious company | 305 | 57.8% |
| Recent undergraduates | Suspicious role | 291 | 55.1% |

## Top Suspected Data Issues

| issue | count |
| --- | --- |
| Missing location | 1355 |
| Suspicious company | 483 |
| Suspicious role | 385 |
| Missing company | 327 |
| Missing role | 314 |
| Low data quality score (<70) | 314 |
| Unknown industry | 303 |
| Unknown career category | 303 |

## Recommended Next Cleaning Steps

- Manually review rows with missing company or role before surfacing them in product UI.
- Use `data/review/suspicious_companies.csv` to correct company values that are roles, locations, departments, or internal labels.
- Expand `data/manual/company_industry_overrides.csv` for valid companies still mapped to Other or Unknown.
- Expand `data/manual/role_overrides.csv` for generic titles whose source employment text provides clear context.
- Improve remaining `Other` and `Unknown` industry assignments using source employment text.
- Add richer company alias normalization after reviewing duplicate employer spellings.
- Review location extraction because the source location column is mostly missing.
- Keep `source_name` out of public outputs and use only aggregated reports for exploration.

Raw input columns validated: 14