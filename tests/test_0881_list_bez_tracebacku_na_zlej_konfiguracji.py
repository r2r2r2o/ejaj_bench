"""test_0881_list_bez_tracebacku_na_zlej_konfiguracji — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_list_bez_tracebacku_na_zlej_konfiguracji(tmp_path):
    """`localbench list` na złym `models.yaml`: BŁĄD + rc=2, nie traceback.

    Wada #31 (zmierzona): `run` i `doctor` zamieniają `ConfigError` na
    „BŁĄD konfiguracji" + `rc=2`. `list` robiło samo `load_models()`:

        Traceback (most recent call last):
        localbench.config.ConfigError: Model #1 ('zly'): 'base_url' musi zaczynac sie od ...
        rc=1

    `list` to najprostsza komenda diagnostyczna — używana właśnie po to, żeby
    sprawdzić konfigurację przed przebiegiem. Surowy traceback w tym miejscu
    jest mylący (wygląda na błąd programu, a nie pliku).
    """
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    zly = tmp_path / "zle.yaml"
    zly.write_text("models:\n  - name: zly\n    base_url: 'ftp://cos'\n", encoding="utf-8")

    for plik, fragment in ((str(zly), "BŁĄD konfiguracji"),
                           (str(tmp_path / "nie-ma.yaml"), "Nie znaleziono pliku")):
        r = subprocess.run([sys.executable, "-m", "localbench", "list", "--models-file", plik],
                           capture_output=True, text=True, cwd=root)
        assert r.returncode == 2, f"rc={r.returncode}\n{r.stderr[-400:]}"
        assert "Traceback" not in r.stderr, r.stderr[-400:]
        assert fragment in r.stdout, r.stdout[:300]

    # poprawny plik dalej działa
    r = subprocess.run([sys.executable, "-m", "localbench", "list"],
                       capture_output=True, text=True, cwd=root)
    assert r.returncode == 0, r.stderr[-400:]
    assert "MODELE (models.yaml)" in r.stdout, r.stdout[:200]

