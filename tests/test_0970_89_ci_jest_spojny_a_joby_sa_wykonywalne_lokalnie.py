"""test_0970_89_ci_jest_spojny_a_joby_sa_wykonywalne_lokalnie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import pathlib
import os
import re
import sys
from proc_zegar import zegar

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _89_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_89_ci_jest_spojny_a_joby_sa_wykonywalne_lokalnie(tmp_path):
    """CI #89: workflow bez zaszytych liczb testów + lokalna symulacja jobów.

    UWAGA: GitHub Actions NIE zostało uruchomione zdalnie — w tym workspace
    nie ma repozytorium remote, `gh` ani połączonej aplikacji GitHub. Zamiast
    udawać wykonanie, sprawdzamy strukturę workflowu i wykonujemy jego komendy
    lokalnie; zdalny przebieg wymaga pusha przez użytkownika.
    """
    import os
    import re
    import subprocess
    import sys
    import yaml
    root = str(_89_korzen())
    wf = yaml.safe_load((_89_korzen() / ".github/workflows/ci.yml").read_text(
        encoding="utf-8"))
    assert set(wf["jobs"]) == {"quick", "packaging", "full"}
    assert set(wf["jobs"]["full"]["needs"]) == {"quick", "packaging"}
    nazwy = [j["name"] for j in wf["jobs"].values()]
    assert not [n for n in nazwy if re.search(r"\b\d{3}\b", n)], \
        "nazwa joba znowu kłamie o liczbie testów (359/384/399)"
    szybki = str(wf["jobs"]["quick"]["steps"])
    pelny = str(wf["jobs"]["full"]["steps"])
    assert "tools/gates.sh --quick" in szybki and "pip install -e ." in szybki
    # `quick` wywołuje `--parallel=4`, a `pip install -e .` NIE ciągnie xdista
    # (jest w extra `parallel-test`). Bez jawnej instalacji job odpaliłby
    # `gates.sh`, który słusznie odmawia rc=2 — czyli CI czerwone bez przyczyny
    # w kodzie. Pilnujemy tego tu, a nie dopiero na runnerze.
    assert "pytest-xdist" in szybki, "quick z --parallel=4 bez zainstalowanego pytest-xdist"
    assert "setuptools>=68" in szybki and "setuptools>=68" in pelny, \
        "--no-build-isolation na czystym runnerze Python 3.13 wymaga setuptools"
    assert "set -o pipefail" in szybki, "collect-only | tail połyka rc"
    assert "tools/gates.sh" in pelny and "npm ci" in pelny
    assert "GATES_KEEP_LOGS" in pelny and "set -o pipefail" in pelny
    assert "actions/upload-artifact@v4" in pelny, "logi z awarii przepadają"

    # Job `packaging`: sucha instalacja...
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

