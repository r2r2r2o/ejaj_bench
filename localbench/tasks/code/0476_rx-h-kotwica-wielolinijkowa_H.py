# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-h-kotwica-wielolinijkowa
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
"""rx-h-kotwica-wielolinijkowa — Regex: kotwice w tekście wielolinijkowym

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-h-kotwica-wielolinijkowa", domain="regex", level=4, tags=["edge", "statyczna"],
             title="Regex: kotwice w tekście wielolinijkowym",
             prompt=(
                 "Wzorzec z kotwicą początku działa na jednej linii, a na całym pliku dopasowuje "
                 "tylko pierwszy fragment. Wyjaśnij, co trzeba włączyć."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["flagi", "tryb", "opcj"],
                 ["multiline", "wielolinijkow", "m."],
                 ["nowej linii", "\\n", "koniec linii"],
             ]),
             solution=(
                 "Kotwica początku i końca odnosi się domyślnie do CAŁEGO tekstu, nie do każdej "
                 "linii — dlatego dopasowanie wypada raz. Trzeba włączyć tryb WIELOLINIJKOWY "
                 "(flaga `m`), wtedy kotwice działają przy każdym znaku NOWEJ LINII. Osobna flaga "
                 "`s` (dotall/singleline) zmienia znaczenie kropki, żeby obejmowała również "
                 "przejścia do nowej linii — to druga, często mylona opcja. Nazwy flag bywają "
                 "odwrócone między językami, więc warto sprawdzić dokumentację konkretnej "
                 "biblioteki."
             ),
             expect="Flaga m (multiline, tryb wielolinijkowy): kotwice ^ i $ dopasowują się przy każdej nowej linii; flaga s (opcja dotall) zmienia kropkę.")
]


def fill() -> None:
    register(_T)
