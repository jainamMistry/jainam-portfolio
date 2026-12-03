"""
Single source of truth for portfolio content.

Everything here is taken from Jainam's resume (and the project brief he wrote).
Edit this file to change copy, links or projects — no template changes needed.
Technologies mentioned in the brief but absent from the resume (Flask, Vector DB,
Azure DevOps, BeautifulSoup, Selenium) are intentionally not listed in SKILLS.
"""

PROFILE = {
    "name": "Jainam Mistry",
    "first_name": "Jainam",
    "title": "Backend Developer | Python Developer | Software Engineer",
    "roles": ["Backend Developer", "Python Developer", "Software Engineer"],
    "location": "Vadodara, Gujarat, India",
    "email": "jainammistry147@gmail.com",
    "phone": "+91 8780661212",
    "phone_href": "+918780661212",
    "linkedin": "https://www.linkedin.com/in/jainam-mistry/",
    "github": "https://github.com/jainamMistry",
    "leetcode": "https://leetcode.com/u/Jainam_mistry14/",
    "hackerrank": "https://www.hackerrank.com/profile/jainammistry147",
    "hero_stack": ["Python", "Django", "DRF", "FastAPI", "PostgreSQL", "Redis", "Celery"],
    "tagline": (
        "I build scalable backend systems, secure REST APIs, and data-driven "
        "applications that solve real-world problems."
    ),
    "availability": "Open to relevant software engineering opportunities",
    "resume_filename": "Jainam_Mistry_Resume.pdf",
    "meta_description": (
        "Jainam Mistry — Backend Developer and Software Engineer in Vadodara, India. "
        "Python, Django, Django REST Framework, FastAPI, PostgreSQL, Redis and Celery."
    ),
}

ABOUT = {
    "paragraphs": [
        "I'm a software engineer focused on backend development. Day to day I work in "
        "Python and Django, designing REST APIs, modelling data, and keeping production "
        "systems secure, fast and maintainable.",
        "At Maareva Agri Solutions I build audit-management software used by 200+ people — "
        "from role-based access and JWT authentication to caching, background jobs and "
        "payment workflows. Before that, at Rigel Networks, I worked on quantitative "
        "trading software: real-time WebSocket data feeds, data pipelines and strategy "
        "backtesting with Pandas and NumPy.",
        "I'm drawn to the unglamorous parts of software that make products reliable: "
        "query optimization, caching strategy, API versioning and clean permission models. "
        "I also write frontend code with JavaScript, React and Bootstrap when a project "
        "needs it.",
    ],
    "focus": [
        ("API design", "RESTful APIs with Django REST Framework & FastAPI, JWT auth, versioning"),
        ("Data layer", "PostgreSQL, MySQL, SQLite, MongoDB — SQL tuning, indexing, caching with Redis"),
        ("Async & real-time", "Celery background jobs, WebSockets and third-party API integration"),
        ("Security", "RBAC, permission management, API authentication & authorization"),
    ],
    "stats": [
        {"value": "200+", "label": "users on a production audit platform"},
        {"value": "~200ms", "label": "DB query latency reduced via SQL tuning & caching"},
        {"value": "11%", "label": "ML model accuracy improvement"},
        {"value": "150+", "label": "DSA problems solved on LeetCode"},
    ],
}

