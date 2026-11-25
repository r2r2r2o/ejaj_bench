"""Regresja F0463: bramka ASCII w szyfrach implementacyjnych.

'isalpha()' w Pythonie łapie też litery spoza ASCII (np. 'Ł'), a prompt
mówi o a–z/A–Z. Stare fixture nie miały znaków spoza ASCII, więc błąd
przechodził. Wzorce używają jawnych zakresów, fixture mają Ł/Ó/Ż.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

CEZAR = get_task("crypto-cezar-kod")
VIGENERE = get_task("crypto-vigenere-kod")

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


def test_cezar_wzorzec_przechodzi():
    assert _evaluate(CEZAR, CEZAR.solution or "")[0] == 1.0


def test_cezar_isalpha_nie_przechodzi():
    assert "Ł".isalpha()  # świadek: bramka łapie Ł
    assert _evaluate(CEZAR, BUGGY_CEZAR)[0] < 2 / 3


def test_vigenere_wzorzec_przechodzi():
    assert _evaluate(VIGENERE, VIGENERE.solution or "")[0] == 1.0


def test_vigenere_isalpha_nie_przechodzi():
    assert _evaluate(VIGENERE, BUGGY_VIGENERE)[0] < 2 / 3


def test_fixture_maja_znaki_spoza_ascii():
    assert "u0141" in CEZAR.test_code or "Ł" in CEZAR.test_code
    assert "u0141" in VIGENERE.test_code or "Ł" in VIGENERE.test_code
