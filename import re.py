import re

user_name = None

def get_name(text):
    """Extracts name if user says: my name is ___"""
    pattern = r"my name is (\w+)"
    match = re.search(pattern, text.lower())
    if match:
        return match.group(1).capitalize()
    return None


def chatbot_response(user_input):
    global user_name
    text = user_input.lower()

    
    if text in ["hi", "hello", "hey", "hola"]:
        if user_name:
            return f"Hello {user_name}! How can I help you today?"
        return "Hello! What's your name?"

    
    name = get_name(text)
    if name:
        user_name = name
        return f"Nice to meet you, {user_name}! How can I help you?"

    
    if "how are you" in text:
        return "I'm doing great! Thanks for asking 😊"

    if "your name" in text or "who are you" in text:
        return "I'm a medium-level Python chatbot created to help and chat with you!"

    if "help" in text:
        return "I can chat with you, remember your name, and respond to basic queries!"

    if "what can you do" in text:
        return "I can greet you, learn your name, respond smartly, and chat like a mini assistant!"

    
    if text in ["bye", "exit", "quit"]:
        return "Goodbye! Have a great day 😊"


    return (
        "I'm not sure I understand that.\n"
        "Try asking things like:\n"
        "- hi / hello\n"
        "- my name is ___\n"
        "- how are you\n"
        "- what can you do\n"
        "- help\n"
    )



print("Chatbot: Hello! Start chatting with me (type 'bye' to exit).")

while True:
    user = input("You: ")

    response = chatbot_response(user)
    print("Chatbot:", response)

    if "Goodbye!" in response:
        break
