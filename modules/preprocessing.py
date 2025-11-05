import spacy

# Load the English SpaCy model
nlp = spacy.load("en_core_web_sm")

def preprocess_text(text: str):
    """
    Cleans and tokenizes startup idea text using SpaCy NLP.
    
    Steps:
    1. Tokenization
    2. Lowercasing
    3. Stop-word removal
    4. Lemmatization
    5. Removing punctuation, numbers, and extra spaces
    """
    # Process the input text
    doc = nlp(text)
    
    # Keep only meaningful tokens (no stopwords, punctuations, or numbers)
    tokens = [
        token.lemma_.lower()
        for token in doc
        if not token.is_stop and not token.is_punct and not token.like_num
    ]
    
    # Join back into a cleaned text
    clean_text = " ".join(tokens)
    
    # Return both for flexibility
    return {
        "original_text": text,
        "clean_text": clean_text,
        "tokens": tokens
    }
