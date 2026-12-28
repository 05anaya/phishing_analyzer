from parser import parse_email
from detector import find_urgency ,find_fear

if __name__ == "__main__":
    email_parts = parse_email("samples/test1.eml")
    text = email_parts["subject"] + " " + email_parts["body"]
    urgency_matches = find_urgency(text)
    fear_matches = find_fear(text)
    print(f"Urgency matches found: {urgency_matches}")
    print(f"Fear matches found: {fear_matches}")