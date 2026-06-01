import re

STOPWORDS = set(["the", "is", "and", "to", "of", "in", "a", "for", "on", "with", "as", "by"])

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    words = text.split()
    return [w for w in words if w not in STOPWORDS]