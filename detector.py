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
    "will expire",
    "expire within:",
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
    "unusual sign",
    "has expired",
]

AUTHORITY_PHRASES = [
    "it support",
    "security team",
    "human resources",
    "compliance department",
    "legal department",
    "executive office",
    "bank manager",
    "help desk",
    "billing department",
    "account team",
]

REWARD_PHRASES = [
    "free gift",
    "exclusive offer",
    "claim your",
    "unclaimed funds",
    "free iphone",
    "cash prize",
]

TRIGGERS = {
    "urgency": URGENCY_PHRASES,
    "fear": FEAR_PHRASES,
    "authority": AUTHORITY_PHRASES,
    "reward": REWARD_PHRASES,
}

EXPLANATIONS = {
    "urgency": "Creates panic with a short deadline, so people react before they stop to check whether the email is real.",
    "fear": "Makes people think they're about to lose something, like their account or money, so they do whatever the email says to protect it.",
    "authority": "Pretends to be someone people trust or obey, like IT or a bank, so people do what it asks without giving it a second thought.",
    "reward": "Offers something of value to entice people to take action, often with a sense of exclusivity.",
}

def find_triggers(text):
    lower_text = text.lower().replace("’", "'")
    matches = {}
    for category, phrases in TRIGGERS.items():
        matches[category] = []
        for phrase in phrases:
            if phrase in lower_text:
                matches[category].append(phrase)
    return matches

def determine_score(matches):
    score = 0
    for category, phrases in matches.items():
        if phrases:
            score += 1

    if score == 0:
        verdict = "No manipulation tricks found"
    elif score == 1:
        verdict = "Low risk"
    elif score == 2:
        verdict = "Medium risk"
    else:
        verdict = "High risk"

    return score, verdict