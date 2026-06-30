import csv
from dataclasses import dataclass
from pathlib import Path

from career_atlas.config import MANUAL_DIR
from career_atlas.taxonomy import clean_text


@dataclass(frozen=True)
class ManualConfig:
    company_aliases: dict[str, tuple[str, int]]
    company_industry_overrides: dict[str, str]
    role_overrides: dict[str, dict[str, str]]
    known_locations: set[str]
    invalid_company_terms: list[dict[str, str]]
    career_path_rules: list[dict[str, str]]


def normalize_key(value: str) -> str:
    return clean_text(value).lower()


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return [dict(row) for row in csv.DictReader(handle)]


def load_manual_config(manual_dir: Path = MANUAL_DIR) -> ManualConfig:
    alias_rows = read_csv_rows(manual_dir / "company_aliases.csv")
    industry_rows = read_csv_rows(manual_dir / "company_industry_overrides.csv")
    role_rows = read_csv_rows(manual_dir / "role_overrides.csv")
    location_rows = read_csv_rows(manual_dir / "known_locations.csv")
    invalid_rows = read_csv_rows(manual_dir / "invalid_company_terms.csv")
    career_path_rows = read_csv_rows(manual_dir / "career_path_rules.csv")

    aliases = {}
    for row in alias_rows:
        raw = normalize_key(row.get("raw_company", ""))
        clean = clean_text(row.get("clean_company", ""))
        if raw and clean:
            aliases[raw] = (clean, int(row.get("confidence_score", "95") or 95))

    industries = {}
    for row in industry_rows:
        company = normalize_key(row.get("company", ""))
        industry = clean_text(row.get("industry", ""))
        if company and industry:
            industries[company] = industry

    roles = {}
    for row in role_rows:
        role = normalize_key(row.get("role", ""))
        if role:
            roles[role] = {
                "role_category": clean_text(row.get("role_category", "")),
                "role_function": clean_text(row.get("role_function", "")),
                "role_seniority": clean_text(row.get("role_seniority", "")),
                "career_path": clean_text(row.get("career_path", "")),
                "confidence_score": clean_text(row.get("confidence_score", "")),
            }

    locations = {normalize_key(row.get("term", "")) for row in location_rows if normalize_key(row.get("term", ""))}

    invalid_terms = []
    for row in invalid_rows:
        term = clean_text(row.get("term", ""))
        if term:
            invalid_terms.append(
                {
                    "term": term,
                    "issue_type": clean_text(row.get("issue_type", "uncertain")),
                    "match_type": clean_text(row.get("match_type", "exact")).lower(),
                }
            )

    career_path_rules = sorted(
        [row for row in career_path_rows if clean_text(row.get("pattern", ""))],
        key=lambda row: int(row.get("priority", "999") or 999),
    )

    return ManualConfig(
        company_aliases=aliases,
        company_industry_overrides=industries,
        role_overrides=roles,
        known_locations=locations,
        invalid_company_terms=invalid_terms,
        career_path_rules=career_path_rules,
    )
