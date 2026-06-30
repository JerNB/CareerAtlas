from collections import Counter

import pandas as pd


DECISION_MODE_PATHS = {
    "Software Engineering",
    "Data Science / Analytics",
    "Machine Learning / AI",
    "Quant / Trading",
    "Finance / Investment",
    "Consulting / Strategy",
    "Product / Business Analytics",
    "Healthcare / Biostatistics",
}

DEPRIORITIZED_PATHS = {
    "Academia / Research",
    "Graduate Study",
    "Public Sector / Policy",
    "Other",
    "Unknown",
}

PATH_GUIDANCE = {
    "Software Engineering": {
        "freshman_accessibility": "High",
        "technical_difficulty": "Medium",
        "fit_for_stats": 3,
        "fit_for_cs": 5,
        "fit_for_finance": 2,
        "fit_for_ai": 3,
        "recommended_first_project": "Build and deploy a full-stack web app.",
        "fall_actions": "Learn Python or Java, start data structures, ship one small GitHub project.",
        "winter_break_actions": "Practice LeetCode basics and deploy a web app with a database-backed feature.",
        "spring_actions": "Apply to startups, Duke tech roles, and freshman/sophomore engineering programs.",
        "freshman_actions": "Learn data structures, practice LeetCode basics, build a GitHub portfolio, apply to small startups and freshman programs.",
        "networking_targets": "Duke CS students, startup founders, SWE alumni at Google, Meta, Microsoft, and local startups.",
        "internship_strategy": "Prioritize small companies, campus tech roles, and early-identification programs before large internship cycles.",
        "skills_to_learn": "Python, Java or C++, Git, web basics, databases, data structures.",
        "duke_opportunities": "Duke OIT student jobs, CS clubs, HackDuke, Code+, startup projects.",
    },
    "Data Science / Analytics": {
        "freshman_accessibility": "High",
        "technical_difficulty": "Medium",
        "fit_for_stats": 5,
        "fit_for_cs": 4,
        "fit_for_finance": 3,
        "fit_for_ai": 3,
        "recommended_first_project": "Build a data analysis dashboard using Python, pandas, and Streamlit.",
        "fall_actions": "Learn pandas, SQL basics, visualization, and statistical summaries.",
        "winter_break_actions": "Publish a dashboard using a public dataset and write a short analysis memo.",
        "spring_actions": "Apply to Duke Data+, research assistant roles, analytics internships, and campus data teams.",
        "freshman_actions": "Learn SQL, pandas, visualization, statistics, apply to Duke Data+ and research assistant roles.",
        "networking_targets": "Duke Data+ mentors, statistics faculty, analytics alumni, student research teams.",
        "internship_strategy": "Use portfolio projects and research experience to target analytics roles earlier than formal internship cycles.",
        "skills_to_learn": "Python, pandas, SQL, statistics, visualization, Streamlit.",
        "duke_opportunities": "Data+, Bass Connections, SSRI, research assistant roles, statistics seminars.",
    },
    "Quant / Trading": {
        "freshman_accessibility": "Medium",
        "technical_difficulty": "High",
        "fit_for_stats": 5,
        "fit_for_cs": 4,
        "fit_for_finance": 5,
        "fit_for_ai": 2,
        "recommended_first_project": "Build a simple trading/backtesting notebook.",
        "fall_actions": "Strengthen probability, statistics, Python, and mental math.",
        "winter_break_actions": "Build a backtest, read market microstructure basics, and practice probability interview questions.",
        "spring_actions": "Apply selectively to quant discovery programs and finance/analytics roles.",
        "freshman_actions": "Study probability, statistics, markets, mental math, Python, and apply selectively to quant discovery programs.",
        "networking_targets": "Alumni at Two Sigma, Jane Street, BlackRock, Citadel, and finance clubs.",
        "internship_strategy": "Use quant-adjacent analytics and finance roles as stepping stones while preparing technical interviews.",
        "skills_to_learn": "Probability, statistics, Python, algorithms, markets, mental math.",
        "duke_opportunities": "Investment clubs, trading competitions, statistics coursework, math/probability seminars.",
    },
    "Finance / Investment": {
        "freshman_accessibility": "High",
        "technical_difficulty": "Medium",
        "fit_for_stats": 4,
        "fit_for_cs": 2,
        "fit_for_finance": 5,
        "fit_for_ai": 1,
        "recommended_first_project": "Build a company analysis / stock research dashboard.",
        "fall_actions": "Learn accounting basics, valuation vocabulary, and Excel/Python for finance.",
        "winter_break_actions": "Write a stock pitch and build a simple valuation model.",
        "spring_actions": "Join finance clubs, attend career events, and apply to analyst or search fund roles.",
        "freshman_actions": "Learn accounting basics, valuation, Excel/Python, join finance clubs, target analyst and investment roles.",
        "networking_targets": "Duke finance clubs, DUMAC-adjacent contacts, alumni at banks and asset managers.",
        "internship_strategy": "Start with boutique firms, search funds, campus funds, and analyst externships.",
        "skills_to_learn": "Accounting, valuation, Excel, Python, market research.",
        "duke_opportunities": "Finance clubs, DUMAC events, career fairs, alumni coffee chats.",
    },
    "Consulting / Strategy": {
        "freshman_accessibility": "High",
        "technical_difficulty": "Medium",
        "fit_for_stats": 3,
        "fit_for_cs": 2,
        "fit_for_finance": 4,
        "fit_for_ai": 1,
        "recommended_first_project": "Build a market-entry or company strategy case study.",
        "fall_actions": "Learn structured problem solving and start business/strategy reading.",
        "winter_break_actions": "Complete two written case studies and practice verbal case walkthroughs.",
        "spring_actions": "Join consulting clubs and apply to campus business analyst or strategy roles.",
        "freshman_actions": "Practice case interviews, join consulting clubs, build structured communication skills.",
        "networking_targets": "Consulting club members, alumni at McKinsey, BCG, Bain, Deloitte, Accenture.",
        "internship_strategy": "Target boutique consulting, nonprofit consulting, campus strategy roles, and externships.",
        "skills_to_learn": "Case frameworks, Excel, slide writing, market sizing, structured communication.",
        "duke_opportunities": "Consulting clubs, case competitions, career fairs, student consulting groups.",
    },
    "Product / Business Analytics": {
        "freshman_accessibility": "Medium",
        "technical_difficulty": "Medium",
        "fit_for_stats": 4,
        "fit_for_cs": 4,
        "fit_for_finance": 3,
        "fit_for_ai": 3,
        "recommended_first_project": "Build a product teardown plus metrics dashboard.",
        "fall_actions": "Study product sense, analytics funnels, and user research basics.",
        "winter_break_actions": "Write product memos and instrument a simple app or dashboard.",
        "spring_actions": "Apply to product analytics, growth, operations, and startup roles.",
        "freshman_actions": "Learn product sense, SQL, user research, analytics, and write product memos.",
        "networking_targets": "PM and product analytics alumni, student founders, Duke startup ecosystem.",
        "internship_strategy": "Use analytics and startup roles as the most accessible early product entry points.",
        "skills_to_learn": "SQL, metrics, experimentation, user research, product writing.",
        "duke_opportunities": "Duke Innovation & Entrepreneurship, startup clubs, product projects, Data+.",
    },
    "Machine Learning / AI": {
        "freshman_accessibility": "Medium",
        "technical_difficulty": "High",
        "fit_for_stats": 5,
        "fit_for_cs": 5,
        "fit_for_finance": 2,
        "fit_for_ai": 5,
        "recommended_first_project": "Build a small applied ML or LLM evaluation project.",
        "fall_actions": "Learn Python, linear algebra basics, and supervised learning workflows.",
        "winter_break_actions": "Build an ML demo with evaluation metrics and a short model card.",
        "spring_actions": "Seek research assistant, applied ML, or data science roles with demos.",
        "freshman_actions": "Learn Python, ML basics, model evaluation, and build demos.",
        "networking_targets": "ML research groups, AI clubs, alumni in ML engineering and data science.",
        "internship_strategy": "Start with data science, research, and applied analytics roles while building ML depth.",
        "skills_to_learn": "Python, scikit-learn, model evaluation, linear algebra, statistics, LLM basics.",
        "duke_opportunities": "Bass Connections, AI/ML research labs, Data+, HackDuke.",
    },
    "Healthcare / Biostatistics": {
        "freshman_accessibility": "Medium",
        "technical_difficulty": "Medium",
        "fit_for_stats": 5,
        "fit_for_cs": 3,
        "fit_for_finance": 1,
        "fit_for_ai": 3,
        "recommended_first_project": "Analyze a healthcare or clinical dataset.",
        "fall_actions": "Learn biostatistics vocabulary and responsible clinical data handling.",
        "winter_break_actions": "Analyze a public health dataset and write reproducible methods notes.",
        "spring_actions": "Contact labs, clinical analytics teams, and Bass Connections health projects.",
        "freshman_actions": "Learn biostatistics, causal inference basics, clinical data context, and research opportunities.",
        "networking_targets": "Duke health analytics researchers, biostatistics alumni, clinical data teams.",
        "internship_strategy": "Use research assistant and health analytics roles to build domain credibility early.",
        "skills_to_learn": "Biostatistics, causal inference, Python/R, clinical context, reproducibility.",
        "duke_opportunities": "Duke Health research, Bass Connections, biostatistics seminars, RA roles.",
    },
}

