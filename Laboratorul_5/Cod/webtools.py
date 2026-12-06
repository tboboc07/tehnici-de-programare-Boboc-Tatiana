# Laborator: funcții, metode și importuri pe web
# Student: Boboc Tatiana

from datetime import datetime
import json
import socket
import ssl
import time
from typing import Any, Dict, List, Optional
import urllib.parse
import requests

DEFAULT_HEADERS = {"User-Agent": "WebLab-<Numele Tau>"}
TIMEOUT = 10


def fetch(url: str, timeout: int = TIMEOUT) -> requests.Response:
    """Efectuează o cerere GET folosind antetele implicite ale modulului."""
    return requests.get(url, headers=DEFAULT_HEADERS, timeout=timeout)


def get_status(url: str) -> int:
    """Returnează codul de stare HTTP."""
    res = fetch(url)
    return res.status_code


def get_title(html: str) -> str:
    """Extrage titlul dintr-un document HTML."""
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


def security_headers(url: str) -> Dict[str, bool]:
    """Verifică antetele de securitate."""
    res = fetch(url)
    target_headers = [
        "Strict-Transport-Security",
        "Content-Security-Policy",
        "X-Frame-Options",
        "X-Content-Type-Options",
        "Referrer-Policy",
    ]
    return {h: h in res.headers for h in target_headers}


def score_headers(sec_dict: Dict[str, bool]) -> str:
    """Calculează scorul antetelor de securitate."""
    present = sum(1 for v in sec_dict.values() if v)
    return f"{present}/{len(sec_dict)}"


def resolve(hostname: str) -> str:
    """Află IP-ul domeniului."""
    try:
        return socket.gethostbyname(hostname)
    except Exception:
        return "N/A"


def cert_days_left(hostname: str) -> int:
    """Află numărul de zile până la expirarea certificatului SSL."""
    try:
        context = ssl.create_default_context()
        with socket.create_connection(
            (hostname, 443), timeout=TIMEOUT
        ) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                not_after_str = cert["notAfter"]
                expire_date = datetime.strptime(
                    not_after_str, "%b %d %H:%M:%S %Y %GMT"
                )
                return (expire_date - datetime.utcnow()).days
    except Exception:
        return 0


def fetch_robots(base: str) -> Optional[str]:
    """Află conținutul robots.txt."""
    url = base.rstrip("/") + "/robots.txt"
    try:
        res = fetch(url)
        if res.status_code == 200:
            return res.text
    except Exception:
        pass
    return None


def disallowed_paths(robots_text: Optional[str]) -> List[str]:
    """Extrage căile nepermise din robots.txt."""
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


def check_paths(base: str, paths: List[str]) -> Dict[str, int]:
    """Verifică lista de căi."""
    results = {}
    for p in paths:
        full_url = base.rstrip("/") + "/" + p.lstrip("/")
        try:
            results[p] = get_status(full_url)
        except Exception:
            results[p] = 0
        time.sleep(1)
    return results


def site_report(url: str) -> Dict[str, Any]:
    """Generează raportul complet al site-ului și îl salvează în report.json."""
    parsed = urllib.parse.urlparse(url)
    hostname = parsed.netloc or parsed.path

    # Cerere principala
    res = fetch(url)
    final_url = res.url
    status_code = res.status_code
    title = get_title(res.text)

    # IP & Certificat
    ip_addr = resolve(hostname)
    days_left = cert_days_left(hostname)

    # Redirecționări
    http_url = f"http://{hostname}"
    try:
        res_redir = requests.get(http_url, timeout=TIMEOUT)
        redir_chain = " -> ".join(
            [str(r.status_code) for r in res_redir.history]
            + [res_redir.url]
        )
        if not res_redir.history:
            redir_chain = f"Fără redirecționare ({res_redir.status_code})"
    except Exception:
        redir_chain = "Eroare la verificare"

    # Antete de securitate
    sec_dict = security_headers(url)
    sec_score = score_headers(sec_dict)

    # Legături
    import re

    raw_links = re.findall(r'href="([^"]+)"', res.text)
    internal, external = 0, 0
    for l in set(raw_links):
        full_l = urllib.parse.urljoin(url, l)
        if urllib.parse.urlparse(full_l).netloc == hostname:
            internal += 1
        else:
            external += 1

    # Robots.txt
    robots_content = fetch_robots(url)
    disallowed = disallowed_paths(robots_content)

    report_data = {
        "status_code": status_code,
        "final_url": final_url,
        "title": title,
        "ip_address": ip_addr,
        "redirect_chain": redir_chain,
        "security_score": sec_score,
        "cert_days_left": days_left,
        "internal_links": internal,
        "external_links": external,
        "disallowed_paths": disallowed,
    }

    # Afișare raport pe consolă
    print(f"=== Raport site: {url} ===")
    print(f"Cod de stare:      {status_code}")
    print(f"Titlu:             {title}")
    print(f"Adresă IP:         {ip_addr}")
    print(f"Redirecționări:    {redir_chain}")
    print(f"Scor securitate:   {sec_score}")
    print(f"Certificat:        {days_left} de zile rămase")
    print(f"Legături:          {internal} interne, {external} externe")
    print(
        f"Căi interzise:     {', '.join(disallowed) if disallowed else 'Niciuna'}"
    )

    with open("report.json", "w", encoding="utf-8") as f:
        json.dump(report_data, f, indent=2, ensure_ascii=False)
    print("Salvat în report.json")

    return report_data


if __name__ == "__main__":
    print("Autotest:", get_status("https://cybercor.org"))
