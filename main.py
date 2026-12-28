from parser import parse_email
from detector import find_triggers, determine_score, EXPLANATIONS

if __name__ == "__main__":
    email_parts = parse_email("samples/test2.eml")
    text = email_parts["sender"] + " " + email_parts["subject"] + " " + email_parts["body"]
    trigger_matches = find_triggers(text)

    for category, phrases in trigger_matches.items():
        if phrases:
            print(f"{category}: {phrases}")
            print(f"Explanation: {EXPLANATIONS[category]}")
    score, verdict = determine_score(trigger_matches)
    print(f"Result: {verdict} ({score} tricks found)")