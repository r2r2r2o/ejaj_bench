# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-mapa-grupowanie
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
"""kt-mapa-grupowanie — Kotlin: groupBy i liczenie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-mapa-grupowanie", domain="kotlin", kind="kotlin", level=3,
             title="Kotlin: groupBy i liczenie",
             prompt=("Masz listę słów: `[\"ala\", \"kot\", \"ala\", \"pies\", \"kot\", \"ala\"]`. "
                     "Wypisz pary `slowo=liczba` posortowane malejąco po liczbie, a przy równej "
                     "liczbie rosnąco po słowie — jedna linia, oddzielona spacjami."),
             max_tokens=500,
             expected_stdout=["ala=3 kot=2 pies=1"],
             expect="""fun main() {
    val slowa = listOf("ala", "kot", "ala", "pies", "kot", "ala")
    val wynik = slowa.groupingBy { it }.eachCount()
        .entries
        .sortedWith(compareByDescending<Map.Entry<String, Int>> { it.value }.thenBy { it.key })
        .joinToString(" ") { "${it.key}=${it.value}" }
    println(wynik)
}""",
             solution='''fun main() {
    val slowa = listOf("ala", "kot", "ala", "pies", "kot", "ala")
    val wynik = slowa.groupingBy { it }.eachCount()
        .entries
        .sortedWith(compareByDescending<Map.Entry<String, Int>> { it.value }.thenBy { it.key })
        .joinToString(" ") { "${it.key}=${it.value}" }
    println(wynik)
}''')
]


def fill() -> None:
    register(_T)
