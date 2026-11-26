"""test_1898_teza_xor_szyfrogramow_zbita — wyodrębnione z tests/test_shard10_f0464_cbc_nonlinear.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-v-iv-wielokrotny")


def test_teza_xor_szyfrogramow_zbita():
    odp = ("W CBC przy stałym IV ten sam jawny blok daje identyczny pierwszy blok "
           "szyfrogramu, więc różnica szyfrogramów ujawnia różnicę bloków jawnych, "
           "bo IV się skraca. Trzeba nowy IV za każdym razem.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

