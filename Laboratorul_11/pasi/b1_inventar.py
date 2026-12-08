"""B1. Inventar, o clasa-container (constructor alternativ cu @classmethod).
Rulare: python -m pasi.b1_inventar
"""
from arsenal.windows.inventar import Inventar

inv = Inventar.din_json("arsenal/windows/start/procese.json")
print("procese:", len(inv))
