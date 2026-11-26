"""linux-awk-sum — Linux: awk — suma kolumny

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _awk_sum(text: str) -> tuple[float, str]:
    body = (text or "").replace("`", "")
    checks = {"awk": "awk" in body, "FS=;": "-F" in body and ";" in body, "suma": "+=" in body,
              "printf/format": "printf" in body or "%.2f" in body, "NR>1": "nr>1" in body.lower()}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="linux-awk-sum", domain="linux", difficulty=2, lang="pl", title="Linux: awk — suma kolumny",
         prompt=("Masz plik `sales.csv` z kolumnami `data;produkt;kwota`. Napisz polecenie `awk` sumujące kwoty "
                 "i wypisujące `SUMA: <liczba>` z dwoma miejscami po przecinku.\nZwróć polecenie w ```bash."),
         max_tokens=350,
         evaluator=lambda text, _r=(""): _awk_sum(text),
         expect="awk -F';' 'NR>1 {s+=$3} END {printf \"SUMA: %.2f\\n\", s}' sales.csv")
]


def fill() -> None:
    register(_T)
