# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-h-tablica-dynamiczna
# verifier_kind=rubric_judge
# execution_requirement=none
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""vb-h-tablica-dynamiczna — VB.NET: powiększanie tablicy a kolekcja

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-h-tablica-dynamiczna", domain="vbnet", level=4, tags=["edge", "statyczna"],
             title="VB.NET: powiększanie tablicy a kolekcja",
             prompt=(
                 "Tablica ma stały rozmiar. Wyjaśnij, jak dodać do niej element i czym różni się "
                 "to od kolekcji dynamicznej."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["redim", "redim preserve"],
                 ["list(of", "kolekcj"],
                 ["kopiowan", "nowa tablica", "realokacj"],
                 ["preserve", "zachow"],
             ]),
             solution=(
                 "Dodanie elementu wymaga utworzenia NOWEJ TABLICY o większym rozmiarze i "
                 "SKOPIOWANIA zawartości — w VB służy do tego `ReDim Preserve`, które robi realokację "
                 "i KOPIOWANIE. Bez `Preserve` zawartość zostaje wyzerowana, więc to najczęstsza "
                 "pomyłka. Kolekcja dynamiczna, np. `List(Of T)`, robi to samo wewnątrz, ale "
                 "amortyzowanie (podwajanie pojemności), więc seria dodawań jest liniowa, a nie "
                 "kwadratowa. Do częstych zmian rozmiaru zawsze kolekcja, nie tablica."
             ),
             expect="""ReDim Preserve kopiuje do nowej tablicy; List(Of T) amortyzuje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kopiowan, nowa tablica, realokacj.""")
]


def fill() -> None:
    register(_T)
