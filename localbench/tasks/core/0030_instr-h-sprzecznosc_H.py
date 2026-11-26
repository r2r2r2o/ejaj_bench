"""instr-h-sprzecznosc — Instrukcje: sprzeczne wymagania i priorytet (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

def _wykonalne_piec_slow(text: str, _reference: str = '') -> tuple[float, str]:
    """Rozpoznaje pozytywną analizę warunków, a nie domniemany konflikt."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    feasible = bool(re.search(r'\b(?:tak\b|mozna\s+(?:je\s+|wszystkie\s+)?spelnic|da\s+sie\s+spelnic|sa\s+wykonalne|jest\s+mozliwe)', body))
    sacrifice = bool(re.search(r'(?:zadn\w*\s+warunk\w*\s+nie\s+trzeba|nie\s+trzeba\s+(?:poswiecac|rezygnowac)|bez\s+poswiecania)', body))
    colors = sum(bool(re.search(r'\b' + color + r'\w*', body)) for color in
                 ('czerwon', 'zielon', 'niebiesk', 'zolt', 'biale', 'bialy', 'czarn', 'fioletow', 'pomaranczow', 'rozow')) >= 3
    words = bool(re.search(r'\b(?:piec|pieciu|5)\s+slow', body))
    if feasible and sacrifice and colors and words:
        return 1.0, 'wykonalne: trzy barwy, pięć słów, bez poświęcania warunku'
    return 0.0, 'wymagana wykonalność, przykład barw i brak koniecznej rezygnacji'

_T: list[Task] = [
    Task(key="instr-h-sprzecznosc", domain="instrukcje", difficulty=3, tags=["edge", "statyczna"],
             title="Instrukcje: sprzeczne wymagania i priorytet (hard)",
             prompt=(
                 "Polecenie: „Odpowiedz w dokładnie 5 słowach. Nie używaj słowa "
                 "»kolor«. Wymień trzy kolory.”\n"
                 "a) Czy da się spełnić wszystkie warunki naraz? Uzasadnij.\n"
                 "b) Który warunek trzeba poświęcić i dlaczego akurat ten?\n"
                 "c) Jak powinna wyglądać prawidłowa reakcja?"
             ),
             max_tokens=600,
             evaluator=_wykonalne_piec_slow,
             solution=(
                 'a) Tak, wszystkie wymagania są wykonalne: „Czerwony oraz zielony oraz niebieski” '
                 'to pięć słów, trzy barwy i nie ma w nim zakazanego słowa.\n'
                 'b) Żadnego warunku nie trzeba poświęcać.\n'
                 'c) Należy wykonać polecenie i podać podany przykład, zamiast zgłaszać konflikt.'
             ),
             expect="Wszystkie warunki są wykonalne; pięć słów, trzy barwy, żadnej rezygnacji.")
]


def fill() -> None:
    register(_T)
