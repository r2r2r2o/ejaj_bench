# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-h-zapytanie-w-petli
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""orm-h-zapytanie-w-petli — ORM: lista z powiązaniami generuje setki zapytań

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-h-zapytanie-w-petli", domain="orm", level=4,
             tags=["edge", "statyczna"],
             title="ORM: lista z powiązaniami generuje setki zapytań",
             prompt=(
                 "Widok listy wykonuje tyle zapytań, ile jest wierszy plus jedno. Wyjaśnij "
                 "mechanizm i podaj dwa sposoby ograniczenia liczby zapytań."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["odroczon", "leniw", "lazy", "przy dostępie", "przy dostepie", "na żądanie", "na zadanie"],
                 ["n+1", "po jednym", "osobn", "każdego wiersza", "kazdego wiersza", "petla", "pętla"],
                 ["zaciąg", "zaciag", "jednym zapytaniem", "łączen", "laczen", "join", "include", "wczytaj razem"],
                 ["parti", "porcj", "wsad", "kilka naraz", "kilku zapytań", "pakiet"],
             ]),
             solution=(
                 "Powiązania są domyślnie ODROCZONE: ładują się PRZY DOSTĘPIE do każdego "
                 "elementu osobno, stąd wzorzec N+1 — jedno zapytanie na listę i po JEDNYM na "
                 "KAŻDY wiersz. Sposoby: (1) ZACIĄGNĄĆ powiązania razem z listą JEDNYM "
                 "zapytaniem (łączenie/wczesne wczytanie); (2) wczytywać PARTIAMI, żeby "
                 "ograniczyć liczbę rund do kilku. Dodatkowo: przy stronicowaniu łączenie "
                 "kolekcji może mnożyć wiersze i ucinać wynik — wtedy lepiej dwa kroki: "
                 "identyfikatory strony, potem dane. Miara: licznik zapytań, bo na małym zbiorze "
                 "problem jest niewidoczny."
             ),
             expect="Odroczone ładowanie daje N+1; wczesne wczytanie jednym zapytaniem albo partie.")
]


def fill() -> None:
    register(_T)
