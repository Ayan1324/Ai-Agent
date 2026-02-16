import google.generativeai as genai
import gradio as gr
import os

# Configure Gemini
genai.configure(api_key="Your-api-key")  
model = genai.GenerativeModel("gemini-1.5-flash")

# Load memory from file
memory_file = "memory.txt"
if os.path.exists(memory_file):
    with open(memory_file, "r") as file:
        conversation_history = file.read().splitlines()
else:
    conversation_history = []

# Define how the agent replies
def chat_with_ai(user_input,history=None):
    # Detect intent
    if "joke" in user_input.lower():
        intent = "joke"
    elif any(char.isdigit() for char in user_input):
        intent = "math"
    elif any(word in user_input.lower() for word in ["sad", "feel", "tired", "stress", "alone"]):
        intent = "emotional"
    elif "remember" in user_input.lower():
        intent = "memory_query"
    else:
        intent = "general"

    # Build prompt
    if intent == "joke":
        prompt = "Tell a short, funny joke."
    elif intent == "math":
        prompt = f"Solve this: {user_input}"
    elif intent == "emotional":
        prompt = f"The user is feeling low. Comfort them. Message: {user_input}"
    elif intent == "memory_query":
        memory_text = "\n".join(conversation_history)
        prompt = f"User wants to recall something. Chat history:\n{memory_text}"
    else:
        memory_text = "\n".join(conversation_history)
        prompt = f"{memory_text}\nUser: {user_input}"

    # Generate response
    response = model.generate_content(prompt)
    reply = response.text

    # Save to memory
    conversation_history.append(f"User: {user_input}")
    conversation_history.append(f"AI: {reply}")
    with open(memory_file, "a") as file:
        file.write(f"User: {user_input}\n")
        file.write(f"AI: {reply}\n")

    return reply

# Create the Gradio interface
chatbot = gr.ChatInterface(fn=chat_with_ai, title="Your title")

# Launch the app
chatbot.launch(share=False,
               inbrowser=True)