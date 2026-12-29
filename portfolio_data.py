"""
Editable Portfolio Content Configuration.

Replace any values marked with [Sample Placeholder] with your real details.
All sections in templates/index.html render dynamically from this file.
"""

SITE_META = {
    "title": "Yuvraj | Web Developer & Python Developer Portfolio",
    "description": (
        "Personal developer portfolio of Yuvraj, B.Sc. CA & IT student at "
        "Ganpat University, Gujarat, India. Aspiring Web Developer & Python Developer."
    ),
    "keywords": "Yuvraj, Python Developer, Web Developer, Flask, B.Sc. CA & IT, Ganpat University, Portfolio",
    "brand_name": "Yuvraj.dev",
}

PROFILE = {
    "name": "Yuvraj Thakor",
    "full_name": "Yuvraj Thakor",
    "role": "Web Developer / Python Developer",
    "degree": "B.Sc. CA & IT",
    "university": "Ganpat University",
    "experience_label": "3 Months",
    "location": "Gujarat, India",
    "availability": "Web Developer",
    "profile_image": "images/profile.jpg",
    "typing_roles": [
        "Web Developer",
        "Python Developer",
        "Flask Backend Learner",
        "B.Sc. CA & IT Student",
    ],
    "hero_intro": (
        "B.Sc. CA & IT student at Ganpat University, Gujarat, India, passionate about "
        "building responsive web applications and clean Python/Flask backends."
    ),
    "email": "ythakor040@gmail.com",
    "github": "https://github.com/YuvrajThakor1",
    "linkedin": "https://www.linkedin.com/in/yuvraj-thakor-251a11394",
    "resume_download_name": "Yuvraj_Thakor_Resume.pdf",
}

ABOUT = {
    "intro": (
        "Hello! I am Yuvraj, an aspiring Web Developer and Python Developer pursuing "
        "B.Sc. CA & IT at Ganpat University in Gujarat, India. [Sample Placeholder — "
        "Personalize this paragraph with your story and motivation.]"
    ),
    "career_objective": (
        "Seeking an entry-level developer role or internship where I can apply my "
        "foundation in Python, Flask, HTML, CSS, JavaScript, and SQL while learning "
        "from experienced engineering teams."
    ),
    "education_summary": (
        "Currently pursuing B.Sc. CA & IT at Ganpat University, building strong "
        "fundamentals in programming, web technologies, and database management."
    ),
    "technical_interests": [
        "Python & Flask Backend Development",
        "Responsive Frontend Design (HTML5, CSS3, JS)",
        "Relational Databases & SQL Queries",
        "Version Control with Git & GitHub",
    ],
    "professional_goals": (
        "Build real-world full-stack web applications, contribute to collaborative "
        "codebases, and grow into a dependable Python Full Stack Developer."
    ),
}

# Add, remove, or adjust skill percentages and categories freely.
SKILLS = [
    {"name": "HTML", "level": 90, "category": "frontend", "icon": "fa-brands fa-html5"},
    {"name": "CSS", "level": 85, "category": "frontend", "icon": "fa-brands fa-css3-alt"},
    {"name": "JavaScript", "level": 78, "category": "frontend", "icon": "fa-brands fa-js"},
    {"name": "Python", "level": 85, "category": "backend", "icon": "fa-brands fa-python"},
    {"name": "C / C++", "level": 75, "category": "backend", "icon": "fa-solid fa-code"},
    {"name": "Java", "level": 72, "category": "backend", "icon": "fa-brands fa-java"},
    {"name": "SQL", "level": 80, "category": "tools", "icon": "fa-solid fa-database"},
    {"name": "Git and GitHub", "level": 82, "category": "tools", "icon": "fa-brands fa-git-alt"},
]

# [Sample Project Templates] Replace these with your own real projects.
# Simply copy one dictionary to add a new project card.
PROJECTS = [
    {
        "title": "Hotel Booking System — Full-Stack Web App",
        "is_sample": False,
        "image": "images/hotel-booking.svg",
        "description": (
            "Full-stack hotel booking application built with React (Vite) and a PHP Laravel "
            "REST API. Includes JWT authentication (register, login, logout, profile), "
            "hotel and room browsing, booking creation & cancellation, and an admin "
            "dashboard for managing hotels, bookings, users, and stats backed by SQLite."
        ),
        "technologies": ["React", "Laravel", "PHP", "JWT Auth", "SQLite"],
        "github_url": "https://github.com/YuvrajThakor1/hotel-booking",
        "demo_url": "http://127.0.0.1:5173",
    },
    {
        "title": "Veridian — Real Estate Website (WordPress)",
        "is_sample": False,
        "image": "images/veridian-real-estate.svg",
        "description": (
            "Responsive WordPress real-estate website built with Astra theme and "
            "Elementor Pro. Features property listings with detailed descriptions, "
            "image galleries, location details, custom categories, Rank Math SEO, "
            "and WPForms inquiry forms for lead generation."
        ),
        "technologies": ["WordPress", "Elementor Pro", "Astra", "Rank Math SEO", "WPForms"],
        "github_url": "",
        "demo_url": "https://dev-veridian-real-estate.pantheonsite.io/",
    },
    {
        "title": "Sample Project 3 — SQL Query & Inventory Tool",
        "is_sample": True,
        "image": "images/project-3.svg",
        "description": (
            "[Sample Template — Replace with your own project] A lightweight "
            "CRUD dashboard demonstrating Python database connectivity, validation, "
            "and clean tabular reporting."
        ),
        "technologies": ["Python", "SQL", "Flask", "Git"],
        "github_url": "https://github.com/your-username/sample-project-3",
        "demo_url": "https://example.com/sample-demo-3",
    },
]

