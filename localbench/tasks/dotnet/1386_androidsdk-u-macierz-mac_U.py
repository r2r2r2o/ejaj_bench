# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-u-macierz-mac
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""androidsdk-u-macierz-mac — Android SDK: macierz wariantów w CI

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-u-macierz-mac", domain="androidsdk", level=6,
             tags=["statyczna"],
             title="Android SDK: macierz wariantów w CI",
             prompt=(
                 "Potok ma budować cztery warianty produktu na trzech poziomach API. Opisz, jak "
                 "zorganizować macierz zadań, by nie budować wszystkiego wszędzie i nie utracić "
                 "pokrycia."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["macierz", "matrix", "równoleg", "rownoleg", "parallel"],
                 ["zależnoś", "zaleznos", "graf", "dag", "etap"],
                 ["cache", "podręczn", "podreczn", "artefakt", "współdziel"],
                 ["smoke", "test dymny", "krytyczn", "priorytet", "pełn", "pelen"],
                 ["emulator", "urządzen", "urządzen", "device", "api poziom"],
             ]),
             solution=(
                 "Nie budujemy pełnego iloczynu: dzielimy pracę na DAG ETAPÓW, gdzie kompilacja i "
                 "testy jednostkowe idą raz (na jednym poziomie API), a macierz EMULATORÓW dostaje "
                 "tylko warianty KRYTYCZNE i SMOKE-testy; pełna macierz uruchamiana nocą lub przed "
                 "wydaniem. Współdzielony CACHE ARTEFAKTÓW eliminuje powieloną kompilację, a wyniki "
                 "są RÓWNOLEGŁE z limitem współbieżności. Efekt: POKRYCIE zostaje, a liczba "
                 "zbędnych przebiegów spada."
             ),
             expect="DAG etapów, cache artefaktów, smoke na macierzy emulatorów, pełne nocą.")
]


def fill() -> None:
    register(_T)
