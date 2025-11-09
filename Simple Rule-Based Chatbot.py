# Simple Chatbot for Customer Interaction

def chatbot_response(user_input):
    user_input = user_input.lower()

    # Define intents and responses (intent-response mapping)
    responses = {
        "hello": "Hello! How can I assist you today?",
        "hi": "Hi there! How can I help you?",
        "how are you": "I'm just a bot, but I'm doing great! How about you?",
        "help": "Sure! You can ask me about our products, services, or working hours.",
        "product": "We offer a variety of products. Could you specify which category you’re interested in?",
        "price": "Our prices are competitive! Can you tell me which product you’d like to know about?",
        "services": "We provide 24/7 customer support, delivery services, and installation assistance.",
        "working hours": "We are open from 9 AM to 9 PM, Monday to Saturday.",
        "thank you": "You're welcome! Is there anything else I can help you with?",
        "bye": "Goodbye! Have a great day!",
    }

    # Match user input to known intents
    for key in responses:
        if key in user_input:
            return responses[key]
    return "I'm sorry, I didn't understand that. Could you please rephrase?"

# ---- Main Chat Loop ----
print("Chatbot: Hello! I'm your assistant. Type 'bye' to exit.\n")

while True:
    user_input = input("You: ")
    if "bye" in user_input.lower():
        print("Chatbot: Goodbye! Have a nice day! ")
        break
    response = chatbot_response(user_input)
    print(" Chatbot:", response)
