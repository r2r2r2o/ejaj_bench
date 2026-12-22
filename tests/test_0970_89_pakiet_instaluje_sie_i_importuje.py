"""test_0970_89_pakiet_instaluje_sie_i_importuje — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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


def test_89_pakiet_instaluje_sie_i_importuje(tmp_path):
    """Sucha instalacja oraz prawdziwa instalacja do osobnego katalogu z importem z /tmp."""
    import os
    import subprocess
    import sys
    root = str(_89_korzen())
    # Sucha instalacja...
    r = subprocess.run([sys.executable, "-m", "pip", "install", "--dry-run",
                        "--no-deps", "--no-build-isolation", "-e", "."],
                       cwd=root, capture_output=True, text=True, timeout=180)
    assert r.returncode == 0 and "Would install localbench" in r.stdout, r.stderr[-300:]
    # ...i PRAWDZIWA instalacja do osobnego katalogu + import z /tmp.
    cel = str(tmp_path / "site")
    r = subprocess.run([sys.executable, "-m", "pip", "install", "--no-deps",
                        "--no-build-isolation", "--target", cel, "."],
                       cwd=root, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr[-400:]
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    env["PYTHONPATH"] = cel
    r = subprocess.run([sys.executable, "-c",
                        "import localbench, localbench.tasks as t; "
                        "from localbench.merge_utils import sprawdz_tozsamosc_merge; "
                        "from localbench.config import settings_snapshot; "
                        "assert hasattr(t, '__path__'); assert len(t.TASKS) == 1786; "
                        "print('OK', localbench.__version__, len(t.TASKS))"],
                       cwd="/tmp", env=env, capture_output=True, text=True, timeout=zegar(120))
    assert r.returncode == 0 and "OK 1.0.0 1786" in r.stdout, r.stderr[-400:]
