def chatbot():
    print("Chatbot: Hello! Type 'bye' to exit.")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Chatbot: Hi!")
        elif user == "how are you?":
            print("Chatbot: I'm fine, thanks!")
        elif user == "what are you?":
            print("Chatbot: I'm a chat bot, created by using Python")
        elif user == "what is your purpose?":
            print("Chatbot: My purpose is to act like a proper chatbot, interacting with you, the user")
        elif user == "bye":
            print("Chatbot: Goodbye!")
            break
        else:
            print("Chatbot: I don't understand that.")

chatbot()