DEFAULT_GUIDANCE = {
    "freshman_accessibility": "Low",
    "technical_difficulty": "Varies",
    "fit_for_stats": 3,
    "fit_for_cs": 2,
    "fit_for_finance": 2,
    "fit_for_ai": 1,
    "recommended_first_project": "Build a small evidence-backed exploration project for this path.",
    "fall_actions": "Clarify path fit and collect examples from alumni outcomes.",
    "winter_break_actions": "Complete one project and write a short reflection.",
    "spring_actions": "Meet people in the path and apply to exploratory opportunities.",
    "freshman_actions": "Use this path as exploration unless it clearly matches your goals.",
    "networking_targets": "Relevant Duke alumni, faculty, student groups, and career center contacts.",
    "internship_strategy": "Prioritize exploratory projects and informational interviews.",
    "skills_to_learn": "Statistics, communication, Python, and domain basics.",
    "duke_opportunities": "Career fairs, clubs, research roles, Bass Connections.",
}

REACH_COMPANIES = {
    "Google",
    "Meta",
    "Microsoft",
    "Palantir Technologies",
    "Two Sigma",
    "Jane Street",
    "Goldman Sachs",
    "Morgan Stanley",
}

STRONG_TARGET_COMPANIES = {
    "Capital One",
    "Bloomberg",
    "Mastercard Data & Services",
    "IBM",
    "Deloitte",
    "Accenture",
    "Bank of America",
    "BlackRock",
    "McKinsey & Company",
    "Boston Consulting Group",
    "Bain & Company",
}

