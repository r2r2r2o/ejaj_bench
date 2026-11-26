"""test_0952_87_conftest_oznacza_toolchain_nie_zmieniajac_liczby_testow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _87_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_87_conftest_oznacza_toolchain_nie_zmieniajac_liczby_testow():
    """Markery dzielą, nie usuwają: 384 zebrane, część z `toolchain`."""
    import subprocess
    import sys
    root = str(_87_korzen())

    ostrzezenia = []

    def _zbierz(expr):
        r = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q",
                            "-m", expr], cwd=root, capture_output=True, text=True,
                           timeout=90)
        assert r.returncode == 0, r.stderr[-400:]
        if "PytestUnknownMarkWarning" in r.stderr:
            ostrzezenia.append(expr)
        return int(r.stdout.strip().splitlines()[-1].split("/")[0].split()[0])

    wszystkie = _zbierz("")
    narzedzia = _zbierz("toolchain")
    reszta = _zbierz("not toolchain")
    # Liczba rośnie z każdą partią (384 po #86, 391 po #87) — nie wpisujemy
    # jej na sztywno. Ważne, że markery DZIELĄ zbiór, a nie go zmieniają.
    assert wszystkie >= 384, wszystkie
    assert 0 < narzedzia < wszystkie, narzedzia
    assert reszta + narzedzia == wszystkie
    assert not ostrzezenia, f"niezarejestrowane markery: {ostrzezenia}"

