from parser import parse_email
from detector import find_triggers
from signals import check_reply_to, find_mismatched_links

FEATURE_NAMES = ["urgency", "fear", "authority", "reward", "reply_to_mismatch", "lying_links"]

def extract_features(path):
    parts = parse_email(path)
    text = parts["sender"] + " " + parts["subject"] + " " + parts["body"]
    matches = find_triggers(text)

    return [
        len(matches["urgency"]),
        len(matches["fear"]),
        len(matches["authority"]),
        len(matches["reward"]),
        int(check_reply_to(parts["sender"], parts["reply_to"])),
        len(find_mismatched_links(parts["html"])),
    ]

if __name__ == "__main__":
    print(FEATURE_NAMES)
    print(extract_features("samples/test4.eml"))