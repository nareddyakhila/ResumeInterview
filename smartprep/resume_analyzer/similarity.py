from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(resume, jd):

    tfidf = TfidfVectorizer()

    matrix = tfidf.fit_transform([resume, jd])

    similarity = cosine_similarity(matrix)[0][1]

    return round(similarity * 100, 2)