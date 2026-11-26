"""fiz-v-opor-zastepczy — Fizyka: dwa oporniki i dwa razy większy opór (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-v-opor-zastepczy", domain="fizyka",
             difficulty=4,
             title="Fizyka: dwa oporniki i dwa razy większy opór (V)",
             prompt=(
                 "Masz dwa oporniki po 10 omów. Student twierdzi, że niezależnie od sposobu "
                 "połączenia opór zastępczy będzie taki sam, bo „opory się sumują”. Policz oba "
                 "przypadki i wyjaśnij, dlaczego w jednym z nich wynik jest mniejszy niż każdy z "
                 "oporników osobno."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["20", "dwadzieścia", "dwadziescia"],
                 ["5", "pięć", "piec"],
                 ["odwrotnoś", "odwrotnos", "1/r", "przewodnoś", "przewodnos"],
                 ["więcej dróg", "wiecej drog", "dodatkow", "równoległ", "rownolegl", "rozgałęzi"],
                 ["mniejsz", "mniejszy", "niż każdy", "niz kazdy", "niż pojedynczy", "niz pojedynczy"],
             ]),
             solution=(
                 "Szeregowo opór zastępczy wynosi 10 + 10 = 20 omów — tu student ma rację. "
                 "RÓWNOLEGLE wynosi (10 · 10) / (10 + 10) = 5 omów, czyli MNIEJ niż każdy z "
                 "oporników osobno, i to jest sedno. Powód: przy połączeniu RÓWNOLEGŁYM prąd ma "
                 "WIĘCEJ DRÓG, więc przy tym samym napięciu płynie go więcej — a większy prąd "
                 "przy tym samym napięciu to mniejszy opór. Formalnie sumuje się nie opór, a "
                 "PRZEWODNOŚĆ, czyli ODWROTNOŚĆ oporu: 1/R = 1/10 + 1/10 = 2/10, stąd R = 5. "
                 "Reguła: przy każdym dodatkowym RÓWNOLEGŁYM odbiorniku opór zastępczy maleje "
                 "(i jest mniejszy od najmniejszego składowego), a przy SZEREGOWYM rośnie. To "
                 "wyjaśnia, dlaczego w instalacji domowej odbiorniki łączymy równolegle: każdy "
                 "dostaje pełne napięcie, a dołożenie żarówki nie przygasza pozostałych w takim "
                 "stopniu jak szeregowo. Uwaga na odwrotność: większy opór to mniejszy prąd, "
                 "więc „opór mniejszy niż każdy z osobna” nie jest błędem — to skutek "
                 "rozgałęzienia."
             ),
             expect="Szeregowo 20 Ω, równolegle 5 Ω; sumuje się przewodność (1/R), bo prąd ma "
                    "więcej dróg.")
]


def fill() -> None:
    register(_T)
