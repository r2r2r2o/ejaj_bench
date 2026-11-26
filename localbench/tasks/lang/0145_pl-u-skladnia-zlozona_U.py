"""pl-u-skladnia-zlozona — Polski: rodzaje zdań złożonych (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-u-skladnia-zlozona", domain="polski", difficulty=5, tags=["statyczna"],
             title="Polski: rodzaje zdań złożonych (ultra hard)",
             prompt=(
                 "Rozbierz zdanie: „Powiedział, że przyjdzie, gdy skończy pracę, ale nie wiedział, "
                 "czy zdąży”. Wskaż typy zdań podrzędnych i relacje."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["dopełnieniow", "dopelnieniow", "dopełnieniowe", "dopelnieniowe"],
                 ["okolicznikow", "okolicznikowe", "czasow", "czasowe"],
                 ["współrzędn", "wspolrzedn", "współrzędnie", "wspolrzednie"],
                 ["przeciwstawien", "przeciwstawn", "ale", "kontrast"],
                 ["podrzędn", "podrzedn", "nadrzędn", "nadrzedn"],
                 ["zdanie złożone", "wielokrotnie złożone", "wielokrotnie zlozone"],
             ]),
             solution=(
                 "To zdanie WIELOKROTNIE ZŁOŻONE. „że przyjdzie” to zdanie DOPEŁNIENIOWE (odpowiada "
                 "na „co powiedział?”). „gdy skończy pracę” to OKOLICZNIKOWE CZASOWE (odpowiada "
                 "na „kiedy?”). „ale nie wiedział…” łączy się WSPÓŁRZĘDNIE PRZECIWSTAWNIE z "
                 "poprzedzającym (kontrast przez `ale`). „czy zdąży” to kolejne DOPEŁNIENIOWE "
                 "(od „nie wiedział”). Relacja: dwa zdania PODRZĘDNE wiszą przy swoich "
                 "NADRZĘDNYCH, a całość spina spójnik współrzędny."
             ),
             expect="Dopełnieniowe + okolicznikowe czasowe + współrzędne przeciwstawne; wielokrotnie złożone.")
]


def fill() -> None:
    register(_T)
