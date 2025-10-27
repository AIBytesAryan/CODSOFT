# CODSOFT AI INTERNSHIP - TASK 1
# Rule-Based Chatbot

import re        # for pattern matching
import random    # for random responses

print("🤖 Hello! I am CodSoft Chatbot.")
print("Type 'bye' anytime to end the chat.\n")



responses = {
    r"(hi|hello|hey|good morning|good evening)": [
        "Hello there! 👋",
        "Hi! How can I help you today?",
        "Hey! Nice to see you 😊"
    ],

    r"(how are you|how do you do)": [
        "I’m just a program, but I’m doing great!",
        "Feeling awesome and ready to chat with you!",
        "I’m doing fine. What about you?"
    ],

    r"(your name|who are you)": [
        "I’m CodSoft Bot — your AI internship assistant ",
        "They call me CodSoft Bot! Always here to help you."
    ],

    r"(help|support)": [
        "Sure! Tell me what you need help with.",
        "I’d love to help — please describe your problem.",
        "Of course! What can I do for you today?"
    ],

    r"(thank you|thanks|thx)": [
        "You’re very welcome 😊",
        "No problem at all!",
        "Anytime! Glad I could help."
    ],

    r"(bye|goodbye|see you)": [
        "Goodbye! Have a wonderful day 🌟",
        "Bye-bye! Come back soon.",
        "See you later 👋"
    ]
}


while True:
    user_input = input("You: ").lower().strip()

    # Exit condition
    if re.search(r"\b(bye|exit|quit)\b", user_input):
        print("Bot: Goodbye! It was nice talking to you 😊")
        break

    matched = False  

    
    for pattern, replies in responses.items():
        if re.search(pattern, user_input):
            print("Bot:", random.choice(replies))
            matched = True
            break

    # --- 4️⃣ If no pattern matched ---
    if not matched:
        print("Bot: Sorry, I didn’t understand that. Could you rephrase?")

