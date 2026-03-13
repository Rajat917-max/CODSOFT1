# Simple Rule-Based Chatbot

print("Hello! I am a Simple Chatbot.")
print("Type 'bye' to exit the conversation.\n")

while True:
    user_input = input("You: ").lower()

    # Greeting
    if "hello" in user_input or "hi" in user_input:
        print("Bot: Hello! How can I help you today?")

    # Asking about name
    elif "your name" in user_input:
        print("Bot: My name is SimpleBot. I am a rule-based chatbot.")

    # Asking about internship
    elif "internship" in user_input:
        print("Bot: An internship helps students gain practical experience in a real work environment.")

    # Asking about NLP
    elif "nlp" in user_input:
        print("Bot: NLP stands for Natural Language Processing. It helps computers understand human language.")

    # Asking about help
    elif "help" in user_input:
        print("Bot: I can answer basic questions like greetings, internship, and NLP.")

    # Asking about time
    elif "time" in user_input:
        import datetime
        now = datetime.datetime.now().strftime("%H:%M:%S")
        print("Bot: Current time is", now)

    # Exit condition
    elif "bye" in user_input or "exit" in user_input:
        print("Bot: Goodbye! Have a nice day.")
        break

    # Default response
    else:
        print("Bot: Sorry, I didn't understand that. Please ask something else.")