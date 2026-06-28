"""
===========================================
            RuleBot AI
-------------------------------------------
Author : Vivek Singh
Internship Project - Task 1
===========================================
"""

from colorama import init
from knowledge import get_response
from utils import (
    show_header,
    bot_reply,
    save_chat,
    startup_animation,
)

# Initialize Colorama
init(autoreset=True)

# Startup
startup_animation()
show_header()

# -----------------------------
# Session Variables
# -----------------------------
last_topic = None

message_count = 0
bot_reply_count = 0
unknown_questions = 0

# -----------------------------
# Username
# -----------------------------
print("\n" + "=" * 60)
print("🤖 RuleBot AI")
print("=" * 60)

USERNAME = input("\n👤 What's your name? ").strip()

if USERNAME == "":
    USERNAME = "Guest"

USERNAME = USERNAME.title()

print(f"\n🤖 Hello {USERNAME}! Nice to meet you.")
print("🤖 Let's start chatting.")
print("=" * 60)

# -----------------------------
# Chat Loop
# -----------------------------
while True:

    # User Input
    user = input(f"\n👤 {USERNAME} > ").strip().lower()

    message_count += 1
    save_chat("USER", user)

    # -----------------------------
    # Exit
    # -----------------------------
    if user in ["exit", "bye", "quit"]:

        goodbye = (
            f"👋 Goodbye, {USERNAME}!\n\n"
            "It was great chatting with you today.\n"
            "See you again soon! 😊"
        )

        bot_reply(goodbye)
        bot_reply_count += 1
        save_chat("BOT", goodbye)

        print("\n" + "=" * 60)
        print("📊 SESSION SUMMARY")
        print("=" * 60)

        print(f"👤 User              : {USERNAME}")
        print(f"💬 Messages Sent     : {message_count}")
        print(f"🤖 Bot Responses     : {bot_reply_count}")
        print(f"❓ Unknown Questions : {unknown_questions}")

        print("=" * 60)

        break

    # -----------------------------
    # Conversation Memory
    # -----------------------------
    if user == "another":

        if last_topic == "joke":

            response = get_response("tell me a joke")

            bot_reply(response)
            bot_reply_count += 1
            save_chat("BOT", response)

        else:

            response = "Another what? 😅"

            bot_reply(response)
            bot_reply_count += 1
            save_chat("BOT", response)

        continue

    # -----------------------------
    # Normal Responses
    # -----------------------------
    response = get_response(user)

    if response:

        bot_reply(response)
        bot_reply_count += 1
        save_chat("BOT", response)

        if user == "tell me a joke":
            last_topic = "joke"

    else:

        unknown_questions += 1

        response = "Sorry! I don't understand that question."

        bot_reply(response)
        bot_reply_count += 1
        save_chat("BOT", response)