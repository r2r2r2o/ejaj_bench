"""instr-v-trzy-powody-bez-cyfr — Instrukcje: powody bez ani jednej cyfry (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import re

def _bez_cyfr_i_wypunktowania(base):
    import re
    def _ev(text, reference=''):
        body = text or ''
        if any(ch.isdigit() for ch in body):
            return 0.0, 'niedozwolone cyfry'
        if re.search(r'(?m)^\s*[-–—*•▪‣◦]', body):
            return 0.0, 'niedozwolone wypunktowanie na początku wiersza'
        return base(body, reference)
    _ev.requires = base.requires
    return _ev

_T: list[Task] = [
    Task(key='instr-v-trzy-powody-bez-cyfr', domain='instrukcje',
             difficulty=4,
             tags=[],
             title='Instrukcje: powody bez ani jednej cyfry (V)',
             prompt='Podaj trzy powody, dla których warto pisać testy automatyczne. Każdą liczbę zapisz słowami, nie cyframi, i nie używaj wypunktowania ani myślników na początku wiersza.',
             max_tokens=950,
             evaluator=_bez_cyfr_i_wypunktowania(must_have([
                 ['regresj'],
                 ['refaktor', 'refaktoryzac', 'zmian'],
                 ['dokumentacj', 'opisuje', 'żywą dokumentacją', 'zywa dokumentacja'],
                 ['odwag', 'odwaga do refaktoryzacji', 'daja odwage', 'dają odwagę'],
             ])),
             solution='Testy chronią przed REGRESJĄ: zmiana w jednym miejscu nie psuje zachowania opisanego wcześniej, bo psucie zostaje natychmiast wykryte. Dają ODWAGĘ do REFAKTORYZACJI, bo istniejąca siatka testów zamienia „nie wiem, czy coś zepsułem” na konkretny wynik. Pełnią też rolę DOKUMENTACJI: pokazują, jak system ma się zachowywać w przypadkach brzegowych, których nikt nie opisał w specyfikacji. Wszystkie liczby w tej odpowiedzi są zapisane słowami, tak jak wymagało polecenie.',
             expect='Testy chronią przed REGRESJĄ: zmiana w jednym miejscu nie psuje zachowania opisanego wcześniej, bo psucie zostaje natychmiast wykryte.')
]


def fill() -> None:
    register(_T)
