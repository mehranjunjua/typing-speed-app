def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you?"
    elif "how are you" in user_input:
        return "I'm fine, thank you! How about you?"
    elif "your name" in user_input:
        return "I'm a simple Python ChatBot."
    elif "bye" in user_input:
        return "Goodbye! Have a nice day!"
    else:
        return "Sorry, I didn't understand that."

# Main chat loop
print("ChatBot: Hello! Type 'bye' to exit.")

while True:
    user_text = input("You: ")
    if user_text.lower() == "bye":
        print("ChatBot: Goodbye! 👋")
        break

    print("ChatBot:", chatbot_response(user_text))
 