# Education timeline entries (replace placeholders with your exact semester/marks).
EDUCATION = [
    {
        "period": "[Current Year — Update Dates]",
        "degree": "B.Sc. CA & IT",
        "course": "Computer Applications & Information Technology",
        "institution": "Ganpat University, Gujarat, India",
        "details": "[Sample Placeholder] Current Semester / Year: Update your current semester and CGPA.",
        "achievements": [
            "[Sample Placeholder] Add academic highlights, coding labs, or college participation here."
        ],
    },
    {
        "period": "[Year — Update 12th Completion Year]",
        "degree": "12th Standard (Higher Secondary)",
        "course": "[Sample Placeholder — Stream, e.g., Science / Commerce]",
        "institution": "[Sample Placeholder — Your Higher Secondary School Name]",
        "details": "[Sample Placeholder] Board & Percentage / Grade: Update with your 12th result.",
        "achievements": [],
    },
    {
        "period": "[Year — Update 10th Completion Year]",
        "degree": "10th Standard (Secondary)",
        "course": "SSC / Secondary Education",
        "institution": "[Sample Placeholder — Your High School Name]",
        "details": "[Sample Placeholder] Board & Percentage / Grade: Update with your 10th result.",
        "achievements": [],
    },
]

# [Sample Certificate Templates] Replace with your actual certificates & awards.
CERTIFICATES = [
    {
        "title": "[Sample Certificate 1 — Replace Course Name]",
        "is_sample": True,
        "issuer": "[Sample Issuing Organization]",
        "date": "[Month Year]",
        "image": "images/cert-1.svg",
        "description": "Replace this sample entry with a real course certificate you completed.",
    },
    {
        "title": "[Sample Certificate 2 — Replace Course Name]",
        "is_sample": True,
        "issuer": "[Sample Issuing Organization]",
        "date": "[Month Year]",
        "image": "images/cert-2.svg",
        "description": "Replace this sample entry with a real workshop, hackathon, or training certificate.",
    },
]

# [Sample Placeholder] Replace with real awards/achievements or leave empty.
ACHIEVEMENTS = [
    {
        "title": "[Sample Achievement — Replace with your own]",
        "detail": "Add any academic awards, hackathon participation, or coding competition milestones here.",
    }
]

# Leave EXPERIENCE empty ([]) to show the professional Fresher section automatically.
# When you complete an internship or freelance work, add a dictionary like:
# {
#     "role": "Python Developer Intern",
#     "organization": "Company Name",
#     "duration": "Jan 2027 - Apr 2027",
#     "type": "Internship",
#     "summary": "What you built and learned."
# }
EXPERIENCE = [
    {
        "role": "WordPress Developer",
        "organization": "Kevalon Technology, Ahmedabad",
        "duration": "3 Months",
        "type": "WordPress",
        "summary": (
            "3 months of hands-on experience in WordPress, including website setup "
            "and customization, managing themes and plugins, updating pages and content, "
            "and maintaining responsive layouts."
        ),
    }
]

FRESHER_HIGHLIGHTS = {
    "status": "Fresher",
    "headline": "Ready to Contribute & Grow as a Web / Python Developer",
    "summary": (
        "As a B.Sc. CA & IT fresher at Ganpat University, I bring strong core "
        "programming fundamentals, hands-on academic coding practice, and high "
        "adaptability to modern web development workflows."
    ),
    "pillars": [
        {
            "title": "Backend & Logic",
            "text": "Comfortable building routes, templates, and SQL-backed forms in Python & Flask.",
            "icon": "fa-solid fa-server",
        },
        {
            "title": "Frontend Craft",
            "text": "Focused on clean, responsive HTML5, CSS3, and interactive JavaScript interfaces.",
            "icon": "fa-solid fa-laptop-code",
        },
        {
            "title": "Team Readiness",
            "text": "Familiar with Git & GitHub version control, debugging, and fast learning.",
            "icon": "fa-solid fa-code-branch",
        },
    ],
}
