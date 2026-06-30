import pandas as pd

from career_atlas.config import EXPECTED_COLUMNS


def load_raw_data(path) -> pd.DataFrame:
    """Load the raw alumni CSV and validate its expected source columns."""
    df = pd.read_csv(path)
    validate_columns(df)
    return df


def validate_columns(df: pd.DataFrame) -> None:
    missing = [column for column in EXPECTED_COLUMNS if column not in df.columns]
    extra = [column for column in df.columns if column not in EXPECTED_COLUMNS]
    if missing:
        raise ValueError(f"Raw CSV is missing expected columns: {missing}")
    if extra:
        raise ValueError(f"Raw CSV contains unexpected columns: {extra}")
