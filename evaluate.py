from pathlib import Path
from collections import Counter
from parser import parse_email
from detector import find_triggers, determine_score

def evaluate_folder(folder):
    results = Counter()
    for path in Path(folder).iterdir():
        if path.name == "cmds":
            continue
        try:
            email_parts = parse_email(path)
            text = email_parts["sender"] + " " + email_parts["subject"] + " " + email_parts["body"]
            trigger_matches = find_triggers(text)
            score, verdict = determine_score(trigger_matches)
            results[verdict] += 1
        except Exception:
            results["Could not read"] += 1
    return results

if __name__ == "__main__":
     for folder in ["data/easy_ham", "data/hard_ham", "data/phishing_pot/email"]:
        print(folder)
        for verdict, count in evaluate_folder(folder).items():
            print(f"  {verdict}: {count}")