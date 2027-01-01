from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from parser import parse_email

def load_texts(folder):
    texts = []
    for path in sorted(Path(folder).iterdir()):
        if path.name == "cmds":
            continue
        try:
            parts = parse_email(path)
        except Exception:
            continue
        text = parts["subject"] + " " + parts["body"]
        texts.append(text.replace("phishing@pot", ""))
    return texts

if __name__ == "__main__":
    # two piles
    phishing = load_texts("data/phishing_pot/email")
    safe = load_texts("data/easy_ham") + load_texts("data/hard_ham")

    # half to teach, half to quiz
    phishing_train, phishing_test = phishing[::2], phishing[1::2]
    safe_train, safe_test = safe[::2], safe[1::2]

    # turn the words into numbers
    vectorizer = TfidfVectorizer(stop_words="english", token_pattern=r"[a-zA-Z]{3,}", min_df=5, max_features=20000)
    rows = vectorizer.fit_transform(phishing_train + safe_train)
    print(rows.shape)

    # teach it (1 = phishing, 0 = safe)
    answers = [1] * len(phishing_train) + [0] * len(safe_train)
    model = LogisticRegression(class_weight="balanced", max_iter=1000)
    model.fit(rows, answers)

    # quiz it on emails it hasn't seen
    caught = model.predict(vectorizer.transform(phishing_test)).mean()
    false_alarms = model.predict(vectorizer.transform(safe_test)).mean()
    print(f"Phishing caught: {caught:.1%}")
    print(f"False alarms: {false_alarms:.1%}")

    # which words does it think are suspicious?
    words = vectorizer.get_feature_names_out()
    weights = model.coef_[0]
    order = weights.argsort()
    print("Weights look okay:", abs(weights).max() < 1000)
    print("Most SAFE words:", ", ".join(words[order[:30]]))
    print("Most PHISHING words:", ", ".join(words[order[-30:]]))