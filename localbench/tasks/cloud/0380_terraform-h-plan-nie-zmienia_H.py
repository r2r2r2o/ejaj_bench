"""terraform-h-plan-nie-zmienia — Terraform: plan pusty, a zasobów nie ma (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-h-plan-nie-zmienia", domain="terraform", difficulty=3, tags=["edge", "statyczna"],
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
