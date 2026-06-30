import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from career_atlas.clean_data import clean_alumni_data
from career_atlas.config import (
    ALUMNI_PRODUCT_READY_PATH,
    CAREER_SUMMARY_REPORT_PATH,
    CAREER_PATH_REPORT_PATH,
    DATA_QUALITY_REPORT_PATH,
    PROCESSED_DATA_PATH,
    RAW_DATA_PATH,
    RECENT_UNDERGRAD_EXCLUDED_PATH,
    RECENT_UNDERGRAD_PRODUCT_READY_PATH,
    RECENT_UNDERGRAD_REPORT_PATH,
    REVIEW_DIR,
    REPORTS_DIR,
)
from career_atlas.export_reports import (
    generate_career_path_summary,
    generate_career_summary,
    generate_data_quality_report,
    generate_recent_undergrad_summary,
    write_review_csvs,
    write_summary_csvs,
)
from career_atlas.load_data import load_raw_data
from career_atlas.product import write_product_exports
from career_atlas.decision import write_decision_exports


def main() -> None:
    raw_df = load_raw_data(RAW_DATA_PATH)
    clean_df = clean_alumni_data(raw_df)

    PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    clean_df.to_csv(PROCESSED_DATA_PATH, index=False)
    product_ready, recent_product_ready, recent_excluded = write_product_exports(clean_df, PROCESSED_DATA_PATH.parent)
    path_comparison, target_shortlist, career_path_scorecards = write_decision_exports(
        recent_product_ready,
        PROCESSED_DATA_PATH.parent,
    )
    companies, roles, skills = write_summary_csvs(clean_df, REPORTS_DIR)
    suspicious_records, suspicious_companies, suspicious_roles = write_review_csvs(clean_df, REVIEW_DIR)

    DATA_QUALITY_REPORT_PATH.write_text(
        generate_data_quality_report(clean_df, raw_df),
        encoding="utf-8",
    )
    CAREER_SUMMARY_REPORT_PATH.write_text(
        generate_career_summary(clean_df, companies, roles, skills),
        encoding="utf-8",
    )
    RECENT_UNDERGRAD_REPORT_PATH.write_text(
        generate_recent_undergrad_summary(clean_df),
        encoding="utf-8",
    )
    CAREER_PATH_REPORT_PATH.write_text(
        generate_career_path_summary(clean_df),
        encoding="utf-8",
    )

    print(f"Loaded {len(raw_df):,} rows from {RAW_DATA_PATH}")
    print(f"Wrote cleaned CSV to {PROCESSED_DATA_PATH}")
    print(
        "Wrote product exports: "
        f"{len(product_ready):,} all product-ready, "
        f"{len(recent_product_ready):,} recent undergrad product-ready, "
        f"{len(recent_excluded):,} recent undergrad excluded"
    )
    print(
        "Wrote decision exports: "
        f"{len(path_comparison):,} path rows, "
        f"{len(target_shortlist):,} company rows, "
        f"{len(career_path_scorecards):,} scorecards"
    )
    print(f"Wrote reports to {REPORTS_DIR}")
    print(
        "Wrote review files to "
        f"{REVIEW_DIR} ({len(suspicious_records):,} records, "
        f"{len(suspicious_companies):,} company values, "
        f"{len(suspicious_roles):,} role values)"
    )


if __name__ == "__main__":
    main()
