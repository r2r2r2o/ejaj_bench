# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mac-h-uklad-liniowo-zalezny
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
"""mac-h-uklad-liniowo-zalezny — Macierze: wyznacznik zero i co z tego wynika (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mac-h-uklad-liniowo-zalezny", domain="macierze", level=4,
             tags=["edge"],
             title="Macierze: wyznacznik zero i co z tego wynika (H)",
             prompt=(
                 "Układ trzech równań z trzema niewiadomymi ma macierz współczynników o "
                 "wyznaczniku zero, a wyrazów wolnych niezerowych. Student liczy dalej metodą "
                 "Cramera i dostaje konkretne liczby. Wyjaśnij, co poszło nie tak i jak opisać "
                 "zbiór rozwiązań."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["cramer", "wzór cramera", "wzor cramera", "dzielimy przez zero", "dzielenie przez zero",
                  "wyznacznik główn", "wyznacznika główn"],
                 ["sprzeczn", "brak rozwiązań", "brak rozwiazan", "nie ma rozwiązania", "nie ma rozwiazania"],
                 ["rząd", "rzed", "linearnie niezależn", "linearnie niezalezn", "zależn", "zalezn"],
                 ["elastyczn", "nieskończon", "nieskonczon", "parametr", "prosta", "płaszczyzn", "plaszczyzn"],
                 ["wyznacznik", "det", "zer"],
             ]),
             solution=(
                 "WZÓR CRAMERA dzieli przez WYZNACZNIK macierzy głównej — gdy ten jest ZERO, "
                 "wzór przestaje obowiązywać, a program dzieli przez zero albo (przy zaokrągleniach) "
                 "zwraca śmieci. Wyznacznik zero znaczy, że wiersze (równania) są LINEARNIE "
                 "ZALEŻNE — RZĄD macierzy jest mniejszy niż liczba niewiadomych. Trzeba porównać "
                 "rząd macierzy współczynników z rzędem macierzy uzupełnionej: jeśli rząd "
                 "uzupełnionej jest większy, układ jest SPRZECZNY (BRAK ROZWIĄZAŃ) — jedno równanie "
                 "mówi coś sprzecznego z pozostałymi. Jeśli rzędy są równe, rozwiązań jest "
                 "NIESKOŃCZENIE WIELE i tworzą one PROSTĄ albo PŁASZCZYZNĘ (zależną od liczby "
                 "parametrów = niewiadome − rząd). Odpowiedź musi więc być zbiorem z PARAMETREM, "
                 "nie trzema liczbami."
             ),
             expect="Cramer dzieli przez zero; rząd < liczba niewiadomych; rząd uzupełnionej "
                    "większy → sprzeczny; równe → nieskończenie wiele rozwiązań z parametrem.")
]


def fill() -> None:
    register(_T)
