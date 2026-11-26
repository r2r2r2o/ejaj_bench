"""test_1867_dowolny_token_z_wyjasnieniem_nie_przechodzi — wyodrębnione z tests/test_shard10_f0459_b64_token.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-baza64")


def test_dowolny_token_z_wyjasnieniem_nie_przechodzi():
    odp = ("Base64: SGVsbG8s — Base64 samo w sobie nie zapewnia poufności, "
           "bo to kodowanie, nie szyfrowanie.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

