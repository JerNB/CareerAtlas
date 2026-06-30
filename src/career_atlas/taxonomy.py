import re
from typing import Iterable

import pandas as pd


PROGRAM_LEVEL_MAP = {
    "Ugrad": "Undergraduate",
    "Ugrad-Other": "Undergraduate",
    "MSS": "Master",
    "MSS-MSEM": "Master",
    "MSS-MSC": "Master",
    "PhD": "PhD",
    "Postdoc": "Postdoc",
}

TARGET_ROLE_CATEGORIES = {
    "Software Engineering",
    "Data Science / Machine Learning",
    "Quant / Trading",
    "Finance / Banking",
    "Consulting / Strategy",
    "Product / Business",
    "Biostatistics / Healthcare Analytics",
    "Academia / Research",
}

TARGET_INDUSTRIES = {
    "Technology",
    "Finance",
    "Consulting",
    "Healthcare / Biotech",
}

TARGET_SKILL_NAMES = {
    "Statistics",
    "Data Science",
    "Machine Learning",
    "Software Engineering",
    "Quantitative Finance",
}

TARGET_SKILL_CATEGORIES = {
    "Statistics",
    "Data Science",
    "Machine Learning / AI",
    "Software Engineering",
    "Finance / Quant",
}


def is_blank(value) -> bool:
    return pd.isna(value) or str(value).strip() == ""


def clean_text(value) -> str:
    if is_blank(value):
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def normalize_program_level(value) -> str:
    return PROGRAM_LEVEL_MAP.get(clean_text(value), "Other")


def normalize_company_with_metadata(value, manual_config=None) -> dict[str, object]:
    text = clean_text(value)
    if not text:
        return {"company": "", "alias_applied": False, "confidence_score": 0}
    if manual_config:
        alias = manual_config.company_aliases.get(text.lower())
        if alias:
            return {"company": alias[0], "alias_applied": True, "confidence_score": alias[1]}
    replacements = {
        "Facebook": "Meta",
        "Google LLC": "Google",
        "Amazon.com": "Amazon",
        "The Boston Consulting Group": "Boston Consulting Group",
        "BCG": "Boston Consulting Group",
    }
    clean_company = replacements.get(text, text)
    return {
        "company": clean_company,
        "alias_applied": clean_company != text,
        "confidence_score": 95 if clean_company != text else 80,
    }


def normalize_company(value) -> str:
    return normalize_company_with_metadata(value)["company"]


LOCATION_COMPANY_VALUES = {
    "austin",
    "bay area",
    "boston",
    "chicago",
    "durham",
    "new york",
    "new york city",
    "san francisco",
    "seattle",
    "washington",
    "washington dc",
    "washington, dc",
}

FIELD_OF_STUDY_COMPANY_VALUES = {
    "statistics",
    "statistical science",
    "biostatistics",
    "mathematics",
    "computer science",
    "data science",
    "economics",
    "finance",
}

INTERNAL_PROGRAM_PATTERNS = [
    r"\bduke statistical science\b",
    r"\bduke stats\b",
    r"\bduke statistics\b",
]

DEPARTMENT_PATTERNS = [
    r"\bdepartment of\b",
    r"\bschool of\b",
    r"\bdivision of\b",
    r"\bcollege of\b",
    r"\bcenter for\b",
    r"\bcentre for\b",
    r"\binstitute for\b",
]

ROLE_COMPANY_PATTERNS = [
    r"\binvestment banking analyst\b",
    r"\bsoftware engineer\b",
    r"\bdata scientist\b",
    r"\bdata analyst\b",
    r"\bquantitative researcher\b",
    r"\bresearch scientist\b",
    r"\bmachine learning engineer\b",
    r"\bproduct manager\b",
    r"\bconsultant\b",
    r"\banalyst\b",
    r"\bassociate\b",
    r"\bmanager\b",
    r"\bintern\b",
    r"\bdirector\b",
    r"\bvice president\b",
    r"\bprofessor\b",
    r"\b(master'?s|graduate|ph\.?d\.?) student\b",
    r"\bph\.?d\.? program\b",
]


def classify_company_issue(company: str, manual_config=None) -> str:
    text = clean_text(company)
    lower = text.lower()
    if not lower or lower in {"unknown", "none", "nan", "n/a"}:
        return "missing"
    if manual_config:
        if lower in manual_config.known_locations:
            return "likely_location"
        for rule in manual_config.invalid_company_terms:
            term = rule["term"].lower()
            match_type = rule["match_type"]
            if (match_type == "contains" and term in lower) or (match_type != "contains" and term == lower):
                return rule["issue_type"]
    if lower in LOCATION_COMPANY_VALUES:
        return "likely_location"
    if any(re.search(pattern, lower) for pattern in INTERNAL_PROGRAM_PATTERNS):
        return "likely_internal_program"
    if lower in FIELD_OF_STUDY_COMPANY_VALUES:
        return "likely_field_of_study"
    if any(re.search(pattern, lower) for pattern in ROLE_COMPANY_PATTERNS):
        return "likely_role"
    if any(re.search(pattern, lower) for pattern in DEPARTMENT_PATTERNS):
        return "likely_department"
    if len(text) <= 2:
        return "uncertain"
    return "valid_company"


