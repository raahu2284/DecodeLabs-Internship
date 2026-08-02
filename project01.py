"""
Project 1: Rule-Based AI Chatbot (Mood-Based Edition)
DecodeLabs Industrial Training Kit

Note: The mood-detection system (asking the user's mood upfront, and
updating it live if they mention feeling happy/sad during the chat)
"""

import random

exit_command = {"bye", "i'm outta here", "goodbye", "exit", "quit"}

abusive_words = ["fuck you", "nigga", "bullshit", "bastard", "motherfucker", "asshole", "dipshit"]

sad_words = ["sad", "tired", "upset", "bad day"]
happy_words = ["happy", "great", "awesome", "good day"]

how_are_you_replies = [
    "I'm just a bunch of if-else statements, but I'm doing great!",
    "Running smoothly, thanks for asking!",
    "Can't complain — I don't have feelings, but I appreciate you asking!",
]


def get_input():
    raw_input = input("You: ")
    clean_input = raw_input.lower().strip()
    return clean_input


def process(user_input, mood):
    neutral_responses = {
        "hello": "Hi there. How can I help you today?",
        "bye": "Goodbye!",
        "thank you": "You're welcome.",
        "who made you": "I was made by an intern called Talha Gillani.",
        "your name": "My name is Chatbot 1.0.",
        "joke": "I told my computer that I needed a break. It froze.",
        "bro": "Bro? Yeah I'm here, what's up!",
        "weather": "Sorry, I can't check live weather yet.",
        "what can you do": "I can chat with you, tell jokes, and adjust my tone to your mood.",
        "good morning": "Good morning! Hope you have a productive day.",
        "good night": "Good night! Sleep well.",
        "i am fine": "Good to know! Let me know if you need anything.",
        "who are you": "I'm Chatbot 1.0, a rule-based assistant built for a DecodeLabs project.",
        "sorry": "No worries at all.",
        "love you": "Aww, that's sweet of you!",
    }
    low_responses = {
        "hello": "Hey... I hope things get better. What's up?",
        "bye": "Take care of yourself, okay?",
        "thank you": "Anytime. I'm here for you.",
        "who made you": "An intern named Talha Gillani made me.",
        "your name": "I'm Chatbot 1.0. Here to listen if you need it.",
        "joke": "Here's something light: I told my computer I needed a break. It froze.",
        "bro": "Hey bro, I'm right here.",
        "weather": "Not sure about the weather, but I hope it's a bit brighter for you today.",
        "what can you do": "I can just sit here and chat with you for a while, if that helps.",
        "good morning": "Good morning. Take it slow today, one step at a time.",
        "good night": "Good night. Rest well, tomorrow's a new day.",
        "i am fine": "Okay, I'm glad. I'm still here if that changes.",
        "who are you": "I'm Chatbot 1.0 — just here to keep you company for now.",
        "sorry": "You don't need to apologize.",
        "love you": "That means a lot, thank you for saying that.",
    }
    good_responses = {
        "hello": "Heyyy! Love the energy today!",
        "bye": "Bye! Keep that good vibe going!",
        "thank you": "Anytime, happy to help!",
        "who made you": "An awesome intern named Talha Gillani!",
        "your name": "Chatbot 1.0, at your service!",
        "joke": "Since you're in a good mood: I told my computer I needed a break. It froze!",
        "bro": "BRO. Let's gooo!",
        "weather": "No live weather yet, but it's looking sunny in here!",
        "what can you do": "Loads of stuff! Chat, jokes, vibes — let's keep this going!",
        "good morning": "Good morning! Let's make today a great one!",
        "good night": "Good night! End the day on this high note!",
        "i am fine": "Love that for you! Keep it up!",
        "who are you": "Chatbot 1.0 — your upbeat AI buddy for today!",
        "sorry": "No apology needed, all good!",
        "love you": "Love you too, buddy!",
    }

    if mood == "low":
        response = low_responses
    elif mood == "good":
        response = good_responses
    else:
        response = neutral_responses

    reply = response.get(user_input, "I do not understand.")
    return reply


print("=" * 50)
print("        Mood-Based Rule Chatbot 1.0")
print("   A DecodeLabs Internship Project by Talha Gillani")
print("=" * 50)
print()

current_mood = "neutral"

print("Bot: Hello! Type 'exit' or 'quit' to end our chat.")

mood_input = input("Bot: Before we start, how are you feeling today? (happy / sad / okay): ").lower().strip()

if any(word in mood_input for word in sad_words):
    current_mood = "low"
    print("Bot: I'm sorry to hear that. I'll keep things gentle today.")
elif any(word in mood_input for word in happy_words):
    current_mood = "good"
    print("Bot: That's great to hear! Let's chat!")
else:
    print("Bot: Alright, let's get started!")

while True:
    user_input = get_input()

    if any(word in user_input for word in abusive_words):
        print("Bot: Let's keep the conversation respectful, please.")
    elif any(word in user_input for word in happy_words):
        current_mood = "good"
        print("Bot: Glad to hear that! I'll keep things upbeat now.")
    elif any(word in user_input for word in sad_words):
        current_mood = "low"
        print("Bot: I'm sorry to hear that. I'll be a bit gentler now.")
    elif "how are you" in user_input:
        reply = random.choice(how_are_you_replies)
        print(f"Bot: {reply}")
    elif user_input in exit_command:
        print("Bot: Goodbye! Have a great day.")
        break
    elif user_input == "":
        print("Bot: ...I didn't quite catch that. Try typing something!")
    else:
        print(f"Bot: {process(user_input, current_mood)}")