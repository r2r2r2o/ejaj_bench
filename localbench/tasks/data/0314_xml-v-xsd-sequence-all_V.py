"""xml-v-xsd-sequence-all — XML: xs:sequence vs xs:all (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-v-xsd-sequence-all", domain="xml", difficulty=4, tags=["statyczna"],
             title="XML: xs:sequence vs xs:all (very hard)",
             prompt=(
                 "W schemacie XSD musisz zadeklarować trzy elementy potomne. Kiedy `xs:sequence`, "
                 "a kiedy `xs:all`? Jakie są ograniczenia `xs:all`?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kolejno", "kolejności", "kolejnosci", "w podanej kolejno", "w tej kolejno"],
                 ["dowoln", "dowolnej kolejno", "dowolna kolejno", "bez znaczenia", "w jakiejkolwiek"],
                 ["maxoccurs", "wielokrotn", "powtarza", "wielokrotnie"],
                 ["1", "raz", "jednokrotn"],
                 ["ogranicz", "nie można", "nie mozna", "tylko", "zakaz"],
             ]),
             solution=(
                 "`xs:sequence` wymusza KOLEJNOŚĆ elementów, ale pozwala je powtarzać "
                 "(`maxoccurs`). `xs:all` pozwala na DOWOLNĄ kolejność, ale każdy element może "
                 "wystąpić najwyżej RAZ (`maxoccurs` = 1) — i nie można w nim zagnieżdżać innych "
                 "grup. Wybór: `all` dla zestawu niezależnych pól, `sequence` gdy kolejność ma "
                 "znaczenie albo gdy elementy się powtarzają."
             ),
             expect="sequence = kolejność (możliwa powtarzalność), all = dowolna kolejność ale max 1.")
]


def fill() -> None:
    register(_T)
