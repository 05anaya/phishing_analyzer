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

def find_urgency(text):
    lower_text = text.lower()
    matches = []
    for phrase in URGENCY_PHRASES:
        if phrase in lower_text:
            matches.append(phrase)
    return matches

def find_fear(text):
    lower_text = text.lower()
    matches = []
    for phrase in FEAR_PHRASES:
        if phrase in lower_text:
            matches.append(phrase)
    return matches

if __name__ == "__main__":
    print(find_urgency("URGENT: aCt now or lose access"))
    print(find_urgency("Want to get lunch tomorrow?"))