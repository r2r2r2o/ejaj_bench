"""test_1895_fixture_maja_znaki_spoza_ascii — wyodrębnione z tests/test_shard10_f0463_ascii_gate.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

CEZAR = get_task("crypto-cezar-kod")


VIGENERE = get_task("crypto-vigenere-kod")


def test_fixture_maja_znaki_spoza_ascii():
    assert "u0141" in CEZAR.test_code or "Ł" in CEZAR.test_code
    assert "u0141" in VIGENERE.test_code or "Ł" in VIGENERE.test_code

