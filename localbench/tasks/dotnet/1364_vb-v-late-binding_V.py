"""vb-v-late-binding — VB.NET: późne wiązanie i nazwa metody

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-v-late-binding", domain="vbnet", tags=["statyczna"], difficulty=4,
             title="VB.NET: późne wiązanie i nazwa metody",
             prompt=(
                 "Kod wywołuje metodę na zmiennej typu Object i działa, ale po zmianie nazwy metody "
                 "błąd pojawia się dopiero u klienta. Opisz mechanizm i poprawkę."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["late binding", "późn"],
                 ["reflection", "refleksj"],
                 ["runtime", "w czasie wykonania"],
                 ["option strict on", "wczesn", "early"],
                 ["interfejs", "siln typowan", "deklaracj"],
             ]),
             solution=(
                 "Na zmiennej typu Object kompilator nie zna typu, więc stosuje LATE BINDING: nazwa "
                 "metody jest rozwiązywana w RUNTIME przez REFLEKSJĘ. Zmiana nazwy nie jest więc "
                 "błędem kompilacji — wychodzi dopiero w czasie wykonania, u klienta. Poprawka: "
                 "`Option Strict On` wymusza EARLY BINDING i wyłapuje literówkę przy budowaniu. "
                 "Docelowo zmienną zadeklarować jako INTERFEJS albo konkretny typ (silne typowanie), "
                 "a jeśli późne wiązanie jest konieczne — opakować wywołanie w `Try/Catch` i "
                 "sprawdzać `Type.GetMember` przed wywołaniem."
             ),
             expect="Late binding przez refleksję; Option Strict On i interfejs dają early binding.")
]


def fill() -> None:
    register(_T)
