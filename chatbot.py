print("hello my name is WENDESDAY and i am a chatbot ",end="")
print("created to assist you with your queries. How can I help you today?")

def wednesday():

    while True:
        user_message = input("Say to wednesday: ").lower()
        if user_message == "hello" or user_message == "hi" or user_message == "hey":
            print("Hello! there, What's on Your Mind today?")
        elif user_message == "how are you?" or user_message == "how are you doing":
            print("I am doing great! Thank you for asking. How about you buddy?")
        elif user_message == "i am fine" or user_message == "i am good" or user_message == "i am doing well":
            print("That's great to hear! How can I assist you today?")
        elif user_message == "bye" or user_message == "goodbye" or user_message == "see you later":
            print("Goodbye! Have a great day ahead!")
            break
        else:
            print("I'm sorry, I didn't understand that.")
wednesday()