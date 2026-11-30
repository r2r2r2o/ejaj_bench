# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-v-stan-zdalny-blokada
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""terraform-v-stan-zdalny-blokada — Terraform: dwie osoby, jeden stan (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-v-stan-zdalny-blokada", domain="terraform", level=5, tags=["statyczna"],
             title="Terraform: dwie osoby, jeden stan (very hard)",
             prompt=(
                 "Dwóch inżynierów uruchamia `apply` w tej samej chwili i jeden nadpisuje zmiany "
                 "drugiego. Jak temu zapobiec w praktyce?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zdalny", "remote backend", "backend", "s3", "chmura"],
                 ["blokad", "lock", "blokada", "dynamodb", "lease"],
                 ["stan lokaln", "lokalny stan", "lokalnym pliku", "nie lokalnie", "nie trzymaj lokalnie"],
                 ["współdziel", "wspoldziel", "jeden stan", "jedno źródło", "jedno zrodlo"],
                 ["potwierdzen", "zatwierdzen", "review", "pipeline", "ci", "automat"],
             ]),
             solution=(
                 "Problem to brak współdzielonego stanu: każdy ma swój STAN LOKALNY i ostatni "
                 "zapis wygrywa. Rozwiązanie: ZDALNY backend (np. S3 + DynamoDB, Terraform Cloud) "
                 "jako JEDNO ŹRÓDŁO stanu, z BLOKADĄ (lock/lease) — drugi `apply` czeka lub "
                 "odmawia. Dodatkowo zmiany idą przez PIPELINE z REVIEW, więc `apply` nie jest "
                 "uruchamiane z laptopa."
             ),
             expect="""Zdalny backend + blokada + apply w CI z review.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: stan lokaln, lokalny stan, lokalnym pliku, nie lokalnie, nie trzymaj lokalnie, współdziel, wspoldziel, jeden stan, jedno źródło, jedno zrodlo.""")
]


def fill() -> None:
    register(_T)
