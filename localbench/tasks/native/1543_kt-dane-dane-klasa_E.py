# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-dane-dane-klasa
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
"""kt-dane-dane-klasa — Kotlin: data class i filtrowanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-dane-dane-klasa", domain="kotlin", kind="kotlin", level=2,
             title="Kotlin: data class i filtrowanie",
             prompt=("Napisz program w Kotlinie: `data class Produkt(val nazwa: String, val cena: Double)`, "
                     "lista trzech produktów (chleb 4.5, maslo 7.25, mleko 3.0). Wypisz nazwy tych, "
                     "których cena jest większa niż 4.0 — jedna linia, oddzielone przecinkami, "
                     "w kolejności z listy."),
             max_tokens=450,
             expected_stdout=["chleb,maslo"],
             expect="""data class Produkt(val nazwa: String, val cena: Double)

fun main() {
    val produkty = listOf(
        Produkt("chleb", 4.5),
        Produkt("maslo", 7.25),
        Produkt("mleko", 3.0)
    )
    println(produkty.filter { it.cena > 4.0 }.joinToString(",") { it.nazwa })
}""",
             solution='''data class Produkt(val nazwa: String, val cena: Double)

fun main() {
    val produkty = listOf(
        Produkt("chleb", 4.5),
        Produkt("maslo", 7.25),
        Produkt("mleko", 3.0)
    )
    println(produkty.filter { it.cena > 4.0 }.joinToString(",") { it.nazwa })
}''')
]


def fill() -> None:
    register(_T)
