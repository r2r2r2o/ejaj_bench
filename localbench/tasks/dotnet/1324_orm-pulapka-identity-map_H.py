"""orm-pulapka-identity-map — ORM: pułapka Identity Map i cache

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-pulapka-identity-map", domain="orm", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="ORM: pułapka Identity Map i cache",
             prompt=("Dwa zapytania w tej samej sesji ORM zwracają dokładnie ten sam obiekt "
                     "w pamięci dla tego samego rekordu. Wyjaśnij nazwę i zasadę działania wzorca, "
                     "który za to odpowiada, dlaczego dane „nie chcą się odświeżyć”, oraz jak to "
                     "obejść punktowo (bez wyłączania całego bufora)."),
             max_tokens=1000,
             evaluator=must_have([
                 [["identity map", "mapa tozsamosci", "tozsamosci", "tożsamości"]],
                 [["cache", "kesz", "pierwszego poziomu", "first level"]],
                 [["ten sam", "ta sama instancj", "tej samej instancj", "wspoldziel"]],
                 [["refresh", "expire", "nowa sesja", "cleare", "evict", "wyczysc"]],
             ]),
             expect="Identity Map trzyma w kontekście sesji jeden obiekt na dany klucz — drugie "
                    "zapytanie zwraca tę samą instancję z cache pierwszego poziomu, więc zmiany z "
                    "bazy nie są widoczne. Obejście: `Refresh`/`Reload` encji, nowa sesja/kontekst, "
                    "`Clear`/`Expire` cache albo projekcja wartości, gdy chcesz świeże dane.",
             solution="Identity Map gwarantuje jedną instancję na id w danym kontekście; ponowne "
                      "zapytanie trafia w cache pierwszego poziomu i zwraca ten sam obiekt bez "
                      "odświeżenia. Obejście: Refresh/Reload encji, nowy kontekst, wyczyszczenie "
                      "cache encji albo projekcja wartości.")
]


def fill() -> None:
    register(_T)
