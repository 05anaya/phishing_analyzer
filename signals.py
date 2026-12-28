from email.utils import parseaddr
from urllib.parse import urlparse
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

def get_link_domain(url):
    if "://" not in url:
        url = "http://" + url
    domain = urlparse(url).hostname or ""
    return domain.removeprefix("www.")

def find_mismatched_links(html):
    mismatched = []
    for text, url in find_links(html):
        if text.lower().startswith(("http://", "https://", "www.")):
            if get_link_domain(text) != get_link_domain(url):
                mismatched.append((text, url))
    return mismatched

def find_outside_domains(html, sender):
    sender_domain = get_domain(sender)
    outside = set()
    for text, url in find_links(html):
        domain = get_link_domain(url)
        if url.startswith("http") and domain != sender_domain and not domain.endswith("." + sender_domain):
            outside.add(domain)
    return sorted(outside)

if __name__ == "__main__":
    print(find_mismatched_links('<a href="http://example.net/login">www.example.com</a>'))
    print(find_mismatched_links('<a href="https://example.com/login">www.example.com</a>'))
    print(find_mismatched_links('<a href="http://example.net">Click here</a>'))