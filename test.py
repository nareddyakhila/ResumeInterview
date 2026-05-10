from smartprep.resume_analyzer.pipeline import analyze_resume

jd = """
Python developer with SQL and Flask experience
"""

result = analyze_resume(
    "resumes/sample_resume.pdf",
    jd
)

print(result)