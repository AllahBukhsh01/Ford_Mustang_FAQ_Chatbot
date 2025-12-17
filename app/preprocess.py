# NLP preprocessing

import nltk
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# -----------------------------
# Required NLTK downloads
# -----------------------------
# Newer NLTK versions require punkt_tab as well
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

# -----------------------------
# Stopwords
# -----------------------------
stop_words = set(stopwords.words("english"))

# -----------------------------
# Text Preprocessing Function
# -----------------------------
def preprocess_text(text: str) -> str:
    """
    Cleans and preprocesses input text using NLP techniques.
    Steps:
    - Lowercasing
    - Removing punctuation
    - Tokenization
    - Stopword removal
    """

    if text is None:
        return ""

    # Convert to string and lowercase
    text = str(text).lower()

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Tokenize
    tokens = word_tokenize(text)

    # Remove stopwords
    tokens = [t for t in tokens if t not in stop_words]

    return " ".join(tokens)
