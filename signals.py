from email.utils import parseaddr
from bs4 import BeautifulSoup

def get_domain(address):
    name, email_address = parseaddr(address)
    return email_address.split("@")[-1].lower()

def check_reply_to(sender, reply_to):
    if not reply_to:
        return False
    return get_domain(sender) != get_domain(reply_to)

def find_links(html):
    soup = BeautifulSoup(html, "html.parser")
    links = []
    for tag in soup.find_all("a", href=True):
        links.append((tag.get_text(strip=True), tag["href"]))
    return links

if __name__ == "__main__":
    print(check_reply_to("IT <support@example.com>", "help@example.net"))
    print(check_reply_to("IT <support@example.com>", "help@example.com"))
    print(check_reply_to("IT <support@example.com>", ""))
    print(find_links('<a href="http://example.net/login">www.example.com</a>'))