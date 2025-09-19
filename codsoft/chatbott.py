import re
import datetime

def clean(text: str) -> str:
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text.strip()

def find_intent(text: str) -> str:
    intents = {
        "greet": {"hello", "hi", "hey", "good morning", "good afternoon", "good evening"},
        "bye": {"bye", "exit", "quit", "goodbye", "see you"},
        "name": {"your name", "who are you", "what is your name"},
        "status": {"how are you", "hows it going", "how do you do"},
        "help": {"help", "support", "assist", "need help"},
        "weather": {"weather", "temperature", "forecast"},
        "time": {"time", "current time", "what time"},
        "date": {"date", "today's date", "what date"},
        "code": {"programming", "code", "python", "java", "language"},
        "math": {"calculate", "math", "plus", "minus", "times", "divide"},
    }

    for key, words in intents.items():
        if any(word in text for word in words):
            return key
    return "unknown"

def solve_math(text: str) -> str:
    try:
        text = text.lower()
        ops = {
            'plus': '+',
            'minus': '-',
            'times': '*',
            'multiply': '*',
            'multiplied': '*',
            'x': '*',
            'divided': '/',
            'divide': '/'
        }

        for word, symbol in ops.items():
            text = text.replace(word, symbol)

        valid = "0123456789+-*/. "
        expr = ''.join(c for c in text if c in valid)

        if not expr.strip():
            return "Please give me a simple math problem like '5 plus 2'."

        result = eval(expr)
        return f"The result is {result}."
    except:
        return "Sorry, I couldn't solve that. Try something like '12 plus 5'."

def reply(intent: str, message: str = "") -> str:
    if intent == "math":
        return solve_math(message)

    now = datetime.datetime.now()
    replies = {
        "greet": "Hello! How can I help you?",
        "bye": "Goodbye! Have a great day!",
        "name": "I'm GradBot, your smart and friendly assistant.",
        "status": "I'm doing great, thanks for asking! How about you?",
        "help": "I'm here to help! Just ask me anything.",
        "weather": "I can't check the weather yet, but I hope it's sunny!",
        "time": f"The time is {now.strftime('%H:%M:%S')}.",
        "date": f"Today is {now.strftime('%Y-%m-%d')}.",
        "code": "I know languages like Python, Java, and C++. What would you like to know?",
        "unknown": "I didn't quite get that. Can you say it differently?",
    }

    return replies.get(intent, replies["unknown"])

def chat():
    print("=" * 60)
    print("Welcome to CharBot - Chat Assistant")
    print("Type 'bye', 'exit', or 'quit' to end the chat.")
    print("=" * 60)

    while True:
        msg = input("You: ")
        cleaned = clean(msg)
        intent = find_intent(cleaned)
        answer = reply(intent, msg)
        print(f"ChatBot: {answer}")
        if intent == "bye":
            break

if __name__ == "__main__":
    chat()
