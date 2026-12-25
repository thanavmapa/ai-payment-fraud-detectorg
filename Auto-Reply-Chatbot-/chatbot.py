"""An auto reply chatbot. Its answers are in replies.json."""
import json
import random
from datetime import datetime
from pathlib import Path

REPLIES_FILE = Path(__file__).parent / "replies.json"
PUNCTUATION = ".,!?;:\"'()।"


def clean(text):
    """Lower case, no punctuation around words, with a space at both ends."""
    words = (word.strip(PUNCTUATION) for word in text.lower().split())
    return " " + " ".join(word for word in words if word) + " "


def find_reply(message, book):
    """Pick the rule with the longest matching words, so "how are you" beats "hey"."""
    text = clean(message)
    best_length, best_replies = 0, book["unknown"]
    for rule in book["rules"]:
        for words in rule["words"]:
            phrase = clean(words)
            if phrase.strip() and phrase in text and len(phrase) > best_length:
                best_length, best_replies = len(phrase), rule["replies"]

    now = datetime.now()
    reply = random.choice(best_replies)
    return reply.replace("{time}", now.strftime("%I:%M %p")).replace("{date}", now.strftime("%d %B %Y"))


def main():
    book = json.loads(REPLIES_FILE.read_text(encoding="utf-8"))
    print("Chatbot is ready. Type quit to stop.")
    while True:
        try:
            message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if message.lower() in ("quit", "exit"):
            break
        if message:
            print("Bot:", find_reply(message, book))


if __name__ == "__main__":
    main()
