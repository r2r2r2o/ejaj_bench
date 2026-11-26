"""terraform-u-migracja-stanu — Terraform: przeniesienie zasobu do modułu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-u-migracja-stanu", domain="terraform", difficulty=5, tags=["statyczna"],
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
             expect="Backup → moved/state mv → import → plan bez destroy → apply.")
]


def fill() -> None:
    register(_T)
