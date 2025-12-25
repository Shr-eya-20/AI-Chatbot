# AI Chatbot (Streamlit + Ollama)

## Description
A local AI chatbot using Streamlit and Ollama with:
- Multi-session chat memory
- Chat history and switching
- System prompt for structured answers
- New Chat and Clear Chat functionality

## Features
- Context-aware responses
- Multi-turn conversations
- Sidebar chat controls
- Beginner-friendly and resume-ready

## Tech Stack
- Python 3.13
- Streamlit
- Ollama (local LLM)
- Requests

## How to Run
1. Make sure Ollama is installed and a model is pulled:
   ```bash
   ollama pull mistral
   ollama serve

2. Install dependencies
    pip install -r requirements.txt

3. Run the Streamlit app:
    python -m streamlit run app.py

4. Open localhost:8501 in your browser.


