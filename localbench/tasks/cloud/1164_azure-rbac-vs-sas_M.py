"""azure-rbac-vs-sas — Azure: RBAC vs SAS

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="azure-rbac-vs-sas", domain="azure", difficulty=3, tags=STATIC,
             title="Azure: RBAC vs SAS",
             prompt=("Czym różni się kontrola dostępu RBAC od SAS w Azure Storage? Kiedy użyć "
                     "której i jakie są zagrożenia?"),
             max_tokens=900,
             evaluator=must_have([["rbac"], ["sas"], ["rol", "role", "uprawnien", "permission"]]),
             expect="RBAC przypisuje role do tożsamości (użytkownik/principal) na poziomie zasobu "
                    "i działa przez Entra ID. SAS to podpisany token z ograniczonym zakresem i "
                    "czasem — wygodny dla klientów zewnętrznych, ale wyciek tokenu = dostęp do "
                    "danych do końca ważności.")
]


def fill() -> None:
    register(_T)
