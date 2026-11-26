"""windbg-u-heap-nie-usunieta — WinDbg: pamięć rośnie mimo zwalniania (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='windbg-u-heap-nie-usunieta', domain='windbg',
             difficulty=5,
             tags=['statyczna'],
             title='WinDbg: pamięć rośnie mimo zwalniania (U)',
             prompt='Aplikacja zużywa coraz więcej pamięci, a w kodzie widać zwolnienia. Jak ustalić, co naprawdę zajmuje pamięć, nie zgadując?',
             max_tokens=1100,
             evaluator=reject_specific_claim(must_have([
                 ['heap', 'stert'],
                 ['statystyk', '!heap -s', '-stat'],
                 ['wyciek', 'rośnie', 'rosnie'],
                 ['alokacj', 'stack', 'wywołań', 'wywolan'],
             ]), [r"jesli rozmiar rosnie,? to wyciek"]),
             solution='Zamiast zgadywać, porównaj STATYSTYKI STERTY w kilku porównywalnych fazach obciążenia, np. po rozgrzaniu i po powtarzalnych cyklach pracy. Wzrost to trop, nie samodzielny dowód WYCIEKU: może oznaczać żywe obiekty, cache albo rezerwacje alokatora. Włącz śledzenie ALOKACJI, porównaj stosy wywołań i sprawdź własność, czas życia oraz ścieżki zwalniania rosnących obiektów. Dopiero nieuzasadnione zatrzymywanie pamięci po przewidzianym czasie życia potwierdza problem.',
        )
]


def fill() -> None:
    register(_T)
