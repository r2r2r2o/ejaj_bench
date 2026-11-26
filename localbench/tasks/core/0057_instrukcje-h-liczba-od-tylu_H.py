"""instrukcje-h-liczba-od-tylu — Instrukcje: liczba mnoga od końca (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _slowa_od_tylu(text: str, _reference: str = '') -> tuple[float, str]:
    """Ścisły wynik listy: dwa małe słowa, we właściwej kolejności."""
    import re
    body = (text or '').strip()
    good = bool(re.fullmatch(r'werandzie\s*,\s*smaczny[.]?', body))
    return (1.0 if good else 0.0), 'poprawna lista' if good else 'oczekiwano: werandzie, smaczny'

_T: list[Task] = [
    Task(key='instrukcje-h-liczba-od-tylu', domain='instrukcje', difficulty=3, tags=["edge"],
             title='Instrukcje: liczba mnoga od końca (H)',
             prompt='Wypisz słowa z tego zdania, które mają więcej niż 6 liter, w kolejności OD KOŃCA zdania, małymi literami. Zdanie: „Szybki kot zjadł smaczny obiad na werandzie”.',
             max_tokens=900,
             evaluator=_slowa_od_tylu,
             solution='werandzie, smaczny',
             expect='werandzie, smaczny — dwa słowa (szybki ma dokładnie 6 liter, więc nie spełnia „więcej niż 6”); w kolejności od końca zdania.')
]


def fill() -> None:
    register(_T)
