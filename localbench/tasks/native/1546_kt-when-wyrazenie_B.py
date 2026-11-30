# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-when-wyrazenie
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
"""kt-when-wyrazenie — Kotlin: when jako wyrażenie

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-when-wyrazenie", domain="kotlin", kind="kotlin", level=1,
             title="Kotlin: when jako wyrażenie",
             prompt=("Napisz program z funkcją `ocena(punkty: Int): String`, która zwraca "
                     "`\"celujacy\"` dla >= 90, `\"dobry\"` dla >= 70, `\"dostateczny\"` dla >= 50, "
                     "inaczej `\"ndst\"`. Wypisz wynik dla 95 i 60, każdy w osobnej linii."),
             max_tokens=450,
             expected_stdout=["celujacy", "dostateczny"],
             kotlin_test_code='''object __LocalbenchOcenaProbe {
    @JvmStatic fun main(args: Array<String>) {
        for (n in listOf(-1, 0, 49, 50, 51, 69, 70, 71, 89, 90, 91, 100)) {
            println(ocena(n))
        }
    }
}''',
             expect="""fun ocena(punkty: Int): String = when {
    punkty >= 90 -> "celujacy"
    punkty >= 70 -> "dobry"
    punkty >= 50 -> "dostateczny"
    else -> "ndst"
}

fun main() {
    println(ocena(95))
    println(ocena(60))
}""",
             solution='''fun ocena(punkty: Int): String = when {
    punkty >= 90 -> "celujacy"
    punkty >= 70 -> "dobry"
    punkty >= 50 -> "dostateczny"
    else -> "ndst"
}

fun main() {
    println(ocena(95))
    println(ocena(60))
}''')
]


def fill() -> None:
    register(_T)
