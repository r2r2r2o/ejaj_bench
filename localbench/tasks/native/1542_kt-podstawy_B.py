# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-podstawy
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""kt-podstawy — Kotlin: lista, sortowanie, sumowanie (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

KOTLIN_MAIN = '''fun main() {
    val liczby = listOf(3, 8, 1, 6, 2)
    println(liczby.sorted().joinToString(","))
    println(liczby.sum())
}
'''

_T: list[Task] = [
    Task(key="kt-podstawy", domain="kotlin", kind="kotlin", level=1,
             title="Kotlin: lista, sortowanie, sumowanie (banalne)",
             prompt=("Napisz w Kotlinie program, który dla listy `[3, 8, 1, 6, 2]` wypisze "
                     "dwie linie: elementy posortowane rosnąco, oddzielone przecinkami, "
                     "a potem ich sumę."),
             max_tokens=400,
             expected_stdout=["1,2,3,6,8", "20"],
             expect="""fun main() {
    val liczby = listOf(3, 8, 1, 6, 2)
    println(liczby.sorted().joinToString(","))
    println(liczby.sum())
}
""",
             solution=KOTLIN_MAIN)
]


def fill() -> None:
    register(_T)
