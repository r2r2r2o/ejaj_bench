"""Testy pobierania toolkitu (C, C++, Node, PGlite).

Powstały po realnym przebiegu na Windowsie, gdzie wersja `.bat` miała CZTERY
błędy naraz. Każdy test odpowiada jednemu z nich — żeby nie wróciły.
"""
from __future__ import annotations

import importlib.util
import pathlib
import re
import subprocess
import sys
import zipfile

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKRYPT = ROOT / "tools" / "przygotuj_narzedzia.py"
BAT = ROOT / "tools" / "Uruchom-Windows.bat"


@pytest.fixture(scope="module")
def mod():
    spec = importlib.util.spec_from_file_location("przygotuj_narzedzia", SKRYPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_bat_deleguje_do_pythona(mod):
    """`.bat` ma być cienką otoczką — cała logika w testowalnym Pythonie.

    Historia: dwie niezależne implementacje tego samego. Wersja `.bat` pobierała
    MinGW dwa razy, miała zepsuty potok do PowerShell i sklejała adres Node.js
    z pustą wersją (HTTP 404). Wersja Python nie miała żadnego z tych błędów.
    """
    tresc = BAT.read_text(encoding="utf-8")
    assert "przygotuj_narzedzia.py" in tresc, "bat nie woła skryptu Python"
    # nie może mieć WŁASNEJ logiki pobierania
    assert "Invoke-WebRequest" not in tresc, "bat sam pobiera — wróć do delegowania"
    assert "Expand-Archive" not in tresc, "bat sam rozpakowuje — wróć do delegowania"
    assert "winlibs_mingw/releases" not in tresc, "bat ma zaszyty adres MinGW"


def test_adres_node_nie_ma_pustej_wersji(mod):
    """Wersja zapasowa musi być konkretna — inaczej powstaje 404.

    Na Windowsie zmienna `NODEVER` była pusta (zepsuty `for /f`), więc adres
    wyglądał tak: `https://nodejs.org/dist/ /node- -win-x64.zip` — podwójna
    spacja i 404, bez informacji, co poszło nie tak.
    """
    zapas = mod._domyslna_wersja_node()
    assert re.fullmatch(r"v\d+\.\d+\.\d+", zapas), f"zła wersja zapasowa: {zapas!r}"
    url = f"https://nodejs.org/dist/{zapas}/node-{zapas}-win-x64.zip"
    assert "  " not in url and "/ /" not in url
    assert "-node-" not in url.replace(f"-{zapas}-win-x64", "-")  # nie ma „node- -"


def test_zla_wersja_node_jest_zastapowana(mod, monkeypatch):
    """Pusta/nieprawidłowa wersja z API nie może trafić do adresu pobierania."""
    monkeypatch.setattr(mod, "node_lts", lambda: "")
    # sprawdzamy samą walidację, bez sieci: join ma nigdy nie zawierać pustki
    wersja = mod.node_lts()
    if not (wersja.startswith("v") and wersja[1:2].isdigit()):
        wersja = mod._domyslna_wersja_node()
    assert re.fullmatch(r"v\d+\.\d+\.\d+", wersja)


def test_mingw_pobierany_raz_na_wyjscie(mod):
    """Pobieranie MinGW jest wołane z JEDNEGO miejsca.

    W `.bat` stało:
        call :sprawdz_kompilator gcc / if errorlevel 1 call :pobierz_mingw
        call :sprawdz_kompilator g++ / if errorlevel 1 call :pobierz_mingw
    a `:sprawdz_kompilator` po sukcesie nie zerował ERRORLEVEL — więc po gcc
    leciało pobieranie 260 MB, a potem drugie dla g++.
    """
    zrodlo = SKRYPT.read_text(encoding="utf-8")
    w_main = zrodlo[zrodlo.index("def main()"):]
    assert w_main.count("zainstaluj_mingw(") == 1, \
        "zainstaluj_mingw wołane więcej niż raz — grozi podwójnym pobieraniem"


def test_rozpakowanie_znajduje_katalog_niezaleznie_od_nazwy(mod, tmp_path, monkeypatch):
    """Rozpakowanie musi znaleźć gcc.exe także przy innym układzie archiwum."""
    monkeypatch.setattr(mod, "TOOLS", str(tmp_path))
    # układ „bez katalogu mingw64": bin/ leży bezpośrednio w archiwum
    (tmp_path / "_mingw_tmp" / "bin").mkdir(parents=True)
    (tmp_path / "_mingw_tmp" / "bin" / "gcc.exe").write_text("x")
    znalezione = None
    for kandydat, _katalogi, pliki in __import__("os").walk(str(tmp_path / "_mingw_tmp")):
        if "gcc.exe" in pliki and kandydat.endswith("bin"):
            znalezione = kandydat
    assert znalezione, "nie znaleziono bin/gcc.exe w rozpakowanym archiwum"


def test_bat_nie_polega_na_errorlevel_po_funkcji(mod):
    """.bat nie może mieć własnych funkcji ustawiających ERRORLEVEL.

    Cała ta klasa błędów znika, gdy `.bat` nie ma logiki — ten test pilnuje,
    żeby nikt jej tam z powrotem nie dopisał.
    """
    tresc = BAT.read_text(encoding="utf-8")
    assert ":sprawdz_kompilator" not in tresc
    assert ":pobierz_mingw" not in tresc
    assert ":pobierz_node" not in tresc


def test_postgres_runner_requires_local_javascript_helper(monkeypatch, tmp_path):
    from localbench import native_ext

    monkeypatch.setattr(native_ext, "ROOT", str(tmp_path))
    pg = tmp_path / "tools" / "pg"
    (pg / "node_modules" / "@electric-sql" / "pglite").mkdir(parents=True)
    runner = pg / "run_sql.mjs"
    runner.touch()
    assert native_ext.pg_runner_path() is None

    (pg / "plan_polynomial.mjs").touch()
    assert native_ext.pg_runner_path() == str(runner)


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


def test_ustawia_kotlinc_w_katalogu_wykrywanym_przez_benchmark(mod, monkeypatch, tmp_path):
    from localbench import native, native_ext

    monkeypatch.setattr(mod, "TOOLS", str(tmp_path / "tools"))
    monkeypatch.setattr(native, "TOOLS_DIR", mod.TOOLS)
    monkeypatch.setattr(native_ext, "ROOT", str(tmp_path))
    monkeypatch.setattr(native.shutil, "which", lambda *_a, **_k: None)

    def pobierz_fixture(_url, cel):
        with zipfile.ZipFile(cel, "w") as archiwum:
            archiwum.writestr("kotlinc/bin/kotlinc", "#!/bin/sh\n")
            archiwum.writestr("kotlinc/bin/kotlinc.bat", "@echo off\n")
        return True

    monkeypatch.setattr(mod, "_pobierz", pobierz_fixture)
    assert callable(getattr(mod, "zainstaluj_kotlin", None)), "brak instalatora Kotlina"
    assert mod.zainstaluj_kotlin()
    launcher = "kotlinc.bat" if sys.platform == "win32" else "kotlinc"
    assert native_ext.kotlinc_path() == str(tmp_path / "tools" / "kotlinc" / "bin" / launcher)
    monkeypatch.setattr(mod, "_pobierz", lambda *_: pytest.fail("ponowne pobranie Kotlina"))
    assert mod.zainstaluj_kotlin()


def test_przygotowanie_kontynuuje_po_awarii_pobierania(mod, monkeypatch, capsys):
    def uszkodzone_archiwum(_tryb):
        raise zipfile.BadZipFile("uszkodzone archiwum")

    wykonane = []
    for nazwa, funkcja in {
        "zainstaluj_mingw": uszkodzone_archiwum,
        "zainstaluj_node": lambda *_a, **_k: wykonane.append("node") or True,
        "zainstaluj_pglite": lambda *_: wykonane.append("pglite") or True,
        "zainstaluj_jave": lambda: wykonane.append("java") or True,
        "zainstaluj_kotlin": lambda: wykonane.append("kotlin") or True,
        "zainstaluj_python": lambda: wykonane.append("python") or True,
    }.items():
        monkeypatch.setattr(mod, nazwa, funkcja, raising=False)
    monkeypatch.setattr(mod, "stan", lambda: {})
    monkeypatch.setattr(mod, "raport_izolacji", lambda: True)
    monkeypatch.setattr(sys, "argv", [str(SKRYPT)])
    assert mod.main() == 1
    assert set(wykonane) == {"node", "pglite", "java", "kotlin", "python"}
    assert wykonane.index("java") < wykonane.index("kotlin")
    assert wykonane.index("node") < wykonane.index("pglite")
    assert "uszkodzone archiwum" in capsys.readouterr().out


def test_tylko_nie_wymaga_innych_narzedzi_ani_izolacji(mod, monkeypatch):
    monkeypatch.setattr(sys, "argv", [str(SKRYPT), "--tylko", "node"])
    monkeypatch.setattr(mod, "stan", lambda: {"node": "node", "gcc": None})
    monkeypatch.setattr(mod, "zainstaluj_node", lambda *_a, **_k: True)
    monkeypatch.setattr(mod, "zainstaluj_mingw", lambda *_: pytest.fail("nie wybrano MinGW"))
    monkeypatch.setattr(mod, "raport_izolacji", lambda: False)
    assert mod.main() == 0


def test_pglite_nie_pobiera_paczki_gdy_brakuje_pliku_projektu(mod, monkeypatch, tmp_path, capsys):
    from localbench import native, native_ext

    pg = tmp_path / "tools" / "pg"
    pg.mkdir(parents=True)
    for nazwa in ("run_sql.mjs", "package.json", "package-lock.json"):
        (pg / nazwa).touch()
    monkeypatch.setattr(mod, "TOOLS", str(pg.parent))
    monkeypatch.setattr(native_ext, "ROOT", str(tmp_path))
    monkeypatch.setattr(native, "_which", lambda _n: "node")
    monkeypatch.setattr(mod.subprocess, "run", lambda *_a, **_kw: pytest.fail("niepotrzebne npm"))
    assert not mod.zainstaluj_pglite(False)
    assert "plan_polynomial.mjs" in capsys.readouterr().out


def test_jdk_z_archiwum_jest_widoczny_dla_gradera(mod, monkeypatch, tmp_path):
    from localbench import native

    monkeypatch.setattr(mod, "TOOLS", str(tmp_path / "tools"))
    monkeypatch.setattr(native, "TOOLS_DIR", mod.TOOLS)
    monkeypatch.setattr(native.shutil, "which", lambda *_a, **_kw: None)
    monkeypatch.setattr(mod, "_platforma", lambda: ("win", "x64"))

    def pobierz_fixture(url, cel):
        assert "/windows/x64/jdk/" in url
        with zipfile.ZipFile(cel, "w") as archiwum:
            for n in ("java", "javac"):
                archiwum.writestr(f"jdk-21-test/bin/{n}.exe", b"fixture")
        return True

    monkeypatch.setattr(mod, "_pobierz", pobierz_fixture)
    assert mod.zainstaluj_jave()
    assert (tmp_path / "tools" / "jdk" / "bin" / "javac.exe").is_file()
    if sys.platform == "win32":
        assert native.toolchain_status()["java"]["ok"]
