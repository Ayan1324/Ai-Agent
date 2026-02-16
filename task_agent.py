import google.generativeai as genai

genai.configure(api_key="Your-api-key")

model = genai.GenerativeModel("gemini-1.5-flash")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit","quit"]:
        print("AI:Goodbye!")
        break

    prompt = f"You are a task-solving assistant. Solve this: {user_input}"
    response = model.generate_content(prompt)

    print("AI:" , response.text)