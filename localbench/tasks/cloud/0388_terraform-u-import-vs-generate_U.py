# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-u-import-vs-generate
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
"""terraform-u-import-vs-generate — Terraform: istniejąca infrastruktura do kodu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-u-import-vs-generate", domain="terraform", level=6, tags=["statyczna"],
             title="Terraform: istniejąca infrastruktura do kodu (ultra hard)",
             prompt=(
                 "Masz 200 ręcznie utworzonych zasobów. Trzeba je objąć Terraformem. Opisz "
                 "podejście, kolejność i pułapki."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["import", "zaimportuj", "importowanie", "import block"],
                 ["config generation", "wygeneruj konfiguracj", "generate-config-out", "ściażka", "sciezka"],
                 ["jeden zasób", "po jednym", "partiami", "inkrementaln", "stopniowo"],
                 ["plan", "dry", "porównaj", "porownaj", "zero zmian", "bez zmian"],
                 ["kopia", "backup", "stan", "pull"],
                 ["ręczn", "reczn", "atrybut", "domyśln", "domysln", "tag"],
             ]),
             solution=(
                 "Podejście INKREMENTALNE, PO JEDNYM zasobie (albo małą PARTIĄ): `import` do stanu "
                 "plus wygenerowanie konfiguracji (`-generate-config-out` w Terraform ≥1.5 albo "
                 "ręcznie). Po każdym kroku `plan` ma pokazać ZERO ZMIAN — każda różnica to "
                 "atrybut, którego konfiguracja nie odwzorowuje (domyślne wartości, TAG-i, "
                 "normalizacje), i trzeba go dopisać, zanim pójdziesz dalej. Obowiązkowa KOPIA "
                 "stanu przed startem. Pułapka: import nie tworzy kodu, tylko wpis w stanie — "
                 "zostawienie tego na później daje stan bez konfiguracji, który przy następnym "
                 "`apply` zniknie."
             ),
             expect="""Import partiami + generacja konfiguracji + plan bez zmian po każdym kroku; kopia stanu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: config generation, wygeneruj konfiguracj, generate-config-out, ściażka, sciezka, ręczn, reczn, atrybut, domyśln, domysln, tag.""")
]


def fill() -> None:
    register(_T)
