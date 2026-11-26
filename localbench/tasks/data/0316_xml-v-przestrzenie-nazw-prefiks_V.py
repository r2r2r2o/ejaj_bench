"""xml-v-przestrzenie-nazw-prefiks — XML: prefiks a URI przestrzeni nazw (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-v-przestrzenie-nazw-prefiks", domain="xml", difficulty=4, tags=["statyczna"],
             title="XML: prefiks a URI przestrzeni nazw (very hard)",
             prompt=(
                 "Ten sam dokument raz parsuje się poprawnie, raz nie — zależy, czy query używa "
                 "prefiksu `ns:` czy nie. Wyjaśnij rolę prefiksu i URI."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['alias', 'skrót', 'skrot'],
                 ['uri', 'namespace uri', 'identyfikator przestrzeni'],
                 ['równoważn', 'rownowazn', 'to samo znaczenie', 'ten sam uri'],
                 ['xmlns', 'deklaracj', 'zadeklarow'],
                 ['mapować prefiks', 'mapowac prefiks', 'mapowanie prefiksu', 'prefiks w zapytaniu'],
             ]),
             solution=(
                 "W przestrzeniach nazw znaczenie ma URI, nie PREFIKS. Prefiks to tylko ALIAS "
                 "zadeklarowany przez `xmlns:ns=\"...\"`; ten sam URI pod innym prefiksem jest "
                 "RÓWNOWAŻNY. Dlatego zapytanie z prefiksem działa tylko wtedy, gdy prefiks jest "
                 "zadeklarowany w kontekście zapytania — a dokument może używać dowolnego prefiksu "
                 "albo domyślnego `xmlns`. Najbezpieczniej mapować prefiks w zapytaniu na URI."
             ),
             expect="Znaczenie ma URI, prefiks to alias; brak deklaracji = brak dopasowania.")
]


def fill() -> None:
    register(_T)
