# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-null-safety
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""kt-null-safety — Kotlin: null safety i Elvis

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-null-safety", domain="kotlin", kind="kotlin", level=2,
             title="Kotlin: null safety i Elvis",
             prompt=("Napisz program, który dla `val a: String? = null` oraz `val b: String? = \"kot\"` "
                     "wypisze dwie linie: długość `a` z użyciem bezpiecznego wywołania i wartością "
                     "zastępczą `-1`, potem długość `b` (bez wartości zastępczej, ale z typem nie-null)."),
             max_tokens=700,
             expected_stdout=["-1", "3"],
             expect="""fun main() {
    val a: String? = null
    val b: String? = "kot"
    println(a?.length ?: -1)
    println(requireNotNull(b).length)
}""",
             solution='''fun main() {
    val a: String? = null
    val b: String? = "kot"
    println(a?.length ?: -1)
    println(requireNotNull(b).length)
}''')
]


def fill() -> None:
    register(_T)
