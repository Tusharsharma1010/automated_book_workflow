# 📘 Automated Book Publication Workflow

## 🔍 Overview

This project is a modular system to automate content collection, rewriting, and versioning of online book chapters — primarily from sources like Wikisource.

It fetches chapter content and screenshots from a given URL, rewrites the chapter using AI logic, and stores each version with semantic search and feedback in mind.

---

## 🚀 Features

- ✨ Fetch content and screenshot using Playwright
- ✍️ Rewrites chapters using AI logic (via custom NLP rules)
- 💾 Saves and searches past versions using ChromaDB
- 🔁 Human-in-the-loop revision interface with Streamlit
- 🔍 Semantic version search with RL reward placeholder

---

## 🧰 Tech Stack

| Tool        | Purpose                                  |
|-------------|------------------------------------------|
| Python 3.10 | Core language                            |
| Streamlit   | Web UI                                   |
| Playwright  | Web scraping and screenshots             |
| ChromaDB    | Store + search rewritten content         |
| asyncio     | Async support for Windows compatibility  |

---

## 🖼️ Demo

Here’s a screenshot of the scraped chapter rendered by the app:

![Chapter Screenshot](assets/screenshots/chapter1.png)
---

## ⚙️ How to Run

```bash
# Clone repo
git clone https://github.com/<Tusharsharma1010>/automated_book_workflow.git
cd automated_book_workflow

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

## 🔐 Environment Setup
Create a `.env` file in the root directory:
OPENAI_API_KEY=your open ai key
This key is used for the AI rewriting component. Do **not** commit the `.env` file to GitHub.


# Install dependencies
pip install -r requirements.txt

# Install Playwright drivers
python -m playwright install

# Run Streamlit app
streamlit run app.py

📁 Project Structure
automated_book_workflow/
├── app.py
├── requirements.txt
├── README.md
├── assets/
│   └── screenshots/
├── modules/
│   ├── scraper.py
│   ├── ai_writer.py
│   └── version_store.py

💡 Notes
Works only with public text-based chapters like:

https://en.wikisource.org/wiki/The_Gates_of_Morning/Book_1/Chapter_1

AI reward and reviewer logic can be expanded further

📜 License
This project is submitted solely for evaluation purposes as part of an assignment.
The developer retains full ownership of the code.
Soft-Nerve has no commercial or derivative rights to the submission.

