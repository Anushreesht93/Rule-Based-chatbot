def chatbot():
    print("Chatbot: Hello! I am a simple chatbot.")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hi" or user_input == "hello":
            print("Bot: Hello! How can I help you?")

        elif "how are you" in user_input:
            print("Bot: I'm doing great! Thanks for asking.")

        elif "your name" in user_input:
            print("Bot: I am a Rule-Based Chatbot.")

        elif "help" in user_input:
            print("Bot: I can answer simple questions like greetings and basic info.")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I didn't understand that.")

chatbot()