import fitz  # PyMuPDF
import re

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def extract_email(text):
    match = re.search(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    return match.group() if match else "Not found"

def extract_phone(text):
    match = re.search(r"\b\d{10}\b", text)
    return match.group() if match else "Not found"

def extract_skills(text):
    # Define a sample list of skills to match
    skill_keywords = ['python', 'sql', 'machine learning', 'tensorflow', 'nlp', 'pandas', 'opencv', 'react']
    skills_found = [skill for skill in skill_keywords if skill.lower() in text.lower()]
    return list(set(skills_found))

def extract_education(text):
    if 'b.tech' in text.lower():
        return 'B.Tech or equivalent'
    elif 'bachelor' in text.lower():
        return 'Bachelor’s Degree'
    elif 'master' in text.lower():
        return 'Master’s Degree'
    else:
        return 'Not found'

if __name__ == "__main__":
    pdf_path = "sample_resume.pdf"
    text = extract_text_from_pdf(pdf_path)

    print("Email:", extract_email(text))
    print("Phone:", extract_phone(text))
    print("Education:", extract_education(text))
    print("Skills:", extract_skills(text))
