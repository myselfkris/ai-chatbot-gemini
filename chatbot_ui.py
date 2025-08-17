import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load .env
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Memory setup
if "memory" not in st.session_state:
    st.session_state.memory = []

# Streamlit UI
st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("💬 AI Chatbot with Memory")
st.write("Chat naturally with AI — it remembers what you say.")

# User input
user_input = st.text_input("You:", "")

if user_input:
    # Send to Gemini
    model = genai.GenerativeModel("gemini-1.5-flash")
    chat = model.start_chat(history=st.session_state.memory)
    response = chat.send_message(user_input)

    # Save to memory
    st.session_state.memory.append({"role": "user", "parts": user_input})
    st.session_state.memory.append({"role": "model", "parts": response.text})

    # Display response
    st.write(f"**Bot:** {response.text}")

# Show memory
if st.button("Show Memory"):
    st.write(st.session_state.memory)

# Clear memory
if st.button("Clear Chat"):
    st.session_state.memory.clear()
    st.write("Memory cleared!")
