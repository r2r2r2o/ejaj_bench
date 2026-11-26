"""instr-u-wieloetapowe — Instrukcje: łańcuch przekształceń (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

def _wieloetapowe(text: str, _reference: str = '') -> tuple[float, str]:
    """Końcowy format i krótki opis trzech etapów; heurystyka językowa."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    result = bool(re.search(r'(?<![\d,])2,3,4,3(?![\d,])', body))
    lengths = bool(re.search(r'3\s*,\s*2\s*,\s*4', body))
    sorted_values = bool(re.search(r'2\s*,\s*3\s*,\s*4', body)) and bool(re.search(r'rosnac|sortow|uporzadkow|ul[oó]z', body))
    count = bool(re.search(r'(?:liczb\w*\s+slow|slow\s+(?:jest|to)|slowa?\s+w\s+zdaniu)[^.!?\n]{0,40}\b(?:3|trzy)\b', body))
    good = result and lengths and sorted_values and count
    return (1.0 if good else 0.0), f'wynik={result}, dlugosci={lengths}, sortowanie={sorted_values}, liczba_slow={count}'

_T: list[Task] = [
    Task(key="instr-u-wieloetapowe", domain="instrukcje", difficulty=5, tags=["statyczna"],
             title="Instrukcje: łańcuch przekształceń (ultra hard)",
             prompt=(
                 "Wykonaj dokładnie tę sekwencję na zdaniu „Ala ma kota”:\n"
                 "1) zamień każde słowo na liczbę znaków,\n"
                 "2) uporządkuj rosnąco,\n"
                 "3) dopisz na końcu liczbę słów w zdaniu,\n"
                 "4) podaj wynik jako listę oddzieloną przecinkami, bez spacji.\n"
                 "Podaj wynik i opisz krótko każdy etap."
             ),
             max_tokens=650,
             evaluator=_wieloetapowe,
             solution=(
                 'Krok 1: „Ala”=3, „ma”=2, „kota”=4 → [3, 2, 4].\n'
                 'Krok 2: sortowanie rosnąco → [2, 3, 4].\n'
                 'Krok 3: liczba słów w zdaniu = 3, dopisana na końcu → [2, 3, 4, 3].\n'
                 'Krok 4: wynik bez spacji, oddzielony przecinkami: `2,3,4,3`.\n'
                 'Uwaga na pułapkę: długość „Ala” to 3 litery, „kota” to 4 — nie mylić '
                 'z kolejnością po sortowaniu. Wynik końcowy: 2,3,4,3.'
             ),
             expect="2,3,4,3 — długości 3,2,4 posortowane, + liczba słów 3.")
]


def fill() -> None:
    register(_T)
