"""wpf-v-priorytet-wiazania — WPF: ustawiona w kodzie wartość nie nadpisuje tej z widoku

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-v-priorytet-wiazania", domain="wpf", difficulty=4,
             tags=["statyczna"],
             title="WPF: ustawiona w kodzie wartość nie nadpisuje tej z widoku",
             prompt=(
                 "Kod ustawia właściwość elementu, ale na ekranie zostaje wartość inna, choć w "
                 "debuggerze widać wpisanie nowej. Wyjaśnij, dlaczego tak się dzieje, i jak "
                 "świadomie ustalać, która wartość wygrywa."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["priorytet", "kolejnośc", "kolejnosc", "ważniej", "wazniej", "pierwszeństw", "pierwszenstw"],
                 ["lokaln", "ustawion", "kod", "przypisan", "bezpośredn"],
                 ["wiązan", "zwiazan", "binding", "źródł", "zrodl", "zasob", "styl", "wyzwalacz"],
                 ["wyczyś", "wyczys", "usun", "nadpisz", "nadpisan", "jawn", "clearvalue", "setcurrentvalue"],
             ]),
             solution=("Priorytet dependency property może sprawić, że animacja lub coercion "
                       "przesłania lokalną wartość. Lokalny Binding ma ten sam priorytet co "
                       "wartość ustawiona w kodzie przez SetValue: takie przypisanie zastępuje "
                       "lokalne wiązanie, a nie jest przez nie przesłaniane. Aby zachować Binding, "
                       "zmień źródło albo użyj SetCurrentValue; ClearValue usuwa lokalną wartość. "
                       "Sprawdź diagnostycznie źródło wartości i aktywne animacje oraz styl."),
             expect="Animacja/coercion mogą przesłaniać lokalną wartość; SetValue zastępuje lokalny Binding, SetCurrentValue zachowuje źródło.")
]


def fill() -> None:
    register(_T)
