
import time
import requests

BASE_URL = "https://cybercor.org"
ECHO_URL = "https://httpbin.org"
TIMEOUT = 10

# Exercițiul 9: Elementele de bază ale răspunsului
print("--- Exercițiul 9 ---")
response = requests.get(BASE_URL, timeout=TIMEOUT)
print("status_code:", response.status_code)  # Atribut
print("ok:", response.ok)  # Atribut
print("url:", response.url)  # Atribut
print("encoding:", response.encoding)  # Atribut

# Exercițiul 10: Tratarea erorilor cu o metodă
print("\n--- Exercițiul 10 ---")
response.raise_for_status()  # Nu aruncă eroare pentru 200 OK

try:
    bad_res = requests.get(
        BASE_URL + "/this-page-does-not-exist", timeout=TIMEOUT
    )
    bad_res.raise_for_status()
except requests.HTTPError as e:
    print("Eroare HTTP prinsă cu succes:", e)

# Exercițiul 11: Toate antetele
print("\n--- Exercițiul 11 ---")
for k, v in response.headers.items():
    print(f"{k}: {v}")

# Exercițiul 12: Metode de dicționar
print("\n--- Exercițiul 12 ---")
print("Server:", response.headers.get("Server", "lipsește"))
print("Content-Type:", response.headers.get("Content-Type", "lipsește"))
print(
    "content-type (lowercase):",
    response.headers.get("content-type", "lipsește"),
)

# Exercițiul 13: Înlănțuirea metodelor de șir
print("\n--- Exercițiul 13 ---")
count_cyber = response.text.lower().count("cyber")
print("Apariții 'cyber':", count_cyber)

# Exercițiul 14: Găsirea titlului
print("\n--- Exercițiul 14 ---")
html = response.text
start_tag = "<title>"
end_tag = "</title>"
start_pos = html.find(start_tag) + len(start_tag)
end_pos = html.find(end_tag)
title = html[start_pos:end_pos].strip() if start_pos != -1 else "Fără titlu"
print("Titlu extras:", title)

# Exercițiul 15: Numărarea liniilor
print("\n--- Exercițiul 15 ---")
lines = html.splitlines()
print("Număr linii:", len(lines))
longest_line = max(lines, key=len) if lines else ""
print("Lungimea celei mai lungi linii:", len(longest_line))

# Exercițiul 16: Verificarea HTTPS
print("\n--- Exercițiul 16 ---")
if response.url.startswith("https://"):
    print("Conexiune securizată")
else:
    print("Conexiune nesecurizată")

# Exercițiul 17: Urmărirea redirecționărilor
print("\n--- Exercițiul 17 ---")
time.sleep(1)
res_redir = requests.get("http://cybercor.org", timeout=TIMEOUT)
for r in res_redir.history:
    print(f"Redirecționare: {r.status_code} -> {r.url}")
print("URL final:", res_redir.url)

# Exercițiul 18: HEAD versus GET
print("\n--- Exercițiul 18 ---")
time.sleep(1)
res_head = requests.head(BASE_URL, timeout=TIMEOUT)
res_get = requests.get(BASE_URL, timeout=TIMEOUT)
print("Lungime corp HEAD:", len(res_head.content))
print("Lungime corp GET:", len(res_get.content))

# Exercițiul 19: Cookie-uri
print("\n--- Exercițiul 19 ---")
if response.cookies:
    for c in response.cookies:
        print(f"Cookie: {c.name}, Secure: {c.secure}")
else:
    print("Niciun cookie setat")

# Exercițiul 20: Sesiuni
print("\n--- Exercițiul 20 ---")
session = requests.Session()
session.headers.update({"User-Agent": "WebLab-<Numele Tau>"})
res_sess = session.get(ECHO_URL + "/headers", timeout=TIMEOUT)
print("Rezultat verificare antete sesiune:")
print(res_sess.json().get("headers", {}).get("User-Agent"))

