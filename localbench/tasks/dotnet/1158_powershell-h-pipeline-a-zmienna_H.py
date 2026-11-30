# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=powershell-h-pipeline-a-zmienna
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
"""powershell-h-pipeline-a-zmienna — PowerShell: potok a zmienna (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='powershell-h-pipeline-a-zmienna', domain='powershell', level=4, tags=["edge", "statyczna"],
             title='PowerShell: potok a zmienna (H)',
             prompt='W PowerShell 7 przypisujemy $x = Get-Process z filtrem dającym zero, jeden lub wiele wyników. Jaki kształt ma $x i jak zapewnić tablicę?',
             max_tokens=900,
             evaluator=must_have([
                 ['jeden obiekt', 'jednym obiekcie', 'pojedyncz', 'nie tablic'],
                 ['.count na', 'właściwość count', 'wlasciwosc count'],
                 ['@(...)', '@(get-process', 'wymuś tablicę', 'wymus tablice'],
                 ['foreach', 'foreach-object', 'petl', 'pętli'],
             ]),
             solution='W PowerShell 7 brak wyników daje $null, jeden obiekt pozostaje skalarem, a wiele tworzy tablicę. Właściwość Count na typowym pojedynczym obiekcie Get-Process wynosi 1; $x[0] i $x.ForEach(...) działają też dla takiego skalara. Foreach iteruje zarówno skalar, jak i tablicę. Gdy potrzebna jest rzeczywista tablica także dla zera lub jednego wyniku, wymuś tablicę: $x = @(Get-Process -Name nazwa).',
             expect="""Zero wyników to $null, jeden to skalar, wiele to tablica; @(...) wymusza tablicę. W PowerShell 7 scalar Count, [0] i ForEach działają.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: jeden obiekt, jednym obiekcie, pojedyncz, nie tablic, .count na, właściwość count, wlasciwosc count.""")
]


def fill() -> None:
    register(_T)
