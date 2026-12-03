
import re

TECHNICAL_SKILLS = [
    "Python",
    "Django",
    "FastAPI",
    "Angular",
    "React",
    "Node.js",
    "JavaScript",
    "TypeScript",
    "AWS",
    "MySQL",
    "PostgreSQL",
    "MongoDB",
    "Docker",
    "Kubernetes",
    "Machine Learning",
    "Generative AI",
    "LangChain",
    "LangGraph",
    "MCP"
]


def extract_skills(resume_text):

    found_skills = []

    text = resume_text.lower()

    for skill in TECHNICAL_SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def parse_resume(resume_text):

    skills = extract_skills(resume_text)

    experience = extract_experience(resume_text)

    resume_data = {
        "skills": skills,
        "total_skills": len(skills),
        "experience": experience
    }

    return resume_data

def extract_experience_years(text):

    patterns = [
        r'(\d{1,2})\+?\s*(?:years?|yrs?)\s*(?:of\s+)?(?:professional\s+)?experience',
        r'experience\s*[:\-]?\s*(?:of\s*)?(\d{1,2})\+?\s*(?:years?|yrs?)'
    ]

    text = text.lower()

    for pattern in patterns:
        match = re.search(pattern, text)

        if match:
            return int(match.group(1))

    return 0

def extract_experience(resume_text):

    patterns = [
        r'(\d{1,2}\+?)\s*(?:years?|yrs?)\s*(?:of\s+)?(?:professional\s+)?experience',
        r'experience\s*(?:of\s*)?(\d{1,2}\+?)\s*(?:years?|yrs?)'
    ]

    text = resume_text.lower()

    for pattern in patterns:
        match = re.search(pattern, text)

        if match:
            experience = match.group(1)

            if experience.endswith("+"):
                return experience.replace("+", "") + "+ years"

            return experience + " years"

    return "Not specified"

