import os
import streamlit as st
from dotenv import load_dotenv
import pdfplumber
from pdf2image import convert_from_path
from PIL import Image
import pytesseract
import google.generativeai as genai

# ──────────────────────────────────────────────────────────────
# 🔐 Load API key and configure Gemini
# ──────────────────────────────────────────────────────────────
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# ──────────────────────────────────────────────────────────────
# 📄 Function: Extract text from PDF (with fallback to OCR)
# ──────────────────────────────────────────────────────────────
def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text
        if text.strip():
            return text.strip()
    except Exception as e:
        print(f"[ERROR] Direct text extraction failed: {e}")

    print("Falling back to OCR for image-based PDF.")
    try:
        images = convert_from_path(pdf_path)
        for image in images:
            page_text = pytesseract.image_to_string(image)
            text += page_text + "\n"
    except Exception as e:
        print(f"[ERROR] OCR failed: {e}")

    return text.strip()

# ──────────────────────────────────────────────────────────────
# 🤖 Function: Analyze resume using Gemini
# ──────────────────────────────────────────────────────────────
def analyze_resume(resume_text, job_description=None):
    if not resume_text:
        return {"error": "Resume text is required for analysis."}

    model = genai.GenerativeModel("gemini-1.5-flash")

    base_prompt = f"""
You are an experienced HR professional with technical expertise in:

- Data Science
- Data Analytics
- DevOps
- Machine Learning
- Prompt Engineering
- Artificial Intelligence
- Full Stack Web Development
- Big Data
- Software Development
- Marketing Analytics
- Human Resource Management

Review the candidate’s resume and provide:

1. Matching job roles
2. Current technical and soft skills
3. Suggestions for improvement
4. Recommended certifications/courses
5. Strengths and weaknesses
6. Overall resume evaluation

Resume:
{resume_text}
"""

    if job_description:
        base_prompt += f"""

Now, compare it with the following job description:

{job_description}

Please assess:
- Job match quality
- Missing skills or gaps
- Relevant strengths
- Match score out of 10 with explanation
"""

    MAX_LENGTH = 5000
    if len(base_prompt) > MAX_LENGTH:
        base_prompt = base_prompt[:MAX_LENGTH] + "\n... [TRUNCATED]"

    response = model.generate_content([{"role": "user", "parts": [base_prompt]}])
    return response.text.strip()

# ──────────────────────────────────────────────────────────────
# 🌐 Streamlit App UI
# ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="AI Resume Analyzer", layout="wide")
st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and optionally compare it with a job description using **Google Gemini AI**.")

# ───── File Upload & Job Description Input ─────
col1, col2 = st.columns(2)
with col1:
    uploaded_file = st.file_uploader("📎 Upload your resume (PDF only)", type=["pdf"])
with col2:
    job_description = st.text_area("📋 Paste Job Description (optional)", placeholder="Paste the job description here...", height=150)

# ───── Handle Upload & Analysis ─────
if uploaded_file:
    st.success("✅ Resume uploaded successfully!")

    with open("uploaded_resume.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())

    resume_text = extract_text_from_pdf("uploaded_resume.pdf")

    if st.button("Analyze Resume"):
        with st.spinner("🔍 Analyzing your resume..."):
            try:
                result = analyze_resume(resume_text, job_description)
                st.success("✅ Analysis Complete")
                st.markdown("### 💡 Resume Evaluation")
                st.markdown(result)
            except Exception as e:
                st.error(f"❌ Analysis failed: {e}")
else:
    st.info("📎 Please upload a PDF resume to begin.")

# ───── Footer ─────
st.markdown("---")
st.markdown("""
<p style='text-align: center; color: gray;'>
    Powered by <b>Streamlit</b> and <b>Google Gemini AI</b> | Customized by <b>You</b>
</p>
""", unsafe_allow_html=True)
