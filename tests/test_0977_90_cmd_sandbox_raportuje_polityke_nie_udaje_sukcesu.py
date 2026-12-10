"""test_0977_90_cmd_sandbox_raportuje_polityke_nie_udaje_sukcesu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import pathlib
import os
import sys
from proc_zegar import zegar

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _89_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_90_cmd_sandbox_raportuje_polityke_nie_udaje_sukcesu():
    """Bez izolacji `sandbox` mowi ZABLOKOWANA, a gates.sh to akceptuje."""
    import subprocess
    import sys
    root = str(_89_korzen())
    env = {**os.environ, "LOCALBENCH_FORCE_NO_ISOLATION": "1"}
    r = subprocess.run([sys.executable, "-m", "localbench.cli", "sandbox"],
                       cwd=root, capture_output=True, text=True, timeout=zegar(120),
                       env=env)
    assert r.returncode == 0, r.stderr[-400:]
    assert "ocena wykonawcza ZABLOKOWANA (fail-closed)" in r.stdout
    assert "wszystkie testy izolacji przeszły" not in r.stdout, \
        "brak izolacji nie moze udawac pelnego sukcesu"
    assert r.stdout.count("OK   fail-closed") >= 4
    # Jedyna bramka musi uznac ten wynik za poprawny (polityka, nie feature).
    bramka = (_89_korzen() / "tools" / "gates.sh").read_text(encoding="utf-8")
    assert "ocena wykonawcza ZABLOKOWANA (fail-closed)" in bramka
    assert "export LOCALBENCH_UNSAFE_EXEC" not in bramka, \
        "bramka nie moze domyslnie wlaczac trybu unsafe"
    assert "bramka nie dopuszcza trybu UNSAFE" in bramka, \
        "bramka musi jawnie odmowic, gdy operator wlaczyl obejscie"

