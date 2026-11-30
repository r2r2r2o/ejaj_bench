# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-h-dimension-degenerate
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
"""olap-h-dimension-degenerate — OLAP: wymiar zdegenerowany (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-h-dimension-degenerate", domain="olap", level=4, tags=["edge", "statyczna"],
             title="OLAP: wymiar zdegenerowany (hard)",
             prompt=(
                 "W tabeli faktów jest kolumna `numer_zamowienia`, której nie ma w żadnym wymiarze. "
                 "Jak to się nazywa i czy to błąd?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['zdegenerowan', 'degenerate'],
                 ['w tabeli faktów', 'w tabeli faktow', 'klucz transakcji w fakcie', 'numer w fakcie'],
                 ['nie jest błędem', 'nie jest bledem', 'poprawna praktyka', 'poprawną praktyką', 'normalne'],
                 ['brak atrybutów', 'brak atrybutow', 'bez atrybutów', 'bez atrybutow', 'tylko klucz'],
             ]),
             solution=(
                 "To wymiar zdegenerowany (degenerate dimension): klucz biznesowy transakcji trzymany "
                 "bezpośrednio w tabeli faktów, bez osobnej tabeli wymiaru. To nie jest błąd: "
                 "poprawna praktyka, bo to wymiar bez atrybutów: brak atrybutów poza numerem. "
                 "Osobna tabela dodałaby join bez korzyści."
             ),
             expect="""Wymiar zdegenerowany — poprawna praktyka, bo brak atrybutów poza kluczem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: w tabeli faktów, w tabeli faktow, klucz transakcji w fakcie, numer w fakcie.""")
]


def fill() -> None:
    register(_T)
