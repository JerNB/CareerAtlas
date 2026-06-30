import csv
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "data" / "curated"
LAST_CHECKED = "2026-06-30"

SOURCE_STAT_COURSES = "https://stat.duke.edu/courses"
SOURCE_STAT_MAJOR = "https://stat.duke.edu/undergraduate/major"
SOURCE_STAT_PATHWAYS = "https://stat.duke.edu/undergraduate/major/pathways"
SOURCE_CS_CATALOG = "https://cs.duke.edu/course-catalog"
SOURCE_CS_DEGREES = "https://cs.duke.edu/undergraduate/degrees"
SOURCE_CS_STARTING = "https://cs.duke.edu/undergraduate/starting"
SOURCE_AI_DUKE = "https://ai.duke.edu/ai-resources/learn-with-ai/"

SKILL_CATEGORIES = {
    "statistics": "Statistics",
    "probability": "Probability",
    "regression": "Regression / Modeling",
    "inference": "Statistical Inference",
    "data_science": "Data Science",
    "machine_learning": "Machine Learning / AI",
    "deep_learning": "Deep Learning",
    "nlp": "Natural Language Processing",
    "programming": "Programming",
    "software_engineering": "Software Engineering",
    "algorithms": "Algorithms / Data Structures",
    "databases_sql": "Databases / SQL",
    "visualization": "Data Visualization",
    "optimization": "Optimization",
    "finance_quant": "Finance / Quant",
    "research_methods": "Research Methods",
    "communication": "Communication",
    "ethics_policy": "Ethics / Policy",
    "domain_analytics": "Domain Analytics",
    "other": "Other",
}

