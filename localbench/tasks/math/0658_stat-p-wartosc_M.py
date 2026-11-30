# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-p-wartosc
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""stat-p-wartosc — Statystyka: p-value

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="stat-p-wartosc", domain="statystyka", level=3, lang="pl", title="Statystyka: p-value",
         prompt=("Co dokładnie oznacza p = 0,03? Podaj poprawną interpretację i dwa najczęstsze błędne odczytania."),
         max_tokens=450,
         # F0441: grupy wymagały współwystępowania słów kluczowych — teza
         # posterior („H0 prawdziwa w 97%") dawała 1,0. Teraz: ogon warunkowy
         # na H0 + jawne odrzucenie obu błędnych odczytań + kontekst decyzji.
         evaluator=kw([("ogon warunkowy", ["ekstremaln", "skrajn", "zaobserwowania", "uzyskania",
                                            "lub bardziej", "co najmniej tak", "takich lub", "takiej lub",
                                            "gdy h0", "gdyby h0", "przy h0", "dane|h0"]),
                       ("odrzucenie posterior", ["nie oznacza", "nie znaczy", "nie jest prawdopodobieństwem",
                                                "nie jest prawdopodobienstwem", "błędne", "bledne",
                                                "odwraca", "nie mówi", "nie mowi"]),
                       ("odrzucenie efektu", ["nie mówi o wielkości", "nie mowi o wielkosci",
                                             "p nie mówi", "p nie mowi", "nie opisuje efektu",
                                             "nie mierzy efektu", "osobno policzyć", "osobno policzyc"]),
                       ("kontekst", ["alfa", "0,05", "0.05", "próg", "prog", "poziom istotności",
                                    "poziom istotnosci", "odrzuc", "decyzj"])]),
         expect="p = 0,03: gdyby H0 była prawdziwa, prawdopodobienstwo zaobserwowania (lub bardziej "
                "ekstremalnego) wyniku jest 3%. Błędne: „3% szans, że hipoteza jest prawdziwa” oraz „efekt "
                "jest duży/ważny” (p nie mówi o wielkości efektu). Przy alfa 0,05 odrzucamy H0, ale to "
                "decyzja proceduralna, nie miara prawdziwości hipotezy.")
]


def fill() -> None:
    register(_T)
