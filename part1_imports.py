# Laborator: funcții, metode și importuri pe web
# Student: Tatiana Boboc

import time
import urllib.request
import requests

BASE_URL = "https://cybercor.org"
ECHO_URL = "https://httpbin.org"
TIMEOUT = 10  # secunde

print("--- Exercițiul 1 ---")
print("Versiune requests:", requests.__version__)

# Exercițiul 2: Două stiluri de import
print("\n--- Exercițiul 2 ---")
res1 = requests.get(BASE_URL, timeout=TIMEOUT)
print("Stil 1 (import requests) Status:", res1.status_code)

from requests import get

res2 = get(BASE_URL, timeout=TIMEOUT)
print("Stil 2 (from requests import get) Status:", res2.status_code)

# Exercițiul 3: Alias-uri
print("\n--- Exercițiul 3 ---")
import requests as rq

res3 = rq.get(BASE_URL, timeout=TIMEOUT)
print("Status cu alias:", res3.status_code)

# Exercițiul 4: Doar biblioteca standard
print("\n--- Exercițiul 4 ---")
with urllib.request.urlopen(BASE_URL) as response:
    status_code = response.status
    body_bytes = response.read()
    body_text = body_bytes.decode("utf-8")
    print("urllib status:", status_code)
    print("Primele 200 de caractere:\n", body_text[:200])

# Exercițiul 5: Priviți în interiorul unui modul
print("\n--- Exercițiul 5 ---")

# Exercițiul 6: Citiți documentația
print("\n--- Exercițiul 6 ---")
res_timeout = requests.get(BASE_URL, timeout=5)
print("Cerere cu timeout completată cu status:", res_timeout.status_code)

# Exercițiul 7: Cronometrarea unei cereri
print("\n--- Exercițiul 7 ---")
t1 = time.perf_counter()
res_time = requests.get(BASE_URL, timeout=TIMEOUT)
t2 = time.perf_counter()
durata_masurata = t2 - t1
print(f"Timp măsurat cu time.perf_counter(): {durata_masurata:.4f} secunde")
print(f"Timp din response.elapsed: {res_time.elapsed.total_seconds():.4f} secunde")

# Exercițiul 8: Când un import eșuează
print("\n--- Exercițiul 8 ---")
try:
    import bs4
    print("bs4 este deja instalat!")
except ImportError:
    print("Instalați modulul cu: pip install beautifulsoup4")
EOF
