"""test_1894_vigenere_isalpha_nie_przechodzi — wyodrębnione z tests/test_shard10_f0463_ascii_gate.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

VIGENERE = get_task("crypto-vigenere-kod")


BUGGY_VIGENERE = """
def vigenere(text, key):
    out = []
    ki = 0
    key = key.upper()
    for ch in text:
        if ch.isalpha():
            shift = ord(key[ki % len(key)]) - ord('A')
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + shift) % 26 + base))
            ki += 1
        else:
            out.append(ch)
    return ''.join(out)
"""


def test_vigenere_isalpha_nie_przechodzi():
    assert _evaluate(VIGENERE, BUGGY_VIGENERE)[0] < 2 / 3

