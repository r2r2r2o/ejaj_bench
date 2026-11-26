"""log-stoliki — Logika: wnioskowanie z ograniczeń

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _seating(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    if len(low.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    order = [w for w in ("celina", "anna", "ania", "bartek") if w in low]
    idx = {w: low.find(w) for w in order}
    if not all(name in low for name in ("celina", "bartek")) or not ("anna" in low or "ania" in low):
        return 0.0, "brak którejś z osób"
    if idx.get("celina", 1 << 30) < idx.get("bartek", -1) and (
            idx.get("celina", 1 << 30) < idx.get("anna", idx.get("ania", 1 << 30))
            < idx.get("bartek", -1)):
        return 1.0, "poprawnie: Celina, Anna, Bartek"
    return 0.0, "zła kolejność (wymagane: Celina, Anna, Bartek)"

_T: list[Task] = [
    Task(key="log-stoliki", domain="logika", difficulty=3, lang="pl",
         title="Logika: wnioskowanie z ograniczeń",
         prompt=("Trzy osoby siedzą przy stole w rzędzie: Anna, Bartek i Celina. Anna nie siedzi na końcu, "
                 "Celina siedzi na lewo od Bartka. Podaj kolejność od lewej do prawej (dwa rozwiązania?). "
                 "Format: `<imię>, <imię>, <imię>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _seating(t),
         expect="Celina, Anna, Bartek — kolejność lewej do prawej (Ania nie na końcu, Celina na lewo od Bartka).")
]


def fill() -> None:
    register(_T)
