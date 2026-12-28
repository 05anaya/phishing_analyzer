from email.utils import parseaddr

def get_domain(address):
    name, email_address = parseaddr(address)
    return email_address.split("@")[-1].lower()

def check_reply_to(sender, reply_to):
    if not reply_to:
        return False
    return get_domain(sender) != get_domain(reply_to)

if __name__ == "__main__":
    print(check_reply_to("IT <support@example.com>", "help@example.net"))
    print(check_reply_to("IT <support@example.com>", "help@example.com"))
    print(check_reply_to("IT <support@example.com>", ""))