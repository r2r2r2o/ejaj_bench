"""winforms-u-forma-blokuje — WinForms: okno zamarza podczas długiej operacji (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='winforms-u-forma-blokuje', domain='winforms',
             difficulty=5,
             tags=['statyczna'],
             title='WinForms: okno zamarza podczas długiej operacji (U)',
             prompt='Po kliknięciu przycisku okno przestaje reagować, nie odrysowuje się i nie da się go przesunąć, choć operacja trwa poprawnie. Jaka jest przyczyna i dwa sposoby naprawy?',
             max_tokens=1100,
             evaluator=must_have([
                 ['wątek interfejsu', 'watku interfejsu', 'ui', 'główn'],
                 ['blokuj', 'blokad', 'zajęt', 'zajet', 'czeka'],
                 ['backgroundworker', 'task', 'async', 'await', 'wątek robocz'],
                 ['progres', 'postęp', 'postep', 'enable', 'raportuj'],
             ]),
             solution='Długa operacja wykonuje się w WĄTKU INTERFEJSU, który w tym czasie nie obsługuje komunikatów — okno nie odrysowuje się i nie reaguje, bo pętla komunikatów jest ZAJĘTA. Dwa sposoby: (1) przenieść pracę do wątku roboczego (BackgroundWorker, Task) i raportować POSTĘP przez powiadomienia do wątku interfejsu; (2) napisać operację asynchronicznie z await, jeśli składa się z operacji wejścia/wyjścia. W obu wariantach trzeba zablokować ponowne kliknięcie (wyłączyć przycisk) i pokazać postęp, żeby użytkownik wiedział, że program pracuje. Zasada: wątek interfejsu ma tylko rysować i obsługiwać zdarzenia — nigdy czekać.')
]


def fill() -> None:
    register(_T)
