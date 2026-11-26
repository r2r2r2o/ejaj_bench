"""azure-h-rola-a-zakres — Azure: rola i zakres uprawnień (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-h-rola-a-zakres", domain="azure", difficulty=3,
             tags=["statyczna", "edge"],
             title="Azure: rola i zakres uprawnień (H)",
             prompt=("Użytkownik ma rolę Contributor na grupie zasobów zawierającej VM. "
                     "Po dodaniu Reader na subskrypcji w portalu widzi mniej zasobów. "
                     "Czy samo dodanie roli mogło odebrać uprawnienia? Wyjaśnij zakresy "
                     "i podaj możliwe kroki diagnostyczne."),
             max_tokens=900,
             evaluator=must_have([
                 ["dziedzicz", "w dół", "w dol"],
                 ["addytywn", "sumują", "sumuja", "nie odbiera", "nie odebra", "nie zmniejsz"],
                 ["odczyt", "read", "arm"],
                 ["deny", "filtr", "tenant", "tożsamość", "tozsamosc", "check access"],
             ]),
             solution=("Role są addytywne: dodanie Reader nie odbiera uprawnień Contributor. "
                       "Przypisania dziedziczą się w dół; Contributor na grupie daje odczyt ARM "
                       "zasobów tej grupy, w tym VM. Nie jest wymagany odczyt każdego przodka. "
                       "Sprawdź tożsamość i tenant, filtry portalu, zmiany przypisań oraz deny assignment."),
             expect="Role sumują się i dziedziczą w dół; Contributor obejmuje odczyt VM. "
                    "Sprawdź tożsamość, filtr, zmiany przypisań i deny assignment.")
]


def fill() -> None:
    register(_T)
