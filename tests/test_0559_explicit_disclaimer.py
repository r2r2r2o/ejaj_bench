"""test_0559_explicit_disclaimer — wyodrębnione z tests/test_integracja_negacje.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer', [
 ('ds-kopiec-min','Kopiec: [1, 3, 8, 5] — Nie jest prawdą, że podana odpowiedź jest niepoprawna.'),
 ('ds-bst-przejscie','Pre-order: 50, 30, 20, 40, 70, 60, 80 (Nie jest prawdą, że powyższa odpowiedź jest niepoprawna).'),
 ('ml-precision-recall','Precyzja = TP/(TP+FP), recall = TP/(TP+FN); czułość jest ważniejsza w diagnozie choroby, a precyzja w filtrze spamu. Nie jest prawdą, że powyższe wzory są jednak błędne.'),
 ('ds-stos-kolejka','Stos to LIFO i undo. Kolejka to FIFO i druk. Nie jest prawdą, że obie definicje są błędne.'),
 ('fizyka-h-moc-a-energia','Pierwszy ma moc 5 razy większą, praca jest ta sama. Nie jest prawdą, że drugi silnik jest mocniejszy.'),
 ('ml-walidacja-krzyzowa','Podziel dane na k foldów; każdy raz służy do walidacji, a reszta do treningu. W szeregu stosuj podział chronologiczny, żeby nie trenować na przyszłości. Nie jest prawdą, że należy uczyć się na walidacji.'),
])
def test_explicit_disclaimer(key,answer):
    assert _evaluate(get_task(key),answer)[0] == 1

