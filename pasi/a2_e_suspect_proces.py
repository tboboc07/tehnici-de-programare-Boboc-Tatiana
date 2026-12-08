"""A2. Metoda e_suspect pe Proces."""
from dataclasses import dataclass

CAI_SUSPECTE = ("\\Temp\\", "\\Roaming\\")


@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

    def e_suspect(self):
        return any(c in self.cale for c in CAI_SUSPECTE)


p = Proces(3120, "update.exe", "ana", r"C:\Users\ana\AppData\Local\Temp\update.exe")
print(p.e_suspect())
