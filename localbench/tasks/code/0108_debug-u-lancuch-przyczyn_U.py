# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-u-lancuch-przyczyn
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
"""debug-u-lancuch-przyczyn — Debug: objaw daleko od przyczyny (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-u-lancuch-przyczyn", domain="debug", level=6, tags=["statyczna"],
             title="Debug: objaw daleko od przyczyny (ultra hard)",
             prompt=(
                 "Raport pokazuje złe liczby, ale błąd jest w zupełnie innym miejscu systemu. "
                 "Jak pracować z takim łańcuchem przyczynowym?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["przyczyn", "root cause", "źródłow", "zrodlow", "pierwotn"],
                 ["wstecz", "cofaj", "od końca", "trace", "śledź", "sledz", "linia po linii"],
                 ["dane źródłowe", "dane zrodlowe", "wejści", "wejsc", "surow", "pierwotn"],
                 ["potwierdz", "sprawdz", "weryfik", "hipotez", "eksperyment"],
                 ["zakres", "zawęzi", "zawezi", "bisect", "połow", "polow"],
                 ["test", "regresj", "zabezpiecz", "dodaj przypadek", "pokrycie"],
             ]),
             solution=(
                 "Pracować WSTECZ od OBJAWU do PRZYCZYNY ŹRÓDŁOWEJ: sprawdzić DANE ŹRÓDŁOWE na "
                 "każdym etapie (wejście → transformacja → wyjście) i znaleźć pierwsze miejsce, "
                 "gdzie wartość przestaje się zgadzać. Zawężać ZAKRES metodą połowienia (bisect) "
                 "po etapach, a każdą HIPOTEZĘ POTWIERDZAĆ eksperymentem, nie przeczuciem. Na "
                 "końcu dodać TEST REGRESYJNY, który zabezpieczy przypadek — inaczej błąd wróci."
             ),
             expect="""Od objawu wstecz do źródła, bisect po etapach, potwierdzanie hipotez, test regresyjny.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przyczyn, root cause, źródłow, zrodlow, pierwotn, dane źródłowe, dane zrodlowe, wejści, wejsc, surow, pierwotn.""")
]


def fill() -> None:
    register(_T)