def company_quality_flag(issue_type: str) -> str:
    if issue_type == "valid_company":
        return "ok"
    return "review"


def normalize_role(value) -> str:
    text = clean_text(value)
    if not text:
        return ""
    return text


def normalize_location(value) -> str:
    return clean_text(value)


def normalize_career_category(value) -> str:
    text = clean_text(value)
    mapping = {
        "Industry": "Industry",
        "Academia": "Academia / Research",
        "Research": "Academia / Research",
        "Further Study": "Graduate Study",
        "Public Sector": "Public Sector",
        "Retired": "Retired",
        "Other": "Other",
        "Unknown": "Unknown",
        "": "Unknown",
    }
    return mapping.get(text, "Other")


def normalize_industry(value) -> str:
    text = clean_text(value)
    mapping = {
        "Technology": "Technology",
        "Finance": "Finance",
        "Consulting": "Consulting",
        "Healthcare/Biotech": "Healthcare / Biotech",
        "Healthcare / Biotech": "Healthcare / Biotech",
        "Higher Education": "Higher Education",
        "Research": "Research",
        "Government/Public Sector": "Government / Public Sector",
        "Government / Public Sector": "Government / Public Sector",
        "Sports": "Sports Analytics",
        "Sports Analytics": "Sports Analytics",
        "Media": "Media",
        "Graduate Education": "Graduate Education",
        "Retired": "Other",
        "Other": "Other",
        "Unknown": "Unknown",
        "": "Unknown",
    }
    return mapping.get(text, "Other")


def infer_industry_with_source(
    industry: str,
    company: str = "",
    role: str = "",
    source_employment: str = "",
    manual_config=None,
) -> dict[str, str]:
    normalized = normalize_industry(industry)
    company_text = clean_text(company).lower()
    role_text = clean_text(role).lower()
    source_text = clean_text(source_employment).lower()
    evidence = f"{company_text} {role_text} {source_text}"

    if manual_config:
        override = manual_config.company_industry_overrides.get(company_text)
        if override:
            return {"industry": override, "source": "company_override"}

    if normalized not in {"Unknown", "Other"}:
        return {"industry": normalized, "source": "raw"}

    inferred = ""
    source = "role_inference"
    if re.search(r"\b(google|meta|facebook|amazon|apple|microsoft|linkedin|netflix|uber|spotify|adobe|bytedance|pinterest|airbnb|salesforce|oracle|ibm)\b", evidence):
        inferred = "Technology"
    elif re.search(r"\b(capital one|hsbc|goldman sachs|jpmorgan|jp morgan|morgan stanley|two sigma|citadel|bank|banking|trading|private equity|asset management|quantitative researcher)\b", evidence):
        inferred = "Finance"
    elif re.search(r"\b(mckinsey|bcg|boston consulting group|bain|deloitte|consulting|consultant)\b", evidence):
        inferred = "Consulting"
    elif re.search(r"\b(genentech|pharma|clinical|biometrics|biostatistics|biostatistician|biotech|healthcare|hospital|medical|medicine)\b", evidence):
        inferred = "Healthcare / Biotech"
    elif re.search(r"\b(duke university|stanford university|texas a&m university|university of|college|professor|lecturer|ph\.?d\.? program|phd student|postdoctoral)\b", evidence):
        inferred = "Higher Education"
    elif re.search(r"\b(draftkings|fanduel|football|baseball|basketball|astros|ravens|seahawks|sports)\b", evidence):
        inferred = "Sports Analytics"
        source = "keyword_inference"
    elif re.search(r"\b(bloomberg|reuters|media|entertainment|audible|comcast)\b", evidence):
        inferred = "Media"
        source = "keyword_inference"
    elif re.search(r"\b(government|federal|legislator|public policy|digital corps)\b", evidence):
        inferred = "Government / Public Sector"
        source = "keyword_inference"
    elif re.search(r"\b(ph\.?d\.? program|master'?s program|graduate student|duke mss)\b", evidence):
        inferred = "Graduate Education"
        source = "role_inference"

    if inferred:
        return {"industry": inferred, "source": source}
    return {"industry": normalized, "source": "unknown" if normalized == "Unknown" else "raw"}


def infer_industry_from_signals(industry: str, company: str = "", role: str = "") -> str:
    return infer_industry_with_source(industry, company, role)["industry"]


