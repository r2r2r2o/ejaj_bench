# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-v-import-drift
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
"""terraform-v-import-drift — Terraform: import a drift (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-v-import-drift", domain="terraform", level=5, tags=["statyczna"],
             title="Terraform: import a drift (very hard)",
             prompt=(
                 "Zasób powstał ręcznie w konsoli AWS. Chcesz go objąć Terraformem.\n"
                 "a) Jak to zrobić (nazwa komendy)?\n"
                 "b) Co stanie się przy `apply` zaraz po imporcie, jeśli konfiguracja "
                 "różni się od rzeczywistości?\n"
                 "c) Czym jest drift i jak go wykryć?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["import", "terraform import"],
                 ["plan", "zaplanuj", "różnic", "roznic", "zmian"],
                 ["odtworzy", "zmieni", "przywróci", "przywroci", "nadpisze", "usunie"],
                 ["drift", "rozjazd", "odchyleni"],
                 ["plan", "-detailed-exitcode", "refresh", "wykry"],
             ]),
             solution=(
                 'a) `terraform import <adres> <id>` (albo blok `import` w kodzie).\n'
                 'b) Import tylko DODAJE zasób do stanu — nie tworzy konfiguracji. Jeśli '
                 'kod nie odpowiada rzeczywistości, `terraform plan` pokaże różnice, a '
                 '`apply` je WYRÓWNA: zmieni lub ODTWORZY zasób zgodnie z kodem '
                 '(potencjalnie niszcząc ręczne ustawienia).\n'
                 'c) Drift to rozjazd między stanem a rzeczywistością (ktoś zmienił coś '
                 'poza Terraformem). Wykrycie: `terraform plan` (odświeża stan), '
                 '`-detailed-exitcode` w CI (kod 2 = są zmiany), regularny `refresh`.'
             ),
             expect="""terraform import; plan pokaże różnice, apply wyrówna; drift wykrywa plan/refresh.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: odtworzy, zmieni, przywróci, przywroci, nadpisze, usunie.""")
]


def fill() -> None:
    register(_T)
