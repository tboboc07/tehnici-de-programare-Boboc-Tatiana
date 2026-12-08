"""A3. Clasa Eveniment si ID-urile Windows."""
from dataclasses import dataclass

SUSPECTE_ID = {4625, 1102, 7045}


@dataclass
class Eveniment:
    id: int
    nivel: str
    sursa: str
    cont: str
    mesaj: str

    def e_suspect(self):
        return self.id in SUSPECTE_ID or self.nivel == "critical"


e1 = Eveniment(4625, "warning", "Security", "administrator", "An account failed to log on")
e2 = Eveniment(4624, "info", "Security", "ana", "An account was successfully logged on")
print(e1.e_suspect())  # True
print(e2.e_suspect())  # False
