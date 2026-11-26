"""instr-v-ograniczenie-formatu — Instrukcje: lista bez czasowników (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="instr-v-ograniczenie-formatu", domain="instrukcje", difficulty=4, tags=["statyczna"],
             title="Instrukcje: lista bez czasowników (very hard)",
             prompt=(
                 "Podaj trzy powody, dla których warto pisać testy, ale bez użycia czasowników. "
                 "Jak to zrobić i gdzie jest granica wykonalności?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['nominalizacj', 'rzeczownikow', 'formie rzeczownikow', 'rzeczownikowa', 'odczasownikow'],
                 ['orzeczen', 'orzeczenia', 'bez czasownikow', 'wyrażenia rzeczownikowe'],
                 ['niezręczn', 'niezreczn', 'nienaturaln', 'sztuczn', 'trudny', 'zubaz'],
                 ['kompromis', 'granic', 'częściow', 'czesciow', 'uproszczen', 'nie absolutn'],
             ]),
             solution=(
                 "Sztuczka: budować wyrażenia RZECZOWNIKOWE (nominalizacja) zamiast ORZECZEŃ — "
                 "np. „wykrywanie regresji”, „ochrona przed błędami”, „bezpieczeństwo zmian” "
                 "zamiast „wykrywają”, „chronią”, „zabezpieczają”. Granica: bez CZASOWNIKÓW tekst "
                 "staje się TRUDNY i NIEZRĘCZNY, więc zwykle da się to utrzymać tylko w krótkiej "
                 "liście. Rozsądny KOMPROMIS to forma nominalna, a nie absolutny zakaz — "
                 "całkowite jego przestrzeganie wymaga UPROSZCZEŃ, które zubażają treść."
             ),
             expect="Nominalizacja (rzeczowniki odczasownikowe); granica = niezręczność i uproszczenia.")
]


def fill() -> None:
    register(_T)
