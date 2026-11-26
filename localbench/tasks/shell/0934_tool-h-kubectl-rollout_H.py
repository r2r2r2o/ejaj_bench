"""tool-h-kubectl-rollout — Narzędzia: wdrożenie utknęło

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-h-kubectl-rollout", domain="narzedzia", difficulty=3, tags=["edge", "statyczna"],
             title="Narzędzia: wdrożenie utknęło",
             prompt=(
                 "Po zmianie obrazu nowe pody nie wstają, a stare dalej działają. Opisz kolejność "
                 "diagnostyki i rolę sond."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["describe", "opis zasobu", "zdarzeni"],
                 ["log", "logi"],
                 ["probe", "sond", "readiness", "liveness"],
                 ["imagepull", "pull", "rejestr", "obraz"],
                 ["status", "rollout", "get"],
             ]),
             solution=(
                 "Kolejność: `rollout status` pokazuje, czy wdrożenie utknęło i na którym etapie; "
                 "`describe` poda ZDARZENIA z sekcji eventów (najczęściej błąd ciągnięcia obrazu "
                 "albo nieudane sondy); dopiero potem `log` nowego poda. Najczęstsza przyczyna po "
                 "stronie aplikacji to sonda gotowości — pod żyje, ale nigdy nie jest READY, więc "
                 "wdrożenie wstrzymuje się, a stare repliki zostają. Druga to brak dostępu do "
                 "REJESTRU lub zły tag OBRAZU. Trzecia: limit zasobów, przez który pod nie startuje."
             ),
             expect="rollout status, describe (events), log; sonda gotowości blokuje.")
]


def fill() -> None:
    register(_T)
