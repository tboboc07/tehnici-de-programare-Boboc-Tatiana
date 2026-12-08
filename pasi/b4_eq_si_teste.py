"""B4. __eq__ generat de @dataclass. Testele pytest sunt in arsenal/windows/test_inventar.py.
Rulare: python -m pasi.b4_eq_si_teste
"""
from arsenal.windows.inventar import Proces

a = Proces(1, "x.exe", "ana", "C:\\Users\\ana\\AppData\\Local\\Temp\\x.exe")
b = Proces(1, "x.exe", "ana", "C:\\Users\\ana\\AppData\\Local\\Temp\\x.exe")
c = Proces(2, "x.exe", "ana", "C:\\Users\\ana\\AppData\\Local\\Temp\\x.exe")
print(a == b)  # True: aceleasi campuri
print(a == c)  # False: pid diferit
