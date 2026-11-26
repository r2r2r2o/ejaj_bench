"""json-u-schema-rekurencja — JSON Schema: rekurencja i cykle

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="json-u-schema-rekurencja", domain="json", difficulty=5,
             title="JSON Schema: rekurencja i cykle",
             prompt=(
                 "Schemat opisuje drzewo katalogów o nieograniczonej głębokości. Opisz, jak wyrazić "
                 "taką strukturę, i jakie problemy sprawiają walidatory przy takich dokumentach."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["$ref", "$defs", "definitions"],
                 ["rekurencyjn", "self-referenc", "odwołanie do samego"],
                 ["stos", "przepełnien", "nieskończon", "głębokoś"],
                 ["kotwic", "$anchor", "$id"],
                 ["cykl", "circular"],
                 ["walidator", "walidacj"],
             ]),
             solution=(
                 "Rekurencję wyraża się przez `$ref` do definicji w `$defs`: węzeł ma pole potomne "
                 "będące tablicą odwołań do samego siebie, więc schemat jest rekurencyjny, a nie "
                 "kopiowany w głąb. Przy dużych projektach używa się `$id` i `$anchor` w miejsce "
                 "długich ścieżek. Nieograniczona głębokość to ryzyko: walidator schodzi "
                 "rekurencyjnie i może przepełnić stos, a dokument z cyklem nie da się bezpiecznie "
                 "obejść. Dlatego walidatory nakładają limit głębokości, wykrywają cykle i zwracają "
                 "błąd walidacji zamiast zapętlenia."
             ),
             expect="$ref/$defs do samego siebie; limit głębokości i wykrywanie cykli.")
]


def fill() -> None:
    register(_T)
