# 🎥 AI YouTube Scriptwriter (LangChain + Flask + Streamlit)

A full-stack GenAI application that generates structured YouTube scripts. This project demonstrates a **decoupled architecture** using a Flask backend to handle LangChain logic and a Streamlit frontend for the user interface.

## 🚀 Features
* **LangChain Expression Language (LCEL):** Uses the pipe operator `|` for clean chain orchestration.
* **Prompt Engineering:** Dynamic templates for `Topic` and `Audience` inputs.
* **Decoupled Stack:** Flask API handles the LLM logic while Streamlit provides a reactive UI.
* **Streaming-ready:** Prepared for integration with modern LLM providers.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Orchestration:** [LangChain](https://python.langchain.com/)
* **LLM:** OpenAI GPT-4o (can be swapped for Ollama/Llama 3)
* **Backend:** Flask
* **Frontend:** Streamlit
* **Communication:** REST API (Requests)

---

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/ai-scriptwriter.git](https://github.com/your-username/ai-scriptwriter.git)
   cd ai-scriptwriter
   ```
Create a virtual environment:

#
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

Install dependencies:
```bash
pip install flask streamlit langchain-openai requests
Set your API Key:
export OPENAI_API_KEY='your_actual_key_here'
# On Windows: set OPENAI_API_KEY=your_actual_key_here
```

# 🏃 How to Run
This application requires two terminals to be running simultaneously.

Step 1: Start the Flask Backend
In the first terminal, run:

```bash
python app.py
The server will start at http://127.0.0.1:5000.
```

Step 2: Start the Streamlit Frontend
In a second terminal, run:

```
Bash
streamlit run ui.py
Your browser will automatically open to http://localhost:8501.
```

🗺️ Project Structure
Plaintext
.
├── app.py           # Flask Backend & LangChain Logic
├── ui.py            # Streamlit Frontend UI
├── README.md        # Project Documentation
└── requirements.txt # Project Dependencies