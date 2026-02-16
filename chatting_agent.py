import google.generativeai as genai

genai.configure(api_key="Your-api-key")

# Use lightweight fast model
model = genai.GenerativeModel("gemini-1.5-flash")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    response = model.generate_content(user_input)
    print("AI:", response.text)