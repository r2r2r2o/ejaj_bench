# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-v-inversion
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
"""en-v-inversion — English: inversion after negative adverbials (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-v-inversion", domain="angielski", level=5, tags=["statyczna"],
             title="English: inversion after negative adverbials (very hard)",
             prompt=(
                 "Zdanie „Never I have seen such a thing” jest błędne. Wyjaśnij regułę i podaj "
                 "poprawną formę oraz inne wyzwalacze tej konstrukcji."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["inwersj", "inversion", "przestawienie", "szyk przestawny"],
                 ["never have i", "never have i seen", "have i seen"],
                 ["operator", "auxiliary", "czasownik posiłkowy", "do/does/did"],
                 ["hardly", "scarcely", "no sooner", "rarely", "seldom", "not only"],
             ]),
             solution=(
                 "Po przysłówku negacyjnym na początku zdania obowiązuje INWERSJA — operator "
                 "(czasownik posiłkowy) staje przed podmiotem: „Never HAVE I seen such a thing”. "
                 "Gdy nie ma operatora, wstawia się `do/does/did`: „Rarely DO I go there”. "
                 "Wyzwalacze: `hardly`, `scarcely`, `no sooner`, `seldom`, `not only`. To szyk "
                 "przestawny, nie zwykłe zdanie oznajmujące."
             ),
             expect="Never have I seen — inwersja z operatorem; także hardly/scarcely/no sooner/seldom.")
]


def fill() -> None:
    register(_T)
