"""test_1891_cezar_wzorzec_przechodzi — wyodrębnione z tests/test_shard10_f0463_ascii_gate.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

CEZAR = get_task("crypto-cezar-kod")


def test_cezar_wzorzec_przechodzi():
    assert _evaluate(CEZAR, CEZAR.solution or "")[0] == 1.0

