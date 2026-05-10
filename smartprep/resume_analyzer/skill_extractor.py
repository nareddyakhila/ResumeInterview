import json

with open("datasets/skills_dataset.json") as f:
    skills_db = json.load(f)

def extract_skills(text):

    found = []

    for skill in skills_db:

        if skill.lower() in text.lower():
            found.append(skill)

    return found