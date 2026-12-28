from parser import parse_email
from detector import find_triggers, EXPLANATIONS

if __name__ == "__main__":
    email_parts = parse_email("samples/test1.eml")
    text = email_parts["sender"] + " " + email_parts["subject"] + " " + email_parts["body"]
    trigger_matches = find_triggers(text)

    for category, phrases in trigger_matches.items():
        if phrases:
            print(f"{category}: {phrases}")
            print(f"Explanation: {EXPLANATIONS[category]}")