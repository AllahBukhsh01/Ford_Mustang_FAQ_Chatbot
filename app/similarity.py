# Cosine similarity engine

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SimilarityEngine:
    def __init__(self, corpus):
        self.vectorizer = TfidfVectorizer()
        self.vectors = self.vectorizer.fit_transform(corpus)

    def find_best_match(self, query):
        query_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vec, self.vectors)
        best_index = scores.argmax()
        confidence = scores[0][best_index]
        return best_index, confidence
