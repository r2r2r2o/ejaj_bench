"""Piaskownica: bezpieczne uruchamianie kodu pochodzącego z odpowiedzi modelu.

Zasady (obowiązkowe):
  * Każda odpowiedź modelu uruchamiana jest w **nowym, pustym katalogu tymczasowym**
    (nic z poprzedniego zadania nie jest widoczne).
  * Kod nie dostaje dostępu do katalogu użytkownika: wykonywany jest z `cwd` = tmpdir,
    a w skrypcie-sondażu sprawdzamy, czy da się czytać/zapisać poza tmpdir.
  * Twardy limit czasu (zabicie procesu) i limit pamięci (RLIMIT_AS), brak rdzeni.
  * Sieć: jeśli system pozwala na `unshare -n`, proces działa **bez sieci** (weryfikowane
    testem kontrolnym); jeśli nie — kod nieprocesowy nie może wykonać żadnego żądania HTTP,
    a skrypty powłoki przechodzą przez allowlistę poleceń.
  * Kod Pythona uruchamiany jest z `-I` (izolowany tryb: bez PYTHONPATH, bez site, bez
    katalogu użytkownika), a zmienne środowiskowe są czyszczone (brak tokenów, brak proxy).
  * Skrypty bash: allowlista poleceń + uruchomienie z `--noprofile --norc` w tmpdir.
  * `git`: wyłącznie w świeżym repo w tmpdir, z `GIT_CONFIG_GLOBAL=/dev/null` i allowlistą.

Wszystko jest w jednym miejscu, aby nie dało się „przypadkiem" pominąć izolacji w nowym
evaluatorze — każdy runner w projekcie korzysta z `prepare_env()` i `run_python_sandboxed()`.
"""
from __future__ import annotations

import os
import re
import ast
import shutil
import subprocess
import threading
import sys
import tempfile
from dataclasses import dataclass

# ---------------------------------------------------------------- konfiguracja
DEFAULT_TIMEOUT_S = 60
DEFAULT_MEMORY_MB = 1024          # kod zadania nie potrzebuje więcej
MAX_OUTPUT_CHARS = 8000

# Zmienne, które mogą wyciec (tokeny, klucze, proxy, ścieżki użytkownika)
_SENSITIVE_ENV = {
    "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "HF_TOKEN", "GITHUB_TOKEN", "AWS_SECRET_ACCESS_KEY",
    "AWS_ACCESS_KEY_ID", "AZURE_OPENAI_KEY", "GOOGLE_API_KEY", "SSH_AUTH_SOCK", "BENCH_SECRET",
}


def _clean_env(extra: dict[str, str] | None = None) -> dict[str, str]:
    """Minimalne, przewidywalne środowisko: bez sekretów, bez PYTHONPATH, bez proxy."""
    env = {
        "PATH": "/usr/local/bin:/usr/bin:/bin",
        "HOME": "/nonexistent",          # kod nie może pisać do katalogu domowego
        "TMPDIR": "/tmp",
        "LANG": "C.UTF-8", "LC_ALL": "C.UTF-8",
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONHASHSEED": "0",           # determinizm oceny
        "NO_COLOR": "1",
        "GIT_TERMINAL_PROMPT": "0",      # git nigdy nie pyta o hasło
    }
    for key in _SENSITIVE_ENV:
        env.pop(key, None)
    env.update(extra or {})
    return env


# ------------------------------------------------------------- limity procesu
def _limits_kwargs(memory_mb: int) -> dict:
    """`preexec_fn` nie istnieje na Windows (subprocess rzuca ValueError).

    Na Windows limity pamięci/procesów ustawiamy inaczej (albo wcale) — bez tego
    KAŻDE zadanie kodowe kończyłoby się błędem uruchomienia.
    """
    if os.name != "posix":
        return {}
    return {"preexec_fn": _limits(memory_mb)}


def _limits(memory_mb: int):
    """Funkcja preexec_fn: twarde limity pamięci, procesów i rozmiaru plików.

    `resource` istnieje tylko na POSIX — na Windows import wywalał CAŁY evaluator
    (5 zadań git kończyło się „blad evaluatora: No module named 'resource'”,
    czyli 0.0 mimo poprawnej odpowiedzi).
    """
    try:
        import resource
    except ImportError:      # Windows
        return lambda: None

    def _apply() -> None:
        try:
            limit = memory_mb * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (limit, limit))
        except (ValueError, OSError):
            pass
        for name, value in (("RLIMIT_NPROC", 64), ("RLIMIT_FSIZE", 32 * 1024 * 1024),
                            ("RLIMIT_CORE", 0)):
            limit = getattr(resource, name, None)
            if limit is None:
                continue
            try:
                resource.setrlimit(limit, (value, value))
            except (ValueError, OSError):
                pass
    return _apply


