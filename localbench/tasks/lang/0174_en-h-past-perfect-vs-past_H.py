"""en-h-past-perfect-vs-past — Angielski: past perfect a zwykłe past (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='en-h-past-perfect-vs-past', domain='angielski', difficulty=3, tags=["edge"],
             title='Angielski: past perfect a zwykłe past (H)',
             prompt='Uzupełnij: „When we ___ (arrive) at the cinema, the film ___ (already / start).” Wyjaśnij, dlaczego jeden czasownik wymaga innej formy niż drugi.',
             max_tokens=900,
             evaluator=must_have([
                 ['arrived'],
                 ['had already started', 'had already start', 'already started'],
                 ['wcześniej', 'wczesniej', 'przed', 'earlier', 'before'],
                 ['past perfect', 'zaprzeszł', 'zaprzeszl'],
             ]),
             solution='„When we ARRIVED at the cinema, the film HAD ALREADY STARTED.” Pierwszy czasownik w zwykłym past simple, bo podaje moment odniesienia. Drugi w PAST PERFECT (had + 3. forma), bo wydarzył się WCZEŚNIEJ niż ten moment — to „przeszłość w przeszłości”. Bez tej formy zdanie „the film already started” jest zrozumiałe, ale gubi informację o kolejności. Słowo „already” zwykle współwystępuje z past perfect, ale samo go nie wymusza — o formie decyduje KOLEJNOŚĆ zdarzeń. Uwaga: „when we had arrived” znaczyłoby „po tym, jak dotarliśmy”, czyli odwrotną kolejność.',
             expect='arrived / had already started — film zaczął się wcześniej niż przyjście, stąd past perfect (przeszłość w przeszłości).')
]


def fill() -> None:
    register(_T)