def parse_role(role: str, manual_config=None) -> dict[str, str]:
    text = clean_text(role).lower()
    if not text:
        return {"role_seniority": "Unknown", "role_function": "Unknown", "role_category": "Unknown"}
    if manual_config and text in manual_config.role_overrides:
        override = manual_config.role_overrides[text]
        return {
            "role_seniority": override.get("role_seniority") or "Other",
            "role_function": override.get("role_function") or "Other",
            "role_category": override.get("role_category") or "Other",
        }

    seniority = "Other"
    if re.search(r"\b(chief|ceo|cto|cfo|coo|founder|partner|principal)\b", text):
        seniority = "Executive / Principal"
    elif re.search(r"\b(vice president|vp|head of|director)\b", text):
        seniority = "VP / Director"
    elif re.search(r"\b(manager|lead|staff|senior)\b", text):
        seniority = "Senior / Manager"
    elif re.search(r"\b(associate|analyst|assistant)\b", text):
        seniority = "Associate / Analyst"
    elif re.search(r"\b(professor|lecturer|faculty)\b", text):
        seniority = "Faculty"
    elif re.search(r"\b(student|candidate|program|postdoc|postdoctoral|intern)\b", text):
        seniority = "Student / Trainee"

    role_function = "Other"
    category = "Other"
    if re.search(r"\b(ph\.?d\.?|doctoral|graduate|master'?s?|m\.s\.|msc)\s+(program|student|candidate)\b", text):
        role_function = "Graduate Study"
        category = "Graduate Study"
    elif re.search(r"biostatistician|biostatistics|biometrics|clinical|pharma|epidemiolog", text):
        role_function = "Biostatistics / Healthcare Analytics"
        category = "Biostatistics / Healthcare Analytics"
    if re.search(r"\bsoftware\b|\bdeveloper\b|\bswe\b|software development|data engineer|frontend|backend|full stack", text):
        role_function = "Software Engineering"
        category = "Software Engineering"
    elif re.search(r"data scientist|machine learning|\bml\b|\bai\b|artificial intelligence|analytics engineer|data analyst|data science", text):
        role_function = "Data Science / Machine Learning"
        category = "Data Science / Machine Learning"
    elif re.search(r"\bquant|trading|trader|research analyst", text):
        role_function = "Quant / Trading"
        category = "Quant / Trading"
    elif re.search(r"investment banking|banking analyst|private equity|asset management|portfolio|wealth|credit analyst|finance analyst|financial analyst", text):
        role_function = "Finance / Banking"
        category = "Finance / Banking"
    elif re.search(r"consultant|consulting|strategy|business analyst", text):
        role_function = "Consulting / Strategy"
        category = "Consulting / Strategy"
    elif re.search(r"product manager|\bpm\b|growth|operations|business operations|program manager", text):
        role_function = "Product / Business"
        category = "Product / Business"
    elif re.search(r"professor|lecturer|research scientist|postdoc|postdoctoral|faculty|research director|statistician|scientist", text):
        role_function = "Academia / Research"
        category = "Academia / Research"
    elif re.search(r"government|public policy|policy analyst|federal|city of|county", text):
        role_function = "Public Sector"
        category = "Public Sector"

    return {"role_seniority": seniority, "role_function": role_function, "role_category": category}


def categorize_role(role: str) -> str:
    return parse_role(role)["role_category"]


GENERIC_ROLE_VALUES = {"analyst", "associate", "director", "vice president", "manager", "intern"}


def classify_role_issue(role: str, company: str = "", manual_config=None) -> str:
    text = clean_text(role)
    lower = text.lower()
    if not lower or lower in {"unknown", "none", "nan", "n/a"}:
        return "missing"
    if lower in GENERIC_ROLE_VALUES:
        return "too_generic"
    if manual_config:
        if lower in manual_config.company_industry_overrides or lower in manual_config.company_aliases:
            return "likely_company"
        for rule in manual_config.invalid_company_terms:
            term = rule["term"].lower()
            if rule["issue_type"] in {"likely_department", "likely_internal_program"}:
                if (rule["match_type"] == "contains" and term in lower) or term == lower:
                    return "likely_department"
    if any(re.search(pattern, lower) for pattern in DEPARTMENT_PATTERNS):
        return "likely_department"
    if re.search(r"\b(university|college|school of|department of)\b", lower) and len(lower.split()) <= 5:
        return "likely_school"
    if len(text) <= 2:
        return "unclear"
    return "valid_role"


def role_confidence_score(role_issue_type: str, role_category: str) -> int:
    if role_issue_type == "valid_role" and role_category not in {"Unknown", "Other"}:
        return 90
    if role_issue_type == "valid_role":
        return 60
    if role_issue_type == "too_generic":
        return 35
    if role_issue_type == "missing":
        return 0
    return 25


