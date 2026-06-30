import pandas as pd


def safe_int(value, default: int = 0) -> int:
    """Convert CSV-derived values to int without failing on blanks or NA values."""
    if value is None:
        return default
    if pd.isna(value):
        return default
    text = str(value).strip()
    if text in {"", "<NA>", "nan", "NaN", "None"}:
        return default
    try:
        return int(float(text))
    except (TypeError, ValueError):
        return default
