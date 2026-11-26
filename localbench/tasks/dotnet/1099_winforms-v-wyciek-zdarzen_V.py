"""winforms-v-wyciek-zdarzen — WinForms: wyciek przez subskrypcje zdarzeń

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-v-wyciek-zdarzen", domain="winforms", tags=["statyczna"], difficulty=4,
             title="WinForms: wyciek przez subskrypcje zdarzeń",
             prompt=(
                 "Formularz otwierany wielokrotnie zużywa coraz więcej pamięci. Podejrzewasz "
                 "zdarzenia. Wyjaśnij mechanizm i sposób weryfikacji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["subskrypcj", "subskryb", "addhandler"],
                 ["odsubskrybow", "unsubscribe", "usun"],
                 ["siln", "strong reference", "trzyma referencj"],
                 ["garbage", "gc", "nie zwolni"],
             ]),
             solution='Delegat trzyma SILNĄ REFERENCJĘ do obiektu docelowego. Jeśli źródło zdarzenia żyje dłużej niż subskrybent (np. klasa statyczna albo długo żyjący serwis), to SUBSKRYPCJA trzyma zamknięty formularz w pamięci i GARBAGE COLLECTOR go NIE ZWOLNI. Stąd wzrost pamięci przy każdym otwarciu. Weryfikacja: licznik instancji albo profil pamięci po kilkunastu cyklach otwórz/zamknij. Poprawka: ODSUBSKRYBOWAĆ w `FormClosed`/`Dispose` albo użyć słabych referencji (WeakEventManager) tam, gdzie źródło jest długowieczne.',
             expect="Silna referencja w delegacie; odsubskrybować w Dispose/FormClosed.")
]


def fill() -> None:
    register(_T)
