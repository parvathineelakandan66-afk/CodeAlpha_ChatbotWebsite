# Simple FAQ Chatbot - CodeAlpha Task 4
from difflib import get_close_matches

# 1. The bot's knowledge: question -> answer
faq = {
    "hello": "Hi! How can I help you today?",
    "what are your opening hours": "We are open 9 AM to 6 PM, Monday to Saturday.",
    "where are you located": "We are located in Delhi, India.",
    "how can i contact support": "Email us at support@example.com.",
    "what is your return policy": "You can return items within 7 days.",
    "do you offer delivery": "Yes, we deliver across the country.",
}

# 2. Find the best matching question and return its answer
def get_answer(user_question):
    user_question = user_question.lower().strip()
    matches = get_close_matches(user_question, faq.keys(), n=1, cutoff=0.5)
    if matches:
        return faq[matches[0]]
    return "Sorry, I don't understand. Please ask another question."

# 3. Chat loop
print("Bot: Hello! Ask me a question (type 'bye' to exit).")
while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Bot: Goodbye!")
        break
    print("Bot:", get_answer(user))
