"""B2. Metodele de interogare: suspecte() si pe_user().
Rulare: python -m pasi.b2_interogare
"""
from arsenal.windows.inventar import Inventar

inv = Inventar.din_json("arsenal/windows/start/procese.json")
for p in inv.suspecte():
    print(f" [{p.pid}] {p.nume} {p.cale}")
print(inv.pe_user())
