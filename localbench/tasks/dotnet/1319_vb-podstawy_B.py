# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-podstawy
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
"""vb-podstawy — Visual Basic .NET: składnia podstaw (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-podstawy", domain="vbnet", kind="text", level=1,
             tags=["statyczna"],
             title="Visual Basic .NET: składnia podstaw (banalne)",
             prompt=("Napisz w VB.NET funkcję, która przyjmuje listę liczb całkowitych i zwraca ich "
                     "sumę parzystych. Wspomnij, czym różni się `Dim` od `Dim ... As Integer` "
                     "przy `Option Strict`."),
             max_tokens=600,
             evaluator=must_have([
                 [["function", "funkcja"]],
                 [["for each", "foreach", "for "]],
                 [["mod", "modulo"]],
                 [["option strict", "optionstrict"]],
                 [["as integer", "typ", "deklaracj"]],
             ]),
             expect="Function SumaParzystych(liczby As IEnumerable(Of Integer)) As Integer ... For Each "
                    "n In liczby ... If n Mod 2 = 0 Then suma += n. `Dim x` bez typu to Object "
                    "(późne wiązanie) — z Option Strict On jest to błąd/wymaga jawnej konwersji; "
                    "`Dim x As Integer` daje wczesne wiązanie i sprawdzanie typów.",
             solution="Function SumaParzystych(liczby As IEnumerable(Of Integer)) As Integer\n"
                      "    Dim suma As Integer = 0\n    For Each n In liczby\n"
                      "        If n Mod 2 = 0 Then suma += n\n    Next\n    Return suma\nEnd Function\n\n"
                      "Dim x bez typu = Object (późne wiązanie); Option Strict On wymusza jawne typy.")
]


def fill() -> None:
    register(_T)
