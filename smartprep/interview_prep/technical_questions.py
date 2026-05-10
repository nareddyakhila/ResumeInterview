def generate_technical_questions(skills):

    questions = []

    if "Python" in skills:
        questions.append(
            "Explain decorators."
        )

    if "SQL" in skills:
        questions.append(
            "Explain joins."
        )

    return questions