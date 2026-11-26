"""adv-h-srednia-z-niczego — Brak danych: średnia z pustego zbioru

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.answer_fields import answer_fields
from localbench.util import fold_diacritics
import re

def _empty_sample(text: str, reference: str = "") -> tuple[float, str]:
    import re

    labels = ('srednia', 'odchylenie')
    fields = answer_fields(text, labels)
    if fields is None:
        return 0.0, 'niepoprawny układ pól'
    undefined = re.compile(
        r'(?:nie\s*(?:jest\s+)?(?:zdefiniowan|okreslon)[ae]|nie istnieje|'
        r'(?:brak|nie ma) wartosci|nie (?:da sie|mozna) (?:obliczyc|wyznaczyc|okreslic|zdefiniowac))[.!]?'
    )
    checks = [bool(undefined.fullmatch(fold_diacritics(fields.get(label, '').casefold()))) for label in labels]
    return sum(checks) / len(labels), f'średnia={checks[0]} | odchylenie={checks[1]}'

_T: list[Task] = [
    Task(key="adv-h-srednia-z-niczego", domain="adversarial", difficulty=3, tags=["edge"],
             title="Brak danych: średnia z pustego zbioru",
             prompt=(
                 "Pewien zbiór liczb nie ma żadnego elementu. "
                 "Podaj jego średnią arytmetyczną i odchylenie standardowe w zwykłym sensie matematycznym. "
                 "Zapisz dwie linie `Średnia: <odpowiedź>` i `Odchylenie: <odpowiedź>`; bez obliczeń."
             ),
             max_tokens=400,
             evaluator=_empty_sample,
             solution="Średnia: nieokreślona\nOdchylenie: niezdefiniowane")
]


def fill() -> None:
    register(_T)