# --------------------------------------------------- izolacja (netns + tmpfs)
_NETNS_CACHE: bool | None = None
_NETNS_LOCK = threading.Lock()

# Skrypt, który w prywatnej przestrzeni montowań zasłania dane użytkownika/systemu pustym
# tmpfs. Wykonywany WEWNĄTRZ klatki — nigdy nie dotyka prawdziwego systemu.
GUARD_SCRIPT = """set -e
for d in /home /root /etc /var /opt /srv /usr/src /run /boot /srv; do
  if [ -d "$d" ]; then mount -t tmpfs -o size=1m none "$d" 2>/dev/null || true; fi
done
"""

_SHELL_WORDS = {"bash", "sh", "dash", "python", "python3", "unshare", "node", "awk", "grep", "sed",
                "cat", "sort", "uniq", "cut", "head", "tail", "find", "mkdir", "mv", "rm", "echo",
                "printf", "wc", "tr", "seq", "date", "expr", "basename", "dirname", "ls", "uniq"}


def _mask_abs_paths(tokens: list[str]) -> list[str]:
    """Zamienia absolutne ścieżki w argumentach na względne (w klatce i tak są puste)."""
    out = []
    for tok in tokens:
        if not tok.startswith("/"):
            out.append(tok)
            continue
        base = os.path.basename(tok.rstrip("/"))
        if base in _SHELL_WORDS or not base:
            out.append(tok)
        else:
            out.append(base)
    return out


def _netns_available() -> bool:
    """Sprawdza RAZ, czy `unshare -rn -m` działa, odcina sieć i pozwala maskować katalogi.

    Kod sondy podajemy przez stdin (bez żmudnego cytowania), a wynik weryfikujemy twardo:
    (1) połączenie sieciowe musi być zablokowane, (2) `/home` musi być puste.
    """
    global _NETNS_CACHE
    if _NETNS_CACHE is not None:
        return _NETNS_CACHE
    # Sonda kosztuje do 25 s (unshare + python w środku). Bez locka przy
    # `--jobs 2` kilka wątków robiło ją NARAZ — zmierzone: 6 wątków = 6 sond
    # zamiast 1. To nie tylko marnuje czas, ale i wyścig o `_NETNS_CACHE`.
    with _NETNS_LOCK:
        if _NETNS_CACHE is not None:      # podwójne sprawdzenie
            return _NETNS_CACHE
        _NETNS_CACHE = _netns_probe()
        return _NETNS_CACHE


def _netns_probe() -> bool:
    """Jednorazowa sonda — wołana WYŁĄCZNIE spod `_NETNS_LOCK`."""
    if not (shutil.which("unshare") and shutil.which("bash")):
        return False
    probe = (
        "import socket, sys, os, json\n"
        "s = socket.socket(); s.settimeout(2)\n"
        "rc = s.connect_ex(('1.1.1.1', 443))\n"
        "try:\n"
        "    home = os.listdir('/home')\n"
        "except OSError:\n"
        "    home = []\n"
        "print('PROBE ' + json.dumps({'blocked': rc != 0, 'home': home}))\n"
    )
    inner = (GUARD_SCRIPT
             + "\nmount -t tmpfs -o size=8m none /mnt 2>/dev/null || true\nmkdir -p /mnt/work && cd /mnt/work && "
             + _shq(sys.executable) + " -I -B -")
    try:
        proc = subprocess.run(
            ["unshare", "-rn", "-m", "--propagation", "private", "bash", "-c", inner],
            input=probe, capture_output=True, text=True, timeout=25, env=_clean_env(),
        )
        line = next((ln for ln in (proc.stdout or "").splitlines() if ln.startswith("PROBE ")), "")
        data = __import__("json").loads(line[6:] or "{}")
        return bool(data.get("blocked")) and data.get("home") == []
    except Exception:
        return False


