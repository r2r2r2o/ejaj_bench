"""log-falsyfikacja — Logika: co falsyfikuje twierdzenie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _falsify(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    chosen_b = bool(re.search(r"(odpowied[źz]\s*:?\s*\(?b\)?|\(b\)|^\s*b\)|\bb\)\s*—)", low))
    is_a = bool(re.search(r"(odpowied[źz]\s*:?\s*\(?a\)?|\(a\)|^\s*a\)|\ba\)\s*—)", low)) \
        or "czarny łabęd" in low or "czarny labedz" in low
    if is_a and not chosen_b:
        return 1.0, "poprawnie: czarny łabędź jako kontrprzykład"
    return 0.0, "wskazano zły przykład — twierdzenie ogólne obala tylko kontrprzykład (czarny łabędź)"

_T: list[Task] = [
    Task(key="log-falsyfikacja", domain="logika", difficulty=2, lang="pl", tags=["edge"],
         title="Logika: co falsyfikuje twierdzenie",
         prompt=("Twierdzenie: „Każdy łabędź jest biały”. Który pojedynczy przykład je obala: "
                 "(a) czarny łabędź, (b) biała gęś, (c) niebieska sroka, (d) 1000 białych łabędzi? "
                 "Podaj literę i jedno zdanie uzasadnienia."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _falsify(t),
         expect="(a) czarny łabędź — jeden kontrprzykład obala twierdzenie ogólne; reszta nic nie wnosi.")
]


def fill() -> None:
    register(_T)
