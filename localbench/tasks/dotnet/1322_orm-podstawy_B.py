# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-podstawy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""orm-podstawy — ORM: co robi i kiedy go nie używać (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-podstawy", domain="orm", kind="text", level=1,
             tags=["statyczna"],
             title="ORM: co robi i kiedy go nie używać (banalne)",
             prompt=("Czym jest ORM? Podaj dwie korzyści i dwa przypadki, w których lepiej napisać "
                     "surowy SQL."),
             max_tokens=650,
             evaluator=must_have([
                 [["mapowan", "mapuje", "obiekt", "tabel"]],
                 [["sql", "zapytan"]],
                 [["wydajn", "koszt", "n+1", "wolno"]],
                 [["raport", "agregac", "bulk", "masow", "zlozon", "złożon"]],
             ]),
             expect="ORM mapuje wiersze tabel na obiekty i generuje SQL. Korzyści: mniej boilerplate, "
                    "przenośność, migracje, bezpieczeństwo (parametry). Kiedy surowy SQL: raporty z "
                    "agregacjami i oknami, operacje masowe (bulk), trudne plany zapytań i miejsca, "
                    "gdzie ORM generuje N+1.",
             solution="ORM mapuje obiekty ↔ tabele i generuje SQL: mniej ręcznego kodu, parametryzacja, "
                      "migracje. Surowy SQL lepszy przy raportach z agregacjami, bulk-insertach i "
                      "tam, gdzie ORM robi N+1 albo generuje zły plan.")
]


def fill() -> None:
    register(_T)