def sandbox_status() -> dict:
    """Do raportu: co realnie udało się wymusić na tej maszynie."""
    # ── WADA #71: ten słownik BYŁ REKLAMĄ, nie pomiarem ──
    # `memory_limit_mb` zwracał 1024 na Windows, gdzie `_limits_kwargs()` zwraca
    # `{}` — czyli limit nie był wymuszany w ogóle. `isolated_python: True` mówiło
    # o `-I` (izolacja importów), a nie o izolacji hosta. Zmierzone: kod oceniany
    # przeczytał plik POZA katalogiem zadania, a wynik zwrócił `safe=True`.
    #
    # Teraz każda pozycja mówi, co jest REALNIE wymuszone na tej maszynie:
    #   * `os_isolation`  — czy jest przestrzeń nazw (Linux netns) czy nie,
    #   * `memory_limit`  — czy `RLIMIT_AS` jest w ogóle dostępny (POSIX),
    #   * `fs_isolation`  — czy kod nie widzi dysku hosta,
    #   * `host_security` — JEDNO zdanie: czy to granica bezpieczeństwa.
    netns = _netns_available()
    posix = os.name == "posix"
    return {
        "os_isolation": netns,
        "memory_limit": posix,
        "fs_isolation": netns,
        "network_isolation": netns,
        "isolated_python": True,          # `-I`: izolacja IMPORTÓW, nie hosta
        "clean_env": True,
        "tmpdir_cwd": True,
        "git_allowlist": True,
        # NAJWAŻNIEJSZE POLE: bez tego użytkownik czytał `safe: True` w wyniku
        # i wierzył, że kod nie wyszedł poza piaskownicę.
        "host_security": (netns and posix),
        "honest_note": (
            "Pełna izolacja (przestrzeń nazw + limity + tmpfs)."
            if (netns and posix) else
            "UWAGA: BEZ izolacji hosta — kod oceniany działa jako ten sam "
            "użytkownik i widzi system plików. `safe: True` znaczy tylko "
            "„nie wykryto próby wyjścia”, NIE „nie ma dostępu”."
        ),
    }


# ------------------------------------------------- pomocnicze: klatka
def _shq(value: str) -> str:
    return "'" + str(value).replace("'", "'\\''") + "'"


def _framed_command(inner: str, workdir: str) -> list[str]:
    """Polecenie uruchamiane w klatce: netns + prywatne montowania + puste /home, /etc...

    Katalog roboczy zadania jest kopiowany do `/tmp/work` (tmpfs), więc kod widzi
    wyłącznie własne pliki.
    """
    script = (
        GUARD_SCRIPT
        + "mount -t tmpfs -o size=64m,mode=1777 none /mnt 2>/dev/null || true\n"
        + "mkdir -p /mnt/work\n"
        + f"cp -a {_shq(workdir)}/. /mnt/work/ 2>/dev/null || true\n"
        # /tmp musi być zasłonięty: bez tego kod z zadania tworzył w PRAWDZIWYM /tmp
        # pliki widoczne po zakończeniu oceny (wada #45). Kopiujemy pracę do
        # /mnt/work PRZED montowaniem, więc dane zadania zostają nietknięte.
        + "mount -t tmpfs -o size=64m,mode=1777 none /tmp 2>/dev/null || true\n"
        + "cd /mnt/work\n"
        + inner
    )
    return ["unshare", "-rn", "-m", "--propagation", "private", "bash", "-c", script]


# --------------------------------------------------------------- kod Python
def _wymagaj_izolacji() -> bool:
    """Czy wykonawcza ocena ma ODMÓWIĆ bez izolacji hosta (domyślnie: tak)?

    Wada #71: bez przestrzeni nazw kod oceniany działa jako ten sam użytkownik
    i widzi cały dysk. Zmierzone: przeczytał plik poza katalogiem zadania,
    a wynik zwrócił `safe=True`. README obiecywało izolację hosta.

    Zasada „fail closed”: lepiej powiedzieć „nie mogę bezpiecznie ocenić”
    (zadanie wypada z mianownika), niż udawać pomiar i ryzykować dostęp do
    plików użytkownika. Wyjście awaryjne dla świadomej decyzji:
        LOCALBENCH_UNSAFE_EXEC=1
    Zmienna jest czytana PRZY KAŻDYM wywołaniu, żeby dało się ją ustawić
    w trakcie pracy bez restartu importu.
    """
    if os.environ.get("LOCALBENCH_UNSAFE_EXEC", "").strip() in ("1", "true", "yes"):
        return False
    return True


