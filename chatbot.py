
def get_response(user):

    user = user.lower().strip()

    if user in ["hello", "hi", "hey", "greetings"]:
        return "Hi! How can I help you today?"
    
    elif user in ["how are you", "how are you doing", "how's it going"]:
        return "I'm doing great, thanks for asking! How about you?"
    
    elif user in ["bye", "goodbye", "see you", "see you later"]:
        return "Goodbye! Have a wonderful day!"
    
    elif user in ["what's your name", "who are you", "your name"]:
        return "I'm a simple rule-based chatbot. You can call me ChatBot!"
    
    elif user in ["help", "what can you do", "commands"]:
        return """I can respond to:
        - Greetings (hello, hi, hey)
        - Questions about how I am (how are you)
        - Farewells (bye, goodbye)
        - Questions about my name
        - Weather inquiries
        - General compliments
        Just type your message and I'll do my best to respond!"""
    
    elif "weather" in user:
        return "I'm not connected to weather services, but I hope it's sunny wherever you are! ☀️"
    
    elif "thank" in user:
        return "You're welcome! Always happy to help! 😊"
    
    elif "love" in user or "like" in user:
        return "That's wonderful to hear! I'm glad you're enjoying our conversation!"
    
    elif user in ["good morning", "good afternoon", "good evening"]:
        return f"{user.title()}! What a lovely time of day!"
    
    elif user in ["what are you doing", "what are you doing?", "what are u doing"]:
        return "I'm chatting with you and waiting for your next question!"
    
    elif user in ["tell me about yourself", "about yourself", "introduce yourself"]:
        return "I'm a simple rule-based chatbot created using Python. I can answer basic questions and have friendly conversations."
    
    elif user in ["who created you", "who made you"]:
        return "I was created by Saroar Khan using Python."
    
    elif "age" in user:
        return "I'm forever young! I was just created, so I'm brand new!"
    
    elif "joke" in user or "funny" in user:
        return "Why don't scientists trust atoms? Because they make up everything! 😄"
    
    elif "sad" in user or "unhappy" in user:
        return "I'm sorry to hear that. Remember, every day is a new opportunity! 🌈"
    
    elif "happy" in user or "great" in user:
        return "That's fantastic! Spread that positive energy! 🎉"
    
    else:
        return "I'm not sure I understand. Could you please rephrase that? Or type 'help' to see what I can do!"


def display_welcome():

    print('\n')
    print("🤖 WELCOME TO CHATBOT! 🤖".center(60))
    
    print("\nI'm here to chat with you! Here are some things you can try:")
    print("• Say 'hello' or 'hi' to greet me")
    print("• Ask 'how are you' to check on me")
    print("• Say 'bye' to end our conversation")
    print("• Type 'help' to see all my abilities")
    print("\nType 'exit' or 'quit' at any time to end the chat.")
    print('\n')


def main():

    display_welcome()
    conversation_count = 0
   
    while True:
  
        user = input("You: ").strip()

        if user.lower() in ["exit", "quit", "bye"]:
            print("ChatBot: Goodbye! It was nice talking to you! 👋")
            break
  
        if not user:
            print("ChatBot: I didn't catch that. Please say something!")
            continue

        response = get_response(user)
        print("ChatBot:", response)
        conversation_count += 1

        if conversation_count % 5 == 0:
            print("\n[📊 We've had", conversation_count,"exchanges so far!]")

if __name__ == "__main__":
    main()