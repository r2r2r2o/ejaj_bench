# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-h-countable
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""en-h-countable — English: countable vs uncountable quantifiers (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-h-countable", domain="angielski", level=4, tags=["edge", "statyczna"],
             title="English: countable vs uncountable quantifiers (hard)",
             prompt=(
                 "Popraw zdanie: „She gave me many informations and few advices”. Wyjaśnij regułę "
                 "i podaj poprawną wersję."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["uncountable", "niepoliczaln", "mass noun", "countable"],
                 ["much information", "little information", "a lot of information", "some information"],
                 ["much advice", "little advice", "a piece of advice", "some advice"],
                 ["nie ma liczby mnogiej", "nie tworzy liczby mnogiej", "no plural", "nieodmienialn"],
             ]),
             solution=(
                 "Rzeczowniki „information” i „advice” są UNCOUNTABLE (niepoliczalne), więc nie "
                 "mają formy mnogiej i nie łączą się z „many”/„few”. Poprawnie: „much information”, "
                 "„little advice” albo „a lot of information”, „some advice”. Mówiąc o jednej "
                 "sztuce: „a piece of advice”. Reguła: przy niepoliczalnych używamy much/little/a "
                 "lot of — nie ma liczby mnogiej."
             ),
             expect="""Information/advice są niepoliczalne: much/little, nie many/few; „a piece of advice”.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: much information, little information, a lot of information, some information, nie ma liczby mnogiej, nie tworzy liczby mnogiej, no plural, nieodmienialn.""")
]


def fill() -> None:
    register(_T)
