import email
from email import policy

def parse_email(path):
    with open(path, "rb") as f:
        msg = email.message_from_binary_file(f, policy=policy.default)
    sender = msg['From']
    subject = msg['Subject']
    reply_to = msg["Reply-To"] or ""
    body_part = msg.get_body(preferencelist=("plain", "html"))
    body = body_part.get_content() if body_part else ""
    html_part = msg.get_body(preferencelist=("html",))
    html = html_part.get_content() if html_part else ""
    dict_of_email_parts = {"sender": sender, "subject": subject, "reply_to": reply_to, "body": body, "html": html}
    return dict_of_email_parts

if __name__ == "__main__":
    print(parse_email("samples/test1.eml"))
