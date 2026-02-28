def clean_text(text):
    import re
    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text.strip().lower()


def tokenize_text(text):
    from nltk.tokenize import word_tokenize
    # Tokenizing the cleaned text
    return word_tokenize(text)


def remove_stopwords(tokens):
    from nltk.corpus import stopwords
    stop_words = set(stopwords.words('english'))
    # Filtering out stopwords
    return [word for word in tokens if word not in stop_words]


def preprocess_text(text):
    cleaned = clean_text(text)
    tokens = tokenize_text(cleaned)
    filtered_tokens = remove_stopwords(tokens)
    return filtered_tokens
