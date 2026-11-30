# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-u-lambda-domkniecie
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
"""vb-u-lambda-domkniecie — VB.NET: domknięcie pętli i modyfikacja zmiennej

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-u-lambda-domkniecie", domain="vbnet", tags=["statyczna"], level=6,
             title="VB.NET: domknięcie pętli i modyfikacja zmiennej",
             prompt=(
                 "W pętli `For i As Integer = 1 To 3` tworzysz trzy lambdy `Sub() Console.WriteLine(i)` "
                 "i wywołujesz je po zakończeniu pętli. Powiedz, co zostanie wypisane i dlaczego "
                 "wynik zależy od języka."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["domknięc", "closure", "przechwyt"],
                 ["4", "cztery"],
                 ["jej zakończeniu", "po pętli", "wszystkie tę samą"],
                 ["kopia", "nowa zmienna", "każdej iteracji", "per iteration"],
                 ["c#", "java", "inny język", "różni"],
                 ["zmienn", "shared", "wspóln"],
             ]),
             solution=(
                 "Lambdy tworzą DOMKNIĘCIE (closure) i przechwytują ZMIENNĄ, nie jej wartość. "
                 "Ponieważ VB.NET trzyma jedną zmienną sterującą pętlą, po jej zakończeniu ma ona "
                 "wartość 4 — więc wszystkie trzy lambdy wypiszą to samo: 4. Wynik zależy od "
                 "języka: C# od wersji 5 tworzy dla `foreach` KOPIĘ per iteracja i wypisałby 1, 2, "
                 "3, a Java ma podobnie zmienną efektywnie finalną. W VB rozwiązanie to lokalna "
                 "kopia w ciele pętli (`Dim j = i`) — każda iteracja dostaje własną ZMIENNĄ, "
                 "więc lambdy przechwytują różne obiekty."
             ),
             expect="""Wypisze 4,4,4 — domknięcie trzyma zmienną, nie wartość; kopia w ciele pętli.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: 4, cztery, jej zakończeniu, po pętli, wszystkie tę samą, c#, java, inny język, różni.""")
]


def fill() -> None:
    register(_T)
