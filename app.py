# backend/app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from parser import extract_text_from_pdf
from matcher import extract_skills, calculate_match_score, get_suggestions

app = Flask(__name__)
CORS(app)  # allows React frontend to talk to this server

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)  # create uploads folder if missing
@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "Server is running! Use POST /analyze to test."})
@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Receives a PDF + job description.
    Returns match score, skills found, and suggestions.
    """
    # Get the uploaded file and job description text
    pdf_file = request.files.get("resume")
    job_desc = request.form.get("job_description", "")

    if not pdf_file:
        return jsonify({"error": "No resume uploaded"}), 400

    # Save the PDF temporarily
    pdf_path = os.path.join(UPLOAD_FOLDER, pdf_file.filename)
    pdf_file.save(pdf_path)

    # Process it
    resume_text   = extract_text_from_pdf(pdf_path)
    resume_skills = extract_skills(resume_text)
    job_skills    = extract_skills(job_desc)
    score         = calculate_match_score(resume_text, job_desc)
    missing       = get_suggestions(resume_skills, job_skills)

    return jsonify({
        "score": score,
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "missing_skills": missing
    })

if __name__ == "__main__":
    app.run(debug=True)