# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-h-plan-nie-zmienia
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
"""terraform-h-plan-nie-zmienia — Terraform: plan pusty, a zasobów nie ma (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-h-plan-nie-zmienia", domain="terraform", level=4, tags=["edge", "statyczna"],
             title="Terraform: plan pusty, a zasobów nie ma (hard)",
             prompt=(
                 "`terraform plan` mówi „No changes”, ale w konsoli nie ma zasobów. Co się stało "
                 "i jak to sprawdzić?"
             ),
             max_tokens=900,
             # F0398: plan najpierw ODŚWIEŻA stan (czyta obiekty znane ze stanu),
             # a pusty stan przy deklarującej konfiguracji dałby '+ create', nie
             # 'No changes' — stąd grupy: mechanizm, zakres, refresh/drift oraz
             # odrzucenie tezy 'pusty stan tłumaczy objaw'.
             evaluator=must_have([
                 ["stan", "state", "tfstate", "plik stanu"],
                 ["workspace", "backend", "katalog", "zakres", "scope", "poświadczen",
                  "poswiadczen", "credentials", "profil", "konto", "zły stan", "zly stan",
                  "inny stan"],
                 ["refresh", "odśwież", "odswiez", "refresh-only", "drift", "import",
                  "state list"],
                 ["+ create", "create", "tworzenie", "nie tłumaczy", "nie tlumaczy",
                  "nie wyjaśnia", "nie wyjasnia"],
             ]),
             solution=(
                 "Plan najpierw ODŚWIEŻA stan (refresh czyta obiekty znane ze stanu) "
                 "i porównuje konfigurację z ODŚWIEŻONYM stanem. „No changes” przy "
                 "pustej konsoli to zwykle: (1) zły ZAKRES — plan w złym KATALOGU "
                 "(pusta efektywna konfiguracja), zły WORKSPACE albo BACKEND lub "
                 "poświadczenia wskazujące inny stan; sprawdź katalog, "
                 "`terraform workspace show` i konfigurację backendu; (2) wyłączony "
                 "refresh (`-refresh=false`) przy zasobach usuniętych poza "
                 "Terraformem — wtedy `terraform refresh` albo `plan -refresh-only` "
                 "pokaże DRIFT; (3) naprawdę nic nie zadeklarowano. Sam PUSTY stan "
                 "przy konfiguracji deklarującej zasoby dałby `+ create`, nie "
                 "„No changes” — więc „pusty stan” nie tłumaczy objawu."
             ),
             expect="Plan porównuje z odświeżonym stanem; sprawdź zakres (katalog/workspace backend) i drift; pusty stan sam nie tłumaczy.")
]


def fill() -> None:
    register(_T)
