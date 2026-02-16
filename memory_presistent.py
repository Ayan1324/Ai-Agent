import google.generativeai as genai
import os

genai.configure(api_key="Your-api-key")
model = genai.GenerativeModel("gemini-1.5-flash")

memory_file = "memory.txt"

# Load previous memory
if os.path.exists(memory_file):
    with open(memory_file, "r") as file:
        conversation_history = file.read().splitlines()
else:
    conversation_history = []

while True:
    user_input = input("YOU: ")

    if user_input.lower() in ["exit", "quit"]:
        print("AI: Goodbye!")
        break

    conversation_history.append(f"User: {user_input}")
    history_text = "\n".join(conversation_history)

    prompt = f"""
You are a smart assistant. If the user is chatting, reply naturally.
If the user gives you a task like math or word games, solve it directly.
Here is the conversation so far:
{history_text}
"""

    response = model.generate_content(prompt)
    ai_reply = response.text
    print("AI:", ai_reply)

    conversation_history.append(f"AI: {ai_reply}")

    # Save to memory.txt
    with open(memory_file, "a") as file:
        file.write(f"User: {user_input}\n")
        file.write(f"AI: {ai_reply}\n")