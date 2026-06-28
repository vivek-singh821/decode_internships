"""
===========================================
        RuleBot AI - Knowledge Base
-------------------------------------------
Stores all chatbot responses.
===========================================
"""

import random
from datetime import datetime

# ------------------------------------------
# Knowledge Base
# ------------------------------------------

knowledge = {

    # Greetings
    "hi": [
        "Hello! 😊",
        "Hi there!",
        "Hey! Nice to meet you."
    ],

    "hello": [
        "Hello! 😊",
        "Hi! Welcome back.",
        "Hey! Hope you're doing well."
    ],

    "hey": [
        "Hey! 👋",
        "Hello there!",
        "Hi!"
    ],

    "good morning": [
        "Good Morning! ☀️ Have a wonderful day!"
    ],

    "good afternoon": [
        "Good Afternoon! 😊 Hope you're having a productive day."
    ],

    "good evening": [
        "Good Evening! 🌇 Hope your day went well."
    ],

    "good night": [
        "Good Night! 🌙 Sleep well and take care."
    ],

    # Conversation
    "how are you": [
        "I'm doing great! Thanks for asking.",
        "I'm always ready to help!",
        "Feeling awesome today!"
    ],

    "what is your name": [
        "I'm RuleBot AI.",
        "My name is RuleBot AI.",
        "You can call me RuleBot."
    ],

    "who are you": [
        "I'm RuleBot AI, a rule-based chatbot built in Python."
    ],

    "tell me about yourself": [
        "I'm RuleBot AI, developed by Vivek Singh for his internship project."
    ],

    "who made you": [
        "I was created by Vivek Singh.",
        "Vivek Singh developed me as his internship project."
    ],

    "how old are you": [
        "I'm still young. I was created recently as an internship project."
    ],

    "where are you from": [
        "I live inside your computer. 😄"
    ],

    "what can you do": [
        "I can answer predefined questions, tell jokes, show the date and time, and chat with you."
    ],

    # Programming
    "what is python": [
        "Python is a simple and powerful programming language used in AI, web development, automation, and more."
    ],

    "what is ai": [
        "AI stands for Artificial Intelligence. It enables computers to perform tasks that normally require human intelligence."
    ],

    "what is machine learning": [
        "Machine Learning is a branch of AI where computers learn from data."
    ],

    "what is cybersecurity": [
        "Cybersecurity is the practice of protecting computers, networks, and data from cyber attacks."
    ],

    "your favorite language": [
        "Python is definitely my favorite programming language. 🐍"
    ],

    "who is your favorite developer": [
        "Every developer who writes clean code is my favorite! 😄"
    ],

    # Appreciation
    "thanks": [
        "You're welcome! 😊",
        "Happy to help!",
        "Anytime!"
    ],

    "thank you": [
        "You're welcome! 😊",
        "Glad I could help."
    ],

    "nice": [
        "Thank you! 😊"
    ],

    "awesome": [
        "Glad you liked it! 😄"
    ],

    # Help Menu
    "help": [
"""══════════════════════════════════════════════
📚 AVAILABLE COMMANDS
══════════════════════════════════════════════

👋 Greetings
• hello
• hi
• hey
• good morning
• good afternoon
• good evening
• good night

💬 Conversation
• how are you
• what is your name
• who are you
• who made you
• thank you
• thanks

🎉 Fun
• tell me a joke
• another
• your favorite language

💻 Technology
• what is python
• what is ai
• what is machine learning
• what is cybersecurity

📅 Utilities
• date
• time
• help

❌ Exit
• exit
• bye
• quit

══════════════════════════════════════════════"""
    ],

    # Internship Question
    "what is rule based chatbot": [
        "A rule-based chatbot responds using predefined rules and conditions instead of learning from data."
    ]
}

# ------------------------------------------
# Jokes
# ------------------------------------------

jokes = [

    "Why do programmers prefer dark mode? Because light attracts bugs! 😄",

    "Why was Python so calm? Because it had excellent exception handling. 😎",

    "Debugging is like being the detective in a crime movie where you're also the murderer. 😂",

    "There are only 10 types of people: those who understand binary and those who don't. 😄",

    "Why did the programmer quit his job? Because he didn't get arrays. 😂",

    "A SQL query walks into a bar, walks up to two tables and asks: 'Can I join you?' 😄"
]

# ------------------------------------------
# Response Function
# ------------------------------------------

def get_response(user_input):

    user_input = user_input.strip().lower()

    if user_input == "date":
        return f"Today's date is {datetime.now().strftime('%d-%m-%Y')}"

    if user_input == "time":
        return f"The current time is {datetime.now().strftime('%I:%M %p')}"

    if user_input == "tell me a joke":
        return random.choice(jokes)

    if user_input in knowledge:
        return random.choice(knowledge[user_input])

    return None