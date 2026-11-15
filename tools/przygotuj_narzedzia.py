#!/usr/bin/env python3
"""Przygotowanie narzędzi do benchmarku — wersja przenośna (Windows/Linux/macOS).

Ten sam efekt co `Uruchom-Windows.bat`, ale w Pythonie, żeby dało się go
**przetestować** i uruchomić także na Linuksie (np. na maszynie CI):

    python3 tools/przygotuj_narzedzia.py            # sprawdź i pobierz braki
    python3 tools/przygotuj_narzedzia.py --sprawdz  # tylko raport, nic nie pobieraj
    python3 tools/przygotuj_narzedzia.py --tylko node

Skąd bierze narzędzia (sprawdzone działającymi zapytaniami):
  * Node.js — https://nodejs.org/dist/index.json, pole `lts` → archiwum .zip (Windows)
  * MinGW-w64 — gotowe archiwum winlibs (GCC dla C i C++), UCRT, x86_64
  * PGlite — `npm install` w `tools/pg` (PostgreSQL w WASM, bez serwera)

Po pobraniu kod sam znajduje narzędzia w `tools/` (patrz `native.LOKALNE_NARZEDZIA`),
więc nie trzeba zmieniać PATH w systemie — wystarczy to jedno okno.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import tarfile
import urllib.error
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")

# ── źródła pobierania ────────────────────────────────────────────────────────
NODE_INDEX = "https://nodejs.org/dist/index.json"          # lista wydań + wersje LTS
# winlibs: MinGW-w64 bez instalatora (rozpakować → tools/mingw64)
MINGW_WIN = ("https://github.com/brechtsanders/winlibs_mingw/releases/download/"
             "16.2.0posix-23.1.3-14.0.0-ucrt-r3/"
             "winlibs-x86_64-posix-seh-gcc-16.2.0-mingw-w64ucrt-14.0.0-r3.zip")
MINGW_VERSION = "16.2.0"


def _log(msg: str) -> None:
    print(msg, flush=True)


def _pobierz(url: str, cel: str) -> bool:
    """Pobiera plik z paskiem postępu. Zwraca False, gdy się nie udało."""
    _log(f"[pobieram] {url}")
    try:
        with urllib.request.urlopen(url, timeout=60) as odp, open(cel, "wb") as fh:
            rozmiar = int(odp.headers.get("Content-Length") or 0)
            pobrano = 0
            while True:
                kawalek = odp.read(1024 * 256)
                if not kawalek:
                    break
                fh.write(kawalek)
                pobrano += len(kawalek)
                if rozmiar:
                    procent = 100 * pobrano // rozmiar
                    if procent % 10 == 0:
                        print(f"\r          {procent:3d}%  ({pobrano // 1048576} / "
                              f"{rozmiar // 1048576} MB)", end="", flush=True)
        print("\r          gotowe" + " " * 30)
        return True
    except (urllib.error.URLError, OSError) as exc:
        _log(f"[BLAD] nie udało się pobrać: {exc}")
        return False


def node_lts() -> str:
    """Wersja Node.js LTS z oficjalnego API (np. 'v26.13.0')."""
    try:
        with urllib.request.urlopen(NODE_INDEX, timeout=30) as odp:
            wydania = json.load(odp)
        for w in wydania:
            if w.get("lts"):
                return w["version"]
    except (urllib.error.URLError, OSError, ValueError) as exc:
        _log(f"[uwaga] nie udało się odczytać listy Node.js: {exc}")
    zapas = _domyslna_wersja_node()
    _log(f"[node] używam wersji zapasowej: {zapas}")
    return zapas


def _w_pathu(nazwa: str) -> str | None:
    return shutil.which(nazwa)


def _w_tools(*czesci: str) -> str | None:
    kandydat = os.path.join(TOOLS, *czesci)
    return kandydat if os.path.isfile(kandydat) else None


def stan_lokalny() -> dict[str, str | None]:
    """Co leży w `tools/` — czyli co POBRAŁ ten skrypt (bez PATH).

    Rozróżnienie jest istotne: `stan()` odpowiada „czy benchmark to widzi”,
    a `stan_lokalny()` — „czy mamy to w projekcie”. Na Linuksie z gcc w PATH
    pierwsze jest prawdą, ale pobieranie nic nie da i nie ma się o czym mylić.
    """
    # Rozszerzenie bierzemy z SYSTEMU DOCELOWEGO (`platform.system`), nie z `os.name`:
    # skrypt testowany na Linuksie ma sprawdzać pliki .exe, które właśnie rozpakował.
    exe = ".exe" if platform.system() == "Windows" else ""
    return {
        "gcc": _w_tools("mingw64", "bin", f"gcc{exe}"),
        "g++": _w_tools("mingw64", "bin", f"g++{exe}"),
        "node": _w_tools("node", f"node{exe}"),
        "pglite": (os.path.join(TOOLS, "pg", "node_modules", "@electric-sql", "pglite")
                   if os.path.isdir(os.path.join(TOOLS, "pg", "node_modules",
                                                 "@electric-sql", "pglite")) else None),
    }


def stan() -> dict[str, str | None]:
    """Co jest gotowe — z PATH albo z tools/ (to samo, co widzi benchmark)."""
    exe = ".exe" if platform.system() == "Windows" else ""
    return {
        "gcc": _w_pathu("gcc") or _w_tools("mingw64", "bin", f"gcc{exe}"),
        "g++": _w_pathu("g++") or _w_tools("mingw64", "bin", f"g++{exe}"),
        "node": _w_pathu("node") or _w_tools("node", f"node{exe}"),
        "pglite": (os.path.join(TOOLS, "pg", "node_modules", "@electric-sql", "pglite")
                   if os.path.isdir(os.path.join(TOOLS, "pg", "node_modules",
                                                 "@electric-sql", "pglite")) else None),
    }


def raport(s: dict) -> None:
    for nazwa, sciezka in s.items():
        _log(f"  [{'ok' if sciezka else 'brak'}] {nazwa:8s} {sciezka or ''}".rstrip())


# ── instalacje ──────────────────────────────────────────────────────────────
def zainstaluj_node(tylko_sprawdz: bool) -> bool:
    if stan()["node"]:
        # Node z PATH wystarcza benchmarkowi — nie ma po co pobierać drugiego.
        _log("[node] już dostępny w PATH — pomijam pobieranie")
        return True
    if tylko_sprawdz:
        return False
    wersja = node_lts()
    system = platform.system()
    _log(f"[node] wersja LTS: {wersja} ({system})")
    if system == "Windows":
        # wersja MUSI wyglądać jak vX.Y.Z — inaczej powstaje adres z podwójną
        # spacją i 404, który trudno zdiagnozować z samego komunikatu
        if not wersja.startswith("v") or not wersja[1:2].isdigit():
            _log(f"[node] nieprawidłowy numer wersji {wersja!r} — używam zapasowej")
            wersja = _domyslna_wersja_node()
        url = f"https://nodejs.org/dist/{wersja}/node-{wersja}-win-x64.zip"
        archiwum = os.path.join(TOOLS, "_node.zip")
        if not _pobierz(url, archiwum):
            return False
        with zipfile.ZipFile(archiwum) as z:
            z.extractall(os.path.join(TOOLS, "_node_tmp"))
        zrodlo = os.path.join(TOOLS, "_node_tmp", f"node-{wersja}-win-x64")
        if not os.path.isdir(zrodlo):
            # nazwa katalogu w archiwum bywa inna niż numer wersji z API
            for kandydat in os.listdir(os.path.join(TOOLS, "_node_tmp")):
                if kandydat.startswith("node-") and os.path.isdir(
                        os.path.join(TOOLS, "_node_tmp", kandydat)):
                    zrodlo = os.path.join(TOOLS, "_node_tmp", kandydat)
                    break
        cel = os.path.join(TOOLS, "node")
        if os.path.isdir(cel):
            shutil.rmtree(cel, ignore_errors=True)
        shutil.move(zrodlo, cel)
        shutil.rmtree(os.path.join(TOOLS, "_node_tmp"), ignore_errors=True)
        try:
            os.remove(archiwum)
        except OSError:
            pass
        # sprawdzamy stan LOKALNY: plik musi być w tools/node, niezależnie od PATH
        return bool(stan_lokalny()["node"])
    _log("[node] na tym systemie zainstaluj Node.js z menedżera pakietów "
         "(apt install nodejs npm / brew install node)")
    return False


def zainstaluj_mingw(tylko_sprawdz: bool) -> bool:
    if stan()["gcc"] and stan()["g++"]:
        _log("[mingw] gcc i g++ już dostępne — pomijam pobieranie")
        return True
    if tylko_sprawdz:
        return False
    if platform.system() != "Windows":
        _log("[mingw] to archiwum jest dla Windows; na Linuksie: apt install gcc g++")
        return False
    archiwum = os.path.join(TOOLS, "_mingw.zip")
    if not _pobierz(MINGW_WIN, archiwum):
        _log("        pobierz ręcznie i rozpakuj tak, żeby powstał tools/mingw64/bin/gcc.exe")
        return False
    _log("[mingw] rozpakowuję (ok. 260 MB)...")
    with zipfile.ZipFile(archiwum) as z:
        z.extractall(os.path.join(TOOLS, "_mingw_tmp"))
    # archiwum winlibs ma katalog główny mingw64; bywa też, że rozpakowuje się
    # bez niego (albo z inną nazwą), więc szukamy katalogu, w którym leży bin/gcc.exe.
    zrodlo = os.path.join(TOOLS, "_mingw_tmp", "mingw64")
    if not os.path.isdir(zrodlo):
        for kandydat, _katalogi, pliki in os.walk(os.path.join(TOOLS, "_mingw_tmp")):
            if "gcc.exe" in pliki and os.path.basename(kandydat) == "bin":
                zrodlo = os.path.dirname(kandydat)
                break
    cel = os.path.join(TOOLS, "mingw64")
    if os.path.isdir(zrodlo):
        if os.path.isdir(cel):
            shutil.rmtree(cel, ignore_errors=True)
        shutil.move(zrodlo, cel)
    shutil.rmtree(os.path.join(TOOLS, "_mingw_tmp"), ignore_errors=True)
    try:
        os.remove(archiwum)
    except OSError:
        pass
    lokalny = stan_lokalny()
    ok = bool(lokalny["gcc"] and lokalny["g++"])
    _log(f"[mingw] {'gotowe' if ok else 'NIE udalo sie rozpakac gcc.exe/g++.exe'}"
         f" -> {cel}")
    return ok

def _domyslna_wersja_node() -> str:
    """Wersja zapasowa, gdy API nodejs.org nie odpowie (albo odpowie bez LTS).

    UWAGA: ta wartość MUSI istnieć na serwerze — sprawdza to test, bo przy pustej
    wersji adres sklejał się w „https://nodejs.org/dist/ /node- -win-x64.zip"
    i kończył błędem 404 (dokładnie tak było w wersji .bat).
    """
    return "v22.11.0"


def zainstaluj_pglite(tylko_sprawdz: bool) -> bool:
    if stan()["pglite"]:
        return True
    if tylko_sprawdz:
        return False
    npm = os.path.join(TOOLS, "node", "npm.cmd" if os.name == "nt" else "npm")
    if not os.path.isfile(npm):
        npm = shutil.which("npm") or shutil.which("npm.cmd")
    if not npm:
        _log("[pglite] brak npm — najpierw zainstaluj Node.js")
        return False
    _log("[pglite] npm install w tools/pg (PostgreSQL w WASM, ok. 40 MB)...")
    wynik = subprocess.run([npm, "install", "--no-audit", "--no-fund"],
                           cwd=os.path.join(TOOLS, "pg"))
    return wynik.returncode == 0 and bool(stan()["pglite"])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sprawdz", action="store_true",
                    help="tylko pokaż stan, nic nie pobieraj")
    ap.add_argument("--tylko", choices=["node", "mingw", "pglite"],
                    help="zainstaluj tylko jedno narzędzie")
    args = ap.parse_args()

    _log("Stan narzędzi przed:")
    raport(stan())

    if args.sprawdz:
        return 0

    _log("")
    # KOLEJNOŚĆ I JEDNO WYWOŁANIE NA NARZĘDZIE.
    # W wersji .bat sprawdzanie gcc i g++ wołało pobieranie DWA RAZY (po gcc
    # ERRORLEVEL nie był zerowany, więc g++ „brakowało" i leciało drugie 260 MB).
    # Tutaj jest jedno wywołanie i ono samo decyduje, czy w ogóle pobierać:
    # `zainstaluj_mingw` sprawdza stan LOKALNY (tools/mingw64) i PATH.
    if args.tylko in (None, "mingw"):
        zainstaluj_mingw(False)
    if args.tylko in (None, "node"):
        zainstaluj_node(False)
    if args.tylko in (None, "pglite"):
        zainstaluj_pglite(False)

    _log("\nStan narzędzi po:")
    s = stan()
    raport(s)
    braki = [n for n, v in s.items() if not v]
    if braki:
        _log(f"\n[uwaga] nadal brakuje: {', '.join(braki)} — zadania ich używające "
             f"będą POMIJANE (nie zerowane).")
        return 1
    _log("\n[ok] wszystkie narzędzia gotowe — można uruchomić benchmark.")
    _log("     Następny krok:  python -m localbench doctor")
    _log("                     python -m localbench --model <nazwa>")
    return 0


if __name__ == "__main__":
    sys.exit(main())
