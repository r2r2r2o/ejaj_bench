"""debug-h-zero-jako-falsz — Debug: zero i pusty napis w warunku (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='debug-h-zero-jako-falsz', domain='debug', difficulty=3, tags=["edge"],
             title='Debug: zero i pusty napis w warunku (H)',
             prompt='Funkcja zwraca 0 przy poprawnym wyniku, ale kod wchodzi w gałąź błędu. Co jest przyczyną i jak to naprawić? Fragment: if not policz(): return blad().',
             max_tokens=900,
             evaluator=must_have([
                 ['0 jest fałszem', 'zero jest fałszem', 'falsy', 'fałszem', 'falszem'],
                 ['is none', 'is not none', '== 0', 'porownaj z none', 'porównaj z none'],
                 ['brak rozroznienia', 'brak rozróżnienia', 'nie odroznia', 'nie odróżnia', 'myl'],
                 ['graniczn', 'przypadk', 'test'],
             ]),
             solution='PRZYCZYNA: w Pythonie 0 (i pusty napis, i pusta lista) jest FAŁSZEM w kontekście logicznym. Wyrażenie „if not policz()” nie odróżnia „funkcja zwróciła 0, czyli poprawny wynik” od „funkcja zwróciła None, czyli nie policzyła”. To BRAK ROZRÓŻNIENIA między brakiem wartości a wartością zerową. Naprawa: porównuj jawnie — „if policz() is None” albo „if wynik is None”. Jeżeli funkcja może zwrócić None jako sygnał błędu, warto zamiast tego rzucić wyjątek: wtedy żadna poprawna wartość (w tym 0) nie może zostać pomylona z błędem. Do kompletu TEST PRZYPADKU GRANICZNEGO: wynik 0 musi przechodzić jako sukces.',
             expect='0 jest w Pythonie fałszem; „if not f()” myli brak wyniku z wynikiem zerowym. Naprawa: „is None” albo wyjątek, plus test przypadku z wynikiem 0.')
]


def fill() -> None:
    register(_T)
