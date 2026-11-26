"""linux-chmod-750 — Linux: chmod 750

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _chmod750(text: str) -> tuple[float, str]:
    low = (text or "").lower().replace(" ", "")
    if len(low) < 4:
        return 0.0, "pusta odpowiedź"
    if "rwxr-x---" in low:
        return 1.0, "poprawnie rwxr-x---"
    permutations = ["rwxr-x--x", "rwxr-----", "rwxrwxrwx", "rw-r--r--"]
    for bad in permutations:
        if bad in low:
            return 0.0, f"błędne uprawnienia {bad}"
    return 0.0, "oczekiwano rwxr-x---"

_T: list[Task] = [
    Task(key="linux-chmod-750", domain="linux", difficulty=2, lang="pl",
         title="Linux: chmod 750",
         prompt=("Jakie uprawnienia w zapisie literowym daje `chmod 750 plik`? Format: `Uprawnienia: <rwxr-x--->`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _chmod750(t),
         expect="Uprawnienia: rwxr-x--- (właściciel rwx, grupa r-x, inni brak dostępu).")
]


def fill() -> None:
    register(_T)
