"""Przygotuj przenośne narzędzia benchmarku i sprawdź izolację środowiska.

Binaria trafiają do tools/, pakiety Pythona do uruchomionego interpretera
(zalecany venv). Skrypt nie instaluje pakietów systemowych, WSL ani nie zmienia
polityki izolacji. --sprawdz tylko diagnozuje, bez instalacji i pobierania.
"""
from __future__ import annotations

import argparse
from importlib import metadata
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

# ── źródła pobierania ────────────────────────────────────────────────────────
NODE_INDEX = "https://nodejs.org/dist/index.json"          # lista wydań + wersje LTS
# winlibs: MinGW-w64 bez instalatora (rozpakować → tools/mingw64)
MINGW_WIN = ("https://github.com/brechtsanders/winlibs_mingw/releases/download/"
             "16.2.0posix-23.1.3-14.0.0-ucrt-r3/"
             "winlibs-x86_64-posix-seh-gcc-16.2.0-mingw-w64ucrt-14.0.0-r3.zip")
KOTLIN_VERSION = "2.0.21"
KOTLIN_URL = (f"https://github.com/JetBrains/kotlin/releases/download/v{KOTLIN_VERSION}/"
              f"kotlin-compiler-{KOTLIN_VERSION}.zip")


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
        "node": _w_tools("node", "node.exe") if exe else _w_tools("node", "bin", "node"),
        "pglite": (os.path.join(TOOLS, "pg", "node_modules", "@electric-sql", "pglite")
                   if os.path.isdir(os.path.join(TOOLS, "pg", "node_modules",
                                                 "@electric-sql", "pglite")) else None),
    }


def stan() -> dict[str, str | None]:
    """Co jest gotowe — z PATH albo z tools/ (to samo, co widzi benchmark)."""
    from localbench.native import _which, java_tools, toolchain_status
    from localbench.native_ext import kotlinc_path, pg_runner_path

    native = toolchain_status()
    java, javac = java_tools()
    s = {"c": native["c"]["path"], "cpp": native["cpp"]["path"],
         "node": _which("node"), "pglite": pg_runner_path(),
         "java": java, "javac": javac, "kotlinc": kotlinc_path(),
         "python": sys.executable if not _brakujace_pakiety_pythona() else None}
    if platform.system() == "Linux":
        s.update({n: shutil.which(n) for n in ("bash", "git", "jq", "rg", "unshare", "setpriv",
                                                "mount", "chroot", "python3")})
    return s


def _brakujace_pakiety_pythona() -> list[str]:
    try:
        from packaging.requirements import Requirement
    except ImportError:  # packaging dostarcza m.in. pytest; świeży venv jeszcze go nie ma
        return ["zależności z requirements.txt"]
    braki = []
    for linia in (Path(ROOT) / "requirements.txt").read_text(encoding="utf-8").splitlines():
        if not (tekst := linia.partition("#")[0].strip()):
            continue
        req = Requirement(tekst)
        try:
            wersja = metadata.version(req.name)
        except metadata.PackageNotFoundError:
            wersja = None
        if wersja is None or wersja not in req.specifier:
            braki.append(tekst)
    return braki


def raport(s: dict) -> None:
    for nazwa, sciezka in s.items():
        _log(f"  [{'ok' if sciezka else 'brak'}] {nazwa:8s} {sciezka or ''}".rstrip())
    if "python" in s and not s["python"]:
        _log(f"         {', '.join(_brakujace_pakiety_pythona())}")
    if "pglite" in s and not s["pglite"]:
        braki = _brakujace_pliki_pg()
        if braki:
            _log(f"         brak plików projektu w tools/pg: {', '.join(braki)}")


def raport_izolacji() -> bool:
    from localbench.sandbox import host_isolation

    izolacja = host_isolation()
    if izolacja["isolated"]:
        _log(f"  [ok] izolacja: {izolacja['reason']}")
        return True
    _log(f"  [blokada] izolacja: {izolacja['reason']}")
    if sys.platform != "linux":
        _log("  Ocena wykonawcza wymaga Linuksa lub WSL2 z działającą izolacją. "
             "W WSL2 trzymaj kopię repo w linuksowym systemie plików, nie pod /mnt.")
    else:
        _log("  Worker wymaga m.in. libseccomp, setpriv z obsługą Landlock/seccomp "
             "oraz działających przestrzeni nazw użytkownika i montowań.")
    interpreter = "py" if sys.platform == "win32" else "python3"
    _log(f"  Sprawdź w środowisku docelowym: {interpreter} -m localbench sandbox")
    return False


