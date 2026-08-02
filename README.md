# Mood-Based Rule Chatbot 1.0

**Project 1 — Artificial Intelligence Industrial Training Kit**
DecodeLabs | Batch 2026

---

## Overview

This project is a **rule-based AI chatbot** built as the foundational milestone of the DecodeLabs AI Engineering track. Rather than relying on machine learning or generative models, the chatbot uses deterministic **control flow and dictionary-based logic** to interpret user input and generate predefined responses.

The goal of this project is to demonstrate a solid understanding of:
- Control flow and decision-making logic
- Continuous input/output loops
- Dictionary-based data lookup (as an efficient alternative to long `if-elif` chains)
- Basic conversational design patterns

As an additional feature beyond the core specification, this chatbot also includes a **mood-detection system** that adjusts the tone of its responses based on the user's emotional state.

---

## Features

### Core Features (Base Requirement)
- **Continuous conversation loop** — the chatbot runs indefinitely until an exit command is given.
- **Input sanitization** — all user input is normalized (lowercased and trimmed) before processing.
- **Dictionary-based knowledge base** — responses are looked up via `dict.get()`, providing constant-time lookup instead of a linear `if-elif` ladder.
- **Fallback handling** — any unrecognized input returns a default "I do not understand" response instead of crashing.
- **Exit strategy** — the loop cleanly terminates on any of several exit commands (`bye`, `exit`, `quit`, `goodbye`, `i'm outta here`).
- **Empty input handling** — blank input is caught and prompts the user to try again.

### Additional Features
- **Mood detection and adaptive tone**
  The chatbot asks the user how they're feeling at the start of the conversation, and continues to listen for mood-related keywords throughout the chat. Based on the detected mood (`neutral`, `low`, or `good`), it selects from one of three separate response dictionaries — allowing the same command (e.g. `hello`) to produce a different tone depending on context.

- **Randomized responses**
  The `"how are you"` intent uses `random.choice()` to select from multiple possible replies, adding variation to repeated interactions.

- **Basic abuse/profanity filtering**
  User input is checked against a list of disallowed words. If detected, the bot responds with a moderation message instead of processing the input further, without ending the conversation.

- **Startup banner**
  A short intro header is displayed when the program starts, identifying the chatbot and project.

---

## How It Works

1. The program prints an introductory banner and greets the user.
2. It asks the user how they are feeling and sets an initial mood (`neutral`, `low`, or `good`) based on keyword matching.
3. The chatbot then enters a continuous loop, where for every input it checks, in order:
   - Is the input abusive? → respond with a moderation message.
   - Does it contain a happy/sad keyword? → update the mood and acknowledge it.
   - Is it asking "how are you"? → return a random reply.
   - Is it an exit command? → say goodbye and end the loop.
   - Is it empty? → ask the user to type something.
   - Otherwise → look up the input in the mood-appropriate response dictionary and reply accordingly.

---

## Tech Stack

- **Language:** Python 3
- **Libraries used:** `random` (standard library only — no external dependencies)

---

## Running the Project

1. Ensure Python 3 is installed.
2. Run the script:
   ```bash
   python mood_chatbot_with_intro.py
   ```
3. Follow the on-screen prompts. Type `exit`, `quit`, `bye`, or `goodbye` at any time to end the conversation.

---

## Example Interaction

```
==================================================
        Mood-Based Rule Chatbot 1.0
   A DecodeLabs Internship Project by Talha Gillani
==================================================

Bot: Hello! Type 'exit' or 'quit' to end our chat.
Bot: Before we start, how are you feeling today? (happy / sad / okay): sad
Bot: I'm sorry to hear that. I'll keep things gentle today.
You: hello
Bot: Hey... I hope things get better. What's up?
You: i am happy
Bot: Glad to hear that! I'll keep things upbeat now.
You: hello
Bot: Heyyy! Love the energy today!
You: exit
Bot: Goodbye! Have a great day.
```

---

## Known Limitations

- **Keyword-based, not true sentiment understanding.** Mood detection relies on substring matching (e.g. the word "sad" anywhere in a sentence), so it can be triggered inaccurately by phrases like "I am *not* sad." True sentiment analysis would require NLP/ML techniques, which are outside the scope of this rule-based milestone.
- **Exact-match dictionary lookups.** Recognized intents must match a predefined key exactly (after lowercasing); the bot does not understand paraphrased or partially matching queries outside of the mood/abuse/exit keyword checks.
- **No persistent memory.** The chatbot does not retain conversation history between sessions.

---

## Author

**Talha Gillani**
Intern, DecodeLabs — Batch 2026
Artificial Intelligence Industrial Training Kit, Project 1

---

## License

This project was developed for educational purposes as part of the DecodeLabs internship program.
