# Laborator: funcții, metode și importuri pe web
# Student: Boboc Tatiana

from datetime import datetime
import hashlib
from html.parser import HTMLParser
import json
import re
import socket
import ssl
from typing import List, Tuple
import urllib.parse
import requests

BASE_URL = "https://cybercor.org"
TIMEOUT = 10


# Exercițiul 35
def demo_urlparse():
    u = urllib.parse.urlparse("https://cybercor.org/path?x=1#top")
    print("Scheme:", u.scheme)
    print("Netloc:", u.netloc)
    print("Path:", u.path)
    print("Query:", u.query)
    print("Fragment:", u.fragment)


# Exercițiul 36
def demo_urljoin():
    for rel in ["/about", "contact.html", "../index.html"]:
        print(f"Join '{rel}':", urllib.parse.urljoin(BASE_URL, rel))


# Exercițiul 37
def extract_links(html: str) -> List[str]:
    """Extrage toate legăturile href dintr-un HTML fără duplicate."""
    raw_links = re.findall(r'href="([^"]+)"', html)
    seen = set()
    unique_links = []
    for link in raw_links:
        if link not in seen:
            seen.add(link)
            unique_links.append(link)
    return unique_links


# Exercițiul 38
def split_links(links: List[str], domain: str) -> Tuple[List[str], List[str]]:
    """Separă link-urile în interne și externe bazat pe domeniu."""
    internal = []
    external = []
    for l in links:
        full_url = urllib.parse.urljoin(f"https://{domain}", l)
        parsed = urllib.parse.urlparse(full_url)
        if parsed.netloc == domain:
            internal.append(full_url)
        else:
            external.append(full_url)
    return internal, external


# Exercițiul 39
class ImageFinder(HTMLParser):

    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "img":
            src = dict(attrs).get("src")
            if src:
                self.images.append(src)


# Exercițiul 40
def page_fingerprint(url: str) -> str:
    """Returnează hash-ul SHA256 al conținutului paginii."""
    res = requests.get(url, timeout=TIMEOUT)
    return hashlib.sha256(res.content).hexdigest()


# Exercițiul 41
def save_and_load_headers(url: str):
    res = requests.get(url, timeout=TIMEOUT)
    with open("headers.json", "w", encoding="utf-8") as f:
        json.dump(dict(res.headers), f, indent=2)

    with open("headers.json", "r", encoding="utf-8") as f:
        loaded = json.load(f)
        print("Antet încărcat din JSON (Server):", loaded.get("Server"))


# Exercițiul 42
def resolve(hostname: str) -> str:
    """Returnează adresa IP a host-ului."""
    return socket.gethostbyname(hostname)


# Exercițiul 43
def cert_days_left(hostname: str) -> int:
    """Calculează numărul de zile rămase până la expirarea certificatului SSL."""
    context = ssl.create_default_context()
    with socket.create_connection((hostname, 443), timeout=TIMEOUT) as sock:
        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
            cert = ssock.getpeercert()
            not_after_str = cert["notAfter"]
            expire_date = datetime.strptime(
                not_after_str, "%b %d %H:%M:%S %Y %GMT"
            )
            days_left = (expire_date - datetime.utcnow()).days
            return days_left


if __name__ == "__main__":
    print("--- Ex 35 ---")
    demo_urlparse()

    print("\n--- Ex 36 ---")
    demo_urljoin()

    print("\n--- Ex 39 Test Parser ---")
    test_html = """
    <html><body>
      <img src="/logo.png" alt="Logo">
      <IMG SRC="poza.jpg">
      <img alt="imagine fără src">
      <img src="https://cdn.example.com/banner.webp" />
      <a href="/despre">Aceasta nu este o imagine</a>
    </body></html>
    """
    finder = ImageFinder()
    finder.feed(test_html)
    print("Imagini găsite:", finder.images)
    assert finder.images == [
        "/logo.png",
        "poza.jpg",
        "https://cdn.example.com/banner.webp",
    ], "Parserul nu a găsit exact imaginile așteptate"
    print("Testul a trecut!")

    print("\n--- Ex 40 Fingerprint ---")
    print("Hash 1:", page_fingerprint(BASE_URL))
    print("Hash 2:", page_fingerprint(BASE_URL))

    print("\n--- Ex 41 JSON ---")
    save_and_load_headers(BASE_URL)

    print("\n--- Ex 42 DNS ---")
    print("IP cybercor.org:", resolve("cybercor.org"))

    print("\n--- Ex 43 Certificat SSL ---")
    print("Zile rămase certificat SSL:", cert_days_left("cybercor.org"))