# ── instalacje ──────────────────────────────────────────────────────────────
def _zainstaluj_archiwum(url: str, nazwa: str, *, zip_format: bool,
                         katalog: str, pliki: tuple[str, ...],
                         wykonywalne: tuple[str, ...] = ()) -> bool:
    """Przed przeniesieniem sprawdź, czy archiwum ma oczekiwany układ."""
    cel = Path(TOOLS) / nazwa
    if cel.exists() or cel.is_symlink():
        _log(f"[{nazwa}] nie nadpisuję istniejącego {cel}. Przenieś niekompletny katalog i ponów.")
        return False
    with tempfile.TemporaryDirectory(prefix=f"lb-{nazwa}-") as tmp:
        archiwum = Path(tmp) / ("narzedzie.zip" if zip_format else "narzedzie.tar.gz")
        if not _pobierz(url, str(archiwum)):
            return False
        rozpakowane = Path(tmp) / "rozpakowane"
        if zip_format:
            with zipfile.ZipFile(archiwum) as z:
                z.extractall(rozpakowane)
        else:
            if not hasattr(tarfile, "data_filter"):
                _log(f"[{nazwa}] zaktualizuj Pythona: brakuje bezpiecznego filtra tar 'data'.")
                return False
            with tarfile.open(archiwum) as t:
                t.extractall(rozpakowane, filter="data")
        zrodlo = next((p for p in rozpakowane.glob(katalog)
                      if all((p / f).is_file() for f in pliki)), None)
        if zrodlo is None:
            _log(f"[{nazwa}] brakuje plików w archiwum: {', '.join(pliki)}")
            return False
        for plik in wykonywalne:
            p = zrodlo / plik
            p.chmod(p.stat().st_mode | 0o111)
        cel.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(zrodlo), str(cel))
    return True


def zainstaluj_kotlin() -> bool:
    from localbench.native_ext import kotlinc_path

    if kotlinc_path():
        return True
    windows = platform.system() == "Windows"
    launcher = "bin/kotlinc.bat" if windows else "bin/kotlinc"
    plik = Path(TOOLS) / "kotlinc" / launcher
    if not windows and plik.is_file():
        plik.chmod(plik.stat().st_mode | 0o111)
        return bool(kotlinc_path())
    return _zainstaluj_archiwum(KOTLIN_URL, "kotlinc", zip_format=True,
                                katalog="kotlinc", pliki=(launcher,),
                                wykonywalne=() if windows else (launcher,))


def _platforma() -> tuple[str | None, str | None]:
    system = {"Windows": "win", "Linux": "linux", "Darwin": "darwin"}.get(platform.system())
    arch = {"amd64": "x64", "x86_64": "x64", "arm64": "arm64",
            "aarch64": "arm64"}.get(platform.machine().lower())
    return system, arch


def zainstaluj_node(tylko_sprawdz: bool, *, wymagaj_npm: bool = False) -> bool:
    from localbench.native import _which

    if _which("node") and (not wymagaj_npm or _which("npm")):
        return True
    if tylko_sprawdz:
        return False
    system, arch = _platforma()
    if not (system and arch):
        _log("[node] brak archiwum dla tej platformy — użyj systemowego menedżera pakietów.")
        return False
    wersja = node_lts()
    if not re.fullmatch(r"v\d+\.\d+\.\d+", wersja):
        wersja = _domyslna_wersja_node()
    katalog = f"node-{wersja}-{system}-{arch}"
    windows = system == "win"
    rozszerzenie = "zip" if windows else "tar.gz"
    pliki = ("node.exe", "npm.cmd") if windows else ("bin/node", "bin/npm")
    return _zainstaluj_archiwum(f"https://nodejs.org/dist/{wersja}/{katalog}.{rozszerzenie}",
                                "node", zip_format=windows, katalog=katalog, pliki=pliki)


def zainstaluj_mingw(tylko_sprawdz: bool) -> bool:
    from localbench.native import toolchain_status

    native = toolchain_status()
    if native["c"]["ok"] and native["cpp"]["ok"]:
        return True
    if tylko_sprawdz:
        return False
    if _platforma() != ("win", "x64"):
        _log("[C/C++] zainstaluj kompilatory systemowe (np. apt install build-essential "
             "na Debianie/Ubuntu lub xcode-select --install na macOS).")
        return False
    return _zainstaluj_archiwum(MINGW_WIN, "mingw64", zip_format=True, katalog="**",
                                pliki=("bin/gcc.exe", "bin/g++.exe"))


