# Laborator: funcții, metode și importuri pe web
# Student: Boboc Tatiana

import time
from typing import Dict, List, Optional
import requests

BASE_URL = "https://cybercor.org"
ECHO_URL = "https://httpbin.org"
TIMEOUT = 10


# Exercițiul 21
def fetch(url: str, timeout: int = 10) -> requests.Response:
    """Efectuează o cerere GET către URL și returnează obiectul Response."""
    return requests.get(url, timeout=timeout)


# Exercițiul 22 & 23
def get_status(url: str, timeout: int = 10) -> int:
    """Returnează codul de stare HTTP pentru adresa url."""
    res = fetch(url, timeout=timeout)
    return res.status_code


# Exercițiul 24 & 25
def get_title(html: str) -> str:
    """Extrage și curăță titlul dintr-un document HTML."""
    start_tag = "<title>"
    end_tag = "</title>"
    start_pos = html.find(start_tag)
    if start_pos == -1:
        return "Fără titlu"
    start_pos += len(start_tag)
    end_pos = html.find(end_tag, start_pos)
    if end_pos == -1:
        return "Fără titlu"
    return html[start_pos:end_pos].strip()


# Exercițiul 27
def page_exists(url: str) -> bool:
    """Verifică dacă o pagină există fără a opri executarea la eroare."""
    try:
        res = requests.get(url, timeout=TIMEOUT)
        return res.status_code < 400
    except requests.RequestException:
        return False


# Exercițiul 28
def check_paths(base: str, paths: List[str]) -> Dict[str, int]:
    """Verifică o listă de căi relative și returnează un dicționar {path: status_code}."""
    results = {}
    for p in paths:
        full_url = base.rstrip("/") + "/" + p.lstrip("/")
        try:
            results[p] = get_status(full_url)
        except Exception:
            results[p] = 0
        time.sleep(1)
    return results


# Exercițiul 29
def get_header(url: str, name: str, default: str = "lipsește") -> str:
    """Returnează valoarea unui singur antet pentru un URL."""
    res = fetch(url)
    return res.headers.get(name, default)


# Exercițiul 30
def security_headers(url: str) -> Dict[str, bool]:
    """Verifică prezența a 5 antete de securitate esențiale."""
    res = fetch(url)
    target_headers = [
        "Strict-Transport-Security",
        "Content-Security-Policy",
        "X-Frame-Options",
        "X-Content-Type-Options",
        "Referrer-Policy",
    ]
    return {h: h in res.headers for h in target_headers}


# Exercițiul 31
def score_headers(results: Dict[str, bool]) -> str:
    """Calculează scorul antetelor prezente în format 'x/y'."""
    present = sum(1 for v in results.values() if v)
    return f"{present}/{len(results)}"


# Exercițiul 32
def fetch_robots(base: str) -> Optional[str]:
    """Descarcă fișierul robots.txt sau returnează None dacă lipsește."""
    url = base.rstrip("/") + "/robots.txt"
    try:
        res = fetch(url)
        if res.status_code == 200:
            return res.text
    except Exception:
        pass
    return None


def disallowed_paths(robots_text: Optional[str]) -> List[str]:
    """Extrage căile Disallow din textul robots.txt."""
    if not robots_text:
        return []
    paths = []
    for line in robots_text.splitlines():
        if line.strip().startswith("Disallow:"):
            parts = line.split(":", 1)
            if len(parts) > 1:
                val = parts[1].strip()
                if val:
                    paths.append(val)
    return paths


# Exercițiul 33
def response_times(*urls: str) -> Dict[str, float]:
    """Măsoară timpul de răspuns pentru mai multe URL-uri."""
    times = {}
    for url in urls:
        t1 = time.perf_counter()
        fetch(url)
        t2 = time.perf_counter()
        times[url] = round(t2 - t1, 4)
        time.sleep(1)
    return times


# Exercițiul 34
def log(message: str, **details) -> None:
    """Afișează un mesaj însoțit de detalii transmise ca argumente cu nume."""
    formatted_details = " | ".join(f"{k}={v}" for k, v in details.items())
    if formatted_details:
        print(f"{message} | {formatted_details}")
    else:
        print(message)


# Testare
if __name__ == "__main__":
    print("Ex 21 - fetch status:", fetch(BASE_URL).status_code)

    print("\nEx 22 - check status code for paths:")
    for p in ["/", "/robots.txt", "/sitemap.xml"]:
        print(f"Path {p}:", get_status(BASE_URL + p))
        time.sleep(1)

    print("\nEx 25 - Docstring help(get_title):")
    help(get_title)

    print("\nEx 26 - Type hint test:")
    # get_status(123) # În Python, adnotările sunt doar informative și nu opresc execuția la runtime.

    print(
        "\nEx 27 - Domain existance check:",
        page_exists("https://this-domain-does-not-exist.invalid"),
    )

    print(
        "\nEx 28 - check_paths:",
        check_paths(BASE_URL, ["/", "/robots.txt", "/sitemap.xml"]),
    )

    print(
        "\nEx 29 - get_header Server:",
        get_header(BASE_URL, name="Server"),
    )

    sec_res = security_headers(BASE_URL)
    print("\nEx 30 - Security headers:", sec_res)
    print("Ex 31 - Score:", score_headers(sec_res))

    robots = fetch_robots(BASE_URL)
    print("\nEx 32 - Disallowed paths:", disallowed_paths(robots))

    print("\nEx 33 - Response times:", response_times(BASE_URL, ECHO_URL))

    print("\nEx 34 - Log function:")
    log("verificat", url=BASE_URL, status=200)

