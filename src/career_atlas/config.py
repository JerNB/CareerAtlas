from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "duke_alumni_all.csv"
PROCESSED_DATA_PATH = PROJECT_ROOT / "data" / "processed" / "alumni_clean.csv"
ALUMNI_PRODUCT_READY_PATH = PROJECT_ROOT / "data" / "processed" / "alumni_product_ready.csv"
RECENT_UNDERGRAD_PRODUCT_READY_PATH = PROJECT_ROOT / "data" / "processed" / "recent_undergrad_product_ready.csv"
RECENT_UNDERGRAD_EXCLUDED_PATH = PROJECT_ROOT / "data" / "processed" / "recent_undergrad_excluded.csv"
PATH_COMPARISON_PATH = PROJECT_ROOT / "data" / "processed" / "path_comparison.csv"
TARGET_COMPANY_SHORTLIST_PATH = PROJECT_ROOT / "data" / "processed" / "target_company_shortlist.csv"
CAREER_PATH_SCORECARDS_PATH = PROJECT_ROOT / "data" / "processed" / "career_path_scorecards.csv"
REPORTS_DIR = PROJECT_ROOT / "reports"
REVIEW_DIR = PROJECT_ROOT / "data" / "review"
MANUAL_DIR = PROJECT_ROOT / "data" / "manual"

TOP_COMPANIES_PATH = REPORTS_DIR / "top_companies.csv"
TOP_ROLES_PATH = REPORTS_DIR / "top_roles.csv"
TOP_SKILLS_PATH = REPORTS_DIR / "top_skills.csv"
DATA_QUALITY_REPORT_PATH = REPORTS_DIR / "data_quality_report.md"
CAREER_SUMMARY_REPORT_PATH = REPORTS_DIR / "career_summary.md"
RECENT_UNDERGRAD_REPORT_PATH = REPORTS_DIR / "recent_undergrad_summary.md"
CAREER_PATH_REPORT_PATH = REPORTS_DIR / "career_path_summary.md"

EXPECTED_COLUMNS = [
    "major",
    "grad_year",
    "current_company",
    "current_role",
    "career_category",
    "industry",
    "location",
    "skills",
    "source_name",
    "source_program",
    "source_employment",
    "source_project",
    "source_advisor",
    "source_url",
]
