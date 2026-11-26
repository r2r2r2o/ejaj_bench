"""llm-h-finish-length — LLM: odpowiedź ucięta przez limit

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-h-finish-length", domain="llm", difficulty=3, tags=["edge", "statyczna"],
             title="LLM: odpowiedź ucięta przez limit",
             prompt=(
                 "Odpowiedź urywa się w połowie zdania, a w metadanych widać, że model przestał "
                 "generować nie z własnej woli. Jakie pole to zdradza i co zrobić w aplikacji?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["finish_reason", "finishreason", "stop_reason"],
                 ["length", "max_tokens"],
                 ["ucię", "obcię", "niepełn", "przerwan"],
                 ["kontynuuj", "kolejne wywołanie", "podziel", "podwyż", "stream"],
             ]),
             solution=(
                 "Zdradza to `finish_reason` (w API OpenAI) albo `stop_reason`: wartość `length` "
                 "znaczy, że model dobił do limitu `max_tokens`, a nie zakończył wypowiedzi. "
                 "Aplikacja nie może takiej odpowiedzi pokazać jako kompletnej. Rozwiązania: "
                 "podwyższyć limit, podzielić zadanie na kroki, a przy streamingu wysłać kolejne "
                 "wywołanie z dotychczasową treścią (kontynuacja). Odpowiedź jest ucięta także "
                 "wtedy, gdy tekst kończy się w środku zdania."
             ),
             expect="finish_reason = length; podwyższyć limit albo kontynuować.")
]


def fill() -> None:
    register(_T)
