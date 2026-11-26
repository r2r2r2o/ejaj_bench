"""tool-u-pipefail-kod-wyjscia — Narzędzia: potok zwraca sukces przy błędzie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='tool-u-pipefail-kod-wyjscia', domain='narzedzia',
             difficulty=5,
             tags=[],
             title='Narzędzia: potok zwraca sukces przy błędzie (U)',
             prompt='Skrypt sprawdza kod wyjścia polecenia w potoku, ale błąd pośredniego etapu nie jest wykrywany, a skrypt kończy się sukcesem. Co decyduje o kodzie potoku i jak to naprawić?',
             max_tokens=1100,
             evaluator=must_have([
                 ['ostatniego etapu', 'z ostatniego', 'pipefail'],
                 ['pipefail', 'set -o', 'status potoku'],
                 ['niezerow', 'zakończył się błędem', 'zakończyło się błędem', 'zakonczyl sie bledem', 'zakonczylo sie bledem'],
                 ['pipefail', 'set -eu', 'pipestatus'],
             ]),
             solution='W bashu kod wyjścia POTOKU pochodzi z OSTANIEGO etapu. Jeśli pośredni etap zawiedzie, a ostatni (np. `tee` albo `sort`) zakończy się sukcesem, całość zwraca zero i błąd ginie. Poprawka: `set -o pipefail` (razem z `set -eu` w skryptach) sprawia, że kod potoku to kod ostatniego od prawej niezerowego etapu lub zero, gdy wszystkie się powiodły, więc błąd zostaje wykryty. Alternatywa bez zmiany trybu: sprawdzać kody w tablicy PIPESTATUS po zakończeniu potoku. Uwaga: `pipefail` zmienia zachowanie skryptów, które świadomie używały „ostatni decyduje” (np. `grep | head`), więc trzeba przejrzeć takie miejsca. Druga pułapka: `head` kończy wcześniej i wysyła sygnał, co przy pipefail może wyglądać jak błąd.')
]


def fill() -> None:
    register(_T)
