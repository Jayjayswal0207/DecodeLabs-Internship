print("🤖 AI Chatbot Started!")
print("Type 'bye' to exit.\n")

responses = {
    "hello": "Hi there!",
    "hi": "Hello!",
    "how are you": "I am fine. Thank you!",
    "what is your name": "I am an AI Chatbot.",
    "good morning": "Good Morning!",
    "good night": "Good Night!",
    "bye": "Goodbye! Have a nice day."
}

while True:

    user = input("You: ").strip().lower()

    if user == "bye":
        print("Bot:", responses["bye"])
        break

    elif user in responses:
        print("Bot:", responses[user])

    else:
        print("Bot: Sorry, I don't understand.")