DUKE_NETWORK_COMPANIES = {"Duke University", "DUMAC"}

EXPLORATION_COMPANIES = {
    "Flatiron Health",
    "Optum",
    "Coursera",
    "Cohere",
    "Spotify",
    "Expedia Group",
}

CAREER_PATH_SCORECARD_COLUMNS = [
    "career_path",
    "record_count",
    "share_of_product_ready_records",
    "top_companies",
    "top_roles",
    "top_skills",
    "typical_industries",
    "average_career_relevance_score",
    "average_freshman_actionability_score",
    "data_confidence_level",
    "freshman_accessibility_level",
    "technical_difficulty_level",
    "recommended_first_project",
    "recommended_freshman_actions",
]

PATH_COMPARISON_COLUMNS = [
    "career_path",
    "record_count",
    "top_companies",
    "top_roles",
    "top_skills",
    "average_relevance_score",
    "average_actionability_score",
    "freshman_accessibility",
    "technical_difficulty",
    "fit_for_stats",
    "fit_for_cs",
    "fit_for_finance",
    "fit_for_ai",
    "recommended_first_project",
]

TARGET_COMPANY_SHORTLIST_COLUMNS = [
    "company",
    "tier",
    "record_count",
    "career_paths_represented",
    "common_roles",
    "common_skills",
    "why_relevant",
    "suggested_next_action",
]


