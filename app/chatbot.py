# Chatbot logic

import pandas as pd
from app.preprocess import preprocess_text
from app.similarity import SimilarityEngine

class FAQChatbot:
    def __init__(self, data_path):
        self.df = pd.read_csv(data_path)
        self.df["processed"] = self.df["question"].apply(preprocess_text)
        self.engine = SimilarityEngine(self.df["processed"].tolist())

    def get_response(self, user_query):
        processed_query = preprocess_text(user_query)
        idx, confidence = self.engine.find_best_match(processed_query)

        if confidence < 0.25:
            return (
                    "I couldn't find an exact answer. Try asking:\n"
                    "- What engine options does Mustang have?\n"
                    "- Is Mustang available in automatic?\n"
                    "- What is the top speed of Mustang?"
                )

        return self.df.iloc[idx]["answer"]
