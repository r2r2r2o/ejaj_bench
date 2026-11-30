# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-h-iam-polityka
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
"""aws-h-iam-polityka — AWS: jawna odmowa i kolejność oceny IAM (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-h-iam-polityka", domain="aws", level=4, tags=["edge", "statyczna"],
             title="AWS: jawna odmowa i kolejność oceny IAM (hard)",
             prompt=(
                 "Tożsamość ma politykę zezwalającą na `s3:*`. Dołączono do niej drugi "
                 "mechanizm, który dopuszcza wyłącznie `s3:GetObject`, a na poziomie "
                 "całej organizacji obowiązuje zakaz usuwania obiektów.\n"
                 "Czy `s3:DeleteObject` się powiedzie? Uzasadnij, wymieniając warstwy "
                 "i nazywając je po imieniu."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["nie powiedzie", "nie uda", "odmow", "zabronion", "blok"],
                 ["permissions boundar", "granica uprawnie", "granica uprawnien"],
                 ["scp", "service control polic", "polityka organizacji", "organizacji"],
                 ["jawna odmowa", "explicit deny", "deny ma priorytet", "deny wygrywa"],
             ]),
             solution=(
                 'NIE. Działają trzy warstwy: (1) polityka tożsamości zezwala, ale '
                 '(2) permissions boundary dopuszcza TYLKO `s3:GetObject`, więc Delete '
                 'wypada poza granicę — a (3) SCP dodatkowo daje jawną odmowę, która ma '
                 'najwyższy priorytet. Wynik: dostęp zabroniony (jawna odmowa wygrywa '
                 'z każdym zezwoleniem).'
             ),
             expect="""Nie — boundary nie dopuszcza Delete, a jawna odmowa SCP ma pierwszeństwo.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: permissions boundar, granica uprawnie, granica uprawnien.""")
]


def fill() -> None:
    register(_T)
