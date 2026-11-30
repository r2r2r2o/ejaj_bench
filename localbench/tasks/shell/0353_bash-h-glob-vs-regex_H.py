# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-h-glob-vs-regex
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
"""bash-h-glob-vs-regex — Bash: glob a rozszerzone wzorce (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-h-glob-vs-regex", domain="bash", level=4, tags=["edge", "statyczna"],
             title="Bash: glob a rozszerzone wzorce (hard)",
             prompt=(
                 "Chcesz dopasować pliki kończące się na `.log` lub `.txt`. `ls *.log *.txt` "
                 "wywala błąd, gdy któryś wzorzec nic nie pasuje. Jak to rozwiązać bez błędu?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["nullglob", "shopt", "glob null", "brak dopasowań nie jest błędem"],
                 ["failglob", "failglob", "błąd"],
                 ["find", "znajdź", "znajdz", "szukaj"],
                 ["extglob", "rozszerzon", "rozszerzony wzorzec", "+(", "@("],
             ]),
             solution=(
                 "Domyślnie niepasujący glob zostaje w poleceniu jako LITERAŁ (stąd błąd `ls`), "
                 "a nie znika. Włącz `shopt -s nullglob`, żeby niepasujący wzorzec dawał zero "
                 "argumentów. Alternatywy: `find` (nie zależy od globów powłoki) albo `extglob` "
                 "z jednym wzorcem `*.@(log|txt)`. `failglob` robi odwrotnie — wymusza BŁĄD, gdy "
                 "nic nie pasuje."
             ),
             expect="""Niepasujący glob zostaje literałem; nullglob/find/extglob rozwiązują problem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: failglob, failglob, błąd.""")
]


def fill() -> None:
    register(_T)
