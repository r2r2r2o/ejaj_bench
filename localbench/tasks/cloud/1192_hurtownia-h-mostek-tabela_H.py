# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-h-mostek-tabela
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
"""hurtownia-h-mostek-tabela — Hurtownia: tabela mostkowa dla relacji wiele-do-wielu (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-h-mostek-tabela", domain="hurtownia", level=4, tags=["edge", "statyczna"],
             title="Hurtownia: tabela mostkowa dla relacji wiele-do-wielu (hard)",
             prompt=(
                 "Jeden klient ma wielu opiekunów, a jeden opiekun wielu klientów, i to z historią "
                 "przypisań. Jak zamodelować to w hurtowni i jak nie zdublować miar?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ['mostk', 'bridge', 'tabela pośredni', 'tabela posredni'],
                 ['mnoży wiersze', 'mnozy wiersze', 'zwielokrotn', 'mnożenie wierszy', 'mnozenie wierszy'],
                 ['waga', 'alokacj', 'udział', 'udzial', 'proporcj'],
                 ['zawyż', 'zawyzon', 'zawyzon', 'podwójne liczenie', 'podwojne liczenie'],
             ]),
             solution=(
                 "Relację wiele-do-wielu modeluje się tabelą mostkową (bridge) łączącą wymiary, "
                 "z historią przypisań. Kluczowy problem: dołączenie mostka mnoży wiersze faktu, "
                 "więc miary się zawyżają (podwójne liczenie). Rozwiązanie: w mostku trzymać "
                 "wagę/alokację (np. 1/n opiekunów) i nią mnożyć miarę, albo raportować "
                 "świadomie na poziomie mostka."
             ),
             expect="""Tabela mostkowa + waga alokacji; inaczej miary zawyżone.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: mnoży wiersze, mnozy wiersze, zwielokrotn, mnożenie wierszy, mnozenie wierszy.""")
]


def fill() -> None:
    register(_T)