COURSES = [
    ("STA 101L", "Data Analysis and Statistical Inference", "Statistical Science", "Introductory data analysis, statistical inference, and evidence-based reasoning.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 102L", "Introductory Biostatistics", "Statistical Science", "Introductory statistical methods for health, biomedical, and life-science data.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 198L", "Introduction to Global Health Data Science", "Statistical Science", "Data science foundations framed around global health questions and datasets.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 199CCL", "Introduction to Data Science and Statistical Thinking", "Statistical Science", "Entry course for data science workflows, statistical thinking, and uncertainty.", "", "Recommended first-year start for the StatSci major", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 210L", "Regression Analysis", "Statistical Science", "Applied regression modeling and interpretation for quantitative data.", "", "Prior course option; replaced in new major by STA 221L for many students", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 221L", "Regression Analysis: Theory and Applications", "Statistical Science", "Regression theory and applied modeling for statistical science majors.", "Intro statistics and calculus background recommended", "Core StatSci course", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 230", "Probability", "Statistical Science", "Probability foundations for statistics, quant work, and advanced modeling.", "", "Alternative probability core option", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 231", "Advanced Introduction to Probability", "Statistical Science", "More advanced probability foundations for mathematical statistics and quant paths.", "", "Alternative probability core option", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 240L", "Probability for Statistical Inference, Modeling, and Data Analysis", "Statistical Science", "Probability for statistical inference, modeling, and data analysis.", "", "Recommended probability core course", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 310L", "Generalized Linear Models", "Statistical Science", "Modeling for non-Gaussian outcomes and applied statistical analysis.", "", "Data Science concentration elective option", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 313L", "Advanced Data Visualization", "Statistical Science", "Advanced visualization, graphics, and communication of data findings.", "", "Data Science concentration elective option", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 314", "Statistical Optimization", "Statistical Science", "Optimization concepts used in statistical modeling and machine learning.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 322", "Study Design: Design of Surveys and Causal Studies", "Statistical Science", "Survey design, causal study design, and research design for data collection.", "", "Data Science concentration elective option", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 323L", "Statistical Computing", "Statistical Science", "Computational tools for statistical analysis and reproducible data workflows.", "", "Core StatSci course", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 325L", "Machine Learning and Data Mining", "Statistical Science", "Machine learning and data mining methods for predictive analytics.", "", "Data Science concentration elective option", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 332", "Statistical Inference", "Statistical Science", "Theory and methods of statistical learning and inference.", "", "Core StatSci course", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 340", "Introduction to Statistical Decision Analysis", "Statistical Science", "Decision analysis under uncertainty for applied statistical decisions.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 344L", "Introduction to the Statistical Modeling of Spatial and Time Series Data", "Statistical Science", "Applied modeling for spatial and time-series data.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 345", "Statistical Methods for Sports Analytics", "Statistical Science", "Statistical modeling and analytics for sports applications.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 402L", "Bayesian Statistical Modeling and Data Analysis", "Statistical Science", "Bayesian statistical modeling and applied data analysis.", "STA 221L or approved regression preparation", "Core StatSci course", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 410SL", "Multilevel and Hierarchical Models", "Statistical Science", "Hierarchical and multilevel statistical modeling, including applied R workflows.", "STA 360L or STA 402L; R programming recommended", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 440L", "Case Studies in the Practice of Statistics", "Statistical Science", "Senior case studies course emphasizing applied statistical practice and communication.", "", "Senior-year core StatSci course", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 444L", "Statistical Modeling of Spatial and Time Series Data", "Statistical Science", "Advanced spatial and time-series statistical modeling.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 450L", "Theory and Methods for the Analysis of Social Networks", "Statistical Science", "Statistical analysis of social network data and network structure.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 465", "Introduction to High Dimensional Data Analysis", "Statistical Science", "Methods for high-dimensional data analysis and modern statistical learning.", "", "Data Science concentration elective option", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 470S", "Introduction to Statistical Consulting", "Statistical Science", "Consulting process, client communication, and applied statistical problem solving.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 504", "SQL: Data Querying & Analysis", "Statistical Science", "SQL querying and analysis for structured data.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 521L", "Predictive Modeling and Statistical Learning", "Statistical Science", "Predictive modeling and statistical learning for advanced analytics.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 523L", "Programming for Statistical Science", "Statistical Science", "Programming practices for statistical science and data analysis.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 540L", "Case Studies in Statistical and Data Science", "Statistical Science", "Applied statistical and data science case studies with communication deliverables.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 542", "Introduction to Time Series Analysis", "Statistical Science", "Time-series modeling, forecasting, and temporal data analysis.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 561D", "Probabilistic Machine Learning", "Statistical Science", "Probabilistic methods for machine learning and uncertainty-aware prediction.", "", "Data Science concentration elective option", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 571", "Advanced Stochastic Modeling and Machine Learning", "Statistical Science", "Advanced stochastic modeling and machine learning methods.", "", "Data Science concentration elective option", SOURCE_STAT_MAJOR, "official_major_page"),
    ("STA 583", "Communicating Statistics and Data Science", "Statistical Science", "Written and oral communication for statistical and data science work.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 598", "Health Data Science", "Statistical Science", "Data science methods for health and biomedical applications.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 613", "Statistical Methods for Computational Biology", "Statistical Science", "Statistical methods for computational biology and biological data.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 640", "Causal Inference", "Statistical Science", "Causal inference methods for observational and experimental data.", "", "", SOURCE_STAT_COURSES, "official_catalog"),
    ("STA 671D", "Theory and Algorithms for Machine Learning", "Statistical Science", "Machine learning theory and algorithms for advanced students.", "", "Data Science concentration elective option", SOURCE_STAT_MAJOR, "official_major_page"),
    ("COMPSCI 94", "Programming and Problem Solving", "Computer Science", "Introductory programming and problem-solving course; Duke starting page describes it as a slower first course.", "", "Fall semesters per CS starting page", SOURCE_CS_STARTING, "official_starting_page"),
    ("COMPSCI 101L", "Introduction to Computer Science", "Computer Science", "Python-based introduction to computer science, programming, algorithms, testing, and design.", "No previous programming experience required", "Fall and Spring semesters per CS starting page", SOURCE_CS_STARTING, "official_starting_page"),
    ("COMPSCI 116", "Foundations of Data Science", "Computer Science", "Introductory computing and data science foundations.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 171CN", "Learning how to Learn with AI", "Computer Science", "AI literacy course focused on learning effectively with AI tools.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 172CN", "Moral Artificial Intelligence and Algorithmic Justice", "Computer Science", "Ethical and justice-oriented analysis of artificial intelligence systems.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 178A", "Applied Conversational AI: Build Your Own Chatbot", "Computer Science", "Applied conversational AI project course focused on chatbot building.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 201", "Data Structures and Algorithms", "Computer Science", "Core data structures and algorithms course that follows COMPSCI 101 or equivalent preparation.", "COMPSCI 101, 102, or AP Computer Science A preparation", "Fall and Spring semesters per CS starting page", SOURCE_CS_STARTING, "official_starting_page"),
    ("COMPSCI 207", "Introduction to Mobile Application Development in iOS", "Computer Science", "Mobile application development and product implementation in iOS.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 210D", "Introduction to Computer Systems", "Computer Science", "Computer systems foundations for software and infrastructure work.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 216", "Everything Data", "Computer Science", "Broad data management, analysis, and applied data systems course.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 226", "User Research Methods in Human-Centered Computing", "Computer Science", "User research methods for human-centered computing and product design.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 230", "Discrete Math for Computer Science", "Computer Science", "Discrete mathematics foundations for algorithms and computer science theory.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 243", "Programming Interview Skills and Practice", "Computer Science", "Programming interview preparation and technical problem-solving practice.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 250D", "Computer Architecture", "Computer Science", "Computer architecture foundations for systems and performance.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 270L", "Mathematics for Artificial Intelligence", "Computer Science", "Mathematical foundations for artificial intelligence.", "", "Listed as an AI requirement option for CS AB", SOURCE_CS_DEGREES, "official_degree_page"),
    ("COMPSCI 307D", "Software Design and Implementation", "Computer Science", "Software design, implementation practices, and larger program structure.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 308", "Advanced Software Design and Implementation", "Computer Science", "Advanced software design and implementation for complex systems.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 310", "Introduction to Operating Systems", "Computer Science", "Operating systems concepts for software systems and infrastructure.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 316", "Introduction to Database Systems", "Computer Science", "Relational databases, data modeling, and database system foundations.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 320D", "Numerical Data Analysis and Methods", "Computer Science", "Numerical methods for analyzing quantitative data.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 321", "Graph Analysis with Matrix Computation", "Computer Science", "Graph analysis and matrix-computation methods.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 330", "Introduction to the Design and Analysis of Algorithms", "Computer Science", "Algorithm design and analysis for technical computing work.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 333", "Algorithms in the Real World", "Computer Science", "Applied algorithms for real-world systems and decision problems.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 351", "Introduction to Computer Security", "Computer Science", "Computer security foundations for secure software and systems.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 370D", "Introduction to Artificial Intelligence", "Computer Science", "Introductory artificial intelligence methods and applications.", "", "Listed as CS AI course in catalog", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 371", "Elements of Machine Learning", "Computer Science", "Machine learning concepts and methods.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 372", "Introduction to Applied Machine Learning", "Computer Science", "Applied machine learning methods and workflows.", "", "Listed as an AI requirement option for CS AB", SOURCE_CS_DEGREES, "official_degree_page"),
    ("COMPSCI 375", "Introduction to Natural Language Processing", "Computer Science", "Natural language processing foundations.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 376", "Computational Approaches to Human Language", "Computer Science", "Computational methods for human language and NLP.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 378A", "Applied Conversational AI: Build Your Own Chatbot", "Computer Science", "Applied conversational AI systems and chatbot development.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 408", "Delivering Software: From Concept to Client", "Computer Science", "Client-facing software delivery, product implementation, and teamwork.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 434", "Topological Data Analysis", "Computer Science", "Topological methods for data analysis.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 445", "Introduction to High Dimensional Data Analysis", "Computer Science", "High-dimensional data analysis methods.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 474", "Data Science Competition", "Computer Science", "Applied data science competition and project work.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 526", "Data Science", "Computer Science", "Advanced data science course for modeling and analysis.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 527", "Introduction to Computer Vision", "Computer Science", "Computer vision methods and applications.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 531D", "Introduction to Algorithms", "Computer Science", "Graduate or advanced undergraduate algorithms foundation.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 565", "Modern Optimization for Statistical Learning", "Computer Science", "Optimization methods for statistical learning.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 566", "Systems for Machine Learning", "Computer Science", "Systems infrastructure for machine learning workloads.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 570", "Artificial Intelligence", "Computer Science", "Advanced artificial intelligence methods.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 571D", "Probabilistic Machine Learning", "Computer Science", "Probabilistic methods for machine learning.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 572", "Introduction to Natural Language Processing", "Computer Science", "NLP methods for text and language data.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 574", "Deep Learning Fundamentals", "Computer Science", "Deep learning concepts and model-building foundations.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 671D", "Theory and Algorithms for Machine Learning", "Computer Science", "Advanced theory and algorithms for machine learning.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("COMPSCI 675D", "Introduction to Deep Learning", "Computer Science", "Introductory deep learning methods.", "", "", SOURCE_CS_CATALOG, "official_catalog"),
    ("AI-DUKE 001", "Duke AI Suite", "AI at Duke", "Duke-supported AI tools including ChatGPT, Microsoft Copilot, DukeGPT, MyGPT Builder, and AI Gateway.", "", "Available to eligible Duke community members", SOURCE_AI_DUKE, "official_learning_resource"),
    ("AI-DUKE 002", "AI Trainings", "AI at Duke", "Workshops and training materials for using Duke AI tools responsibly and effectively.", "", "", SOURCE_AI_DUKE, "official_learning_resource"),
    ("AI-DUKE 003", "AI Toolkit: Using AI as a Thought Partner to Support Learning", "AI at Duke", "Academic Resource Center toolkit on using AI to extend thinking without replacing critical thinking.", "", "", SOURCE_AI_DUKE, "official_learning_resource"),
    ("AI-DUKE 004", "AI-Focused Code+ Projects", "AI at Duke", "Code+ team projects using AI to build software products and solutions.", "", "10-week summer program per AI at Duke page", SOURCE_AI_DUKE, "official_learning_resource"),
    ("AI-DUKE 005", "Creating a Chatbot for Duke OIT", "AI at Duke", "Code+ example project training a chatbot on Duke-specific information.", "", "", SOURCE_AI_DUKE, "official_learning_resource"),
    ("AI-DUKE 006", "Empowering Researchers to Forge New Connections", "AI at Duke", "AI project identifying similarities between researchers to support collaboration discovery.", "", "", SOURCE_AI_DUKE, "official_learning_resource"),
    ("AI-DUKE 007", "Matching Students with their Ideal Courses", "AI at Duke", "AI-based semantic search and retrieval augmented generation project for course matching.", "", "", SOURCE_AI_DUKE, "official_learning_resource"),
    ("AI-DUKE 008", "Recommendations By and For Students", "AI at Duke", "Student recommendations for responsible academic and co-curricular use of generative AI.", "", "", SOURCE_AI_DUKE, "official_learning_resource"),
]

MANUAL_SKILLS = {
    "STA 101L": [("Statistical inference", "inference", "explicit_from_course_title", 0.95), ("Data analysis", "data_science", "explicit_from_course_title", 0.9), ("Communication of uncertainty", "communication", "manually_curated", 0.7)],
    "STA 102L": [("Biostatistics", "domain_analytics", "explicit_from_course_title", 0.95), ("Statistical inference", "inference", "explicit_from_description", 0.85), ("Health data analysis", "domain_analytics", "manually_curated", 0.8)],
    "STA 198L": [("Global health data science", "domain_analytics", "explicit_from_course_title", 0.95), ("Data science workflow", "data_science", "explicit_from_course_title", 0.9), ("Communication", "communication", "manually_curated", 0.65)],
    "STA 199CCL": [("Data science workflow", "data_science", "explicit_from_course_title", 0.95), ("Statistical thinking", "statistics", "explicit_from_course_title", 0.95), ("Uncertainty reasoning", "probability", "manually_curated", 0.7)],
    "STA 210L": [("Regression modeling", "regression", "explicit_from_course_title", 0.95), ("Applied statistics", "statistics", "inferred_from_course_topic", 0.8)],
    "STA 221L": [("Regression modeling", "regression", "explicit_from_course_title", 0.95), ("Statistical theory", "statistics", "explicit_from_course_title", 0.8), ("Applied modeling", "regression", "explicit_from_course_title", 0.9)],
    "STA 230": [("Probability", "probability", "explicit_from_course_title", 0.95), ("Quantitative reasoning", "finance_quant", "manually_curated", 0.65)],
    "STA 231": [("Advanced probability", "probability", "explicit_from_course_title", 0.95), ("Stochastic reasoning", "finance_quant", "inferred_from_course_topic", 0.75)],
    "STA 240L": [("Probability", "probability", "explicit_from_course_title", 0.95), ("Statistical inference", "inference", "explicit_from_course_title", 0.9), ("Modeling", "regression", "explicit_from_course_title", 0.75)],
    "STA 310L": [("Generalized linear models", "regression", "explicit_from_course_title", 0.95), ("Applied modeling", "regression", "inferred_from_course_topic", 0.85)],
    "STA 313L": [("Data visualization", "visualization", "explicit_from_course_title", 0.95), ("Data communication", "communication", "inferred_from_course_topic", 0.8)],
    "STA 314": [("Statistical optimization", "optimization", "explicit_from_course_title", 0.95), ("Machine learning foundations", "machine_learning", "inferred_from_course_topic", 0.7)],
    "STA 322": [("Study design", "research_methods", "explicit_from_course_title", 0.95), ("Causal study design", "research_methods", "explicit_from_course_title", 0.85), ("Survey methods", "research_methods", "explicit_from_course_title", 0.85)],
    "STA 323L": [("Statistical computing", "programming", "explicit_from_course_title", 0.95), ("Reproducible analysis", "data_science", "manually_curated", 0.75)],
    "STA 325L": [("Machine learning", "machine_learning", "explicit_from_course_title", 0.95), ("Data mining", "data_science", "explicit_from_course_title", 0.95), ("Predictive modeling", "regression", "inferred_from_course_topic", 0.85)],
    "STA 332": [("Statistical inference", "inference", "explicit_from_course_title", 0.95), ("Statistical learning", "machine_learning", "explicit_from_description", 0.75)],
    "STA 340": [("Decision analysis", "statistics", "explicit_from_course_title", 0.95), ("Decision-making under uncertainty", "probability", "inferred_from_course_topic", 0.75)],
    "STA 344L": [("Spatial modeling", "regression", "explicit_from_course_title", 0.9), ("Time series", "domain_analytics", "explicit_from_course_title", 0.95)],
    "STA 345": [("Sports analytics", "domain_analytics", "explicit_from_course_title", 0.95), ("Applied statistical modeling", "regression", "inferred_from_course_topic", 0.8)],
    "STA 402L": [("Bayesian modeling", "statistics", "explicit_from_course_title", 0.95), ("Bayesian inference", "inference", "explicit_from_course_title", 0.95), ("Data analysis", "data_science", "explicit_from_course_title", 0.8)],
    "STA 410SL": [("Hierarchical modeling", "regression", "explicit_from_course_title", 0.95), ("R programming", "programming", "explicit_from_description", 0.75)],
    "STA 440L": [("Statistical practice", "statistics", "explicit_from_course_title", 0.9), ("Case-study communication", "communication", "explicit_from_course_title", 0.8), ("Applied data science", "data_science", "manually_curated", 0.75)],
    "STA 444L": [("Spatial modeling", "regression", "explicit_from_course_title", 0.9), ("Time series", "domain_analytics", "explicit_from_course_title", 0.95)],
    "STA 450L": [("Network analysis", "domain_analytics", "explicit_from_course_title", 0.95), ("Statistical modeling", "regression", "explicit_from_course_title", 0.8)],
    "STA 465": [("High-dimensional data analysis", "data_science", "explicit_from_course_title", 0.95), ("Statistical learning", "machine_learning", "inferred_from_course_topic", 0.8)],
    "STA 470S": [("Statistical consulting", "communication", "explicit_from_course_title", 0.95), ("Client problem framing", "communication", "manually_curated", 0.8), ("Applied statistics", "statistics", "inferred_from_course_topic", 0.8)],
    "STA 504": [("SQL", "databases_sql", "explicit_from_course_title", 0.95), ("Data querying", "databases_sql", "explicit_from_course_title", 0.95), ("Data analysis", "data_science", "explicit_from_course_title", 0.8)],
    "STA 521L": [("Predictive modeling", "machine_learning", "explicit_from_course_title", 0.95), ("Statistical learning", "machine_learning", "explicit_from_course_title", 0.95)],
    "STA 523L": [("Programming for statistics", "programming", "explicit_from_course_title", 0.95), ("Data analysis tooling", "data_science", "inferred_from_course_topic", 0.8)],
    "STA 540L": [("Case-study data science", "data_science", "explicit_from_course_title", 0.9), ("Statistical communication", "communication", "explicit_from_course_title", 0.85)],
    "STA 542": [("Time series", "domain_analytics", "explicit_from_course_title", 0.95), ("Forecasting", "finance_quant", "inferred_from_course_topic", 0.75)],
    "STA 561D": [("Probabilistic machine learning", "machine_learning", "explicit_from_course_title", 0.95), ("Probability", "probability", "explicit_from_course_title", 0.9)],
    "STA 571": [("Stochastic modeling", "probability", "explicit_from_course_title", 0.95), ("Machine learning", "machine_learning", "explicit_from_course_title", 0.95)],
    "STA 583": [("Statistical communication", "communication", "explicit_from_course_title", 0.95), ("Data science communication", "communication", "explicit_from_course_title", 0.95)],
    "STA 598": [("Health data science", "domain_analytics", "explicit_from_course_title", 0.95), ("Applied data science", "data_science", "explicit_from_course_title", 0.85)],
    "STA 613": [("Computational biology", "domain_analytics", "explicit_from_course_title", 0.95), ("Statistical methods", "statistics", "explicit_from_course_title", 0.85)],
    "STA 640": [("Causal inference", "inference", "explicit_from_course_title", 0.95), ("Research methods", "research_methods", "inferred_from_course_topic", 0.8)],
    "STA 671D": [("Machine learning algorithms", "machine_learning", "explicit_from_course_title", 0.95), ("Algorithms", "algorithms", "explicit_from_course_title", 0.9)],
    "AI-DUKE 001": [("Responsible AI tool use", "machine_learning", "explicit_from_description", 0.8), ("AI gateway and applied AI tooling", "software_engineering", "explicit_from_description", 0.75), ("Ethics and data security awareness", "ethics_policy", "manually_curated", 0.7)],
    "AI-DUKE 002": [("AI literacy", "machine_learning", "explicit_from_course_title", 0.8), ("Responsible AI practice", "ethics_policy", "manually_curated", 0.75)],
    "AI-DUKE 003": [("AI-assisted learning strategy", "other", "explicit_from_course_title", 0.85), ("Critical thinking with AI", "ethics_policy", "explicit_from_description", 0.8)],
    "AI-DUKE 004": [("AI product development", "software_engineering", "explicit_from_description", 0.85), ("Team-based software delivery", "software_engineering", "explicit_from_description", 0.8), ("Machine learning / AI", "machine_learning", "explicit_from_course_title", 0.75)],
    "AI-DUKE 005": [("Conversational AI", "nlp", "explicit_from_course_title", 0.9), ("Chatbot development", "software_engineering", "explicit_from_course_title", 0.9)],
    "AI-DUKE 006": [("Semantic similarity", "machine_learning", "explicit_from_description", 0.8), ("Research analytics", "research_methods", "explicit_from_description", 0.75)],
    "AI-DUKE 007": [("Retrieval augmented generation", "nlp", "explicit_from_description", 0.9), ("Semantic search", "machine_learning", "explicit_from_description", 0.85), ("Product analytics", "domain_analytics", "manually_curated", 0.7)],
    "AI-DUKE 008": [("Responsible generative AI use", "ethics_policy", "explicit_from_description", 0.85), ("AI communication norms", "communication", "manually_curated", 0.7)],
}

REQUIREMENTS = [
    ("Software Engineering", "Programming", "required", 5, "Software roles require ability to implement, test, and debug code.", "COMPSCI 101L; COMPSCI 201", "COMPSCI 307D; COMPSCI 308", "Build and deploy a full-stack web app."),
    ("Software Engineering", "Algorithms / Data Structures", "required", 5, "Core interview and engineering skill for efficient programs.", "COMPSCI 201", "COMPSCI 330; COMPSCI 531D", "Implement a searchable data structure library."),
    ("Software Engineering", "Software Engineering", "required", 5, "Larger products require design, maintainability, and delivery discipline.", "COMPSCI 207; COMPSCI 307D", "COMPSCI 308; COMPSCI 408", "Ship a client-facing product with tests and docs."),
    ("Software Engineering", "Databases / SQL", "recommended", 4, "Many software products store and query structured data.", "COMPSCI 216; STA 504", "COMPSCI 316", "Add a database-backed feature to an app."),
    ("Software Engineering", "Ethics / Policy", "nice_to_have", 2, "Responsible engineering depends on privacy and social-impact awareness.", "COMPSCI 172CN", "AI-DUKE 008", "Write a short risk assessment for a software product."),
    ("Data Science / Analytics", "Statistics", "required", 5, "Analytics work depends on valid summaries and uncertainty reasoning.", "STA 199CCL; STA 101L", "STA 332; STA 402L", "Analyze a public dataset and explain uncertainty."),
    ("Data Science / Analytics", "Data Science", "required", 5, "Data roles require data cleaning, modeling, and interpretation workflows.", "STA 199CCL; COMPSCI 116", "STA 323L; COMPSCI 526", "Build a reproducible analysis notebook."),
    ("Data Science / Analytics", "Databases / SQL", "required", 5, "Most analytics work starts with extracting and joining structured data.", "STA 504; COMPSCI 216", "COMPSCI 316", "Create a SQL-backed dashboard."),
    ("Data Science / Analytics", "Data Visualization", "recommended", 4, "Analysts need to communicate patterns and caveats visually.", "STA 313L", "COMPSCI 474; STA 540L", "Publish an interactive dashboard."),
    ("Data Science / Analytics", "Communication", "recommended", 4, "Insights must be translated into decisions for nontechnical audiences.", "STA 440L", "STA 583; STA 470S", "Write an executive summary for a data project."),
    ("Machine Learning / AI", "Machine Learning / AI", "required", 5, "AI/ML roles require model training, evaluation, and deployment literacy.", "STA 325L; COMPSCI 371", "COMPSCI 570; STA 671D", "Train and evaluate a predictive model."),
    ("Machine Learning / AI", "Probability", "required", 5, "Uncertainty and model behavior rely on probability foundations.", "STA 240L; STA 230", "STA 561D; COMPSCI 571D", "Compare probabilistic model outputs."),
    ("Machine Learning / AI", "Optimization", "recommended", 4, "Training models depends on optimization methods and objective functions.", "STA 314", "COMPSCI 565", "Implement gradient-based model fitting."),
    ("Machine Learning / AI", "Deep Learning", "recommended", 4, "Modern AI workflows often use neural networks and representation learning.", "COMPSCI 574", "COMPSCI 675D", "Fine-tune or evaluate a neural model."),
    ("Machine Learning / AI", "Natural Language Processing", "recommended", 4, "Language systems are a major applied AI area.", "COMPSCI 375; COMPSCI 378A", "COMPSCI 572", "Build a retrieval or chatbot prototype."),
    ("Quant / Trading", "Probability", "required", 5, "Quant work depends on stochastic reasoning and risk under uncertainty.", "STA 230; STA 240L", "STA 571", "Solve probability interview-style questions."),
    ("Quant / Trading", "Statistics", "required", 5, "Trading research uses estimation, testing, and model validation.", "STA 101L; STA 221L", "STA 332; STA 402L", "Backtest a simple statistical signal."),
    ("Quant / Trading", "Algorithms / Data Structures", "recommended", 4, "Quant interviews and trading systems require efficient algorithms.", "COMPSCI 201", "COMPSCI 330; COMPSCI 531D", "Implement a fast backtesting engine."),
    ("Quant / Trading", "Optimization", "recommended", 4, "Portfolio and model calibration problems use optimization.", "STA 314", "COMPSCI 565", "Optimize a toy portfolio under constraints."),
    ("Quant / Trading", "Finance / Quant", "recommended", 4, "Domain context helps translate models into market decisions.", "STA 340; STA 542", "STA 571", "Write a trading research memo."),
    ("Finance / Investment", "Statistics", "required", 4, "Investment analysis benefits from quantitative evidence and risk reasoning.", "STA 101L; STA 199CCL", "STA 332; STA 402L", "Analyze company or market data."),
    ("Finance / Investment", "Finance / Quant", "required", 5, "Finance paths need market, risk, and forecasting context.", "STA 240L; STA 340", "STA 542; STA 571", "Build a forecast or valuation-support notebook."),
    ("Finance / Investment", "Communication", "required", 4, "Finance work requires concise memos and stakeholder communication.", "STA 440L", "STA 470S; STA 583", "Create an investment one-pager."),
    ("Finance / Investment", "Data Science", "recommended", 3, "Data skills support screening, reporting, and alternative data work.", "STA 199CCL", "STA 504; COMPSCI 216", "Automate a financial data report."),
    ("Consulting / Strategy", "Communication", "required", 5, "Consultants must explain recommendations clearly to clients.", "STA 440L", "STA 470S; STA 583", "Write a client-facing recommendation memo."),
    ("Consulting / Strategy", "Research Methods", "required", 4, "Structured research supports diagnosis and recommendations.", "STA 322", "STA 640", "Design a survey and summarize implications."),
    ("Consulting / Strategy", "Data Visualization", "recommended", 4, "Consulting deliverables often rely on clean charts and executive summaries.", "STA 313L", "STA 540L", "Create a slide-ready analysis deck."),
    ("Consulting / Strategy", "Domain Analytics", "recommended", 3, "Industry context makes analysis actionable.", "STA 345; COMPSCI 226", "STA 598; STA 450L", "Analyze a business or policy case dataset."),
    ("Product / Business Analytics", "Data Science", "required", 5, "Product analytics depends on measuring behavior and outcomes from data.", "STA 199CCL; COMPSCI 116", "COMPSCI 526; STA 540L", "Analyze a product funnel."),
    ("Product / Business Analytics", "Databases / SQL", "required", 5, "Product analysts frequently query event and customer data.", "STA 504; COMPSCI 216", "COMPSCI 316", "Build SQL metrics for a product."),
    ("Product / Business Analytics", "Research Methods", "recommended", 4, "Product decisions combine behavioral data with user research.", "COMPSCI 226; STA 322", "STA 640", "Run a small user study and metrics review."),
    ("Product / Business Analytics", "Software Engineering", "recommended", 3, "Technical product work benefits from implementation literacy.", "COMPSCI 101L", "COMPSCI 307D; COMPSCI 408", "Prototype a data-informed product feature."),
    ("Healthcare / Biostatistics", "Statistics", "required", 5, "Biostatistics needs rigorous statistical reasoning for health studies.", "STA 102L; STA 198L", "STA 332; STA 402L", "Analyze a clinical or public-health dataset."),
    ("Healthcare / Biostatistics", "Research Methods", "required", 5, "Study design and causal reasoning are central in health evidence.", "STA 322", "STA 640", "Design an observational health study."),
    ("Healthcare / Biostatistics", "Domain Analytics", "required", 5, "Healthcare data work requires biomedical or public-health context.", "STA 198L; STA 102L", "STA 598; STA 613", "Build a health analytics report."),
    ("Healthcare / Biostatistics", "Communication", "recommended", 4, "Health analyses must be communicated carefully to mixed audiences.", "STA 440L", "STA 583; STA 470S", "Write a plain-language health data brief."),
    ("Academia / Research", "Research Methods", "required", 5, "Research paths require study design, evidence evaluation, and reproducibility.", "STA 322", "STA 640", "Join a research project or honors thesis."),
    ("Academia / Research", "Statistical Inference", "required", 5, "Graduate-level research often relies on inference and theory.", "STA 240L; STA 332", "STA 402L; STA 640", "Replicate a published statistical analysis."),
    ("Academia / Research", "Communication", "recommended", 4, "Research impact depends on papers, posters, and presentations.", "STA 440L", "STA 583", "Present a poster or technical write-up."),
    ("Academia / Research", "Machine Learning / AI", "nice_to_have", 3, "Many current research areas use ML methods.", "STA 325L; COMPSCI 371", "STA 671D; COMPSCI 671D", "Prototype a model for a research question."),
    ("Graduate Study", "Probability", "required", 5, "Statistics, ML, and quantitative graduate programs expect probability depth.", "STA 230; STA 240L", "STA 571; COMPSCI 571D", "Work through advanced probability problem sets."),
    ("Graduate Study", "Statistical Inference", "required", 5, "Inference is foundational for statistical science graduate preparation.", "STA 332", "STA 402L; STA 640", "Write a proof-oriented inference note."),
    ("Graduate Study", "Algorithms / Data Structures", "recommended", 4, "CS and ML graduate paths require algorithms and complexity foundations.", "COMPSCI 201", "COMPSCI 330; COMPSCI 531D", "Implement and analyze algorithms."),
    ("Graduate Study", "Research Methods", "required", 5, "Research experience is important preparation for graduate study.", "STA 322", "STA 640", "Complete an independent research project."),
    ("Public Sector / Policy", "Ethics / Policy", "required", 5, "Policy paths require understanding social impact, fairness, and governance.", "COMPSCI 172CN", "AI-DUKE 008", "Write an algorithmic-impact memo."),
    ("Public Sector / Policy", "Statistics", "required", 4, "Policy analysis needs credible evidence and quantitative reasoning.", "STA 101L; STA 199CCL", "STA 322; STA 640", "Evaluate a public program dataset."),
    ("Public Sector / Policy", "Communication", "required", 5, "Policy work requires clear recommendations for nontechnical audiences.", "STA 440L", "STA 583; STA 470S", "Prepare a policy brief with data."),
    ("Public Sector / Policy", "Data Science", "recommended", 4, "Government and civic roles increasingly use data tools and dashboards.", "STA 199CCL; COMPSCI 116", "STA 504; COMPSCI 216", "Build a civic-data dashboard."),
]


def course_level(code: str) -> str:
    if code.startswith("AI-DUKE"):
        return "learning_resource"
    number = code.split(" ", 1)[1]
    digits = "".join(ch for ch in number if ch.isdigit())
    level_num = int(digits[:3]) if digits else 0
    if level_num < 100:
        return "introductory"
    if level_num < 200:
        return "introductory_undergraduate"
    if level_num < 400:
        return "intermediate_undergraduate"
    if level_num < 500:
        return "advanced_undergraduate"
    if level_num < 700:
        return "graduate_or_advanced_undergraduate"
    return "graduate"


def course_rows() -> list[dict[str, str]]:
    rows = []
    for code, title, dept, description, prereq, offered, source_url, source_type in COURSES:
        subject, number = code.split(" ", 1)
        if subject == "STA":
            notes = "Course code and title from official Duke Statistical Science pages; description and mappings manually curated from title, major requirements, and pathway context."
        elif subject == "COMPSCI":
            notes = "Course code and title from official Duke Computer Science pages; description and mappings manually curated from title, degree requirements, and starting-course guidance."
        else:
            notes = "Learning resource from AI at Duke; represented as a resource row for future advisor recommendations."
        rows.append(
            {
                "course_code": code,
                "subject": subject,
                "course_number": number,
                "course_title": title,
                "department": dept,
                "course_level": course_level(code),
                "description": description,
                "prerequisites": prereq,
                "typical_offered": offered,
                "source_url": source_url,
                "source_type": source_type,
                "last_checked": LAST_CHECKED,
                "notes": notes,
            }
        )
    return rows


def infer_cs_skills(title: str) -> list[tuple[str, str, str, float]]:
    low = title.lower()
    skills = []

    def add(skill: str, category: str, evidence: str = "explicit_from_course_title", confidence: float = 0.9) -> None:
        skills.append((skill, category, evidence, confidence))

    if "introduction to computer science" in low or "programming" in low:
        add("Programming", "programming", confidence=0.95)
        add("Problem solving", "programming", "inferred_from_course_topic", 0.85)
    if "data structures" in low or "algorithms" in low:
        add("Algorithms", "algorithms", confidence=0.95)
        add("Data structures", "algorithms", confidence=0.95)
    if "software" in low or "mobile" in low or "client" in low:
        add("Software engineering", "software_engineering", confidence=0.95)
        add("Product implementation", "software_engineering", "manually_curated", 0.8)
    if "computer systems" in low or "operating" in low or "architecture" in low:
        add("Computer systems", "software_engineering")
    if (
        "database" in low
        or "data science" in low
        or "data analysis" in low
        or "data systems" in low
        or "everything data" in low
        or "data competition" in low
    ):
        add("Data systems", "data_science", confidence=0.85)
    if "database" in low:
        add("Databases", "databases_sql", confidence=0.95)
        add("SQL", "databases_sql", "inferred_from_course_topic", 0.85)
    if "data science" in low or "competition" in low or "everything data" in low:
        add("Data science workflow", "data_science", confidence=0.95)
    if "machine learning" in low or "artificial intelligence" in low or "ai" in low or "deep learning" in low:
        add("Machine learning / AI", "machine_learning", confidence=0.95)
    if "deep learning" in low:
        add("Deep learning", "deep_learning", confidence=0.95)
    if "natural language" in low or "human language" in low or "conversational" in low or "chatbot" in low:
        add("Natural language processing", "nlp", confidence=0.95)
    if "optimization" in low:
        add("Optimization", "optimization", confidence=0.95)
    if "security" in low:
        add("Security", "software_engineering")
    if "discrete" in low or "math" in low:
        add("Discrete mathematics", "algorithms")
    if "user research" in low or "human-centered" in low:
        add("User research", "research_methods", confidence=0.95)
        add("Product analytics", "domain_analytics", "manually_curated", 0.75)
    if "moral" in low or "justice" in low:
        add("AI ethics and policy", "ethics_policy", confidence=0.95)
    if "vision" in low:
        add("Computer vision", "machine_learning", confidence=0.95)
    if "graph" in low or "topological" in low or "high dimensional" in low or "numerical" in low:
        add("Advanced data analysis", "data_science", confidence=0.85)
    if not skills:
        add("Computer science foundations", "programming", "manually_curated", 0.65)

    deduped = []
    seen = set()
    for skill in skills:
        key = (skill[0], skill[1])
        if key not in seen:
            deduped.append(skill)
            seen.add(key)
    return deduped


def skill_rows(courses: list[dict[str, str]]) -> list[dict[str, str | float]]:
    rows = []
    for course in courses:
        skills = MANUAL_SKILLS.get(course["course_code"])
        if skills is None and course["subject"] == "COMPSCI":
            skills = infer_cs_skills(course["course_title"])
        if not skills:
            continue
        for skill, category, evidence_type, confidence in skills:
            if evidence_type == "explicit_from_course_title":
                evidence_text = course["course_title"]
            else:
                evidence_text = course["description"]
            rows.append(
                {
                    "course_code": course["course_code"],
                    "skill": skill,
                    "skill_category": SKILL_CATEGORIES[category],
                    "evidence_text": evidence_text,
                    "evidence_type": evidence_type,
                    "confidence_score": confidence,
                    "notes": "Initial curated mapping; review with faculty/student advisors before using as prescriptive guidance.",
                }
            )
    return rows


CAREER_RULES = {
    "Software Engineering": {"Programming", "Software Engineering", "Algorithms / Data Structures", "Databases / SQL", "Natural Language Processing", "Deep Learning"},
    "Data Science / Analytics": {"Statistics", "Regression / Modeling", "Statistical Inference", "Data Science", "Databases / SQL", "Data Visualization", "Domain Analytics", "Research Methods", "Communication"},
    "Machine Learning / AI": {"Machine Learning / AI", "Deep Learning", "Natural Language Processing", "Optimization", "Algorithms / Data Structures", "Probability"},
    "Quant / Trading": {"Probability", "Statistics", "Regression / Modeling", "Optimization", "Finance / Quant", "Algorithms / Data Structures", "Machine Learning / AI"},
    "Finance / Investment": {"Statistics", "Probability", "Regression / Modeling", "Finance / Quant", "Data Science", "Communication"},
    "Consulting / Strategy": {"Data Science", "Data Visualization", "Communication", "Domain Analytics", "Research Methods", "Statistics"},
    "Product / Business Analytics": {"Data Science", "Databases / SQL", "Data Visualization", "Communication", "Domain Analytics", "Software Engineering", "Research Methods"},
    "Healthcare / Biostatistics": {"Statistics", "Statistical Inference", "Regression / Modeling", "Research Methods", "Domain Analytics", "Data Science"},
    "Academia / Research": {"Statistics", "Probability", "Statistical Inference", "Research Methods", "Machine Learning / AI", "Communication"},
    "Graduate Study": {"Statistics", "Probability", "Statistical Inference", "Algorithms / Data Structures", "Machine Learning / AI", "Research Methods", "Optimization"},
    "Public Sector / Policy": {"Statistics", "Data Science", "Research Methods", "Communication", "Ethics / Policy", "Domain Analytics"},
}

STAGE_BY_LEVEL = {
    "introductory": "exploratory",
    "introductory_undergraduate": "freshman_foundation",
    "intermediate_undergraduate": "sophomore_core",
    "advanced_undergraduate": "junior_advanced",
    "graduate_or_advanced_undergraduate": "senior_specialized",
    "graduate": "graduate_level",
    "learning_resource": "exploratory",
}


def career_rows(courses: list[dict[str, str]], skills: list[dict[str, str | float]]) -> list[dict[str, str | int]]:
    course_skill_categories: dict[str, set[str]] = {}
    for row in skills:
        course_skill_categories.setdefault(str(row["course_code"]), set()).add(str(row["skill_category"]))

    rows = []
    for course in courses:
        categories = course_skill_categories.get(course["course_code"], set())
        for career, wanted in CAREER_RULES.items():
            overlap = categories & wanted
            if not overlap:
                continue
            score = min(5, 2 + len(overlap))
            if any(cat in {"Machine Learning / AI", "Deep Learning", "Natural Language Processing"} for cat in overlap) and career == "Machine Learning / AI":
                score = 5
            if "Probability" in overlap and career == "Quant / Trading":
                score = max(score, 4)
            if course["course_code"] in {"STA 102L", "STA 198L", "STA 598", "STA 613"} and career == "Healthcare / Biostatistics":
                score = 5
            if course["course_code"] in {"COMPSCI 201", "COMPSCI 307D", "COMPSCI 308", "COMPSCI 408"} and career == "Software Engineering":
                score = 5
            if course["course_code"] in {"STA 199CCL", "STA 323L", "STA 325L", "STA 504", "COMPSCI 216", "COMPSCI 316", "COMPSCI 474", "COMPSCI 526"} and career == "Data Science / Analytics":
                score = 5

            rows.append(
                {
                    "course_code": course["course_code"],
                    "career_path": career,
                    "relevance_score": score,
                    "relevance_level": "high" if score >= 5 else "medium" if score >= 4 else "low",
                    "recommended_stage": STAGE_BY_LEVEL[course["course_level"]],
                    "reason": f"Develops {', '.join(sorted(overlap))}, which supports {career} preparation.",
                    "notes": "Directional curated mapping, not an objective placement rule.",
                }
            )
    return rows


def requirement_rows() -> list[dict[str, str | int]]:
    fields = [
        "career_path",
        "skill",
        "requirement_level",
        "priority_score",
        "why_it_matters",
        "starter_course_examples",
        "advanced_course_examples",
        "project_examples",
    ]
    return [dict(zip(fields, row)) for row in REQUIREMENTS]


def write_csv(filename: str, rows: list[dict], fields: list[str]) -> None:
    with (OUT_DIR / filename).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    courses = course_rows()
    skills = skill_rows(courses)
    careers = career_rows(courses, skills)
    requirements = requirement_rows()

    write_csv(
        "duke_courses.csv",
        courses,
        ["course_code", "subject", "course_number", "course_title", "department", "course_level", "description", "prerequisites", "typical_offered", "source_url", "source_type", "last_checked", "notes"],
    )
    write_csv(
        "course_skill_map.csv",
        skills,
        ["course_code", "skill", "skill_category", "evidence_text", "evidence_type", "confidence_score", "notes"],
    )
    write_csv(
        "course_career_path_map.csv",
        careers,
        ["course_code", "career_path", "relevance_score", "relevance_level", "recommended_stage", "reason", "notes"],
    )
    write_csv(
        "career_path_skill_requirements.csv",
        requirements,
        ["career_path", "skill", "requirement_level", "priority_score", "why_it_matters", "starter_course_examples", "advanced_course_examples", "project_examples"],
    )
    print(f"Wrote {len(courses)} courses, {len(skills)} course-skill rows, {len(careers)} course-career rows, {len(requirements)} requirement rows.")


if __name__ == "__main__":
    main()
