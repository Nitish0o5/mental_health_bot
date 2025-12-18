import streamlit as st
import requests

# ----------------- PAGE CONFIG -----------------
st.set_page_config(page_title="🧠 Mental Health Companion", page_icon="💬", layout="wide")

# ----------------- PAGE STYLING -----------------
st.markdown("""
    <style>
    body { background-color: #111827; }
    .main { background-color: #111827; color: white; padding-top: 1rem; }

    /* Page layout */
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 0rem !important;
        max-width: 750px !important;
        margin: auto;
    }

    /* Chat message bubbles */
    .chat-bubble {
        border-radius: 15px;
        padding: 12px 18px;
        margin: 10px 0;
        max-width: 80%;
        line-height: 1.5;
        font-size: 1rem;
        word-wrap: break-word;
    }
    .user {
        background-color: #c7f9cc;
        margin-left: auto;
        color: #000;
    }
    .bot {
        background-color: #1f2937;
        border: 1px solid #374151;
        margin-right: auto;
        color: #f9fafb;
    }

    /* Input box & button */
    .stTextInput>div>div>input {
        background-color: #1f2937;
        color: white;
        border-radius: 10px;
        border: 1px solid #4b5563;
        padding: 10px;
    }
    div.stButton>button {
        background-color: #6366f1;
        color: white;
        border-radius: 10px;
        padding: 8px 16px;
        border: none;
        font-weight: bold;
    }
    div.stButton>button:hover {
        background-color: #4f46e5;
    }

    /* Chat area */
    #chat-container {
        min-height: 400px;
        max-height: 60vh;
        overflow-y: auto;
        display: flex;
        flex-direction: column-reverse;
        padding: 0 10px;
        border-radius: 10px;
    }

    hr { border: 1px solid #374151; margin: 10px 0 20px 0; }
    </style>
""", unsafe_allow_html=True)

# ----------------- PAGE HEADER -----------------
st.markdown("""
    <h1 style='text-align:center; margin-bottom:0;'>💬 Mental Health Companion</h1>
    <p style='text-align:center; color:#9ca3af; margin-top:5px;'>
        Your friendly AI companion powered by <b>Mistral 7B Instruct</b> 🧠
    </p>
    <hr/>
""", unsafe_allow_html=True)

# ----------------- CHAT STATE -----------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        ("Companion", "👋 Hi there! I'm your mental health companion. How are you feeling today?")
    ]

# ----------------- CHAT DISPLAY -----------------
st.markdown("<div id='chat-container'>", unsafe_allow_html=True)
for sender, msg in reversed(st.session_state.messages):
    if sender == "You":
        st.markdown(f"<div class='chat-bubble user'>🧍‍♂️ {msg}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='chat-bubble bot'>{msg}</div>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# ----------------- USER INPUT -----------------
with st.form(key="chat_form", clear_on_submit=True):
    cols = st.columns([4, 1])
    user_input = cols[0].text_input("Type your message...", placeholder="e.g. I'm feeling anxious lately.", label_visibility="collapsed")
    submitted = cols[1].form_submit_button("Send 💬")

if submitted and user_input:
    try:
        with st.spinner("Thinking..."):
            response = requests.post("http://127.0.0.1:8000/chat", json={"message": user_input}, timeout=60)
            bot_reply = response.json().get("reply", "I'm here for you, even if I'm a bit confused ❤️") \
                if response.status_code == 200 else "⚠️ Trouble connecting to the server."
    except Exception:
        bot_reply = "⚠️ Unable to reach the backend. Please ensure it's running."

    st.session_state.messages.append(("You", user_input))
    st.session_state.messages.append(("Companion", bot_reply))
    st.rerun()
