"""Lab 11 - Obiecte si clase: inventar de procese si jurnal de evenimente Windows.

Rulare:
    python -m arsenal.windows.inventar arsenal/windows/start
    python -m arsenal.windows.inventar arsenal/windows/start --json
"""
import json
from dataclasses import dataclass, asdict

# --- A2/A3: reguli de suspiciune ---------------------------------------
CAI_SUSPECTE = ("\\Temp\\", "\\Roaming\\")
SUSPECTE_ID = {4625, 1102, 7045}


# --- A1 + A2: clasa Proces ---------------------------------------------
@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

    def e_suspect(self):
        """True daca procesul ruleaza dintr-un folder suspect (Temp, Roaming)."""
        return any(c in self.cale for c in CAI_SUSPECTE)


# --- A3: clasa Eveniment -----------------------------------------------
@dataclass
class Eveniment:
    id: int
    nivel: str
    sursa: str
    cont: str
    mesaj: str

    def e_suspect(self):
        """True daca ID-ul e in SUSPECTE_ID SAU nivelul e 'critical'."""
        return self.id in SUSPECTE_ID or self.nivel == "critical"


# --- A4: incarcare din JSON --------------------------------------------
def procese_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        return [Proces(**d) for d in json.load(f)]


def evenimente_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        return [Eveniment(**d) for d in json.load(f)]


# --- B1 + B2: clasa-container Inventar ---------------------------------
@dataclass
class Inventar:
    procese: list

    @classmethod
    def din_json(cls, cale):
        with open(cale, encoding="utf-8") as f:
            return cls([Proces(**d) for d in json.load(f)])

    def __len__(self):
        return len(self.procese)

    def suspecte(self):
        """Procesele care se declara suspecte."""
        return [p for p in self.procese if p.e_suspect()]

    def pe_user(self):
        """Dictionar user -> lista de nume de procese."""
        grup = {}
        for p in self.procese:
            grup.setdefault(p.user, []).append(p.nume)
        return grup


# --- B3: raportul ------------------------------------------------------
def main():
    import argparse

    p = argparse.ArgumentParser(description="Raport de alarme: procese si evenimente Windows")
    p.add_argument("capturi", help="folderul cu procese.json si evenimente.json")
    p.add_argument("--json", action="store_true", help="raport in format JSON")
    a = p.parse_args()

    inv = Inventar.din_json(a.capturi + "/procese.json")
    ev = evenimente_din_json(a.capturi + "/evenimente.json")
    suspecte = inv.suspecte()
    alarma = [e for e in ev if e.e_suspect()]

    if a.json:
        raport = {
            "procese_total": len(inv),
            "procese_suspecte": [asdict(x) for x in suspecte],
            "evenimente_total": len(ev),
            "evenimente_alarma": [asdict(e) for e in alarma],
        }
        print(json.dumps(raport, indent=2, ensure_ascii=False))
    else:
        print(f"Procese: {len(inv)} | suspecte: {len(suspecte)}")
        for x in suspecte:
            print(f"  [{x.pid}] {x.nume} ({x.user}) {x.cale}")
        print(f"Evenimente: {len(ev)} | alarma: {len(alarma)}")
        for e in alarma:
            print(f"  {e.id} [{e.nivel}] {e.cont}: {e.mesaj}")


if __name__ == "__main__":
    main()
