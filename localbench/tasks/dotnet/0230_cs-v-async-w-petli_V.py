# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-v-async-w-petli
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
"""cs-v-async-w-petli — C#: `await` w pętli szereguje pracę (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-v-async-w-petli", domain="csharp", level=5, tags=["statyczna"],
             title="C#: `await` w pętli szereguje pracę (very hard)",
             prompt=(
                 "Pętla pobiera 100 elementów po kolei i trwa 100 sekund. Jak wykonać to "
                 "współbieżnie i jakie są ograniczenia takiego rozwiązania?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["Task.WhenAll", "WhenAll", "równolegl", "rownolegl", "wszystkie naraz"],
                 ["SemaphoreSlim", "limit", "współbieżnoś", "wspolbieznos", "throttl", "pula"],
                 ["wyjątek", "wyjatek", "AggregateException", "pierwszy", "obsłuż", "obslug"],
                 ["CancellationToken", "timeout", "anulow", "przerwa"],
                 ["DbContext", "nie jest thread-safe", "thread safe", "współdzielon", "wspoldzielon", "scoped"],
             ]),
             solution=(
                 "Zbierać zadania w listę i czekać na `Task.WhenAll` — wtedy żądania lecą "
                 "RÓWNOLEGLE, nie po kolei. Bez LIMITU WSPÓŁBIEŻNOŚCI dostawca API odpowie 429, "
                 "więc trzeba `SemaphoreSlim` (pula). Gdy padnie kilka zadań, `WhenAll` rzuca "
                 "tylko PIERWSZY wyjątek, resztę trzeba przejrzeć z `AggregateException`. "
                 "Przerwanie: `CancellationToken` z timeoutem. Pułapka: `DbContext` NIE JEST "
                 "thread-safe i jest SCOPE-owany — współdzielony między równoległe zadania sypie "
                 "się, więc każdemu zadaniu daj osobny kontekst."
             ),
             expect="WhenAll + SemaphoreSlim + obsługa wyjątków + CancellationToken; DbContext nie współdziel.")
]


def fill() -> None:
    register(_T)