def zainstaluj_jave() -> bool:
    from localbench.native import java_tools

    if all(java_tools()):
        return True
    system, arch = _platforma()
    if not (system and arch):
        _log("[java] zainstaluj JDK z systemowego menedżera pakietów.")
        return False
    system_jdk = {"win": "windows", "linux": "linux", "darwin": "mac"}[system]
    arch_jdk = {"x64": "x64", "arm64": "aarch64"}[arch]
    url = f"https://api.adoptium.net/v3/binary/latest/21/ga/{system_jdk}/{arch_jdk}/jdk/hotspot/normal/eclipse"
    exe = ".exe" if system == "win" else ""
    katalog = "jdk-*/Contents/Home" if system == "darwin" else "jdk-*"
    return _zainstaluj_archiwum(url, "jdk", zip_format=system == "win", katalog=katalog,
                                pliki=(f"bin/java{exe}", f"bin/javac{exe}"))

def _domyslna_wersja_node() -> str:
    """Wersja zapasowa, gdy API nodejs.org nie odpowie (albo odpowie bez LTS).

    UWAGA: ta wartość MUSI istnieć na serwerze — sprawdza to test, bo przy pustej
    wersji adres sklejał się w „https://nodejs.org/dist/ /node- -win-x64.zip"
    i kończył błędem 404 (dokładnie tak było w wersji .bat).
    """
    return "v22.11.0"


def _brakujace_pliki_pg() -> list[str]:
    return [n for n in ("run_sql.mjs", "plan_polynomial.mjs", "package.json", "package-lock.json")
            if not _w_tools("pg", n)]


def zainstaluj_pglite(tylko_sprawdz: bool) -> bool:
    from localbench.native import _which
    from localbench.native_ext import pg_runner_path

    node = _which("node")
    if node and pg_runner_path():
        return True
    if tylko_sprawdz:
        return False
    if (braki := _brakujace_pliki_pg()):
        _log(f"[pglite] przywróć pliki projektu w tools/pg: {', '.join(braki)}")
        return False
    npm = _which("npm")
    if not (node and npm):
        _log("[pglite] brak Node.js lub npm")
        return False
    _log("[pglite] npm ci w tools/pg (wersja z package-lock.json)...")
    env = {**os.environ, "PATH": os.path.dirname(node) + os.pathsep + os.environ.get("PATH", "")}
    wynik = subprocess.run([npm, "ci", "--ignore-scripts", "--no-audit", "--no-fund"],
                           cwd=os.path.join(TOOLS, "pg"), env=env, timeout=300)
    return wynik.returncode == 0 and bool(pg_runner_path())


def zainstaluj_python() -> bool:
    if not (braki := _brakujace_pakiety_pythona()):
        return True
    _log(f"[python] instaluję w {sys.executable}; braki: {', '.join(braki)}")
    wynik = subprocess.run([sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
                            "-r", os.path.join(ROOT, "requirements.txt")], timeout=600)
    if wynik.returncode:
        _log("[python] instalacja nie powiodła się. Użyj venv, jeśli Pythonem zarządza system.")
        return False
    return not _brakujace_pakiety_pythona()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sprawdz", action="store_true",
                    help="tylko pokaż stan, nic nie pobieraj")
    ap.add_argument("--tylko", choices=["mingw", "node", "pglite", "java", "kotlin", "python"],
                    help="przygotuj wskazane narzędzie i jego bezpośrednie zależności")
    args = ap.parse_args()
    if sys.version_info < (3, 13):
        ap.error("projekt wymaga Pythona 3.13 lub nowszego")

    _log("Stan narzędzi przed:")
    przed = stan()
    raport(przed)

    if args.sprawdz:
        raport_izolacji()
        return 0

    instalatory = {
        "python": zainstaluj_python,
        "mingw": lambda: zainstaluj_mingw(False),
        "node": lambda: zainstaluj_node(False, wymagaj_npm=(
            args.tylko != "node" and not _brakujace_pliki_pg() and not przed.get("pglite"))),
        "pglite": lambda: zainstaluj_pglite(False),
        "java": zainstaluj_jave,
        "kotlin": zainstaluj_kotlin,
    }
    zaleznosci = {"pglite": ("node",), "kotlin": ("java",)}
    wybrane = {args.tylko, *zaleznosci.get(args.tylko, ())} if args.tylko else instalatory
    nieudane = []
    for nazwa, instaluj in instalatory.items():
        if nazwa not in wybrane:
            continue
        try:
            if instaluj():
                continue
        except (OSError, EOFError, subprocess.SubprocessError, zipfile.BadZipFile, tarfile.TarError) as exc:
            _log(f"[{nazwa}] {exc}")
        nieudane.append(nazwa)

    _log("\nStan narzędzi po:")
    s = stan()
    raport(s)
    izolacja = raport_izolacji()
    if nieudane:
        _log(f"\n[uwaga] nie przygotowano: {', '.join(nieudane)}")
    if args.tylko:
        return int(bool(nieudane))
    return int(bool(nieudane or not all(s.values()) or not izolacja))


if __name__ == "__main__":
    sys.exit(main())
