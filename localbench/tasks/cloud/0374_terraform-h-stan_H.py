# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-h-stan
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
"""terraform-h-stan — Terraform: rola pliku stanu (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-h-stan", domain="terraform", level=4, tags=["edge", "statyczna"],
             title="Terraform: rola pliku stanu (hard)",
             prompt=(
                 "Dwa zespoły pracują na tym samym kodzie Terraform, każdy trzyma stan "
                 "lokalnie. Zespół A utworzył instancję, zespół B jej nie widzi i tworzy "
                 "drugą. Wyjaśnij rolę stanu i podaj rozwiązanie."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["stan", "state", "terraform.tfstate"],
                 ["mapowanie", "odwzorow", "wiąże", "wiaze", "przypisuje", "zasób do"],
                 ["zdaln", "remote", "backend", "s3", "lock"],
                 ["blokad", "lock", "konflikt", "wyścig", "wyscig"],
             ]),
             solution=(
                 'Stan (`terraform.tfstate`) to MAPOWANIE zasobów z kodu na rzeczywiste '
                 'obiekty w chmurze + ich atrybuty. Bez wspólnego stanu każdy zespół ma '
                 'własne mapowanie, więc B nie wie o instancji A i tworzy duplikat. '
                 'Rozwiązanie: zdalny backend (S3 + DynamoDB do blokad albo Terraform Cloud) '
                 '— wspólny stan i blokada, która zapobiega równoczesnym zmianom.'
             ),
             expect="Stan = mapowanie kod→rzeczywistość; zdalny backend z blokadą.")
]


def fill() -> None:
    register(_T)
