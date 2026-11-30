# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-h-mutacja-listy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""debug-h-mutacja-listy — Debug: mutacja listy podczas iteracji (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-h-mutacja-listy", domain="debug", level=4, tags=["edge", "statyczna"],
             title="Debug: mutacja listy podczas iteracji (hard)",
             prompt=(
                 "Kod: `for x in lista: if x < 0: lista.remove(x)` pomija część "
                 "ujemnych elementów.\n"
                 "a) Dlaczego?\n"
                 "b) Podaj dwie poprawki.\n"
                 "c) Dlaczego to nie jest błąd interpretera?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["indeks", "index", "przesuw", "przesun"],
                 ["lista składan", "list comprehension", "kopi", "[:]", "filtruj"],
                 ["iterator", "iterator", "wskaźnik", "wskaznik"],
                 ["zachowanie", "zgodne", "specyfikacj", "oczekiwan"],
             ]),
             solution=(
                 'a) Usunięcie elementu przesuwa pozostałe w lewo, a iterator trzyma '
                 'indeks — następny element „przeskakuje” niezauważony.\n'
                 'b) Poprawki: (1) iterować po kopii `for x in lista[:]`, (2) zbudować '
                 'nową listę: `lista = [x for x in lista if x >= 0]` (albo `filter`).\n'
                 'c) To nie błąd interpretera — zachowanie jest zgodne ze specyfikacją: '
                 'iterator przesuwa indeks, a usunięcie przesuwa elementy listy w lewo. '
                 'Dlatego można przewidzieć, które elementy zostaną pominięte.'
             ),
             expect="""Przesunięcie indeksów; kopia albo list comprehension.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: iterator, iterator, wskaźnik, wskaznik, zachowanie, zgodne, specyfikacj, oczekiwan.""")
]


def fill() -> None:
    register(_T)
