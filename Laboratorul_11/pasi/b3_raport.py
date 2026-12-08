"""B3. Raportul din obiecte (main cu argparse e in arsenal/windows/inventar.py).
Rulare:
    python -m arsenal.windows.inventar arsenal/windows/start
    python -m arsenal.windows.inventar arsenal/windows/start --json
Acest fisier arata doar apelul programatic.
"""
import json
from dataclasses import asdict
from arsenal.windows.inventar import Inventar, evenimente_din_json

inv = Inventar.din_json("arsenal/windows/start/procese.json")
ev = evenimente_din_json("arsenal/windows/start/evenimente.json")
alarma = [e for e in ev if e.e_suspect()]
print(json.dumps({"procese_suspecte": [asdict(p) for p in inv.suspecte()],
                  "evenimente_alarma": [asdict(e) for e in alarma]},
                 indent=2, ensure_ascii=False))
