# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-kontekst-okno
# verifier_kind=consistency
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""llm-kontekst-okno — LLM: okno kontekstu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-kontekst-okno", domain="llm", level=2, lang="pl", title="LLM: okno kontekstu",
         prompt=("Model ma okno 8k tokenów. Prompt ma 7000 tokenów, a odpowiedź ma zająć 2000 tokenów. "
                 "Co się stanie i jak to naprawić? Podaj 2 rozwiązania techniczne."),
         max_tokens=550,
         evaluator=kw([("przekroczenie", ["przekrocz", "ucięc", "uciec", "obcięc", "obciec", "nie zmieści", "nie zmiesci",
                                          "braknie", "brak miejsca", "nie starczy"]),
                       ("rozw1: chunking/streszczenie", ["chunk", "streszcz", "podziel", "skróć prompt", "skroc prompt", "rag"]),
                       ("rozw2: więcej kontekstu/krótsza odpowiedź", ["zwiększ", "zwieksz", "większ", "wieksz", "ctx", "n_ctx", "krótsz", "krotsz"])]),
         expect="Braknie miejsca: 7000+2000 > 8192, odpowiedź zostanie ucięta (albo prompt obcięty na początku). "
                "Naprawa: skrócenie/streszczenie promptu lub chunking/RAG, ewentualnie większe okno (n_ctx).")
]


def fill() -> None:
    register(_T)
