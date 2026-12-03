
from resumes.resume_parser import extract_skills


def parse_job_description(jd_text):

    required_skills = extract_skills(jd_text)

    jd_data = {
        "required_skills": required_skills,
        "total_required_skills": len(required_skills)
    }

    return jd_data
