# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-partycjonowanie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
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
"""hurtownia-partycjonowanie — Hurtownia: partycjonowanie tabeli faktów

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

from localbench.util import fold_diacritics


def _partition(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(text.lower())
    time_key = bool(re.search(r'\b(?:dat(?:a|y|e|om|ami|ach)|dacie|timestamp\w*|dni\w*|miesiac\w*|czas\w*\s+zdarzen\w*)\b', body))
    benefit = bool(re.search(r'partition pruning|(?:ogranicz\w*|pomij\w*|mniej|tylko)[^.;]{0,60}(?:skan\w*|partycj\w*)|'
                             r'\b(?:czyta\w*|skanuj\w*)\s+tylko[^.;]{0,40}partycj', body))
    pitfalls = bool(re.search(r'(?:zbyt|za)\s+(?:male|duzo|wiele|drobne)|nadmiar\w*\s+partycj|nadmier\w*\s+partycj|narzut|'
                              r'bez filtr\w*|brak filtr\w*|wysok\w*\s+(?:zmiennos\w*|kardynalnos\w*)|nierownomier', body))
    score = sum((time_key, benefit, pitfalls)) / 3
    return (score if time_key else min(score, 0.5)), f'klucz czasu={time_key}, pruning={benefit}, pułapka={pitfalls}'

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="hurtownia-partycjonowanie", domain="hurtownia", level=3, tags=STATIC,
             title="Hurtownia: partycjonowanie tabeli faktów",
             prompt=("Typowe raporty nad dużą tabelą faktów filtrują zakres czasu zdarzeń. "
                     "Po co ją partycjonować, jaki klucz wybrać do tego wzorca zapytań "
                     "i jakie są typowe pułapki?"),
             max_tokens=900,
             evaluator=_partition,
             expect="Partycjonowanie po dacie (dzień/miesiąc) pozwala na partition pruning — "
                    "zapytania czytają tylko potrzebne partycje. Pułapki: zbyt drobne partycje "
                    "(overhead), partycjonowanie po kolumnie o wysokiej zmienności (np. ID) "
                    "i zapytania bez filtra po kolumnie partycjonowania.")
]


def fill() -> None:
    register(_T)
