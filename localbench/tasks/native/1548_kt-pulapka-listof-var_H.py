# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-pulapka-listof-var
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
"""kt-pulapka-listof-var — Kotlin: pułapka mutowalności listy

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="kt-pulapka-listof-var", domain="kotlin", kind="kotlin", level=4,
             tags=["edge", "struktury"],
             title="Kotlin: pułapka mutowalności listy",
             prompt=("Napisz program: `val a = mutableListOf(1, 2, 3)`, `val b = a`, "
                     "`b.add(4)`. Wypisz `a.size`, potem `a == b`, potem zawartość `a` "
                     "oddzieloną przecinkami. Wyjaśnij w komentarzu, dlaczego tak jest."),
             max_tokens=1150,
             expected_stdout=["4", "true", "1,2,3,4"],
             expect="""fun main() {
    val a = mutableListOf(1, 2, 3)
    val b = a          // ta sama instancja, nie kopia
    b.add(4)
    println(a.size)    // 4, bo a i b to ten sam obiekt
    println(a == b)
    println(a.joinToString(","))
}""",
             solution='''fun main() {
    val a = mutableListOf(1, 2, 3)
    val b = a          // ta sama instancja, nie kopia
    b.add(4)
    println(a.size)    // 4, bo a i b to ten sam obiekt
    println(a == b)
    println(a.joinToString(","))
}''')
]


def fill() -> None:
    register(_T)
