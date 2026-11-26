"""test_1892_cezar_isalpha_nie_przechodzi — wyodrębnione z tests/test_shard10_f0463_ascii_gate.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

CEZAR = get_task("crypto-cezar-kod")


BUGGY_CEZAR = """
def caesar(text, k):
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + k) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)
"""


def test_cezar_isalpha_nie_przechodzi():
    assert "Ł".isalpha()  # świadek: bramka łapie Ł
    assert _evaluate(CEZAR, BUGGY_CEZAR)[0] < 2 / 3

