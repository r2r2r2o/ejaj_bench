"""test_1020_sprawdz_odroznia_brak_izolacji_od_braku_narzedzi — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import sys
import pathlib
import pytest
pytestmark = [pytest.mark.toolchain]

ROOT = pathlib.Path(__file__).resolve().parent.parent


SKRYPT = ROOT / "tools" / "przygotuj_narzedzia.py"


def test_sprawdz_odroznia_brak_izolacji_od_braku_narzedzi(tmp_path, monkeypatch):
    monkeypatch.setenv("LOCALBENCH_FORCE_NO_ISOLATION", "1")
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(SKRYPT), "--sprawdz"],
        cwd=tmp_path, capture_output=True, encoding="utf-8", timeout=30,
    )
    assert result.returncode == 0
    assert "[blokada] izolacja:" in result.stdout
    assert "LOCALBENCH_FORCE_NO_ISOLATION" in result.stdout
    assert "--sprawdz" not in result.stderr

