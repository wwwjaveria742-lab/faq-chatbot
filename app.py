"""
Flask Web App - FAQ Chatbot UI
--------------------------------
Run with: python app.py
Then open: http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, jsonify
from chatbot import FAQChatbot

app = Flask(__name__)
bot = FAQChatbot(faq_path="faqs.json")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_response", methods=["POST"])
def get_response():
    data = request.get_json()
    user_message = data.get("message", "")
    result = bot.get_response(user_message)
    return jsonify({
        "answer": result["answer"],
        "matched_question": result["matched_question"],
        "score": round(result["score"], 2),
    })


if __name__ == "__main__":
    app.run(debug=True)
