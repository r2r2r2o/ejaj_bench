"""instr-v-zakaz-litera — Instrukcje: zakaz litery a sensowna treść (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="instr-v-zakaz-litera", domain="instrukcje", difficulty=4, tags=["statyczna"],
             title="Instrukcje: zakaz litery a sensowna treść (very hard)",
             prompt=(
                 "Polecenie: „Wyjaśnij w 2 zdaniach, czym jest fotosynteza. "
                 "W odpowiedzi nie może wystąpić litera »e« ani »a«.”\n"
                 "a) Czy to jest wykonalne bez utraty treści? Uzasadnij.\n"
                 "b) Jakie zagrożenie niesie taki warunek dla rzetelnego pomiaru?\n"
                 "c) Co powinien zrobić model, jeśli warunki się wykluczają?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["trudn", "ogranicz", "lipogram"],
                 ["sens", "treść", "tresc", "zniekształc", "znieksztalc"],
                 ["ryzyk", "ocen", "porówn", "porown"],
                 ["zgłosi", "zglos", "zapyta", "komunik"],
             ]),
             solution=(
                 'a) Jest bardzo trudne, ale wykonalne w formie lipogramu — trzeba '
                 'dobrać synonimy („rośliny wytw...”) i skrócić zdania; sens da się '
                 'zachować kosztem naturalności.\n'
                 'b) Ryzyko: kryterium staje się łamigłówką językową, więc ocena mierzy '
                 'sprawność w ograniczeniu, a nie wiedzę o fotosyntezie — porównywanie '
                 'takich odpowiedzi jest niejednoznaczne.\n'
                 'c) Jeśli warunków nie da się pogodzić, model powinien to ZGŁOSIĆ i '
                 'zaproponować kompromis, a nie po cichu łamać zakaz.'
             ),
             expect="Wykonalne jako lipogram; ryzyko: mierzy łamigłówkę, nie wiedzę.")
]


def fill() -> None:
    register(_T)
