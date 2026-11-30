# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-mapowanie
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
"""nh-mapowanie — NHibernate: mapowanie i strategie pobierania

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-mapowanie", domain="nhibernate", kind="text", level=2,
             tags=["statyczna"],
             title="NHibernate: mapowanie i strategie pobierania",
             prompt=("Zapytanie o listę encji powoduje lawinę dodatkowych zapytań o każdą kolekcję "
                     "osobno. Wyjaśnij, skąd się bierze ten efekt (nazwij go), podaj dwa sposoby "
                     "usunięcia go (jeden w zapytaniu, drugi w mapowaniu) i wyjaśnij rolę "
                     "parametru grupującego pobieranie."),
             max_tokens=1000,
             evaluator=must_have([
                 [["fetch", "join fetch", "eager", "lazy=\"false\"", "not.lazyload"]],
                 [["batch", "batch-size", "batchsize"]],
                 [["n+1", "n + 1"]],
                 [["set", "bag", "collection", "kolekcj"]],
             ]),
             expect="""1) Zapytanie: `Fetch`/`JoinFetch` (albo `FetchMany` dla kolekcji) ładuje powiązania jednym SQL-em. 2) Mapowanie: `lazy="false"` dla pojedynczych asocjacji albo `batch-size` na kolekcji — NHibernate dociąga sąsiednie zbiory porcjami (kilka zapytań zamiast N). Uwaga: `JoinFetch` na dwóch kolekcjach daje iloczyn kartezjański.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: n+1, n + 1.""",
             solution="To klasyczny problem N+1. Fetch/JoinFetch w HQL albo FetchMany — jedno "
                      "zapytanie zamiast N+1. Alternatywnie "
                      "batch-size na kolekcji (dociąganie porcjami). Przy dwóch kolekcjach JoinFetch "
                      "daje produkt kartezjański — wtedy dwie osobne projekcje.")
]


def fill() -> None:
    register(_T)
