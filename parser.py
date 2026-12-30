import email
from email import policy
from bs4 import BeautifulSoup

def parse_email(path):
    with open(path, "rb") as f:
        msg = email.message_from_binary_file(f, policy=policy.default)

    sender = msg["From"] or ""
    subject = msg["Subject"] or ""
    reply_to = msg["Reply-To"] or ""

    body_part = msg.get_body(preferencelist=("plain", "html"))
    body = body_part.get_content() if body_part else ""
    if body_part and body_part.get_content_type() == "text/html":
        body = BeautifulSoup(body, "html.parser").get_text(" ")
    body = " ".join(body.split())

    html_part = msg.get_body(preferencelist=("html",))
    html = html_part.get_content() if html_part else ""

    return {"sender": sender, "subject": subject, "reply_to": reply_to, "body": body, "html": html}

if __name__ == "__main__":
    print(parse_email("samples/test1.eml"))