EXPERIENCE = [
    {
        "company": "Maareva Agri Solutions",
        "role": "Junior Software Engineer",
        "period": "Dec 2025 – Present",
        "current": True,
        "summary": "Audit management and agriculture trading software.",
        "points": [
            "Built audit management software for 200+ users, automating audit workflows, approvals, PDF reports, payment gateway integration and billing.",
            "Implemented RBAC and JWT authentication for secure, role-based access and API authorization.",
            "Optimized SQL queries and added database caching, reducing query latency by approximately 200ms.",
            "Added Celery-based asynchronous email notifications and REST API versioning for responsive background processing and backward compatibility.",
            "Integrated the Google Maps API for geolocation-based selfie verification, with image compression and optimized image storage and uploads.",
        ],
        "tech": ["Python", "Django", "DRF", "PostgreSQL", "Redis", "Celery", "JWT"],
    },
    {
        "company": "Rigel Networks",
        "role": "Trainee Software Engineer",
        "period": "Jan 2025 – Aug 2025",
        "current": False,
        "summary": "Python quant developer and Django developer (intern until Apr 2025).",
        "points": [
            "Developed REST APIs for backend workflows and data processing in quantitative trading software.",
            "Implemented WebSockets to fetch third-party trading API data and keep live market information in sync.",
            "Optimized database queries and data pipelines; contributed to quantitative strategy development and backtesting with Pandas and NumPy.",
            "Designed backend data-integration workflows for reliable real-time synchronization across third-party trading APIs and internal services.",
            "Integrated machine learning models into Django applications and handled CSV data processing.",
        ],
        "tech": ["Python", "Django", "WebSockets", "Pandas", "NumPy", "REST APIs"],
    },
    {
        "company": "STYPIX Technology",
        "role": "Machine Learning Intern",
        "period": "Jun 2024 – Jul 2024",
        "current": False,
        "summary": "Machine learning internship.",
        "points": [
            "Worked on a house price prediction / property valuation project as part of a Machine Learning internship.",
        ],
        "tech": ["Python", "Scikit-learn", "Pandas"],
    },
]

SKILLS = [
    {
        "name": "Backend & APIs",
        "blurb": "The core of my work.",
        "items": ["Python", "Django", "Django REST Framework", "FastAPI", "RESTful APIs", "WebSockets", "JWT"],
    },
    {
        "name": "Databases & Performance",
        "blurb": "Fast, correct, well-indexed.",
        "items": ["PostgreSQL", "MySQL", "SQLite", "MongoDB", "SQLAlchemy", "SQL", "Django ORM",
                  "Redis", "Caching", "Query Optimization", "Database Indexing"],
    },
    {
        "name": "Architecture & Security",
        "blurb": "Access control and scale.",
        "items": ["RBAC", "Permission Management", "API Authentication & Authorization",
                  "API Optimization", "API Versioning", "Scalable Backend Architecture"],
    },
    {
        "name": "Async, Testing & Tools",
        "blurb": "Background work and workflow.",
        "items": ["Celery", "Pytest", "Git", "Postman"],
    },
    {
        "name": "Front-end",
        "blurb": "Enough to ship full-stack.",
        "items": ["JavaScript", "React (Intermediate)", "HTML", "CSS", "Bootstrap", "AJAX", "JSON"],
    },
    {
        "name": "Data & ML",
        "blurb": "From my ML work and quant tooling.",
        "items": ["Pandas", "NumPy", "Scikit-learn", "Matplotlib"],
    },
]

