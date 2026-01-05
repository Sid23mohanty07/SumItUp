from transformers import pipeline

summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

def generate_summary(text):
    try:
        result = summarizer(text[:3000], max_length=200, min_length=80, do_sample=False)
        return result[0]["summary_text"]
    except:
        if len(text) > 400:
            return text[:400]
        return text
