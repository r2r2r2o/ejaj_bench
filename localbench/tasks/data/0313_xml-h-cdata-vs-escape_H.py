"""xml-h-cdata-vs-escape — XML: CDATA a encje (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-h-cdata-vs-escape", domain="xml", difficulty=3, tags=["edge", "statyczna"],
             title="XML: CDATA a encje (hard)",
             prompt=(
                 "Masz wstawić do XML fragment HTML z tagami (z `<` i `&` w treści). Opisz dwie "
                 "dostępne techniki i różnicę w zachowaniu parsera."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ['cdata', 'blok cdata'],
                 ['&lt;', '&amp;', 'encj', 'entity'],
                 ['literalny', 'dosłown', 'surow'],
                 [']]>', 'nie zagnieżdż', 'nie mozna zagniezdzic', 'kończy blok', 'konczy blok'],
             ]),
             solution=(
                 "CDATA pozwala wstawić tekst z `<` i `&` bez escapowania — parser traktuje "
                 "zawartość jako LITERALNY tekst, nie parsuje jej. Encje (`&lt;`, `&amp;`) dają ten "
                 "sam efekt w treści, ale są „normalnym” tekstem i działają wszędzie. Ograniczenie "
                 "CDATA: nie można w niej zagnieździć innego CDATA (sekwencja `]]>` kończy blok), "
                 "więc tekst zawierający `]]>` trzeba rozbić albo escapować."
             ),
             expect="CDATA = literalny blok (nie parsowany); nie zagnieżdża się, kończy ją ]]>.")
]


def fill() -> None:
    register(_T)
