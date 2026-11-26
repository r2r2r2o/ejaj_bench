"""test_1876_dh_prompt_ponizej_progu — wyodrębnione z tests/test_shard10_f0460_labeled_numbers.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

DH = get_task("crypto-dh")


def test_dh_prompt_ponizej_progu():
    assert _evaluate(DH, DH.prompt or "")[0] < 2 / 3

