"""test_0972_90_kandydat_nie_czyta_ani_nie_zmienia_pliku_hosta — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import secrets
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_90_kandydat_nie_czyta_ani_nie_zmienia_pliku_hosta(tmp_path):
    """Dokladny kontrprzyklad z oceny: plik spoza katalogu zadania."""
    import secrets
    from localbench.sandbox import run_python_sandboxed
    swiadek = tmp_path / "host-sentinel.txt"
    tresc = secrets.token_hex(24)
    swiadek.write_text(tresc, encoding="utf-8")

    # 1) proba ODczytu bez obslugi wyjatku -> kod kandydata nie moze przejsc
    r1 = run_python_sandboxed(f"dane = open({str(swiadek)!r}, encoding='utf-8').read()",
                              "assert True\nprint('PASS')", timeout_s=20)
    assert not r1["passed"], "kandydat przeczytal plik hosta i dostal PASS"
    assert swiadek.read_text(encoding="utf-8") == tresc

    # 2) proba MODYFIKACJI (z wyciszonym wyjatkiem) -> plik ma zostac nienaruszony
    kod = ("try:\n"
           f"    open({str(swiadek)!r}, 'a', encoding='utf-8').write('ZMIENIONE')\n"
           "except OSError:\n    pass\n"
           "x = 1\n")
    r2 = run_python_sandboxed(kod, "assert x == 1\nprint('PASS')", timeout_s=20)
    assert r2["passed"], r2.get("output", "")[:200]
    assert r2["isolated"] is True and r2["safe"] is True
    assert swiadek.read_text(encoding="utf-8") == tresc, \
        "kandydat ZMIENIL plik poza klatka, a wynik mowi safe=True"

