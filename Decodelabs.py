print("=== Rule-Based AI Chatbot ===")
print("Type 'exit' to end the chat.\n")

while True:
    
   
    user = input("You: ").lower()

    
    if user == "hello" or user == "hi":
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I'm fine, thanks!")

    elif user == "your name":
        print("Bot: I'm a Rule-Based AI Chatbot.")

    elif user == "help":
        print("Bot: You can say hello, ask my name, or type exit.")

   
    elif user == "exit" or user == "bye":
        print("Bot: Goodbye 👋")
        break

   
    else:
        print("Bot: Sorry, I don't understand.")