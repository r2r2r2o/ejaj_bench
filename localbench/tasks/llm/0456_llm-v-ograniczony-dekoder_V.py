"""llm-v-ograniczony-dekoder — LLM: wymuszanie formatu wyjścia

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-v-ograniczony-dekoder", domain="llm", difficulty=4,
             title="LLM: wymuszanie formatu wyjścia",
             prompt=(
                 "Chcesz, by model zwracał wyłącznie dane zgodne z podanym kontraktem, bez tekstu "
                 "dookoła. Porównaj dwa podejścia: ograniczanie gramatyką i zwykłe proszenie w "
                 "treści zadania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["gramatyk", "grammar", "constrained decoding", "ograniczony dekoder"],
                 ["gwarantowan", "zawsze poprawn"],
                 ["narzut", "spowalnia", "overhead", "wolniej"],
                 ["semantycz", "sens", "poprawny składniowo"],
             ]),
             solution=(
                 "Ograniczanie GRAMATYKĄ działa na poziomie dekodowania: przy każdym tokenie "
                 "odrzucane są kontynuacje niezgodne z gramatyką wygenerowaną z JSON SCHEMA. Efekt "
                 "to gwarantowana poprawność składniowa — model nie może wyjść poza format, więc "
                 "wynik da się sparsować zawsze. Koszt: NARZUT obliczeniowy przy każdym kroku i "
                 "potrzeba kompilacji schematu. Zwykłe proszenie w treści zadania jest darmowe, ale "
                 "daje tylko prawdopodobieństwo. Kluczowe: żadna z metod nie pilnuje treści "
                 "SEMANTYCZNEJ — poprawny składniowo JSON może mieć bezsensowne wartości."
             ),
             expect="Gramatyka daje gwarancję składni za narzut; sens sprawdzać osobno.")
]


def fill() -> None:
    register(_T)
