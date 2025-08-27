from transformers import pipeline

# Use PyTorch backend only, avoid TensorFlow issues
summarizer = pipeline("summarization", model="t5-base", framework="pt")
 
def generate_summary(text, max_tokens=450):  # reduced for safety
    # Truncate long input to avoid model crash
    words = text.split()
    if len(words) > max_tokens:
        text = " ".join(words[:max_tokens])

    summary = summarizer(text, max_length=120, min_length=40, do_sample=False)
    return summary[0]['summary_text']


if __name__ == "__main__":
    from extractor import extract_text_from_pdf
    text = extract_text_from_pdf("sample_resume.pdf")
    summary = generate_summary(text)
    print("\n🔍 Resume Summary:\n", summary)
