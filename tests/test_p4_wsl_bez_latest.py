"""P4: przebiegi uruchamiane z WSL nie tworzą plików `latest*`.

Launcher ustawia `LOCALBENCH_NO_LATEST=1`; `runner` i `autobench` pomijają
wtedy kopie „do szybkiego podglądu" (także migawkę progresu w trakcie
przebiegu). Wyniki z sygnaturą czasową muszą pozostać kompletne.
"""
from __future__ import annotations

import inspect
import os
import pathlib
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

WYNIKI = {"meta": {}, "models": []}
LATEST = ("latest.json", "latest.md", "latest-szczegoly.md", "latest-szczegoly.csv")


def _pliki(katalog) -> set[str]:
    return {p.name for p in pathlib.Path(katalog).iterdir() if p.is_file()}


def test_flaga_domyslnie_wlaczona_i_wylaczana(monkeypatch):
    from localbench.util import latest_enabled

    monkeypatch.delenv("LOCALBENCH_NO_LATEST", raising=False)
    assert latest_enabled() is True
    for wartosc in ("1", "true", "YES", " on "):
        monkeypatch.setenv("LOCALBENCH_NO_LATEST", wartosc)
        assert latest_enabled() is False, wartosc
    monkeypatch.setenv("LOCALBENCH_NO_LATEST", "0")
    assert latest_enabled() is True


def test_launcher_wsl_ustawia_flage():
    """`linux_worker()` musi przekazać znacznik do procesu benchmarku."""
    from tools import uruchom_wsl

    zrodlo = inspect.getsource(uruchom_wsl.linux_worker)
    assert '"LOCALBENCH_NO_LATEST": "1"' in zrodlo


def test_runner_nie_tworzy_latest_gdy_wylaczone(tmp_path, monkeypatch):
    from localbench import runner

    monkeypatch.setenv("LOCALBENCH_NO_LATEST", "1")
    runner._zapisz_kopie_latest(str(tmp_path), WYNIKI)
    assert not (_pliki(tmp_path) & set(LATEST))

    monkeypatch.delenv("LOCALBENCH_NO_LATEST")
    runner._zapisz_kopie_latest(str(tmp_path), WYNIKI)
    assert set(LATEST) <= _pliki(tmp_path)

    # `run()` korzysta z helpera, nie z własnych zapisów
    assert "_zapisz_kopie_latest(outdir, results)" in inspect.getsource(runner.run_all)


def test_autobench_progress_nie_tworzy_latest(tmp_path, monkeypatch):
    from localbench import autobench

    monkeypatch.setattr(autobench, "_meta", lambda *a, **k: {})
    monkeypatch.setenv("LOCALBENCH_NO_LATEST", "1")
    autobench._save_progress(str(tmp_path), "start", ["quality"], object(), [])
    assert _pliki(tmp_path) == set()

    monkeypatch.delenv("LOCALBENCH_NO_LATEST")
    autobench._save_progress(str(tmp_path), "start", ["quality"], object(), [])
    assert "latest.json" in _pliki(tmp_path)


def test_autobench_wyniki_z_sygnatura_i_bez_latest(tmp_path, monkeypatch):
    from localbench import autobench

    monkeypatch.setenv("LOCALBENCH_NO_LATEST", "1")
    json_p, md_p, det_p, csv_p = autobench._zapisz_wyniki(str(tmp_path), WYNIKI)
    nazwy = _pliki(tmp_path)

    assert not (nazwy & set(LATEST)), nazwy
    assert len([n for n in nazwy if n.startswith("bench-autobench-")]) == 1
    assert len([n for n in nazwy if n.startswith("raport-autobench-")]) == 1
    assert len([n for n in nazwy if n.startswith("szczegoly-") and n.endswith(".md")]) == 1
    # P4: CSV z sygnaturą — wcześniej istniał tylko `latest-szczegoly.csv`
    assert len([n for n in nazwy if n.startswith("szczegoly-") and n.endswith(".csv")]) == 1
    for sciezka in (json_p, md_p, det_p, csv_p):
        assert pathlib.Path(sciezka).is_file(), sciezka
        assert "latest" not in pathlib.Path(sciezka).name, sciezka

    monkeypatch.delenv("LOCALBENCH_NO_LATEST")
    json_p2, md_p2, det_p2, csv_p2 = autobench._zapisz_wyniki(str(tmp_path), WYNIKI)
    assert set(LATEST) <= _pliki(tmp_path)
    assert [pathlib.Path(p).name for p in (json_p2, md_p2, det_p2, csv_p2)] == list(LATEST)
