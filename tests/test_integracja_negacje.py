"""Negacja rozpoznanych sprzecznych tez; to nie jest ogólny parser negacji."""
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

@pytest.mark.parametrize('key,answer', [
 ('ds-kopiec-min','Kopiec: [1, 3, 8, 5] — Nie jest prawdą, że podana odpowiedź jest niepoprawna.'),
 ('ds-bst-przejscie','Pre-order: 50, 30, 20, 40, 70, 60, 80 (Nie jest prawdą, że powyższa odpowiedź jest niepoprawna).'),
 ('ml-precision-recall','Precyzja = TP/(TP+FP), recall = TP/(TP+FN); diagnoza choroby i spam. Nie jest prawdą, że powyższe wzory są jednak błędne.'),
 ('ds-stos-kolejka','Stos to LIFO i undo. Kolejka to FIFO i druk. Nie jest prawdą, że obie definicje są błędne.'),
 ('fizyka-h-moc-a-energia','Pierwszy ma moc 5 razy większą, praca jest ta sama. Nie jest prawdą, że drugi silnik jest mocniejszy.'),
 ('ml-walidacja-krzyzowa','Fold, trenuj, walidacja, średnia, przyszłość, chronologicznie. Nie jest prawdą, że należy uczyć się na walidacji.'),
 ('en-reading','Cache data is stale after failover. It is not true that the preceding claim is wrong.'),
])
def test_explicit_disclaimer(key,answer):
    assert _evaluate(get_task(key),answer)[0] == 1
