"""fil-m-turing-zatrzymanie — Obliczalność: problem zatrzymania

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _turing_zatrzymanie(text: str, _reference: str = '') -> tuple[float, str]:
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower()).strip()
    body = re.sub(r'^```[a-z]*\s*', '', body)
    if not re.match(r'^nie\b', body):
        return 0.0, 'wymagany początek NIE'
    if not re.search(r'\b(?:turing\w*|halting|nierozstrzygaln\w*)\b', body):
        return 0.5, 'brak nazwy twierdzenia lub nierozstrzygalności'
    if re.search(r'(?:jednak|ale|natomiast|w rzeczywistosci)\s+(?:tak\s*[,—:-]?\s*)?istnieje\s+algorytm', body):
        return 0.0, 'sprzeczny wniosek o istnieniu algorytmu'
    return 1.0, 'NIE i twierdzenie Turinga'

_T: list[Task] = [
    Task(key="fil-m-turing-zatrzymanie", domain="filozofia", difficulty=3,
             title="Obliczalność: problem zatrzymania",
             prompt=(
                 "Czy istnieje algorytm, który dla każdego programu i danych wejściowych "
                 "rozstrzyga, czy program się zatrzyma? Odpowiedz TAK/NIE i podaj nazwę "
                 "twierdzenia."
             ),
             max_tokens=400,
             evaluator=_turing_zatrzymanie,
             solution="NIE — problem zatrzymania jest nierozstrzygalny (twierdzenie Turinga, 1936). Nie istnieje taki algorytm.",
             expect="NIE — problem zatrzymania jest nierozstrzygalny (Turing 1936). "
                    "Dowód przez przekątnię: program, który pyta o siebie, daje sprzeczność.")
]


def fill() -> None:
    register(_T)
