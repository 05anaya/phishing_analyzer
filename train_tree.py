from pathlib import Path
from features import extract_features, FEATURE_NAMES
from sklearn.tree import DecisionTreeClassifier, export_text

def load_folder(folder):
    rows = []
    for path in sorted(Path(folder).iterdir()):
        if path.name == "cmds":
            continue
        try:
            rows.append(extract_features(path))
        except Exception:
            continue
    return rows

if __name__ == "__main__":
    phishing = load_folder("data/phishing_pot/email")
    safe = load_folder("data/easy_ham") + load_folder("data/hard_ham")

    phishing_train, phishing_test = phishing[::2], phishing[1::2]
    safe_train, safe_test = safe[::2], safe[1::2]

    print("Phishing:", len(phishing_train), "to train,", len(phishing_test), "to test")
    print("Safe:", len(safe_train), "to train,", len(safe_test), "to test")
    rows = phishing_train + safe_train
    answers = [1] * len(phishing_train) + [0] * len(safe_train)

    tree = DecisionTreeClassifier(max_depth=3, class_weight="balanced", random_state=0)
    tree.fit(rows, answers)

    print(export_text(tree, feature_names=FEATURE_NAMES))
    caught = tree.predict(phishing_test).mean()
    false_alarms = tree.predict(safe_test).mean()
    print(f"Phishing caught: {caught:.1%}")
    print(f"False alarms: {false_alarms:.1%}")