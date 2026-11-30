# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-u-odpornosc-na-awarie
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
"""aws-u-odpornosc-na-awarie — AWS: RTO i RPO w praktyce (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-u-odpornosc-na-awarie", domain="aws", level=6, tags=["statyczna"],
             title="AWS: RTO i RPO w praktyce (ultra hard)",
             prompt=(
                 "Właściciel mówi: „mamy backup S3, więc jesteśmy bezpieczni”. Zaprojektuj "
                 "odporność na awarię z określonym RTO/RPO i wskaż, gdzie backup nie wystarcza."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["rto", "rpo", "czas odtworzenia", "utrata danych", "punkt odtworzenia"],
                 ["region", "cross-region", "inny region", "drugi region"],
                 ["dr", "disaster recovery", "pilot light", "warm standby", "active-active",
                  "odtworzenie", "przełączenie", "przelaczenie"],
                 ["infrastruktura jako kod", "iac", "terraform", "cloudformation", "odtwarzaln"],
                 ["ćwiczen", "cwiczen", "test", "dryl", "game day", "sprawdz"],
                 ["backup nie wystarcza", "backup to nie", "sam backup", "nie odtworzy", "nie wystarczy"],
             ]),
             solution=(
                 "Trzeba zacząć od RTO (jak długo może trwać odtworzenie) i RPO (ile danych można "
                 "utracić) — one wyznaczają architekturę. Backup sam nie wystarcza: nie odtworzy "
                 "konfiguracji, sieci ani sekretów, a przy RTO liczonym w minutach odtwarzanie z "
                 "kopii trwa godziny. Wzorce DR: pilot light, warm standby, active-active — "
                 "wymagają drugiego regionu i infrastruktury jako kod (Terraform/CloudFormation), "
                 "żeby środowisko dało się odtworzyć powtarzalnie. Bez ćwiczeń (game day/dryl) plan "
                 "jest teorią — RTO trzeba zmierzyć, nie założyć."
             ),
             expect="RTO/RPO → wzorzec DR w drugim regionie + IaC; backup nie odtworzy całości, ćwiczyć.")
]


def fill() -> None:
    register(_T)
