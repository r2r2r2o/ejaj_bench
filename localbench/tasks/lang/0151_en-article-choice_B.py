# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-article-choice
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":600,"typ":"string","wynik_pole":"wynik"}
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
"""en-article-choice — Articles a/an/the

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.english_review import numbered_english_words

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

def _eval_articles(text: str, _ref: str = '') -> tuple[float, str]:
    fields = numbered_english_words(text, 3)
    if not fields:
        return 0.0, 'wymagany jeden wybór przedimka na pozycję'
    hits = sum(a == b for a, b in zip(fields, ('an', 'the', 'an'), strict=True))
    return (1.0 if hits == 3 else min(hits / 3, 0.5)), f'poprawne przedimki: {hits}/3'

_T: list[Task] = [
    Task(
        key="en-article-choice", domain="angielski", level=1, lang="en", system=EN_SYSTEM,
        title="Articles a/an/the",
        prompt=(
            "Fill in the blanks with the correct article (or `—` if none is needed):\n"
            "1) I saw ___ elephant. 2) ___ sun rises in the east. 3) She is ___ engineer.\n"
            "Format: `1) ..., 2) ..., 3) ...`."
        ),
        max_tokens=150,
        evaluator=_eval_articles,
        expect="1) an, 2) The, 3) an",
    )
]


def fill() -> None:
    register(_T)
