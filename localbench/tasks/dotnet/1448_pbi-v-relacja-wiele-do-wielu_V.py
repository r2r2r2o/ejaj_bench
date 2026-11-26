"""pbi-v-relacja-wiele-do-wielu — Power BI: relacja wiele-do-wielu zawyża sumy

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="pbi-v-relacja-wiele-do-wielu", domain="powerbi", difficulty=4,
             tags=["statyczna"],
             title="Power BI: relacja wiele-do-wielu zawyża sumy",
             prompt=(
                 "Dwie tabele mają relację wiele-do-wielu i po jej dodaniu sumy się podwajają. "
                 "Wyjaśnij, dlaczego tak się dzieje, i jak zaprojektować model poprawnie."
             ),
             max_tokens=650,
             # F0524: relacja propaguje FILTRY, nie mnoży wierszy — zawyżenia
             # biorą się z nakładania (overlapping) członkostwa w grupach.
             evaluator=reject_specific_claim(must_have([
                 ["propag", "filtr", "przepływ", "przeplyw", "przenos"],
                 ["nakład", "naklad", "overlapping", "overlap", "nieaddytywn", "wspóln",
                  "wspoln", "grup"],
                 ["unikaln", "jeden wiersz", "klucz", "brak powtórzeń", "brak powtorzen"],
                 ["tabela pośrednicząc", "tabela posredniczac", "most", "mostk", "bridge",
                  "alokacj", "reguła podziału", "regula podzialu", "normalizacj"],
                 ["agregacj", "najpierw podsumuj", "grupowan", "ziarn"],
             ]), ["wiersze są mnożone", "wiersze sa mnozone", "mnożenie wierszy",
                   "mnozenie wierszy", "join mnoży", "join mnozy", "złączenie mnoży",
                   "zlaczenie mnozy", "fizyczne wiersze się mnożą", "fizyczne wiersze sie mnoza"]),
             solution=(
                 "Relacja w Power BI PROPAGUJE FILTRY, a nie mnoży fizycznych wierszy: kwoty "
                 "NAKŁADAJĄ się przez wspólne członkostwo w grupach (overlapping), więc sumy "
                 "są NIEADDYTYWNE bez duplikowania wierszy w ich własnej komórce. To co innego "
                 "niż duplikacja w JOIN-ie przed modelem. Właściwy model to UNIKALNY klucz w "
                 "tabeli wymiaru i relacja jeden-do-wielu do faktów. Gdy dane naprawdę mają "
                 "wiele-do-wiele, rozwiązania: (1) TABELA POŚREDNICZĄCA (most) z jedną kategorią "
                 "na wiersz, (2) REGUŁA ALOKACJI (podziału kwoty między grupy), (3) NAJPIERW "
                 "PODSUMOWAĆ (AGREGACJA po właściwym ZIARNIE z GRUPOWANIEM) i dopiero potem "
                 "wiązać. Zasada: sumować fakty po ich własnym ziarnie, a wymiary trzymać bez "
                 "duplikatów."
             ),
             expect="Wiele-do-wiele mnoży wiersze przy sumowaniu; unikalny wymiar i relacja jeden-do-wielu, tabela pośrednicząca.")
]


def fill() -> None:
    register(_T)
