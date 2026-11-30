# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-u-cleft-sentences
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""en-u-cleft-sentences — English: cleft sentences and emphasis (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.cleft_review import cleft

_T: list[Task] = [
    Task(key='en-u-cleft-sentences', domain='angielski',
             level=6,
             tags=[],
             title='English: cleft sentences and emphasis (U)',
             prompt='Rewrite: „The manager approved the budget.” — putting emphasis on the manager, then on the budget. Explain what changes and why.',
             max_tokens=1100,
             evaluator=cleft,
             solution='Emphasis on the manager: „It was the MANAGER who approved the budget.” Emphasis on the budget: „It was the BUDGET that the manager approved.” Both are CLEFT sentences: they split one clause into two, putting the focused element after „it was” and the rest in a relative clause. What changes is only the information STRUCTURE — what the sentence presents as new or contrastive. The proposition DOES NOT CHANGE: in both cases, and in the original, the manager approved the budget. A third option, a WHAT-cleft, puts the focus on the action: „What the manager approved was the budget.” In Polish: szyk zdania i konstrukcja z „to” pełnią tę samą rolę co angielska kolejność członów.', expect="""Emphasis on the manager: „It was the MANAGER who approved the budget.” Emphasis on the budget: „It was the BUDGET that the manager approved.” Both are CLEFT sentences: they split one clause into two, putting the focused element after „it was” and the rest in a relative clause. What changes is only the information STRUCTURE — what the sentence presents as new or contrastive. The proposition DOES NOT CHANGE: in both cases, and in the original, the manager approved the budget. A third option, a WHAT-cleft, puts the focus on the action: „What the manager approved was the budget.” In Polish: szyk zdania i konstrukcja z „to” pełnią tę samą rolę co angielska kolejność członów.""")
]


def fill() -> None:
    register(_T)
