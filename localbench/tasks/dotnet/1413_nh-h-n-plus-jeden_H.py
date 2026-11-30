# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-h-n-plus-jeden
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
"""nh-h-n-plus-jeden — NHibernate: ekran listy wykonuje setki zapytań

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-h-n-plus-jeden", domain="nhibernate", level=4,
             tags=["edge", "statyczna"],
             title="NHibernate: ekran listy wykonuje setki zapytań",
             prompt=(
                 "Widok pokazujący listę z powiązanymi danymi generuje bardzo wiele zapytań — "
                 "po jednym na każdy element listy. Wyjaśnij mechanizm i podaj dwa sposoby "
                 "ograniczenia liczby zapytań."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["laz", "leniw", "lazy", "odroczon", "przy pierwszym", "przy dostępie"],
                 ["n+1", "po jednym", "osobn", "każdego elementu", "kazdego elementu", "petla", "pętla"],
                 ["zaciąg", "zaciag", "eager", "fetch", "join", "łączen", "laczen", "jednym zapytaniem"],
                 ["parti", "batch", "porcj", "wsad", "pakiet", "wielu naraz", "kilku zapytań"],
             ]),
             solution=(
                 "Powiązane dane są domyślnie ŁADOWANE LENIWIE: przy pierwszym DOSTĘPIE do "
                 "każdego elementu osobno, stąd wzorzec N+1 — jedno zapytanie na listę plus po "
                 "JEDNYM na KAŻDY element. Sposoby: (1) ZACIĄGNĄĆ powiązania jednym zapytaniem "
                 "(fetch/join) — albo kilkoma jawnie zadeklarowanymi, jeśli łączenie wielu "
                 "kolekcji naraz jest niedozwolone; (2) zgłaszać zapytania PARTIAMI (batch), "
                 "żeby ograniczyć liczbę rund. Dodatkowo: mierzyć liczbę zapytań, bo problem "
                 "nie widać w testach na małych danych; a przy stronicowaniu łączenie kolekcji "
                 "może ucinać wyniki — wtedy lepiej użyć dwóch kroków."
             ),
             expect="""Leniste ładowanie daje N+1; zaciąganie przez fetch/join albo partie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: laz, leniw, lazy, odroczon, przy pierwszym, przy dostępie.""")
]


def fill() -> None:
    register(_T)
