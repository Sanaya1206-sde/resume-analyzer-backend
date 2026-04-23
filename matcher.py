# backend/matcher.py
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nlp = spacy.load("en_core_web_sm")  # load the English NLP model

# A list of common tech skills to look for
SKILL_KEYWORDS = [
    "python", "javascript", "react", "sql", "machine learning",
    "flask", "docker", "git", "pandas", "tensorflow", "excel",
    "communication", "leadership", "java", "node", "css", "html"
]

def extract_skills(text):
    """
    Scans text and returns a list of skills found.
    """
    text_lower = text.lower()
    found = [skill for skill in SKILL_KEYWORDS if skill in text_lower]
    return found

def calculate_match_score(resume_text, job_description):
    """
    Uses TF-IDF + cosine similarity to find how well
    a resume matches a job description. Returns 0-100 score.
    """
    vectorizer = TfidfVectorizer(stop_words="english")
    # Convert both texts into numeric vectors
    vectors = vectorizer.fit_transform([resume_text, job_description])
    # Calculate similarity (0.0 = no match, 1.0 = perfect match)
    score = cosine_similarity(vectors[0], vectors[1])[0][0]
    return round(score * 100, 2)  # convert to percentage

def get_suggestions(resume_skills, job_skills):
    """
    Compares skills and tells the user what's missing.
    """
    missing = list(set(job_skills) - set(resume_skills))
    return missing