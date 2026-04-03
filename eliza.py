import re
import random

# Rule-based patterns: (Pattern, [Responses])
rules = {
    r'I feel (.*)': [
        "Why do you feel %1?",
        "Does feeling %1 happen often?",
        "I'm here to listen. Tell me more about feeling %1." # Modified
    ],
    r'I am (.*)': [
        "Is it common for you to be %1?",
        "How long have you been %1?",
        "Do you enjoy being %1?" # Modified
    ],
    r'Because (.*)': [
        "Is that the real reason?",
        "What other reasons might there be?",
        "Does %1 justify it in your mind?" # Modified
    ],
    r'My (.*) is (.*)': [
        "Tell me more about your %1.",
        "How does your %1 being %2 make you feel?",
        "Have you spoken to your %1 about this?" # Modified
    ],
    r'I need (.*)': [
        "Why do you need %1?",
        "Would getting %1 really help you?",
        "What would it mean to you if you got %1?" # Modified
    ],
    r'Hello(.*)': ["Hello! How are you feeling today?", "Hi there. What's on your mind?"],
    r'My name is (.*)': ["Hello %1. How can I help you today?"],
    r'quit': ["Goodbye! I hope our talk helped.", "See you later."],
}

def reflect(fragment):
    tokens = fragment.lower().split()
    reflections = {"i": "you", "my": "your", "me": "you", "am": "are", "was": "were"}
    return " ".join([reflections.get(t, t) for t in tokens])

def analyze(user_input):
    for pattern, responses in rules.items():
        match = re.match(pattern, user_input, re.IGNORECASE)
        if match:
            response = random.choice(responses)
            if '%1' in response:
                result = reflect(match.group(1))
                response = response.replace('%1', result)
            return response
    return "Please tell me more."

print("ELIZA: Hello. How are you?")
while True:
    user = input("You: ")
    if user.lower() == 'quit':
        print("ELIZA:", analyze('quit'))
        break
    print("ELIZA:", analyze(user))