def assign_career_path(
    role: str,
    role_category: str = "",
    industry: str = "",
    company: str = "",
    manual_config=None,
) -> dict[str, object]:
    role_text = clean_text(role)
    lower_role = role_text.lower()
    if not lower_role:
        return {"career_path": "Unknown", "confidence": 0, "source": "unknown"}

    if manual_config:
        override = manual_config.role_overrides.get(lower_role)
        if override and override.get("career_path"):
            return {
                "career_path": override["career_path"],
                "confidence": int(override.get("confidence_score") or 80),
                "source": "role_override",
            }
        for rule in manual_config.career_path_rules:
            pattern = clean_text(rule.get("pattern", "")).replace("\\\\", "\\")
            if pattern and re.search(pattern, lower_role):
                return {
                    "career_path": clean_text(rule.get("career_path", "Other")),
                    "confidence": int(rule.get("confidence", "80") or 80),
                    "source": clean_text(rule.get("source", "career_path_rule")),
                }

    mapping = {
        "Software Engineering": "Software Engineering",
        "Data Science / Machine Learning": "Data Science / Analytics",
        "Quant / Trading": "Quant / Trading",
        "Finance / Banking": "Finance / Investment",
        "Consulting / Strategy": "Consulting / Strategy",
        "Product / Business": "Product / Business Analytics",
        "Biostatistics / Healthcare Analytics": "Healthcare / Biostatistics",
        "Academia / Research": "Academia / Research",
        "Graduate Study": "Graduate Study",
        "Public Sector": "Public Sector / Policy",
    }
    if role_category in mapping:
        return {"career_path": mapping[role_category], "confidence": 75, "source": "role_category"}

    industry_mapping = {
        "Finance": "Finance / Investment",
        "Consulting": "Consulting / Strategy",
        "Healthcare / Biotech": "Healthcare / Biostatistics",
        "Higher Education": "Academia / Research",
        "Research": "Academia / Research",
        "Government / Public Sector": "Public Sector / Policy",
    }
    if industry in industry_mapping:
        return {"career_path": industry_mapping[industry], "confidence": 50, "source": "industry_context"}
    return {"career_path": "Other", "confidence": 35, "source": "fallback"}


SKILL_NAME_MAP = {
    "bayesian statistics": "Bayesian Statistics",
    "biostatistics": "Biostatistics",
    "causal inference": "Causal Inference",
    "data science": "Data Science",
    "environmental statistics": "Environmental Statistics",
    "genomics": "Genomics",
    "machine learning": "Machine Learning",
    "optimization": "Optimization",
    "quantitative finance": "Quantitative Finance",
    "software engineering": "Software Engineering",
    "spatial statistics": "Spatial Statistics",
    "sports analytics": "Sports Analytics",
    "statistical modeling": "Statistical Modeling",
    "statistics": "Statistics",
    "survey methods": "Survey Methods",
    "time series": "Time Series",
}


def normalize_skill(value: str) -> str:
    text = clean_text(value)
    if not text:
        return ""
    return SKILL_NAME_MAP.get(text.lower(), text.title())


def parse_skills(value) -> list[str]:
    if is_blank(value):
        return []
    pieces = re.split(r";|,|\|", str(value))
    normalized = []
    seen = set()
    for piece in pieces:
        skill = normalize_skill(piece)
        key = skill.lower()
        if skill and key not in seen:
            normalized.append(skill)
            seen.add(key)
    return normalized


def categorize_skill(skill: str) -> str:
    text = clean_text(skill).lower()
    if not text:
        return "Other"
    if any(token in text for token in ["bayesian", "statistics", "statistical", "time series", "spatial", "survey"]):
        return "Statistics"
    if any(token in text for token in ["machine learning", "artificial intelligence", " ai", "deep learning"]):
        return "Machine Learning / AI"
    if any(token in text for token in ["software", "programming", "developer", "data engineering"]):
        return "Software Engineering"
    if any(token in text for token in ["data science", "analytics", "data analysis"]):
        return "Data Science"
    if any(token in text for token in ["finance", "quant", "trading", "risk"]):
        return "Finance / Quant"
    if any(token in text for token in ["biostatistics", "clinical", "biometrics", "epidemiology"]):
        return "Biostatistics"
    if any(token in text for token in ["causal", "survey methods", "research"]):
        return "Research Methods"
    if "optimization" in text:
        return "Optimization"
    if any(token in text for token in ["product", "business", "strategy", "growth"]):
        return "Product / Business"
    if any(token in text for token in ["genomics", "sports", "environmental"]):
        return "Domain-Specific Analytics"
    return "Other"


def skill_categories(skills: Iterable[str]) -> list[str]:
    categories = []
    seen = set()
    for skill in skills:
        category = categorize_skill(skill)
        if category not in seen:
            categories.append(category)
            seen.add(category)
    return categories
