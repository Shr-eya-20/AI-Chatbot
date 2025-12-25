import streamlit as st
import requests

# =========================
# CONFIG
# =========================
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3"   # or llama3 if your system supports it

SYSTEM_PROMPT = """
You are a helpful AI assistant.
- Answer clearly
- Use bullet points for long answers
- Give step-by-step explanations
- If unsure, say so honestly
"""

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 AI Chatbot (Local)")

# =========================
# SESSION STATE INIT
# =========================
if "chats" not in st.session_state:
    st.session_state.chats = {"Chat 1": []}

if "current_chat" not in st.session_state:
    st.session_state.current_chat = "Chat 1"

# =========================
# SIDEBAR (CHAT CONTROLS)
# =========================
st.sidebar.title("💬 Chats")

# New Chat Button
if st.sidebar.button("➕ New Chat"):
    new_chat_name = f"Chat {len(st.session_state.chats) + 1}"
    st.session_state.chats[new_chat_name] = []
    st.session_state.current_chat = new_chat_name
    st.rerun()

# Chat Selector
selected_chat = st.sidebar.radio(
    "Select Chat",
    list(st.session_state.chats.keys()),
    index=list(st.session_state.chats.keys()).index(st.session_state.current_chat)
)
st.session_state.current_chat = selected_chat

# Clear Chat Button
if st.sidebar.button("🗑️ Clear Current Chat"):
    st.session_state.chats[st.session_state.current_chat] = []
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("**Model:** " + MODEL)
st.sidebar.markdown("**Running Locally via Ollama**")

# =========================
# GET CURRENT CHAT
# =========================
messages = st.session_state.chats[st.session_state.current_chat]

# =========================
# DISPLAY CHAT HISTORY
# =========================
for msg in messages:
    st.chat_message(msg["role"]).write(msg["content"])

# =========================
# OLLAMA FUNCTION
# =========================
def ask_ollama(user_input):
    conversation = ""
    for msg in messages:
        conversation += f"{msg['role']}: {msg['content']}\n"

    prompt = (
        SYSTEM_PROMPT
        + "\n"
        + conversation
        + f"user: {user_input}\nassistant:"
    )

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_predict": 400,
            "temperature": 0.3
        }
    }

    try:
        res = requests.post(OLLAMA_URL, json=payload, timeout=300)
        if res.status_code == 200:
            return res.json()["response"]
        else:
            return f"⚠️ AI Error (status {res.status_code})"
    except:
        return "⚠️ Ollama not running or model not loaded."

# =========================
# USER INPUT
# =========================
user_input = st.chat_input("Type your message...")

if user_input:
    messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    with st.spinner("AI is thinking..."):
        reply = ask_ollama(user_input)

    messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
