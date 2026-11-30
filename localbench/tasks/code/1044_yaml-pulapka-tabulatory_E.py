# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-pulapka-tabulatory
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""yaml-pulapka-tabulatory — YAML: pułapka tabulatorów i skalarów logicznych

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-pulapka-tabulatory", domain="yaml", kind="text", level=2,
             tags=["statyczna", "edge"],
             title="YAML: pułapka tabulatorów i skalarów logicznych",
             prompt=("Plik YAML pada z błędem parsowania, a w edytorze wcięcia „wyglądają dobrze”. "
                     "Podaj dwie najczęstsze przyczyny związane z wcięciami i wyjaśnij, dlaczego "
                     "`wersja: 1.0` bywa odczytywane jako liczba, a nie tekst."),
             max_tokens=800,
             evaluator=must_have([
                 ['tabulator', 'tab'],
                 ['spacji', 'liczba spacji', 'niespójn', 'niespojn'],
                 ['float', 'liczbą zmiennoprzecinkow', 'traci końcowe zero', 'traci koncowe zero'],
                 ['cudzysłow', 'cudzyslow', 'quote', 'string'],
             ]),
             expect="""YAML nie pozwala na tabulatory w wcięciach (tylko spacje), a wcięcie musi być spójne w obrębie bloku. `1.0` bez cudzysłowów jest parsowane jako liczba zmiennoprzecinkowa; żeby mieć tekst, trzeba `"1.0"`.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: spacji, liczba spacji, niespójn, niespojn.""",
             solution="Tabulatory są zabronione w wcięciach — parser zgłasza błąd lub liczy wcięcie "
                      "inaczej niż edytor. Drugie: niespójna liczba spacji w rodzeństwie kluczy. "
                      "`1.0` jest liczbą float, więc jako wersja traci końcowe zero; tekst wymaga cudzysłowów.")
]


def fill() -> None:
    register(_T)