def split_values(series: pd.Series) -> list[str]:
    values = []
    for item in series.fillna(""):
        values.extend([piece.strip() for piece in str(item).split(";") if piece.strip()])
    return values


def top_join(series: pd.Series, limit: int = 5) -> str:
    values = [value for value in series.fillna("").astype(str) if value]
    return "; ".join([f"{value} ({count})" for value, count in Counter(values).most_common(limit)])


def top_skills_join(df: pd.DataFrame, limit: int = 5) -> str:
    return "; ".join([f"{skill} ({count})" for skill, count in Counter(split_values(df["skills_list"])).most_common(limit)])


def career_decision_records(product_df: pd.DataFrame, hide_deprioritized: bool = True) -> pd.DataFrame:
    if hide_deprioritized:
        return product_df[product_df["career_path"].isin(DECISION_MODE_PATHS)].copy()
    df = product_df.copy()
    df["decision_priority"] = df["career_path"].map(lambda path: 0 if path in DECISION_MODE_PATHS else 1)
    return df.sort_values(
        ["decision_priority", "freshman_actionability_score", "career_relevance_score"],
        ascending=[True, False, False],
    )


def guidance_for_path(path: str) -> dict[str, object]:
    return {**DEFAULT_GUIDANCE, **PATH_GUIDANCE.get(path, {})}


def data_confidence_level(path_df: pd.DataFrame) -> str:
    if path_df.empty:
        return "Low"
    confidence = (path_df["data_quality_score"].mean() + path_df["career_path_confidence"].mean()) / 2
    if confidence >= 85 and len(path_df) >= 10:
        return "High"
    if confidence >= 75 and len(path_df) >= 5:
        return "Medium"
    return "Low"


def build_career_path_scorecards(product_df: pd.DataFrame) -> pd.DataFrame:
    if product_df.empty:
        return pd.DataFrame(columns=CAREER_PATH_SCORECARD_COLUMNS)

    total = len(product_df)
    rows = []
    for path, path_df in product_df.groupby("career_path"):
        guidance = guidance_for_path(path)
        rows.append(
            {
                "career_path": path,
                "record_count": len(path_df),
                "share_of_product_ready_records": round(len(path_df) / max(total, 1) * 100, 1),
                "top_companies": top_join(path_df["current_company_clean"]),
                "top_roles": top_join(path_df["current_role_clean"]),
                "top_skills": top_skills_join(path_df),
                "typical_industries": top_join(path_df["industry_clean"], 3),
                "average_career_relevance_score": round(path_df["career_relevance_score"].mean(), 1),
                "average_freshman_actionability_score": round(path_df["freshman_actionability_score"].mean(), 1),
                "data_confidence_level": data_confidence_level(path_df),
                "freshman_accessibility_level": guidance["freshman_accessibility"],
                "technical_difficulty_level": guidance["technical_difficulty"],
                "recommended_first_project": guidance["recommended_first_project"],
                "recommended_freshman_actions": guidance["freshman_actions"],
            }
        )
    return pd.DataFrame(rows, columns=CAREER_PATH_SCORECARD_COLUMNS).sort_values(
        ["record_count", "career_path"],
        ascending=[False, True],
    )


def build_path_comparison(product_df: pd.DataFrame) -> pd.DataFrame:
    scorecards = build_career_path_scorecards(product_df)
    if scorecards.empty:
        return pd.DataFrame(columns=PATH_COMPARISON_COLUMNS)

    rows = []
    for _, row in scorecards.iterrows():
        guidance = guidance_for_path(row["career_path"])
        rows.append(
            {
                "career_path": row["career_path"],
                "record_count": row["record_count"],
                "top_companies": row["top_companies"],
                "top_roles": row["top_roles"],
                "top_skills": row["top_skills"],
                "average_relevance_score": row["average_career_relevance_score"],
                "average_actionability_score": row["average_freshman_actionability_score"],
                "freshman_accessibility": guidance["freshman_accessibility"],
                "technical_difficulty": guidance["technical_difficulty"],
                "fit_for_stats": guidance["fit_for_stats"],
                "fit_for_cs": guidance["fit_for_cs"],
                "fit_for_finance": guidance["fit_for_finance"],
                "fit_for_ai": guidance["fit_for_ai"],
                "recommended_first_project": guidance["recommended_first_project"],
            }
        )
    return pd.DataFrame(rows, columns=PATH_COMPARISON_COLUMNS)


