# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-u-linq-odroczone
# verifier_kind=consistency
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
"""vb-u-linq-odroczone — VB.NET: odroczone wykonanie LINQ

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-u-linq-odroczone", domain="vbnet", tags=["statyczna"], level=6,
             title="VB.NET: odroczone wykonanie LINQ",
             prompt=(
                 "Zapytanie zwraca za każdym razem inne wyniki, choć programista nie zmienił danych "
                 "w swoim mniemaniu. Wyjaśnij mechanizm i konsekwencje."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["odroczon", "deferred", "leniw"],
                 ["enumeracj", "iteracj", "foreach"],
                 ["tolist", "toarray", "materializacj"],
                 ["domknięc", "closure", "przechwyt"],
                 ["modyfikacj", "wielokrotn"],
                 ["ienumerable", "zapytani"],
             ]),
             solution=(
                 "Zapytanie LINQ jest ODROCZONE: deklaracja buduje tylko plan, a wykonanie następuje "
                 "przy ENUMERACJI (pierwsze `For Each`, `Count`, `ToList`). Jeśli więc źródło "
                 "zmieni się między iteracjami — także przez DOMKNIĘCIE przechwytujące zmienną "
                 "modyfikowaną w pętli — każde przejście da inny wynik. Konsekwencje: kosztowna "
                 "operacja wykonuje się WIELOKROTNIE, a wynik może być niespójny. Rozwiązanie: "
                 "MATERIALIZACJA przez `ToList`/`ToArray` w miejscu, gdzie chcesz migawkę. Typ "
                 "wyniku to `IEnumerable`, który właśnie tę właściwość koduje w sygnaturze."
             ),
             expect="Deferred execution przy enumeracji; ToList robi migawkę; domknięcia pułapką.")
]


def fill() -> None:
    register(_T)
