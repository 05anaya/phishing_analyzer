import email

def parse_email(path):
    with open(path) as f:
        msg = email.message_from_file(f)
    sender = msg['From']
    subject = msg['Subject']
    body = msg.get_payload()
    dict_of_email_parts = {"sender": sender, "subject": subject, "body": body}
    return dict_of_email_parts

if __name__ == "__main__":
    print(parse_email("samples/test1.eml"))
