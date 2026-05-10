def calculate_ats(similarity, skills):

    score = similarity + len(skills) * 3

    return min(score, 100)