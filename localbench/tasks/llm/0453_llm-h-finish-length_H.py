# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-h-finish-length
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""llm-h-finish-length — LLM: odpowiedź ucięta przez limit

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-h-finish-length", domain="llm", level=4, tags=["edge", "statyczna"],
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
             expect="""finish_reason = length; podwyższyć limit albo kontynuować.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ucię, obcię, niepełn, przerwan.""")
]


def fill() -> None:
    register(_T)