def company_tier(company: str, count: int) -> str:
    if company in REACH_COMPANIES:
        return "Reach"
    if company in STRONG_TARGET_COMPANIES:
        return "Strong Target"
    if company in DUKE_NETWORK_COMPANIES or "Duke" in company or count >= 6:
        return "Duke-Network / Local"
    if company in EXPLORATION_COMPANIES:
        return "Exploration"
    return "Exploration"


def tier_reason(company: str, tier: str) -> str:
    if tier == "Reach":
        return "Highly competitive company aligned with CS, quant, finance, data, or AI interests."
    if tier == "Strong Target":
        return "Repeatedly relevant to analytics, finance, consulting, or technical internship paths."
    if tier == "Duke-Network / Local":
        return "Strong Duke footprint or repeated Duke Statistical Science presence."
    return "Specialized or smaller target useful for exploration and early experience."


def suggested_company_action(tier: str) -> str:
    if tier == "Reach":
        return "Build a polished project, prepare technical or finance interviews, and seek alumni referrals early."
    if tier == "Strong Target":
        return "Track internship postings, network with alumni, and tailor a project to the relevant team."
    if tier == "Duke-Network / Local":
        return "Use campus connections, faculty, and Duke career events to find warm introductions."
    return "Use informational interviews and project-based outreach to test fit."


def build_target_company_shortlist(product_df: pd.DataFrame) -> pd.DataFrame:
    if product_df.empty:
        return pd.DataFrame(columns=TARGET_COMPANY_SHORTLIST_COLUMNS)

    rows = []
    for company, company_df in product_df.groupby("current_company_clean"):
        tier = company_tier(company, len(company_df))
        rows.append(
            {
                "company": company,
                "tier": tier,
                "record_count": len(company_df),
                "career_paths_represented": top_join(company_df["career_path"], 5),
                "common_roles": top_join(company_df["current_role_clean"], 5),
                "common_skills": top_skills_join(company_df, 5),
                "why_relevant": tier_reason(company, tier),
                "suggested_next_action": suggested_company_action(tier),
            }
        )
    order = {"Reach": 0, "Strong Target": 1, "Duke-Network / Local": 2, "Exploration": 3}
    df = pd.DataFrame(rows, columns=TARGET_COMPANY_SHORTLIST_COLUMNS)
    df["tier_order"] = df["tier"].map(order)
    return df.sort_values(["tier_order", "record_count", "company"], ascending=[True, False, True]).drop(columns=["tier_order"])


def freshman_action_plan(paths: list[str]) -> pd.DataFrame:
    rows = []
    for path in paths:
        guidance = guidance_for_path(path)
        rows.append(
            {
                "career_path": path,
                "fall_semester_actions": guidance["fall_actions"],
                "winter_break_actions": guidance["winter_break_actions"],
                "spring_semester_actions": guidance["spring_actions"],
                "first_project_recommendation": guidance["recommended_first_project"],
                "networking_targets": guidance["networking_targets"],
                "internship_search_strategy": guidance["internship_strategy"],
                "skills_to_learn": guidance["skills_to_learn"],
                "duke_opportunities": guidance["duke_opportunities"],
            }
        )
    return pd.DataFrame(rows)


def write_decision_exports(product_df: pd.DataFrame, processed_dir) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    processed_dir.mkdir(parents=True, exist_ok=True)
    comparison = build_path_comparison(product_df)
    shortlist = build_target_company_shortlist(product_df)
    scorecards = build_career_path_scorecards(product_df)
    comparison.to_csv(processed_dir / "path_comparison.csv", index=False)
    shortlist.to_csv(processed_dir / "target_company_shortlist.csv", index=False)
    scorecards.to_csv(processed_dir / "career_path_scorecards.csv", index=False)
    return comparison, shortlist, scorecards
