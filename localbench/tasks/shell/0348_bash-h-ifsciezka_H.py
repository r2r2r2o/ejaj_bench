# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-h-ifsciezka
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""bash-h-ifsciezka — Bash: `[ ]` a `[[ ]]` (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-h-ifsciezka", domain="bash", level=4, tags=["edge", "statyczna"],
             title="Bash: `[ ]` a `[[ ]]` (hard)",
             prompt=(
                 "Fragment: `if [ $x = \"a b\" ]; then ...`. Przy `x` równym `a b` skrypt "
                 "wywala `too many arguments`.\n"
                 "a) Jaki mechanizm powłoki za to odpowiada?\n"
                 "b) Jak to naprawić — dwie poprawki?\n"
                 "c) Jak zachowuje się alternatywna składnia nawiasów podwójnych?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["word splitting", "dzieleni", "dzieli"],
                 ["cudzysłów", "cudzyslow", "quote"],
                 ["[[", "podwójny nawias", "podwojny nawias"],
                 ["nie dzieli", "bez dzielenia", "nie ma dzielenia"],
             ]),
             solution=(
                 'a) Bez cudzysłowów `$x` jest dzielone na słowa (word splitting): '
                 '`a b` daje dwa argumenty, więc `[` dostaje cztery, nie trzy — stąd '
                 '`too many arguments`.\n'
                 'b) Poprawki: (1) ująć zmienną w cudzysłowy `[ "$x" = "a b" ]`, '
                 '(2) użyć `[[ $x = "a b" ]]`.\n'
                 'c) `[[ ]]` nie dzieli słów — nie potrzebuje cudzysłowów wokół zmiennej.'
             ),
             expect="Word splitting; $x w cudzysłowach albo [[ ]]; [[ ]] nie dzieli.")
]


def fill() -> None:
    register(_T)
