# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-h-stan-encji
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
"""orm-h-stan-encji — ORM: zmiana pola raz trafia do bazy, raz nie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-h-stan-encji", domain="orm", level=4,
             tags=["edge", "statyczna"],
             title="ORM: zmiana pola raz trafia do bazy, raz nie",
             prompt=(
                 "Zmiana właściwości encji pobranej z kontekstu zapisuje się sama, a w innym "
                 "miejscu ta sama zmiana ginie. Wyjaśnij, od czego zależy zapis."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["śledzi", "sledzi", "obserwuje", "śledzen", "sledzen", "zmienion", "brud"],
                 ["sesj", "scope", "jednost", "unit of work", "obszar", "trwałości"],
                 ["wysyła", "wysyla", "automatyczn", "na końcu", "przy zatwierdzeniu", "flush"],
                 ["odłączon", "odlaczon", "poza kontekst", "kopia", "nowa instancja", "stan"],
             ]),
             solution=(
                 "Encje w KONTEKŚCIE (JEDNOSTCE PRACY) są ŚLEDZONE: warstwa zapamiętuje stan pól i przy ZAPISIE "
                 "(automatycznym, przed zatwierdzeniem transakcji) wysyła aktualizacje dla "
                 "obiektów ZMIENIONYCH. Jeśli obiekt jest ZARZĄDZANY, zmiana trafia sama. W "
                 "drugim przypadku obiekt był POZA kontekstem: powstał z innego zapytania, jest "
                 "KOPIĄ albo nową INSTANCJĄ tego samego wiersza — nikt go nie ŚLEDZI, więc "
                 "zmiana GINIE. Rozwiązanie: wiedzieć, w jakim STANIE jest obiekt i pracować w "
                 "granicach kontekstu, a obiekty odłączone jawnie dołączać. Markowanie „całej "
                 "encjij jako zmienionej” działa, ale nadpisuje wszystkie kolumny — ryzykowne "
                 "przy równoczesnej edycji."
             ),
             expect="""Śledzenie w kontekście i zapis przy zatwierdzeniu; obiekt odłączony nie jest śledzony i zmiana ginie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: sesj, scope, jednost, unit of work, obszar, trwałości.""")
]


def fill() -> None:
    register(_T)
