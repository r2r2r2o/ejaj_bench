"""test_1701_unqualified_diagnosis_loses_scope_group — wyodrębnione z tests/test_shard09_f0415_gil_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

V = 'py-v-gil-i-watki'


UNQUALIFIED = ('W CPythonie działa GIL: tylko jeden wątek wykonuje kod Pythona naraz. '
               'Wątki pomagają przy I/O — sieć, dysk, czekanie. Do liczenia procesy (multiprocessing).')


def test_unqualified_diagnosis_loses_scope_group():
    assert _evaluate(get_task(V), UNQUALIFIED)[0] == 0.8

