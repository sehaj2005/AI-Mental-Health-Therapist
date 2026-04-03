import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000/chat"

st.set_page_config(page_title="AI Mental Health Therapist", layout="wide")
st.title("AI Mental Health Therapist")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.chat_input("What's on your mind today?")
if user_input:

    st.session_state.chat_history.append({"role": "user", "content": user_input})

    try:
        response = requests.post(BACKEND_URL, json={"message": user_input}, timeout=120)

        if response.headers.get("content-type", "").startswith("application/json"):
            data = response.json()
            reply = data.get("response") or "Sorry, no response from server."
            tool = data.get("tool_called") or "None"
        else:
            reply = response.text or "Sorry, no response from server."
            tool = "Unknown"

    except requests.exceptions.RequestException as e:
        
        reply = f"Error connecting to backend: {e}"
        tool = "None"

    
    st.session_state.chat_history.append({
        "role": "assistant",
        "content": f"{reply} WITH TOOL: [{tool}]"
    })


for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
