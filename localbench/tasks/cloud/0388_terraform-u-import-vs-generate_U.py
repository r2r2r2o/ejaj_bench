"""terraform-u-import-vs-generate — Terraform: istniejąca infrastruktura do kodu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-u-import-vs-generate", domain="terraform", difficulty=5, tags=["statyczna"],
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
             expect="Import partiami + generacja konfiguracji + plan bez zmian po każdym kroku; kopia stanu.")
]


def fill() -> None:
    register(_T)
