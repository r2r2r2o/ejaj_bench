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


def test_89_limity_czasu_jobow_mieszcza_zmierzony_przebieg():
    """`timeout-minutes` nie może być niższy niż ZMIERZONY czas tego samego joba.

    `docs/CI.md` twierdził, że żaden test tego nie pilnuje, i pierwszym skutkiem
    była realna dziura: `full` miał 60 minut, a zmierzony 2026-12-11 czas pełnej
    bramki szeregowej to **4276 s = 71 min 16 s** (`~/gate-logs/20261211T092835Z`,
    WSL Debian, 4 rdzenie, drzewo `6031c90` przeniesione `git archive HEAD` —
    4640 ścieżek, 0 różnych blobów, PGlite z `npm ci`). Limit był przekroczony o
    ~12 min, a dokumentacja tłumaczyła to „job i tak kończy się na kroku 6, więc
    Timeout niczego nie zaciera" — fałsz w swoją szkodę: zabity w 60 min job nie
    dojeżdża do kroku 6 i gubi jedyny sygnał, który ten job produkuje (czerwony
    `audit_answers.py`). Współczynnik 1,15 to zapas na maszynę wolniejszą niż
    pomiarowa, liczony z tego samego pomiaru, nie z powietrza.

    `packaging` nie ma własnego pomiaru czasu, więc dostaje tylko wymóg obecnego i
    dodatniego limitu — bez `timeout-minutes` GitHub daje 6 godzin, a to nie jest
    limit, tylko jego brak.
    """
    import yaml
    wf = yaml.safe_load((_89_korzen() / ".github/workflows/ci.yml").read_text(encoding="utf-8"))
    ZMIERZONE = {
        # `--quick --parallel=4`: 1101,99 s pytesta + kroki setupu (~19 min),
        # ~/gate-logs/20261211T022650Z.
        "quick": 1140,
        # `bash tools/gates.sh` w całości, szeregowo, ~/gate-logs/20261211T092835Z.
        "full": 4276,
    }
    for job, sekundy in ZMIERZONE.items():
        limit = wf["jobs"][job].get("timeout-minutes")
        assert isinstance(limit, int) and limit > 0, f"{job}: brak dodatniego timeout-minutes"
        assert limit * 60 >= sekundy * 1.15, (
            f"{job}: timeout-minutes={limit} nie mieści zmierzonego przebiegu "
            f"{sekundy} s powiększonego o 15% zapasu — jeśli obniżasz limit, "
            "podaj nowy pomiar w docs/CI.md")
    for job in wf["jobs"]:
        limit = wf["jobs"][job].get("timeout-minutes")
        assert isinstance(limit, int) and limit > 0, f"{job}: brak dodatniego timeout-minutes"

