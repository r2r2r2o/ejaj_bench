# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-v-cytowanie-w-find-exec
# verifier_kind=consistency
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
"""bash-v-cytowanie-w-find-exec — Bash: `find -exec` a znak zachęty (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-v-cytowanie-w-find-exec", domain="bash", level=5, tags=["statyczna"],
             title="Bash: `find -exec` a znak zachęty (very hard)",
             prompt=(
                 "`find . -name '*.log' -exec rm {} \\;` działa, ale z `+` na końcu skrypt się "
                 "wywala przy dużej liczbie plików. Wyjaśnij różnicę i podaj bezpieczne użycie."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["średnik", "srednik", ";;", "jedno wywołanie na plik", "osobno dla każdego"],
                 ["+", "plus", "wiele plików naraz", "batch", "partiami"],
                 ["argument", "limit", "arg max", "zbyt długa", "za długa", "e2big"],
                 ["xargs", "-n", "-0", "null"],
                 ["cytowanie", "cudzysłow", "cudzyslow", "spacj", "nazwy z"],
             ]),
             solution=(
                 "Z `\\;` polecenie jest wołane OSOBNO dla każdego pliku, z `+` — JEDNO wywołanie "
                 "z wieloma plikami naraz (partiami). To drugie jest szybsze, ale dobija do limitu "
                 "ARG_MAX („zbyt długa lista argumentów”, E2BIG). Bezpieczniej: `xargs -0` z "
                 "`-n` (porcje) albo `find -delete`; a przy nazwach ze spacjami trzeba pilnować "
                 "CYTOWANIA i używać `-print0`, żeby spacja nie rozbiła nazwy."
             ),
             expect="\\; = per plik, + = batch (ryzyko ARG_MAX); bezpieczniej xargs -0 lub -delete.")
]


def fill() -> None:
    register(_T)
