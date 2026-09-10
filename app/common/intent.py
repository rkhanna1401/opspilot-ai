import re

GREETINGS = [
    "hi",
    "hello",
    "hey",
    "good morning",
    "good afternoon",
    "good evening",
]

THANKS = [
    "thanks",
    "thank you",
    "thankyou",
    "thx",
    "appreciate",
    'welcome'
]

ACKNOWLEDGEMENTS = [
    "ok",
    "okay",
    "cool",
    "sure",
    "got it",
    "understood",
    "makes sense",
]

FAREWELLS = [
    "bye",
    "goodbye",
    "see you",
    "take care",
]


def detect_small_talk(text: str) -> str | None:

    cleaned = re.sub(r"[^\w\s]", " ", text.lower())
    cleaned = " ".join(cleaned.split())

    words = cleaned.split()

    # Long messages are probably investigations.
    if len(words) > 8:
        return None

    # Thanks gets highest priority
    if any(x in cleaned for x in THANKS):
        return "thanks"

    if any(x in cleaned for x in FAREWELLS):
        return "farewell"

    if any(x in cleaned for x in GREETINGS):
        return "greeting"

    if any(x in cleaned for x in ACKNOWLEDGEMENTS):
        return "acknowledgement"

    return None