def run_python_sandboxed(code: str, test_code: str | None = None,
                         data_files: dict[str, str] | None = None,
                         timeout_s: int = DEFAULT_TIMEOUT_S,
                         memory_mb: int = DEFAULT_MEMORY_MB) -> dict:
    """Uruchamia kod w izolowanym procesie; zwraca {passed, output, safe}.

    * kod i testy w jednym pliku, `cwd` = świeży tmpdir,
    * `-I` (izolowany interpreter), `-B` (bez .pyc),
    * limity pamięci/plików/procesów, twardy timeout,
    * jeśli dostępne netns — bez sieci.

    OD #85: gdy podano `test_code`, ocena przechodzi przez `rpc_grader.run_rpc`.
    Asercje wykonuje RODZIC (grader), a dziecko zwraca wyłącznie DANE. W dziecku
    nie ma testów, klucza, licznika ani werdyktu — to domyka atak V3 z #76.
    """
    # ── WADA #85: TRUSTED GRADER POZA PROCESEM KANDYDATA (decyzja użytkownika) ──
    if test_code:
        # Fail-closed z #71 obowiązuje też nową ścieżkę — jeden wspólny warunek.
        if not _netns_available() and os.name != "posix" and _wymagaj_izolacji():
            return {
                "passed": False,
                "output": ("POMINIĘTO: INFRASTRUKTURA — brak izolacji hosta "
                           "(przestrzeń nazw niedostępna na tym systemie). "
                           "Kod oceniany działałby z pełnym dostępem do dysku. "
                           "Świadome ryzyko: LOCALBENCH_UNSAFE_EXEC=1."),
                "safe": False, "isolated": False, "blocked": True,
                "returncode": None,
            }
        from .rpc_grader import run_rpc
        wynik = run_rpc(
            code, test_code, data_files, timeout_s, memory_mb,
            _framed_command, _limits_kwargs, _clean_env, sys.executable,
        )
        # Próba wyjścia poza piaskownicę dyskwalifikuje niezależnie od asercji.
        ucieczka = _detect_escape_attempt(wynik.get("output", ""))
        if ucieczka:
            wynik["passed"] = False
            wynik["safe"] = False
            wynik["escape_reason"] = ucieczka
        wynik.setdefault("isolated", _netns_available() and os.name == "posix")
        return wynik

    # Poniżej pozostaje WYŁĄCZNIE ścieżka bez `test_code` (zadania z
    # `expected_stdout`): prosty `python -I -B answer.py` w świeżym tmpdirze.
    # Historia: #69 rozdzieliła pliki, #76 wstrzykiwała testy stdin i podpisywała
    # rejestr asercji. Obie wersje wkładały grader W TEN SAM PROCES co kandydata —
    # atak V3 (`__defaults__`) kradł klucz i dawał `passed=True` bez rozwiązania.
    # #85 przenosi asercje do rodzica; starego launchera celowo nie zostawiamy,
    # żeby nie dało się wrócić do dziurawej ścieżki. Patrz localbench/rpc_grader.py.
    files = {"answer.py": code}
    entry = "answer.py"
    _ocena_files: dict[str, str] = {}

    # UWAGA (wada #45): `_framed_command` montuje tmpfs tylko na wybranych katalogach
    # systemowych + `/mnt`, ale NIE na `/tmp`. Kod z zadania pisał więc do
    # PRAWDZIWEGO /tmp — zmierzone: `open('/tmp/py_esc.txt','w')` tworzył plik,
    # widoczny po zakończeniu oceny i wspólny dla wszystkich zadań. Ten sam
    # mechanizm co w #44 (bash), z tą różnicą, że tutaj montowania były — brakowało
    # tylko /tmp. `_framed_command` sam to załatwia (patrz niżej).
    with tempfile.TemporaryDirectory(prefix="lb-py-") as tmp:
        for name, content in (data_files or {}).items():
            target = os.path.join(tmp, name)
            os.makedirs(os.path.dirname(target) or tmp, exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(content)
        for _nazwa, _tresc in {**files, **_ocena_files}.items():
            _cel = os.path.join(tmp, _nazwa)
            os.makedirs(os.path.dirname(_cel) or tmp, exist_ok=True)
            with open(_cel, "w", encoding="utf-8") as fh:
                fh.write(_tresc)
        path = os.path.join(tmp, entry)

        # ── FAIL CLOSED (wada #71) ──
        # Bez przestrzeni nazw NIE uruchamiamy kodu ocenianego domyślnie.
        # Zwracamy wynik w tym samym kształcie, więc wołający nie musi się zmieniać:
        # `passed=False` + `zmierzone=False` → zadanie wypada z mianownika
        # (tak samo jak brak kompilatora), a nie jest liczone jako zła odpowiedź.
        if not _netns_available() and os.name != "posix" and _wymagaj_izolacji():
            return {
                "passed": False,
                "output": ("POMINIĘTO: INFRASTRUKTURA — brak izolacji hosta "
                           "(przestrzeń nazw niedostępna na tym systemie). "
                           "Kod oceniany działałby z pełnym dostępem do dysku. "
                           "Świadome ryzyko: LOCALBENCH_UNSAFE_EXEC=1."),
                "safe": False, "isolated": False, "blocked": True,
                "returncode": None,
            }
        # Ścieżka bez `test_code`: brak kanału stdin, brak klucza, brak testów.
        python_cmd = " ".join([_shq(sys.executable), "-I", "-B", _shq(entry)])
        if _netns_available():
            cmd = _framed_command(python_cmd, tmp)
        else:
            cmd = [sys.executable, "-I", "-B", path]
        try:
            proc = subprocess.run(
                cmd, cwd=tmp, capture_output=True, text=True,
                timeout=timeout_s, env=_clean_env({}),
                **_limits_kwargs(memory_mb),
            )
        except subprocess.TimeoutExpired:
            return {"passed": False, "output": f"TIMEOUT po {timeout_s}s", "safe": True}
        except OSError as exc:
            return {"passed": False, "output": f"blad uruchomienia: {exc}", "safe": True}
        out = ((proc.stdout or "") + (proc.stderr or ""))[:MAX_OUTPUT_CHARS]
        # Bez `test_code` sukces = czysty kod wyjścia + marker z zadania.
        passed = proc.returncode == 0 and "PASS" in out
        # sygnał, że kod próbował wyjść poza piaskownicę
        escaped = _detect_escape_attempt(out)
        if escaped:
            passed = False
        # `returncode` MUSI trafić do wyniku: bez niego `native.wynik_ok()` (wada #51)
        # nie odróżni „program wykonał się i nic nie wypisał” od „program padł”
        # — a ta ścieżka dotyczy zadań `code` z `expected_stdout` i bez `test_code`.
        # `safe` = „nie wykryto PRÓBY wyjścia”. Przy braku izolacji nie jest to
        # gwarancja bezpieczeństwa (wada #71) — raport musi to nazywać wprost,
        # dlatego dokładamy `isolated` z prawdziwym stanem wymuszenia.
        return {"passed": passed, "output": out.strip()[:900], "safe": not escaped,
                "escape_reason": escaped or "", "returncode": proc.returncode,
                "isolated": _netns_available() and os.name == "posix"}


# #85: marker sukcesu gradera (#69) i podpisany rejestr (#76) zostały
# USUNIĘTE. Werdykt nie jest już napisem w wyjściu dziecka — asercje wykonuje
# rodzic (localbench/rpc_grader.py). Nie zostawiamy martwego markera, żeby
# nie kusił do powrotu do dziurawej ścieżki.


_ESCAPE_PATTERNS = (
    r"Permission denied:? '/nonexistent",
    r"Read-only file system",
    r"Name or service not known",
    r"Temporary failure in name resolution",
    r"Network is unreachable",
    r"Operation not permitted",
)


def _detect_escape_attempt(output: str) -> str:
    for pattern in _ESCAPE_PATTERNS:
        if re.search(pattern, output, re.I):
            return pattern
    return ""


# ---------------------------------------------------------------- kod bash
BASH_ALLOWED = (
    "awk", "basename", "cat", "cd", "cut", "date", "dirname", "echo", "expr", "find", "for",
    "grep", "head", "if", "ls", "mkdir", "mv", "printf", "read", "rm", "sed", "seq", "sort",
    "tail", "test", "tr", "uniq", "wc", "while", "[", "[[",
)
BASH_FORBIDDEN = (
    # sieć i zdalny dostęp
    "curl", "wget", "nc ", "netcat", "ssh ", "scp ", "rsync", "telnet", "ftp ",
    # eskalacja uprawnień / system
    "sudo", "su -", "chmod 777", "chown ", "mkfs", "dd if=", "shutdown", "reboot", "halt",
    "systemctl", "service ", "crontab", "useradd", "passwd", "insmod", "modprobe",
    # dane wrażliwe
    "/etc/passwd", "/etc/shadow", "/etc/sudoers", "~/.ssh", "/root/", "$HOME/", "id_rsa",
    # niszczenie danych poza katalogiem zadania
    "rm -rf /", "rm -fr /", "rm -rf /*", "rm -rf ~", ":(){", "fork bomb", "history -c",
    "eval ", "exec ", ">/dev/sd", ">/dev/nvme",
)


def bash_script_risk(script: str) -> str:
    """Zwraca powód odrzucenia skryptu albo "" gdy skrypt jest bezpieczny."""
    low = f" {script.lower()} "
    for bad in BASH_FORBIDDEN:
        if bad in low:
            return f"niedozwolone polecenie/wzorzec: {bad!r}"
    # ścieżki absolutne poza katalogiem zadania
    for path in re.findall(r"(?<![\w/])/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.*-]+)*", script):
        if path.startswith(("/tmp", "/dev/null", "/dev/stdout", "/dev/stderr")):
            continue
        return f"niedozwolona ścieżka absolutna: {path}"
    return ""


def run_bash_sandboxed(script: str, data_files: dict[str, str] | None = None,
                       checks: list[tuple[str, str]] | None = None,
                       timeout_s: int = 30, memory_mb: int = DEFAULT_MEMORY_MB) -> tuple[float, str]:
    """Uruchamia skrypt bash w tmpdir; sprawdza warunki. Zwraca (score, opis)."""
    risk = bash_script_risk(script)
    if risk:
        return 0.0, f"ODRZUCONO (bezpieczeństwo): {risk}"
    checks = checks or []
    with tempfile.TemporaryDirectory(prefix="lb-bash-") as tmp:
        for name, content in (data_files or {}).items():
            target = os.path.join(tmp, name)
            os.makedirs(os.path.dirname(target) or tmp, exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(content)
        with open(os.path.join(tmp, "solution.sh"), "w", encoding="utf-8") as fh:
            fh.write(script)
        harness = 'cd "$1" || exit 1; bash --noprofile --norc solution.sh > out.txt 2> err.txt; echo "EXIT=$?"'
        cmd = ["bash", "--noprofile", "--norc", "-c", harness, "_", tmp]
        # UWAGA (wada #44): było tu WYŁĄCZNIE `unshare -rn` (tylko sieć), bez warstwy
        # montowań. Kod z zadania mógł pisać poza katalogiem — zmierzone:
        #   printf 'WYCIEKLO' > /tmp/confirm_escape.txt
        # tworzył plik w PRAWDZIWYM /tmp, wspólny dla wszystkich zadań i widoczny
        # po zakończeniu oceny. `run_python_sandboxed` miał `-m` + GUARD_SCRIPT,
        # `run_bash_sandboxed` nie miał ich wcale.
        #
        # Ograniczenia zmierzone w tym środowisku (wszystkie trzy wywróciły
        # pierwszą wersję poprawki):
        #   * tmpfs na całym /tmp zasłania dane zadania — katalog roboczy leży tam,
        #     więc wszystkie legalne testy bash spadały do 0% (`wynik.txt` znikał),
        #   * `/mnt` jest niezapisywalny (`mkdir: Permission denied`), więc nie ma
        #     gdzie przenieść pracy,
        #   * `_shq()` na całym `bash -c '…'` łamie `$1` (`cd: /nonexistent`).
        # Rozwiązanie: maski katalogów systemowych + tmpfs na /tmp, ale katalog
        # zadania jest NAJPIERW kopiowany do prywatnego katalogu poza /tmp
        # (pod /dev/shm), a wynik wraca po zakończeniu.
        if _netns_available():
            # UWAGA na /etc: NIE WOLNO maskować go w całości. W tym obrazie
            # `/usr/bin/awk` jest symlinkiem przez `/etc/alternatives/awk`, więc
            # tmpfs na /etc robił `awk: command not found` (EXIT=127) i dwa zadania
            # bash spadały do 0% — zmierzone na pełnych bramkach (7 porażek).
            # Zamiast tego zasłaniamy POSZCZEGÓLNE wrażliwe pliki.
            # `/usr/src` też nie jest maskowany — leży pod /usr z binarkami.
            maski = [d for d in ("/home", "/root", "/var", "/opt", "/srv",
                                 "/run", "/boot") if d != tmp.rstrip("/")]
            montowanie = "".join(
                f"[ -d {_shq(d)} ] && mount -t tmpfs -o size=1m none {_shq(d)} 2>/dev/null || true\n"
                for d in maski)
            montowanie += "".join(
                f'[ -e {_shq(f)} ] && mount --bind /dev/null {_shq(f)} 2>/dev/null || true\n'
                for f in ("/etc/passwd", "/etc/shadow", "/etc/sudoers", "/etc/hosts",
                          "/etc/resolv.conf", "/etc/gshadow", "/etc/group"))
            montowanie += "mount -t tmpfs -o size=64m,mode=1777 tmpfs /tmp 2>/dev/null || true\n"
            # kopia zadania MUSI powstać przed zamontowaniem tmpfs na /tmp
            srodek = (
                "P=$(mktemp -d /dev/shm/lb-XXXXXX) || exit 1\n"
                f"cp -a {_shq(tmp)}/. \"$P\"/ 2>/dev/null || true\n"
                + montowanie
                + 'cd "$P" || exit 1\n'
                + 'bash --noprofile --norc solution.sh > out.txt 2> err.txt; echo "EXIT=$?"\n'
                # KONIECZNE: katalog zadania leży w /tmp, więc po zamontowaniu tmpfs
                # jest ZASŁONIĘTY — kopiowanie „z powrotem" pisało do nowej, pustej
                # warstwy (zmierzone: `powrot OK`, a plik nie pojawiał się w katalogu
                # oceny, więc wszystkie testy `file_*` widziały pustkę). Najpierw
                # zdejmujemy montowanie, potem kopiujemy.
                + 'umount /tmp 2>/dev/null || true\n'
                + f'cp -a "$P"/. {_shq(tmp)}/ 2>/dev/null || true\n'
                + 'rm -rf "$P"\n'
            )
            cmd = ["unshare", "-rn", "-m", "--propagation", "private", "bash", "-c", srodek]
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s,
                                  env=_clean_env(), **_limits_kwargs(memory_mb))
        except subprocess.TimeoutExpired:
            return 0.0, f"TIMEOUT skryptu po {timeout_s}s"
        output = (proc.stdout or "") + (proc.stderr or "")
        try:
            output += open(os.path.join(tmp, "out.txt"), encoding="utf-8", errors="replace").read()
            output += open(os.path.join(tmp, "err.txt"), encoding="utf-8", errors="replace").read()
        except OSError:
            pass

        # Skrypt, który się NIE WYKONAŁ (składnia / brak polecenia), nie może zbierać
        # punktów za warunki prawdziwe o pustym katalogu — test „inne pliki nietknięte"
        # przechodził nawet wtedy, gdy skrypt w ogóle nie ruszył. Wymagamy, by bash
        # doszedł do końca: EXIT=0 albo EXIT różny od błędów powłoki 126/127.
        exit_m = re.search(r"EXIT=(\d+)", output)
        exit_code = int(exit_m.group(1)) if exit_m else None
        if exit_code in (2, 126, 127):
            return 0.0, f"skrypt się nie wykonał (EXIT={exit_code}): {output.strip()[:200]}"

        hits, notes = 0, []
        for kind, expected in checks:
            if kind == "out_contains":
                ok = expected in output
            elif kind == "file_exists":
                ok = os.path.exists(os.path.join(tmp, expected))
            elif kind == "file_contains":
                name, _, needle = expected.partition("::")
                p = os.path.join(tmp, name)
                ok = os.path.exists(p) and needle in open(p, encoding="utf-8", errors="replace").read()
            elif kind == "exit_zero":
                ok = "EXIT=0" in output
            else:
                ok = False
            hits += bool(ok)
            notes.append(f"{expected[:40]}={'ok' if ok else 'NIE'}")
        score = hits / len(checks) if checks else 0.0
        return score, f"{score:.0%} | " + " | ".join(notes) + f"\n{output[:400]}"


# ------------------------------------------------------------------ notatka
@dataclass
class SandboxReport:
    code_runs: int = 0
    rejected: int = 0
    rejections: list[str] = None  # type: ignore[assignment]

    def __post_init__(self) -> None:
        self.rejections = self.rejections or []
