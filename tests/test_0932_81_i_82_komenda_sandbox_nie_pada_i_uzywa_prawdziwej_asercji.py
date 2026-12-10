"""test_0932_81_i_82_komenda_sandbox_nie_pada_i_uzywa_prawdziwej_asercji — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import os
import sys
from proc_zegar import zegar

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_81_i_82_komenda_sandbox_nie_pada_i_uzywa_prawdziwej_asercji():
    """#81/#82: `localbench sandbox` kończył się KeyError po #71.

    #71 usunął z `sandbox_status()` klucz `memory_limit_mb` (kłamał o 1024 MB
    na Windows), a `cli.py:751` wciąż go czytał — całe polecenie padało, co
    łamie wymóg „jeden błąd nie może kończyć przebiegu". Po naprawie #81
    wyszło #82: kontrolka podstawiała `print('PASS')` JAKO TEST, czyli zero
    asercji — po #76 słusznie odrzucane. Teraz ma `assert True`.
    """
    import os
    import subprocess
    import sys
    from pathlib import Path

    korzen = Path(__file__).resolve().parent.parent
    env = dict(os.environ)
    env["PYTHONPATH"] = str(korzen)
    p = subprocess.run(
        [sys.executable, "-B", "-m", "localbench.cli", "sandbox"],
        cwd=korzen, env=env, capture_output=True, text=True, timeout=zegar(120),
    )
    assert p.returncode == 0, p.stdout + p.stderr
    assert "KeyError" not in p.stderr, p.stderr
    assert "kod poprawny działa" in p.stdout, p.stdout
    assert "OK   kod poprawny działa" in p.stdout, "kontrolka musi przechodzić"
    assert "wszystkie testy izolacji przeszły" in p.stdout, p.stdout
    # strona naprawy #82: test kontrolki ma prawdziwą asercję, nie marker.
    # (#90) Kontrolkę wydzielono z cli.py do sandbox_check.py (P2 #88), wiec
    # sprawdzamy oba pliki — sens asercji zostaje, zmienia sie tylko lokalizacja.
    zrodlo = "\n".join(
        (korzen / "localbench" / n).read_text(encoding="utf-8")
        for n in ("cli.py", "sandbox_check.py"))
    assert '"assert True\\nprint(\'PASS\')"' in zrodlo, \
        "kontrolka wróciła do gołego print('PASS')"

