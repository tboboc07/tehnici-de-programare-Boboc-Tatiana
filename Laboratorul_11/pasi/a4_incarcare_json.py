"""A4. Incarcarea obiectelor din JSON.
Rulare din radacina depozitului: python -m pasi.a4_incarcare_json
"""
from arsenal.windows.inventar import procese_din_json

procese = procese_din_json("arsenal/windows/start/procese.json")
print("procese:", len(procese))
print("suspecte:", sum(1 for p in procese if p.e_suspect()))
