import re
from extractor import extract_text_from_pdf
from sumarizer import generate_summary

def match_score(text, job_keywords):
    text = text.lower()
    matched_keywords = [kw for kw in job_keywords if kw in text]
    score = len(matched_keywords) / len(job_keywords)
    return round(score * 100), matched_keywords

if __name__ == "__main__":
    # Load resume
    resume_text = extract_text_from_pdf("sample_resume.pdf")

    # Define job description keywords
    target_role = "Research Intern - AI & Data Science"
    keywords = [
        "python", "machine learning", "data science", "llm", "generative ai", 
        "tensorflow", "pandas", "nlp", "research", "deep learning"
    ]

    score, matched = match_score(resume_text, keywords)
    print(f"\n🎯 Role: {target_role}")
    print(f"✅ Match Score: {score}%")
    print("🔍 Matched Keywords:", matched)

    # Optional summary
    summary = generate_summary(resume_text)
    print("\n🧠 Resume Summary:\n", summary)
