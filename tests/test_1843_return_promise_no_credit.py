"""test_1843_return_promise_no_credit — wyodrębnione z tests/test_shard09_f0455_invariants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

PASS = 2 / 3


PROMISE = ('make "d 50\nrepeat 5 [\n fd :d\n rt 144\n make "d :d + 10\n]\n'
           '; 5 odcinków. Po pętli żółw wraca do punktu startu, figura domknięta.')


def test_return_promise_no_credit():
    assert _evaluate(get_task('logo-u-gwiazda-zmienna'), PROMISE)[0] < PASS

