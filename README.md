# 🧠 Mental Health Companion Chatbot

A local, privacy-friendly **mental health support chatbot** built using **FastAPI**, **Streamlit**, and **Ollama (Mistral model)**.  
The chatbot provides **empathetic emotional support** (not medical advice) and runs fully **offline** using a local LLM.

---

## 🚀 Features

- 🤖 Local LLM using **Mistral (Ollama)**
- 💬 Empathetic mental health conversations
- 🔐 Fully offline & privacy-focused
- ⚡ FastAPI backend
- 🎨 Streamlit frontend UI
- 🧼 Light text preprocessing (safe & minimal)
- 🌐 REST API integration

---

## 🏗️ Project Structure

```text
mental-health-bot/
│
├── backend/
│   └── app.py            # FastAPI backend
│
├── frontend.py           # Streamlit frontend
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
└── .venv/                # Virtual environment (optional)
🛠️ Tech Stack

Python 3.10+

FastAPI – backend API

Streamlit – frontend UI

Ollama – local LLM runtime

Mistral:instruct – language model

Requests – API communication

⚙️ Setup Instructions
1️⃣ Create Virtual Environment (Optional but Recommended)
python -m venv .venv
source .venv/bin/activate      # Linux/Mac
.venv\Scripts\activate         # Windows

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Install & Run Ollama

Download Ollama from:
👉 https://ollama.com

Start Ollama:

ollama serve


Pull the Mistral model:

ollama pull mistral:instruct


Verify:

ollama list

4️⃣ Run Backend (FastAPI)
uvicorn backend.app:app --reload


Backend runs at:

http://localhost:8000

5️⃣ Run Frontend (Streamlit)
streamlit run frontend.py


Frontend runs at:

http://localhost:8501

🧠 How It Works

User enters a message in Streamlit UI

Message is sent to FastAPI backend

Backend lightly preprocesses text

Prompt is sent to Mistral model via Ollama

Empathetic response is returned to the frontend

⚠️ Disclaimer

This chatbot does NOT provide medical advice.
It is intended for emotional support only.
For serious mental health concerns, consult a licensed professional.

📌 Future Improvements

Conversation memory

Emotion detection

Crisis detection & redirection

User authentication

Logging & analytics

Mobile app version