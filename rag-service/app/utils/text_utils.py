import re

def clean_text(text):
    # Fix broken characters
    text = re.sub(r'(?<=\w)\s(?=\w)', '', text)

    # Fix punctuation spacing
    text = re.sub(r'\s+([.,])', r'\1', text)

    # Normalize spaces
    text = re.sub(r'\s+', ' ', text)

    return text.strip()