# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-h-stringbuilder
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
"""vb-h-stringbuilder — VB.NET: sklejanie napisów w pętli

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-h-stringbuilder", domain="vbnet", level=4, tags=["edge", "statyczna"],
             title="VB.NET: sklejanie napisów w pętli",
             prompt=(
                 "Metoda dokleja pięćdziesiąt tysięcy krótkich napisów operatorem `&`. Wyjaśnij, "
                 "dlaczego to wolne, i podaj poprawkę."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["stringbuilder"],
                 ["nowy napis", "alokacj", "kopiowan", "niezmienn"],
                 ["append", "dołącz"],
                 ["kwadratow", "o(n^2)", "złożonoś"],
             ]),
             solution=(
                 "Napis w .NET jest NIEZMIENNY, więc każde `&` tworzy NOWY NAPIS i kopiuje całą "
                 "dotychczasową treść — n-ta iteracja kopiuje n znaków, co sumarycznie daje "
                 "złożoność KWADRATOWĄ i lawinę ALOKACJI obciążających GC. Poprawka: "
                 "`StringBuilder` z metodą `APPEND` i jednym `ToString()` na końcu — bufor rośnie "
                 "amortyzowanie, a kopia powstaje raz. Jeśli z góry znasz przybliżony rozmiar, podaj "
                 "pojemność w konstruktorze."
             ),
             expect="Napis niezmienny, więc O(n^2); StringBuilder.Append.")
]


def fill() -> None:
    register(_T)
