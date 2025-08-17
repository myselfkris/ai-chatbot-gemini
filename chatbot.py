import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# Initialize model
model = genai.GenerativeModel("gemini-1.5-flash")

# Conversation memory
conversation_history = []

print("Chatbot with memory started! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        print("Bot: Goodbye!")
        break

    # Add user input to memory
    conversation_history.append(f"You: {user_input}")

    # Combine all memory into one prompt
    prompt = "\n".join(conversation_history) + "\nBot:"

    # Generate response
    response = model.generate_content(prompt)
    bot_reply = response.text.strip()

    # Add bot reply to memory
    conversation_history.append(f"Bot: {bot_reply}")

    print("Bot:", bot_reply)
