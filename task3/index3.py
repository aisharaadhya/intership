import nltk
import random
import string
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Download required NLTK data
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('punkt_tab')

# ============================================
# KNOWLEDGE BASE
# ============================================
knowledge_base = {
    "greeting": {
        "patterns": ["hello", "hi", "hey", "good morning", "good evening", "howdy"],
        "responses": [
            "Hello! How can I help you today?",
            "Hi there! What can I do for you?",
            "Hey! Nice to meet you. How can I assist?"
        ]
    },
    "farewell": {
        "patterns": ["bye", "goodbye", "see you", "take care", "exit", "quit"],
        "responses": [
            "Goodbye! Have a great day!",
            "See you later! Take care!",
            "Bye! Feel free to come back anytime!"
        ]
    },
    "name": {
        "patterns": ["what is your name", "who are you", "your name", "what are you called"],
        "responses": [
            "I'm PyBot, your Python-powered assistant!",
            "My name is PyBot! I'm here to help you.",
        ]
    },
    "how_are_you": {
        "patterns": ["how are you", "how do you do", "are you okay", "how are things"],
        "responses": [
            "I'm doing great, thanks for asking!",
            "All systems running smoothly! How about you?",
        ]
    },
    "weather": {
        "patterns": ["weather", "temperature", "rain", "sunny", "forecast", "climate"],
        "responses": [
            "I can't check live weather, but try openweathermap.org for forecasts!",
            "For real-time weather, check weather.com or Google Weather!"
        ]
    },
    "time": {
        "patterns": ["time", "what time", "current time", "date", "today"],
        "responses": [
            "I don't have a clock, but you can check the time on your device!",
        ]
    },
    "python": {
        "patterns": ["python", "programming", "code", "coding", "script", "developer"],
        "responses": [
            "Python is an amazing language! Great choice for AI and data science.",
            "I love Python! It's powerful yet beginner-friendly.",
        ]
    },
    "help": {
        "patterns": ["help", "assist", "support", "what can you do", "capabilities"],
        "responses": [
            "I can chat with you, answer questions about Python, weather tips, and more!",
            "I'm here to help! Try asking me about Python, greetings, or just chat!"
        ]
    },
    "joke": {
        "patterns": ["joke", "funny", "laugh", "humor", "tell me a joke"],
        "responses": [
            "Why do programmers prefer dark mode? Because light attracts bugs! 😄",
            "Why was the Python developer cold? Because they left their Windows open! 🐍",
            "I told a joke about UDP once... I don't know if you got it!"
        ]
    },
    "thanks": {
        "patterns": ["thank you", "thanks", "thank", "appreciate", "grateful"],
        "responses": [
            "You're welcome! 😊",
            "Happy to help anytime!",
            "Anytime! That's what I'm here for!"
        ]
    }
}

default_responses = [
    "I'm not sure I understand. Could you rephrase that?",
    "Interesting! Tell me more.",
    "I'm still learning. Try asking me something else!",
    "Hmm, I don't have an answer for that yet.",
]

# ============================================
# NLP PROCESSING
# ============================================
stop_words = set(stopwords.words('english'))

def preprocess(text):
    text = text.lower().translate(str.maketrans('', '', string.punctuation))
    tokens = word_tokenize(text)
    tokens = [w for w in tokens if w not in stop_words]
    return tokens

def get_response(user_input):
    tokens = preprocess(user_input)
    best_match = None
    best_score = 0

    for intent, data in knowledge_base.items():
        for pattern in data["patterns"]:
            pattern_tokens = preprocess(pattern)
            # Count matching tokens
            matches = len(set(tokens) & set(pattern_tokens))
            if matches > best_score:
                best_score = matches
                best_match = intent

    if best_match and best_score > 0:
        return random.choice(knowledge_base[best_match]["responses"])
    else:
        return random.choice(default_responses)

# ============================================
# CHATBOT INTERFACE
# ============================================
def run_chatbot():
    print("=" * 50)
    print("       Welcome to PyBot - AI Chatbot")
    print("       Powered by Python & NLTK NLP")
    print("=" * 50)
    print("Type 'bye' to exit\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue

        response = get_response(user_input)
        print(f"PyBot: {response}\n")

        if any(word in user_input.lower() for word in ["bye", "goodbye", "exit", "quit"]):
            break

if __name__ == "__main__":
    run_chatbot()