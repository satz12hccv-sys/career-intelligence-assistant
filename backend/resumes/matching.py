import re
from resumes.resume_parser import extract_experience_years, extract_skills

def calculate_job_match(resume_text, jd_text):

    resume_skills = extract_skills(resume_text)
    required_skills = extract_skills(jd_text)

    resume_set = set(resume_skills)
    required_set = set(required_skills)

    matching_skills = list(resume_set.intersection(required_set))
    missing_skills = list(required_set.difference(resume_set))

    total_required = len(required_set)

    match_percentage = (
        round(len(matching_skills) / total_required * 100, 2)
        if total_required else 0
    )

    # Experience comparison
    candidate_experience = extract_experience_years(resume_text)
    required_experience = extract_experience_years(jd_text)

    experience_match = (
        candidate_experience >= required_experience
        if required_experience > 0 else None
    )

    return {
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "total_required_skills": total_required,
        "total_matching_skills": len(matching_skills),
        "match_percentage": match_percentage,
        "candidate_experience": candidate_experience,
        "required_experience": required_experience,
        "experience_match": experience_match
    }


    # Extract skills from both documents
    resume_skills = extract_skills(resume_text)
    required_skills = extract_skills(jd_text)

    # Convert to sets for comparison
    resume_set = set(resume_skills)
    required_set = set(required_skills)

    # Find matching skills
    matching_skills = list(
        resume_set.intersection(required_set)
    )

    # Find missing skills
    missing_skills = list(
        required_set.difference(resume_set)
    )

    # Calculate match percentage
    total_required = len(required_set)

    if total_required > 0:
        match_percentage = round(
            (len(matching_skills) / total_required) * 100,
            2
        )
    else:
        match_percentage = 0

    return {
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "total_required_skills": total_required,
        "total_matching_skills": len(matching_skills),
        "match_percentage": match_percentage
    }


def calculate_match_score(resume_text, required_skills):
    """
    Compare required skills with the text extracted from a resume.

    Returns a dictionary containing the score, matched skills,
    and missing skills.
    """
    resume_text = (resume_text or "").lower()

    matched_skills = []
    missing_skills = []

    for skill in required_skills:
        skill = str(skill).strip()
        if not skill:
            continue

        # Match the skill as a whole phrase, not just part of another word.
        pattern = rf"(?<!\w){re.escape(skill.lower())}(?!\w)"

        if re.search(pattern, resume_text):
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    total_skills = len(matched_skills) + len(missing_skills)
    score = round((len(matched_skills) / total_skills) * 100) if total_skills else 0

    return {
        "match_percentage": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
    }