PROJECTS = [
    {
        "slug": "dairy-audit-platform",
        "name": "Dairy Audit Platform",
        "category": "backend",
        "category_label": "Backend · Production",
        "tagline": "Production audit-management platform that automates audits, reporting, billing and payments.",
        "summary": (
            "A production-grade audit management platform built at Maareva Agri Solutions. "
            "It replaces manual audit coordination with automated assignment, execution, "
            "approval, reporting, billing and payment workflows."
        ),
        "stack": ["Django REST Framework", "PostgreSQL", "Redis", "Celery", "JavaScript", "HTML", "CSS"],
        "filters": ["backend", "fullstack"],
        "features": [
            "Automated audit, reporting, billing and payment workflows.",
            "Role-based access control (RBAC) with REST APIs for audit assignment, execution, approvals and payment management.",
            "Redis caching for frequently accessed data and dashboards.",
            "Celery background processing for notifications, reports, invoice generation and Excel imports.",
            "JWT authentication, REST API versioning and geolocation-based selfie verification.",
        ],
        "metrics": [
            {"value": "200+", "label": "users"},
            {"value": "~200ms", "label": "lower DB latency"},
        ],
        "flow": ["Client", "JWT + RBAC", "REST API", "Redis cache", "PostgreSQL", "Celery workers"],
        "note": "Client data and internal implementation details are intentionally not shown.",
        "live": "https://audit.maareva.co.in/",
        "github": "",
    },
    {
        "slug": "quantmanagement-software",
        "name": "QuantManagement Software",
        "category": "fullstack",
        "category_label": "Full-stack · Real-time",
        "tagline": "Option-trading analytics platform with live strategy performance and P&L tracking.",
        "summary": (
            "A full-stack analytics platform for option-trading strategies, combining an "
            "Angular front end with a Django REST Framework backend and live updates over WebSockets."
        ),
        "stack": ["Angular", "Django REST Framework", "MySQL", "WebSockets", "Bootstrap", "Celery"],
        "filters": ["fullstack", "backend"],
        "features": [
            "Live strategy performance and P&L tracking.",
            "Interactive trading dashboards.",
            "WebSocket-based real-time updates.",
            "Day-wise P&L reporting with Excel exports.",
            "Asynchronous email notifications using Celery.",
        ],
        "metrics": [{"value": "Live", "label": "WebSocket updates"}],
        "flow": ["Angular UI", "WebSocket", "DRF API", "MySQL", "Celery email"],
        "note": "Private project — no public demo or repository.",
        "live": "",
        "github": "",
    },
    {
        "slug": "property-valuation-model",
        "name": "Property Valuation Model",
        "category": "data",
        "category_label": "Data & ML",
        "tagline": "End-to-end house price prediction model, exposed through a REST API.",
        "summary": (
            "An end-to-end property price prediction model: data preprocessing, feature "
            "engineering and exploratory analysis on real-estate data, then deployment of the "
            "trained model into a Python backend."
        ),
        "stack": ["Python", "Pandas", "NumPy", "Matplotlib", "Scikit-learn"],
        "filters": ["data", "backend"],
        "features": [
            "Data cleaning, preprocessing and exploratory data analysis (EDA).",
            "Linear, Ridge and Lasso regression using features such as location, size and amenities.",
            "Feature engineering, outlier handling and hyperparameter tuning.",
            "Model evaluated with regression metrics.",
            "Trained model integrated into a Python backend and exposed via REST APIs for real-time valuation.",
        ],
        "metrics": [{"value": "+11%", "label": "model accuracy"}],
        "flow": ["Raw data", "Preprocessing", "Feature engineering", "Regression models", "REST API"],
        "note": "Source code and demo are not publicly available.",
        "live": "",
        "github": "",
    },
]

PROJECT_FILTERS = [
    ("all", "All"),
    ("backend", "Backend"),
    ("fullstack", "Full-stack"),
    ("data", "Data & ML"),
]

EDUCATION = [
    {
        "degree": "Bachelor of Engineering — Information Technology",
        "school": "Shantilal Shah Engineering College",
        "university": "Gujarat Technological University",
        "period": "2021 – 2025",
        "score_label": "CGPA",
        "score": "7.91",
    },
    {
        "degree": "Higher Secondary (12th) — Science",
        "school": "",
        "university": "",
        "period": "",
        "score_label": "Score",
        "score": "79.23%",
    },
]

ACHIEVEMENTS = [
    {
        "title": "150+ DSA problems",
        "detail": "Solved on LeetCode.",
        "url": PROFILE["leetcode"],
        "cta": "View LeetCode profile",
        "icon": "code",
    },
    {
        "title": "4-Star SQL badge",
        "detail": "Earned on HackerRank.",
        "url": PROFILE["hackerrank"],
        "cta": "View HackerRank profile",
        "icon": "star",
    },
    {
        "title": "+11% model accuracy",
        "detail": "Property valuation model, via feature engineering, outlier handling and tuning.",
        "url": "",
        "cta": "",
        "icon": "chart",
    },
    {
        "title": "~200ms faster queries",
        "detail": "Database latency reduction at Maareva through SQL optimization and caching.",
        "url": "",
        "cta": "",
        "icon": "bolt",
    },
]

NAV = [
    ("home", "Home"),
    ("about", "About"),
    ("experience", "Experience"),
    ("skills", "Skills"),
    ("projects", "Projects"),
    ("education", "Education"),
    ("contact", "Contact"),
]
