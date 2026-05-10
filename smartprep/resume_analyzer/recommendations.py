def generate_recommendations(score):

    recommendations = []

    if score < 70:
        recommendations.append(
            "Improve ATS keywords"
        )

    return recommendations