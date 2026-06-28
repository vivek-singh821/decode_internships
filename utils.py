"""
===========================================
        RuleBot AI - Utility Functions
-------------------------------------------
This file contains helper functions.
===========================================
"""

from colorama import Fore
from datetime import datetime
import time


# ------------------------------------------
# Get Current Time
# ------------------------------------------
def get_current_time():
    """
    Returns current time in HH:MM format.
    """
    return datetime.now().strftime("%H:%M")


# ------------------------------------------
# Bot Reply Function
# ------------------------------------------
def bot_reply(message):
    """
    Displays chatbot response with typing animation.
    """

    current_time = get_current_time()

    print(Fore.CYAN + f"\n[{current_time}] 🤖 RuleBot AI")

    print(Fore.WHITE + "Typing...", end="", flush=True)
    time.sleep(0.6)

    # Clear the "Typing..." text
    print("\r" + " " * 30, end="\r")

    print(Fore.CYAN + "➜ ", end="")

    for letter in message:
        print(letter, end="", flush=True)
        time.sleep(0.015)

    print()


# ------------------------------------------
# Welcome Screen
# ------------------------------------------
def show_header():
    """
    Displays chatbot header.
    """

    now = datetime.now()

    print(Fore.CYAN + "═" * 65)
    print(Fore.CYAN + "               🤖 RuleBot AI v1.0")
    print(Fore.CYAN + "         Internship Project by Vivek Singh")
    print(Fore.CYAN + "═" * 65)

    print(Fore.GREEN + "🟢 Status : Online")
    print(Fore.YELLOW + f"📅 Date   : {now.strftime('%d %B %Y')}")
    print(Fore.YELLOW + f"🕒 Time   : {now.strftime('%I:%M %p')}")

    print(Fore.CYAN + "═" * 65)

    print(Fore.WHITE + "Type 'help' to see available commands.")
    print(Fore.WHITE + "Type 'exit' to quit the chatbot.")

    print(Fore.CYAN + "═" * 65)


# ------------------------------------------
# Startup Animation
# ------------------------------------------
def startup_animation():
    """
    Displays loading animation.
    """

    print("\nLoading RuleBot AI", end="")

    for _ in range(6):
        print(".", end="", flush=True)
        time.sleep(0.3)

    print("\n")


# ------------------------------------------
# Save Chat History
# ------------------------------------------
def save_chat(sender, message):
    """
    Saves every conversation to logs/chat_history.txt
    """

    current_time = get_current_time()

    with open("logs/chat_history.txt", "a", encoding="utf-8") as file:
        file.write(f"[{current_time}] {sender}: {message}\n")