# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-h-kwantyfikatory-i-zaprzeczenie
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wniosk-h-kwantyfikatory-i-zaprzeczenie — Wnioskowanie: zaprzeczenie zdania z kwantyfikatorem (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wniosk-h-kwantyfikatory-i-zaprzeczenie", domain="wnioskowanie", level=4,
             tags=["edge"],
             title="Wnioskowanie: zaprzeczenie zdania z kwantyfikatorem (H)",
             prompt=(
                 "Ktoś twierdzi: „Każdy student zna Pythona”. Kolega odpowiada: „Nieprawda, "
                 "niektórzy studenci nie znają”. Trzecia osoba dodaje: „Nieprawda, żaden student "
                 "nie zna Pythona”. Oceń oba zaprzeczenia i wskaż, które jest poprawne."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["kontrprzykład", "kontrprzyklad", "jeden student", "jednego studenta", "wystarcz"],
                 ["wystarczy", "jeden kontrprzykład", "jeden kontrprzyklad", "co najmniej jeden",
                  "istnieje", "istnieją", "istnieja"],
                 ["za mocn", "zamocn", "silniejsz", "twierdzi więcej", "twierdzi wiecej", "nie wynika"],
                 ["∀", "dla każdego", "dla kazdego", "kwantyfikator", "ogólny", "ogolny"],
                 ["∃", "negacj", "zaprzeczen", "prawa de morgana", "de morgana"],
             ]),
             solution=(
                 "Zaprzeczenie zdania „∀x: student(x) → zna(x)” to „∃x: student(x) ∧ ¬zna(x)”, "
                 "czyli zdanie drugiej osoby: NIEKTÓRZY studenci nie znają Pythona. Wystarczy "
                 "JEDEN KONTRPRZYKŁAD (jeden student, który nie zna) i zdanie ogólne upada — "
                 "zdanie drugie jest więc poprawnym zaprzeczeniem. Zdanie trzecie („żaden nie "
                 "zna”) jest ZA MOCNE: negacja zdania OGÓLNEGO nie daje zdania ogólnego w drugą "
                 "stronę, a z tego, że nie każdy zna, NIE WYNIKA, że żaden nie zna. Reguła: "
                 "zaprzeczenie KWANTYFIKATORA OGÓLNEGO (∀) daje kwantyfikator SZCZEGÓŁOWY (∃) z "
                 "zaprzeczoną treścią — prawo de MORGANA dla kwantyfikatorów. Mylenie tych dwóch "
                 "zaprzeczeń to najczęstszy błąd w rozumowaniu potocznym."
             ),
             expect="""Poprawne jest „niektórzy nie znają” (∃ + ¬); „żaden nie zna” jest za mocne; zaprzeczenie ∀ daje ∃¬, nie ∀¬.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kontrprzykład, kontrprzyklad, jeden student, jednego studenta, wystarcz, wystarczy, jeden kontrprzykład, jeden kontrprzyklad, co najmniej jeden, istnieje, istnieją, istnieja.""")
]


def fill() -> None:
    register(_T)
