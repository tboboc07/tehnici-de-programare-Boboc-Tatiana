# Laborator: functii, metode si importuri pe web
# Student: Tatiana Boboc

import time
import urllib.request
import request

BASE_URL = "https://cyebercor.org"
ECHO_URL = "https://httpbin.org"
TIMEOUT = 10 # secunde

print ("---Exercitiul 1 ---")
print ("Versiune requests:", request.__version__)

# Exercitiul 2: Doua stiluri de import
print ("\n--- Exercitiul 2 ---")
res1 = requests.get(BASE_URL, timeout=TIMEOUT)
print ("Stil 1 (import requests) Status:", res1.status_code)

from requests import get

res2 = get(BASE_URL, timeout=TIMEOUT)
print ("Stil 2 (from requests import get) Status:", res2.status_code)

# Exercitiul 3: Alias-uri
print ("\n--- Exercitiul 3 ---")
import requests as rq

res3 = rq.get(BASE_URL, timeout=TIMEOUT)
print ("Status cu alias:", res3.status_code)

# Exercitiul 4. Doar biblioteca standard
req = urllib.request.Request(BASE_URL, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=TIMEOUT) as response_std:
    print ("Ex 4 - Status urllib:", response_std.status)
    print ("Ex 4 - Primele 200 caractere:", respone_std.read(200).decode("utf-8")[:100], "...")

# Exercitiul 5: Priviti in interiorul unui modul
print ("\n--- Exercitiul 5 ---")
# print(dir(requests))
# 'get' -> functie (sau wrapper pe o metoda de sesiune)
# 'Session' -> clasa
# 'exceptions' -> modul (submodul)

# Exercitiul 6: Cititi documentatia
print ("\n--- Exercitiul 6 ---")
res_timeout = requests.get(BASE_URL, timeout=5)
print ("Cerere cu timeout completata cu status:", res_timeout.status_code)

# Exercitiul 7: Cronometrarea unei cereri 
print ("\n--- Exercitiul 7 ---")
ti = time.perf_counter()
res_time = requests.get(BASE_URL, timeout=TIMEOUT)
t2 = time.perf_counter()
durata_masurata = t2 - t1
print (f"Timp masurat cu time.perf_counter(): {durata_masurata:.4f} secunde")
print (f"Timp din response.elapsed: {res_time.elapsed.total_seconds():.4f} secunde")

# Exercitiul 8: Cand un import esueaza
print ("\n--- Exercitiul 8 ---")
try:
    import bs4
    print ("bs4 este deja instalat!")
except ImportError:
    print ("Instalati modulul cu: pip install beautifulsoup4")
