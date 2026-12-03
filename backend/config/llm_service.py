
import ollama
from django.conf import settings


def generate_ai_response(system_prompt, user_prompt):

    try:
        response = ollama.chat(
            model=settings.OLLAMA_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        )

        return response.message.content

    except Exception as error:
        print("GenAI Error:", error)
        raise


def generate_match_explanation(match_result):

    system_prompt = """
    You are an expert technical career advisor.

    Explain resume and job description matching results.

    Rules:
    1. Use only the information provided.
    2. Do not invent candidate skills or experience.
    3. Do not change the match percentage.
    4. Explain matching and missing skills.
    5. Provide a concise professional assessment.
    """

    user_prompt = f"""
    Analyze the following job matching result:

    Job Title: {match_result['job_title']}
    Company: {match_result['company_name']}

    Skill Match: {match_result['match_percentage']}%

    Candidate Experience:
    {match_result['candidate_experience']} years

    Required Experience:
    {match_result['required_experience']} years

    Experience Requirement Satisfied:
    {match_result['experience_match']}

    Matching Skills:
    {match_result['matching_skills']}

    Missing Skills:
    {match_result['missing_skills']}

    Explain this result in simple professional language.
    """

    return generate_ai_response(
        system_prompt,
        user_prompt
    )