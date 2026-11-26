"""cs-v-async-w-petli — C#: `await` w pętli szereguje pracę (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-v-async-w-petli", domain="csharp", difficulty=4, tags=["statyczna"],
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
