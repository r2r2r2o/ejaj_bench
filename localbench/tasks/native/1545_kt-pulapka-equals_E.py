# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-pulapka-equals
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""kt-pulapka-equals — Kotlin: pułapka == vs === na napisach

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-pulapka-equals", domain="kotlin", kind="kotlin", level=2,
             tags=["edge"],
             title="Kotlin: pułapka == vs === na napisach",
             prompt=("Napisz program, który utworzy dwa napisy o tej samej treści (`val a = \"abc\"`, "
                     "`val b = String(charArrayOf('a','b','c')`), a następnie wypisze trzy linie: "
                     "wynik `a == b`, wynik `a === b` i długość `a`."),
             max_tokens=450,
             expected_stdout=["true", "false", "3"],
             expect="""fun main() {
    val a = "abc"
    val b = String(charArrayOf('a', 'b', 'c'))
    println(a == b)
    println(a === b)
    println(a.length)
}""",
             solution='''fun main() {
    val a = "abc"
    val b = String(charArrayOf('a', 'b', 'c'))
    println(a == b)
    println(a === b)
    println(a.length)
}''')
]


def fill() -> None:
    register(_T)
