import google.generativeai as genai
import os #for file

genai.configure(api_key="Your-api-key")

model=genai.GenerativeModel("gemini-1.5-flash")


conversation_history=[] #for storing input

while True:
    user_input=input("YOU: ")

    if user_input.lower() in ["exit","quit"]:
        print("AI:Goodbye!")
        break
    conversation_history.append(f"User: {user_input}")
    history="\n".join(conversation_history)

    prompt=f""" You are smart assistant. if the user is chatting, reply naturally.
    If the user gives you a task like math or word games,solve it directly.
    User: {user_input}

    Here is the conversation so far: {history}

"""

    response=model.generate_content(prompt)
    ai_reply=response.text
    print("AI:",ai_reply)

    conversation_history.append(f"AI: {ai_reply}")