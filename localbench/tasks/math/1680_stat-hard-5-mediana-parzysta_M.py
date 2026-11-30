# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-hard-5-mediana-parzysta
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""stat-hard-5-mediana-parzysta — Statystyka: mediana i rozstęp przy parzystej liczbie danych

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import labeled_pair_guard
from localbench.util import numbers

def _two_values(a: float, b: float):
    """Odpowiedź musi zawierać OBIE wartości liczbowe (kolejność dowolna).

    Ocena po liczbach, nie po napisach: „mediana 9, rozstęp 12” i „9 oraz 12” są
    równie poprawne, a grupowy `must_have` z gołą cyfrą łapałby bełkot (audyt to wykrył).
    """
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        found = numbers(text or "")
        hits = sum(1 for want in (a, b) if any(abs(v - want) < 0.01 for v in found))
        # zadanie ma DWIE odpowiedzi: połowiczne trafienie to 0, a nie 0,5 — inaczej
        # przypadkowy tekst z jedną liczbą (np. bełkot „lorem 9”) zbierał punkty.
        return (1.0 if hits == 2 else 0.0), (
            "ok" if hits == 2 else f"trafiono {hits}/2 wymaganych wartości ({a}, {b})")

    return _ev

_T: list[Task] = [
    Task(key="stat-hard-5-mediana-parzysta", domain="statystyka", level=3,
             title="Statystyka: mediana i rozstęp przy parzystej liczbie danych",
             prompt=("Dane: 3, 7, 8, 10, 12, 15. Podaj medianę oraz rozstęp (max − min). "
                     "Napisz obie liczby."),
             max_tokens=350,
             evaluator=labeled_pair_guard(
                 [(r"mediana\w*", 9.0, 0.01), (r"rozst[eę]p\w*", 12.0, 0.01)],
                 _two_values(9.0, 12.0)),
             expect="Mediana = (8+10)/2 = 9 (przy parzystej liczbie uśredniamy dwa środkowe). "
                    "Rozstęp = 15 − 3 = 12. Pułapka: wzięcie tylko jednej ze środkowych wartości "
                    "(8 albo 10) zamiast średniej.",
             solution="n=6, środkowe wyrazy to 8 i 10, więc mediana = (8+10)/2 = 9, a rozstęp = 15 − 3 = 12. "
                      "Uwaga: przy parzystej liczbie elementów mediana to średnia dwóch środkowych, "
                      "nie któryś z nich.")
]


def fill() -> None:
    register(_T)
