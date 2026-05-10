from .parser import extract_text
from .skill_extractor import extract_skills
from .similarity import calculate_similarity
from .ats_score import calculate_ats
from .recommendations import generate_recommendations

def analyze_resume(
    resume_path,
    jd_text
):

    resume_text = extract_text(
        resume_path
    )

    skills = extract_skills(
        resume_text
    )

    similarity = calculate_similarity(
        resume_text,
        jd_text
    )

    ats = calculate_ats(
        similarity,
        skills
    )

    recommendations = generate_recommendations(
        ats
    )

    return {
        "skills": skills,
        "similarity": similarity,
        "ats_score": ats,
        "recommendations": recommendations
    }