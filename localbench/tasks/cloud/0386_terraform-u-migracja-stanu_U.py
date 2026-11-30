# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-u-migracja-stanu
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
"""terraform-u-migracja-stanu — Terraform: przeniesienie zasobu do modułu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-u-migracja-stanu", domain="terraform", level=6, tags=["statyczna"],
             title="Terraform: przeniesienie zasobu do modułu (ultra hard)",
             prompt=(
                 "Przenosisz zasoby do modułu. Terraform chce je zniszczyć i utworzyć od nowa. "
                 "Opisz bezpieczny proces."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["moved", "block moved", "state mv", "przenieś", "przenies"],
                 ["adres", "address", "ścieżk", "sciezk", "module."],
                 ["zaimportuj", "import", "adoptuj", "przyjmij do stanu"],
                 ["plan", "sprawdź", "sprawdz", "dry", "porównaj", "porownaj"],
                 ["backup", "kopia", "kopię stanu", "kopie stanu", "pull", "zapasow"],
                 ["zniszcz", "zniszczenia", "destroy", "uniknij", "bez przebudowy"],
             ]),
             solution=(
                 "Najpierw KOPIA stanu (backup / `terraform state pull`). Potem przenosimy adresy "
                 "bez niszczenia: blok `moved` (Terraform ≥1.1) albo `terraform state mv` ze "
                 "starego ADRESU na nowy (np. `module.x.aws_s3_bucket.b`). Gdy zasób istnieje, a "
                 "nie ma go w stanie — `terraform import`. Następnie `plan` ma pokazać ZERO zmian; "
                 "każda propozycja ZNISZCZENIA oznacza zły adres i trzeba się cofnąć, a nie "
                 "zatwierdzać. Dopiero po czystym planie robimy `apply`."
             ),
             expect="""Backup → moved/state mv → import → plan bez destroy → apply.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: adres, address, ścieżk, sciezk, module..""")
]


def fill() -> None:
    register(_T)
