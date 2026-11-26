"""xml-h-cdata-a-encje — XML: CDATA a encje (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='xml-h-cdata-a-encje', domain='xml', difficulty=3, tags=["edge"],
             title='XML: CDATA a encje (H)',
             prompt='W dokumencie XML treść zawiera znak < oraz &. Jak zapisać ją poprawnie w dwóch sposobach i czego NIE wolno wewnątrz CDATA?',
             max_tokens=900,
             evaluator=must_have([
                 ['![cdata', 'sekcja cdata', 'cdata['],
                 ['&lt;', '&amp;', 'encj'],
                 [']', ']]', 'nie wolno', 'zakończen'],
                 ['nie parsowan', 'bez parsowania', 'dosłown', 'doslown', 'surow'],
             ]),
             solution='Dwa sposoby: (1) ENCJE znaków — `<` zapisujemy jako `&lt;`, a `&` jako `&amp;` (podobnie `&gt;`, `&quot;`, `&apos;`); (2) sekcja CDATA — `<![CDATA[ treść ]]`, w której parser NIE PARSOWANIA zawartości, czyli traktuje ją DOSŁOWNIE (surowy tekst). Ograniczenie CDATA jest jedno i twarde: wewnątrz NIE WOLNO umieścić sekwencji zamykającej `]]>` — bo to natychmiast kończy sekcję, a dalsza treść staje się zwykłym XML-em (zwykle skończy się błędem składni). Dlatego CDATA nie nadaje się do treści, która może zawierać dowolny fragment XML. Encje są bezpieczniejsze, ale trzeba je poprawnie zakodować; encje liczbowe (`&#60;`) działają zawsze. Uwaga na pułapkę: `&` musi być zawsze zakodowany jako `&amp;`, nawet gdy wygląda nieszkodliwie.',
             expect='Encje (`&lt;`, `&amp;`) albo sekcja CDATA (treść bez parsowania); w CDATA nie wolno umieścić `]]>`, bo natychmiast zamyka sekcję.')
]


def fill() -> None:
    register(_T)
