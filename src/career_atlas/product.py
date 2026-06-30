import pandas as pd

from career_atlas.values import safe_int


def product_exclusion_reasons(row) -> list[str]:
    reasons = []
    if row.get("program_level") != "Undergraduate" or safe_int(row.get("grad_year")) < 2018:
        reasons.append("not_recent_undergraduate")
    if not bool(row.get("has_company")):
        reasons.append("missing_company")
    if not bool(row.get("has_role")):
        reasons.append("missing_role")
    if bool(row.get("company_is_suspicious")):
        reasons.append("suspicious_company")
    if bool(row.get("role_is_suspicious")):
        reasons.append("suspicious_role")
    if row.get("career_path") in {"", "Unknown", "Other"}:
        reasons.append("unknown_career_path")
    if row.get("industry_clean") in {"", "Unknown", "Other"}:
        reasons.append("unknown_industry")
    if safe_int(row.get("data_quality_score")) < 70:
        reasons.append("low_data_quality")
    return reasons


def add_product_readiness(clean_df: pd.DataFrame) -> pd.DataFrame:
    df = clean_df.copy()
    reasons = df.apply(product_exclusion_reasons, axis=1)
    df["product_exclusion_reason"] = reasons.map(lambda values: "; ".join(values))
    df["is_product_ready_record"] = df["product_exclusion_reason"] == ""
    return df


def write_product_exports(clean_df: pd.DataFrame, processed_dir) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    processed_dir.mkdir(parents=True, exist_ok=True)
    product_ready = clean_df[clean_df["is_product_ready_record"]].copy()
    recent_undergrads = clean_df[(clean_df["program_level"] == "Undergraduate") & (clean_df["grad_year"] >= 2018)].copy()
    recent_product_ready = recent_undergrads[recent_undergrads["is_product_ready_record"]].copy()
    recent_excluded = recent_undergrads[~recent_undergrads["is_product_ready_record"]].copy()

    product_ready.to_csv(processed_dir / "alumni_product_ready.csv", index=False)
    recent_product_ready.to_csv(processed_dir / "recent_undergrad_product_ready.csv", index=False)
    recent_excluded.to_csv(processed_dir / "recent_undergrad_excluded.csv", index=False)
    return product_ready, recent_product_ready, recent_excluded
