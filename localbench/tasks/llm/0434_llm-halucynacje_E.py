# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-halucynacje
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""llm-halucynacje — LLM: halucynacje

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-halucynacje", domain="llm", level=2, lang="pl", title="LLM: halucynacje",
         prompt=("Wyjaśnij mechanizm powstawania halucynacji w LLM (1 zdanie) i podaj 3 praktyczne sposoby "
                 "ograniczania ich w aplikacji."),
         max_tokens=450,
         evaluator=kw([("mechanizm", ["statystyczn", "prawdopodob", "przewiduj", "następny token", "nastepny token",
                                      "nie ma wiedzy", "nie wie", "luka"]),
                       ("sposób 1", ["rag", "kontekst", "źródł", "zrodl", "cytat", "citation"]),
                       ("sposób 2", ["temperatur", "temp", "greedy", "decoding", "próbkowan", "probkowan"]),
                       ("sposób 3", ["walidac", "sprawdz", "weryfik", "test", "guardrail", "ewaluac", "abstynenc"])]),
         expect="Model przewiduje najbardziej prawdopodobny token, a nie sprawdza faktów — przy lukach w wiedzy "
                "generuje plausible brzmiące bzdury. Ograniczanie: RAG z cytowaniem źródeł, niska temperatura/"
                "greedy, walidacja odpowiedzi + instrukcja abstynencji („nie wiem, gdy brak danych”).")
]


def fill() -> None:
    register(_T)
