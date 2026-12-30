import re
from pathlib import Path
from collections import Counter
from parser import parse_email
from detector import find_triggers, determine_score

KEYWORDS = ["account", "password", "suspend", "expire", "verify", "confirm",
            "payment", "locked", "delivery", "storage", "security", "prize",
            "reward", "winner"]

def count_phrases(paths, only_missed=False):
    counts = Counter()
    for path in paths:
        try:
            parts = parse_email(path)
        except Exception:
            continue
        text = parts["sender"] + " " + parts["subject"] + " " + parts["body"]
        score, verdict = determine_score(find_triggers(text))
        if only_missed and score >= 2:
            continue
        words = re.findall(r"[\w']+", text.lower())
        counts.update({" ".join(words[i:i + 3]) for i in range(len(words) - 2)})
    return counts

if __name__ == "__main__":
    phishing = sorted(Path("data/phishing_pot/email").iterdir())[::2]
    normal = list(Path("data/easy_ham").iterdir()) + list(Path("data/hard_ham").iterdir())

    missed = count_phrases(phishing, only_missed=True)
    ham = count_phrases(normal)

    top = [(p, c) for p, c in missed.most_common()
           if ham[p] <= 2 and any(k in p for k in KEYWORDS)]
    for phrase, count in top[:80]:
        print(count, phrase)