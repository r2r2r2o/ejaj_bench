"""aws-v-s3-wersjonowanie-usuwanie — AWS: usunięte obiekty wciąż kosztują (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-v-s3-wersjonowanie-usuwanie", domain="aws", difficulty=4, tags=["statyczna"],
             title="AWS: usunięte obiekty wciąż kosztują (very hard)",
             prompt=(
                 "Po „wyczyszczeniu” kubełka S3 rachunek się nie zmniejszył. Wyjaśnij, co się "
                 "stało i jak faktycznie usunąć dane."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wersjonowanie", "wersj", "versioning"],
                 ["marker", "delete marker", "znacznik usunięcia", "znacznik usuniecia"],
                 ["poprzednie wersje", "starsze wersje", "wszystkie wersje", "historyczn"],
                 ["lifecycle", "cykl życia", "cykl zycia", "reguła", "regula"],
                 ["koszt", "place", "płacisz", "placi", "nadal"],
             ]),
             solution=(
                 "Kubełek ma włączone WERSJONOWANIE, więc „usunięcie” obiektu dopisało tylko "
                 "DELETE MARKER, a POPRZEDNIE WERSJE nadal leżą i są rozliczane. Trzeba usunąć "
                 "wszystkie wersje (i znaczniki) albo skonfigurować regułę LIFECYCLE, która "
                 "wyczyści stare wersje po N dniach. Dopiero wtedy KOSZT spadnie."
             ),
             expect="Delete marker + stare wersje nadal płatne; usunąć wersje lub lifecycle.")
]


def fill() -> None:
    register(_T)
