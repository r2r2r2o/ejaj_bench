# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-v-xsd-sequence-all
# verifier_kind=rubric_judge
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""xml-v-xsd-sequence-all — XML: xs:sequence vs xs:all (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-v-xsd-sequence-all", domain="xml", level=5, tags=["statyczna"],
             title="XML: xs:sequence vs xs:all (very hard)",
             prompt=(
                 "W schemacie XSD musisz zadeklarować trzy elementy potomne. Kiedy `xs:sequence`, "
                 "a kiedy `xs:all`? Jakie są ograniczenia `xs:all`?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kolejno", "kolejności", "kolejnosci", "w podanej kolejno", "w tej kolejno"],
                 ["dowoln", "dowolnej kolejno", "dowolna kolejno", "bez znaczenia", "w jakiejkolwiek"],
                 ["maxoccurs", "wielokrotn", "powtarza", "wielokrotnie"],
                 ["1", "raz", "jednokrotn"],
                 ["ogranicz", "nie można", "nie mozna", "tylko", "zakaz"],
             ]),
             solution=(
                 "`xs:sequence` wymusza KOLEJNOŚĆ elementów, ale pozwala je powtarzać "
                 "(`maxoccurs`). `xs:all` pozwala na DOWOLNĄ kolejność, ale każdy element może "
                 "wystąpić najwyżej RAZ (`maxoccurs` = 1) — i nie można w nim zagnieżdżać innych "
                 "grup. Wybór: `all` dla zestawu niezależnych pól, `sequence` gdy kolejność ma "
                 "znaczenie albo gdy elementy się powtarzają."
             ),
             expect="sequence = kolejność (możliwa powtarzalność), all = dowolna kolejność ale max 1.")
]


def fill() -> None:
    register(_T)
