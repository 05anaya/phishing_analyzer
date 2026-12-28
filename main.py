import sys
from parser import parse_email
from detector import find_triggers, determine_score, EXPLANATIONS
from signals import check_reply_to, find_mismatched_links


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <email.eml>")
        sys.exit(1)
    email_file = sys.argv[1]

    email_parts = parse_email(email_file)
    text = email_parts["sender"] + " " + email_parts["subject"] + " " + email_parts["body"]
    trigger_matches = find_triggers(text)

    for category, phrases in trigger_matches.items():
        if phrases:
            print(f"{category}: {phrases}")
            print(f"Explanation: {EXPLANATIONS[category]}")
    if check_reply_to(email_parts["sender"], email_parts["reply_to"]):
        print("Warning: replies go to a different domain than the sender")
    for text_shown, url in find_mismatched_links(email_parts["html"]):
        print(f"Warning: link shows {text_shown} but goes to {url}")
    score, verdict = determine_score(trigger_matches)
    print(f"Result: {verdict} ({score} tricks found)")