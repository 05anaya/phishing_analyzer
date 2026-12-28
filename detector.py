URGENCY_PHRASES = [
    "urgent",
    "in 24 hours",
    "act now",
    "immediate action required",
    "last chance",
    "expires soon",
    "expires today",
    "limited time offer",
    "final notice",
    "right away",
    "don't delay",
]

FEAR_PHRASES = [
    "will be suspended",
    "will be locked",
    "will be terminated",
    "unauthorized access",
    "unusual activity",
    "legal action",
    "lose access",
    "has been compromised",
]

TRIGGERS = {
    "urgency": URGENCY_PHRASES,
    "fear": FEAR_PHRASES,
}

def find_triggers(text):
    lower_text = text.lower()
    matches = {}
    for category, phrases in TRIGGERS.items():
        matches[category] = []
        for phrase in phrases:
            if phrase in lower_text:
                matches[category].append(phrase)
    return matches