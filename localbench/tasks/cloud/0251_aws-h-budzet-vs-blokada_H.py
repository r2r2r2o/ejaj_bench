# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-h-budzet-vs-blokada
# verifier_kind=consistency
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
"""aws-h-budzet-vs-blokada — AWS: budżet (budget) a blokada konta (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-h-budzet-vs-blokada", domain="aws", level=4, tags=["edge", "statyczna"],
             title="AWS: budżet (budget) a blokada konta (hard)",
             prompt=(
                 "Wdrożyłeś alert budżetowy na 100 USD i przy 120 USD nic się nie stało — nikt "
                 "nie dostał nawet maila. Wyjaśnij, jak działa AWS Budgets i czego się po nim "
                 "spodziewać."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["budżet nie zatrzymuje", "nie zatrzymuje zasobów", "budżet tylko alarmuje",
                  "sam nie blokuje", "nie wyłącza"],
                 ["sns", "powiadomien", "e-mail", "maila", "subskrypcj"],
                 ["opóźnien", "opoznien", "do 24 godzin", "raz na dobę", "nie w czasie rzeczywistym",
                  "co kilka godzin"],
                 ["budget action", "budget actions", "akcj", "zatrzymanie instancji", "action"],
             ]),
             solution=(
                 "AWS Budgets sam nie zatrzymuje zasobów — budżet tylko alarmuje, i to dopiero po "
                 "wysłaniu powiadomienia przez SNS (trzeba mieć subskrypcję, inaczej mail nie "
                 "przyjdzie). Dane o kosztach są opóźnione o dobę, więc alert nie jest w czasie "
                 "rzeczywistym. Realną blokadę dają dopiero Budget Actions (akcja na próg), ale i "
                 "one działają z opóźnieniem."
             ),
             expect="Budgets alarmuje przez SNS, dane dobowe; blokuje dopiero Budget Action.")
]


def fill() -> None:
    register(_T)
