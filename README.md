# 💬 FAQ Chatbot — Code Alpha Internship (Task 2)

A retrieval-based FAQ chatbot built in Python. It uses **NLTK** for text
preprocessing (tokenization, stopword removal, lemmatization) and
**TF-IDF + Cosine Similarity** (scikit-learn) to match a user's question
to the most relevant FAQ, then returns the corresponding answer. Includes
a simple web chat UI built with **Flask**.

## ✨ Features

- 📚 FAQ dataset stored in a simple, editable `faqs.json` file
- 🧹 NLP preprocessing: lowercasing, punctuation removal, tokenization,
  stopword removal, lemmatization
- 🎯 Question matching using TF-IDF vectorization + cosine similarity
- 💻 Command-line chatbot (`cli.py`) for quick terminal testing
- 🌐 Web-based chat UI (`app.py` + Flask) for an interactive experience
- ⚙️ Easily swap in your own FAQs for any topic/product

## 🗂️ Project Structure

```
faq_chatbot/
├── app.py                 # Flask web app (chat UI backend)
├── cli.py                 # Command-line chatbot
├── chatbot.py              # Core NLP + matching logic
├── faqs.json               # FAQ dataset (question/answer pairs)
├── requirements.txt
├── templates/
│   └── index.html          # Chat UI HTML
├── static/
│   └── style.css           # Chat UI styling
└── README.md
```

## 🚀 Getting Started

### 1. Open the project in VS Code
Unzip the folder and open it in VS Code (`File > Open Folder`).

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run it

**Option A — Command line:**
```bash
python cli.py
```

**Option B — Web chat UI:**
```bash
python app.py
```
Then open your browser at **http://127.0.0.1:5000**

> The first run will auto-download a few small NLTK data packages
> (punkt, stopwords, wordnet) — this only happens once.

## 🧠 How It Works

1. **Preprocessing** — Every FAQ question (and the user's input) is
   lowercased, stripped of punctuation, tokenized, cleared of stopwords,
   and lemmatized using NLTK.
2. **Vectorization** — All processed FAQ questions are converted into
   TF-IDF vectors using `TfidfVectorizer`.
3. **Matching** — The user's processed input is vectorized the same way,
   and **cosine similarity** is computed against every FAQ question.
4. **Response** — The FAQ with the highest similarity score above a
   threshold (default `0.25`) is returned as the answer. If nothing
   scores high enough, the bot asks the user to rephrase.

## ✏️ Customizing for Your Own Topic/Product

Just edit `faqs.json` — add as many question/answer pairs as you like:

```json
[
  {
    "question": "What is your return policy?",
    "answer": "You can return any item within 30 days of purchase."
  }
]
```

No code changes needed — the chatbot rebuilds its vectors from whatever
is in `faqs.json`.

## 📦 Tech Stack

- Python 3
- NLTK (text preprocessing)
- scikit-learn (TF-IDF, cosine similarity)
- Flask (web UI)
- HTML/CSS/JavaScript (frontend)

## 📤 Publishing This Project

### Push to GitHub
```bash
git init
git add .
git commit -m "FAQ Chatbot - Code Alpha Task 2"
git branch -M main
git remote add origin https://github.com/<your-username>/faq-chatbot.git
git push -u origin main
```

### Share on LinkedIn
When posting, consider including:
- A short GIF/screenshot of the chat UI in action
- What you built and the tools used (NLTK, TF-IDF, cosine similarity, Flask)
- A link to the GitHub repo
- Tag `#CodeAlpha #Python #NLP #Chatbot #MachineLearning`

## 📄 License

This project was built for educational purposes as part of the
Code Alpha internship program.
