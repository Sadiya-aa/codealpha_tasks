print(" ChatBot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("ChatBot: Hi!")
    elif user == "how are you":
        print(" ChatBot: I'm fine. Thanks for asking! How about you?")
    elif user == "Good":
        print(" ChatBot: Nice!Glad to hear")
    elif user == "what is your name":
        print("🤖 ChatBot: My name is Python Bot.")
    elif user == "bye":
        print("🤖 ChatBot: Goodbye! Have a nice day.")
        break
    else:
        print("🤖 ChatBot: Sorry, I don't understand that.")