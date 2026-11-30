# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mac-v-wektory-wlasne-macierzy-osobliwej
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""mac-v-wektory-wlasne-macierzy-osobliwej — Macierze: zerowa wartość własna i wektor (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mac-v-wektory-wlasne-macierzy-osobliwej", domain="macierze",
             level=5,
             title="Macierze: zerowa wartość własna i wektor (V)",
             prompt=(
                 "Macierz A = [[2, 4], [1, 2]] ma wyznacznik 0. Student twierdzi, że „skoro "
                 "wyznacznik jest zerem, to nie ma wektorów własnych, bo macierz nie jest "
                 "odwracalna”. Wyjaśnij, gdzie jest błąd, i podaj wartości i wektory własne."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["0 i 4", "0 oraz 4", "zerowa i cztery", "λ = 0", "lambda = 0"],
                 ["[2, 1]", "[-2, -1]", "(2, 1)", "(−2, −1)", "[-2, 1]"],
                 ["jądr", "jadr", "null space", "przestrzeń zerow", "przestrzen zerow",
                  "kernel"],
                 ["nieskończenie", "nieskonczenie", "nieskończon", "nieskonczon", "cała prost"],
                 ["odwracalnoś", "odwracalnos", "odwracaln", "osobliw", "nieodwracaln"], 
             ]),
             solution=(
                 "Błąd: odwracalność nie ma nic wspólnego z istnieniem WEKTORÓW WŁASNYCH. "
                 "Równanie A·v = λ·v ma rozwiązanie dla każdej macierzy kwadratowej — wartości "
                 "własne to pierwiastki wielomianu charakterystycznego, a ten zawsze istnieje "
                 "(nad ciałem algebraicznie domkniętym). Wyznacznik 0 znaczy tylko, że JEDNA z "
                 "wartości własnych wynosi 0 — i to jest kluczowa obserwacja, a nie problem. "
                 "Dla A = [[2, 4], [1, 2]]: ślad = 4, wyznacznik = 0, więc wielomian λ² − 4λ = "
                 "λ(λ − 4) daje wartości własne 0 i 4. Dla λ = 0 rozwiązujemy A·v = 0, czyli "
                 "układ 2x + 4y = 0 i x + 2y = 0 — oba to samo równanie, rozwiązaniem jest CAŁA "
                 "PROSTA v = t·[2, 1] (albo [−2, −1], to ten sam kierunek). Dla λ = 4: A·v = 4v "
                 "daje −2x + 4y = 0, czyli v = [2, 1]? Nie — dla λ = 4 mamy x = 2y, więc wektor "
                 "[2, 1]. Uwaga: przy λ = 0 zbiorem wektorów własnych jest JĄDRO macierzy, "
                 "czyli przestrzeń zerowa — i dlatego mówi się „nieskończenie wiele”, a nie "
                 "„brak”. Sens geometryczny: macierz OSOBLIWA rzutuje płaszczyznę na prostą i "
                 "wszystko, co leży w jądrze, zapada się do zera — a to właśnie znaczy „wartość "
                 "własna 0”."
             ),
             expect="λ = 0 i λ = 4; dla 0 jądro (prosta v = [2,1]), bo osobliwość ≠ brak wektorów "
                    "własnych.")
]


def fill() -> None:
    register(_T)
