"""tool-v-rsync-ukosnik — Narzędzia: rsync kopiuje katalog zamiast zawartości (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='tool-v-rsync-ukosnik', domain='narzedzia',
             difficulty=4,
             tags=[],
             title='Narzędzia: rsync kopiuje katalog zamiast zawartości (V)',
             prompt='Polecenie kopiowania miało odtworzyć zawartość katalogu, a utworzyło katalog w katalogu. Co było przyczyną i jak sprawdzić polecenie przed właściwą synchronizacją?',
             max_tokens=950,
             evaluator=must_have([
                 ['końcowy ukośnik', 'koncowy ukosnik', 'na końcu źródła', 'na koncu zrodla'],
                 ['podkatalog o nazwie', 'tworzy w celu podkatalog', 'podkatalog'],
                 ['dry-run', 'próbny przebieg', 'probny przebieg'],
             ]),
             solution='W rsync KOŃCOWY UKOŚNIK znaczy „zawartość tego katalogu”, a jego brak — „ten katalog razem z nazwą”. `src/` kopiuje ZAWARTOŚĆ do celu, a `src` tworzy w celu PODKATALOG o nazwie src. Objaw opisywany w pytaniu to wersja bez ukośnika. Reguła: gdy chcesz ODTWORZYĆ zawartość, dodaj ukośnik na końcu źródła. Zawsze sprawdź to najpierw przebiegiem --dry-run (albo -n), który pokazuje planowane operacje bez zapisu — a przy kopiowaniu z usuwaniem (--delete) próbny przebieg jest wręcz obowiązkowy, bo ukośnik decyduje o tym, co zostanie usunięte po stronie docelowej.',
             expect='W rsync KOŃCOWY UKOŚNIK znaczy „zawartość tego katalogu”, a jego brak — „ten katalog razem z nazwą”.')
]


def fill() -> None:
    register(_T)
