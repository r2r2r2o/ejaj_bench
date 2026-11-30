# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-h-false-friends
# verifier_kind=rubric_judge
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""en-h-false-friends — English: false friends in Polish-English pairs (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-h-false-friends", domain="angielski", level=4, tags=["edge", "statyczna"],
             title="English: false friends in Polish-English pairs (hard)",
             prompt=("A student means ‘Aktualnie pracuję w Warszawie’ but writes "
                     "‘I actually work in Warsaw’. "
                     "Explain the mistake, give a suitable correction, name the lexical "
                     "phenomenon, and give one more Polish-English example."),
             max_tokens=550,
             evaluator=must_have([
                 ["actually", "actual"],
                 ["currently", "at present", "now"],
                 ["false friend", "false-friend", "fałszywy przyjaciel", "falszywy przyjaciel"],
                 ["eventually", "sympathetic", "eventual", "another pair", "inna para"],
             ]),
             solution=("Here `actually` normally means ‘in fact’, not Polish `aktualnie` "
                       "meaning `currently`. A suitable correction is ‘I currently work in Warsaw.’ "
                       "This is a false-friend lexical trap: similar forms need not share meanings. "
                       "Another example: English `eventually` means ‘in the end’, while Polish "
                       "`ewentualnie` can mean ‘possibly’ or ‘alternatively’."),
             expect="""Currently/at present, not actually for aktualnie; false friends; another Polish-English pair.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: eventually, sympathetic, eventual, another pair, inna para.""")
]


def fill() -> None:
    register(_T)
