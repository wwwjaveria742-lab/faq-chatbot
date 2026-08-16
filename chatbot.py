"""
FAQ Chatbot - Core Logic
-------------------------
This module handles:
1. Loading FAQ data
2. Preprocessing text using NLTK (tokenization, stopword removal, lemmatization)
3. Matching user questions to the most similar FAQ using TF-IDF + Cosine Similarity
4. Returning the best matching answer

Author: Code Alpha Internship - Task 2
"""

import json
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------------------------------------------------------------------------
# One-time NLTK resource download (safe to call multiple times)
# ---------------------------------------------------------------------------
def download_nltk_resources():
    resources = [
        "punkt",
        "punkt_tab",
        "stopwords",
        "wordnet",
        "omw-1.4",
    ]
    for resource in resources:
        try:
            nltk.data.find(
                f"tokenizers/{resource}"
                if "punkt" in resource
                else f"corpora/{resource}"
            )
        except LookupError:
            nltk.download(resource, quiet=True)


download_nltk_resources()

lemmatizer = WordNetLemmatizer()
STOP_WORDS = set(stopwords.words("english"))


def preprocess(text: str) -> str:
    """
    Clean and normalize text:
    - lowercase
    - remove punctuation
    - tokenize
    - remove stopwords
    - lemmatize
    Returns a single cleaned string ready for vectorization.
    """
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    tokens = word_tokenize(text)
    cleaned_tokens = [
        lemmatizer.lemmatize(token)
        for token in tokens
        if token not in STOP_WORDS and token.isalpha()
    ]
    return " ".join(cleaned_tokens)


class FAQChatbot:
    """
    A simple retrieval-based chatbot that matches a user's question
    to the closest FAQ using TF-IDF vectorization and cosine similarity.
    """

    def __init__(self, faq_path: str = "faqs.json", similarity_threshold: float = 0.25):
        self.faq_path = faq_path
        self.similarity_threshold = similarity_threshold
        self.faqs = self._load_faqs()
        self.questions = [item["question"] for item in self.faqs]
        self.answers = [item["answer"] for item in self.faqs]

        # Preprocess all FAQ questions once at startup
        self.processed_questions = [preprocess(q) for q in self.questions]

        # Fit TF-IDF vectorizer on the FAQ question corpus
        self.vectorizer = TfidfVectorizer()
        self.question_vectors = self.vectorizer.fit_transform(self.processed_questions)

    def _load_faqs(self):
        with open(self.faq_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def get_response(self, user_input: str):
        """
        Given a raw user question, return the best matching FAQ answer
        along with the matched question and similarity score.
        """
        if not user_input or not user_input.strip():
            return {
                "answer": "Please type a question so I can help you.",
                "matched_question": None,
                "score": 0.0,
            }

        processed_input = preprocess(user_input)

        if not processed_input.strip():
            return {
                "answer": "I couldn't understand that. Could you rephrase your question?",
                "matched_question": None,
                "score": 0.0,
            }

        input_vector = self.vectorizer.transform([processed_input])
        similarities = cosine_similarity(input_vector, self.question_vectors).flatten()

        best_idx = similarities.argmax()
        best_score = float(similarities[best_idx])

        if best_score < self.similarity_threshold:
            return {
                "answer": "Sorry, I don't have an answer for that. Could you try rephrasing, "
                          "or ask something else related to the topic?",
                "matched_question": None,
                "score": best_score,
            }

        return {
            "answer": self.answers[best_idx],
            "matched_question": self.questions[best_idx],
            "score": best_score,
        }


if __name__ == "__main__":
    # Quick manual test when running this file directly
    bot = FAQChatbot()
    print("FAQ Chatbot is ready! Type 'quit' to exit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ("quit", "exit", "bye"):
            print("Bot: Goodbye!")
            break
        result = bot.get_response(user_input)
        print(f"Bot: {result['answer']}")
        if result["matched_question"]:
            print(f"     (matched FAQ: '{result['matched_question']}', "
                  f"score: {result['score']:.2f})\n")
