"""test_1709_folding_only_loses_pooling_group — wyodrębnione z tests/test_shard09_f0417_const_pooling.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-h-is-a-rowne'


FOLDING_ONLY = ('is porównuje tożsamość, ten sam obiekt (id). Małe liczby od -5 do 256 są internowane. '
                'Dla 257: a = 257; b = 257 to dwa osobne obiekty, stąd False. W pliku .py kompilator '
                'robi constant folding stałych w bytecode. Do wartości używaj ==, to równość.')


def test_folding_only_loses_pooling_group():
    # Skala karty zmieniła się w partii 1045–1119; ta odpowiedź nadal nie jest pełna.
    assert _evaluate(get_task(KEY), FOLDING_ONLY)[0] < 1

