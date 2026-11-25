"""Piaskownica: bezpieczne uruchamianie kodu pochodzącego z odpowiedzi modelu.

Zasady (obowiązkowe):
  * Każda odpowiedź modelu uruchamiana jest w **nowym, pustym katalogu tymczasowym**
    (nic z poprzedniego zadania nie jest widoczne).
  * Kod nie dostaje dostępu do katalogu użytkownika: wykonywany jest z `cwd` = tmpdir,
    a w skrypcie-sondażu sprawdzamy, czy da się czytać/zapisać poza tmpdir.
  * Twardy limit czasu (zabicie procesu) i limit pamięci (RLIMIT_AS), brak rdzeni.
  * Sieć: `unshare -rn -m` + prywatne montowania tmpfs. Sonda (#90) ZAKŁADA
    prawdziwy plik-świadka w katalogu pakietu i z wnętrza klatki próbuje go
    przeczytać ORAZ zmodyfikować; rodzic sprawdza, że plik jest nietknięty.
    Sama obecność `unshare`, puste `/home` i zablokowany `connect_ex()` nie
    wystarczają — to „inspected, not executed" z oceny zewnętrznej.
  * **FAIL-CLOSED (#90, P0):** bez ZWERYFIKOWANEJ izolacji hosta ocena
    wykonawcza ODMawia we WSZYSTKICH ścieżkach (Python/RPC/bash/native/
    mini-SWE/`_evaluate`). Zadanie wypada z mianownika jako INFRASTRUKTURA,
    a nie dostaje zera za „złą odpowiedź". Jawna zgoda operatora:
    `LOCALBENCH_UNSAFE_EXEC=1` — wtedy `safe` jest zawsze `False`.
    `LOCALBENCH_FORCE_NO_ISOLATION=1` wymusza odmowę do audytu/CI.
  * Tymczasowy katalog, `python -I`, czyste env i allowlista poleceń to
    WYGODA, nie granica bezpieczeństwa — ocena zewnętrzna wprost: „A temporary
    cwd, Python -I and command-name filters are not sufficient".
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
# (#90) Pelny werdykt sondy — nie tylko bool "unshare dziala".
_IZOLACJA_CACHE: dict | None = None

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
    """Czy `unshare -rn -m` działa ORAZ klatka naprawdę zasłania hosta.

    Wynik jest cache'owany (sonda kosztuje do 25 s). Wymuszenie testowe
    (`bez_izolacji()`) ma pierwszeństwo — dzięki temu jedna polityka widzi
    ten sam werdykt w `sandbox`, `quality`, `rpc_grader` i `mini_swe`.
    """
    global _NETNS_CACHE
    if _WYMUSZONA_IZOLACJA is not None:
        return bool(_WYMUSZONA_IZOLACJA["isolated"])
    if _wymuszenie_srodowiskowe() is not None:
        return False
    if _NETNS_CACHE is not None:
        return _NETNS_CACHE
    # Bez locka przy `--jobs 2` kilka wątków robiło sondę NARAZ (zmierzone:
    # 6 wątków = 6 sond). To nie tylko marnuje czas, ale i wyścig o cache.
    with _NETNS_LOCK:
        if _NETNS_CACHE is not None:      # podwójne sprawdzenie
            return _NETNS_CACHE
        _NETNS_CACHE = _netns_probe()
        return _NETNS_CACHE


def _netns_probe() -> bool:
    """Sonda RZECZYWISTEGO workera: chroot, Landlock, seccomp i świadkowie.

    Wcześniejsza sonda maskowała /home, ale kandydat mógł wykonać `umount`,
    a native/mini-SWE w ogóle nie korzystały z sondowanej klatki. Testujemy
    teraz dokładnie ten launcher, którego używają wszystkie ścieżki.
    """
    global _IZOLACJA_CACHE
    from .isolated_worker import probe
    _IZOLACJA_CACHE = probe()
    return bool(_IZOLACJA_CACHE.get("isolated"))


def _werdykt(izolacja: bool, siec: bool, ukryty: bool, intact: bool,
             powod: str) -> dict:
    return {"isolated": bool(izolacja), "network_blocked": bool(siec),
            "host_sentinel_hidden": bool(ukryty),
            "host_sentinel_intact": bool(intact),
            "verified": bool(izolacja), "reason": powod}


# ── #90: JEDNA polityka wykonania dla calego projektu ─────────────────────
_WYMUSZONA_IZOLACJA: dict | None = None       # tylko do testow / audytu


def _wymuszenie_srodowiskowe() -> dict | None:
    """`LOCALBENCH_FORCE_NO_ISOLATION=1` = audyt fail-closed na dowolnej maszynie.

    To nie jest obejscie zabezpieczen (przeciwnie: wylacza mozliwosc
    wykonania kodu). Pozwala uzytkownikowi i CI sprawdzic ODMOWE nawet tam,
    gdzie `unshare` dziala.
    """
    if os.environ.get("LOCALBENCH_FORCE_NO_ISOLATION", "").strip().lower() in (
            "1", "true", "yes"):
        return _werdykt(False, False, False, False,
                        "brak izolacji wymuszony przez LOCALBENCH_FORCE_NO_ISOLATION")
    return None


@__import__("contextlib").contextmanager
def bez_izolacji(powod: str = "wymuszone w tescie"):
    """Tymczasowo udaje brak izolacji hosta (kontrprzyklady, audyt, CI).

    Uzywane WYLACZNIE przez testy: pozwala sprawdzic fail-closed na maszynie,
    na ktorej `unshare` dziala. Zmienia werdykt dla WSZYSTKICH wywolan
    (`_netns_available`, `host_isolation`, `exec_policy`), wiec nie da sie
    obejsc bramy przez inny modul.
    """
    global _WYMUSZONA_IZOLACJA
    poprzedni = _WYMUSZONA_IZOLACJA
    _WYMUSZONA_IZOLACJA = _werdykt(False, False, False, False, powod)
    try:
        yield _WYMUSZONA_IZOLACJA
    finally:
        _WYMUSZONA_IZOLACJA = poprzedni


def host_isolation() -> dict:
    """Werdykt o faktycznej izolacji hosta (z prawdziwa sonda, cache'owany)."""
    if _WYMUSZONA_IZOLACJA is not None:
        return dict(_WYMUSZONA_IZOLACJA)
    _srodowisko = _wymuszenie_srodowiskowe()
    if _srodowisko is not None:
        return _srodowisko
    available = _netns_available()  # zapewnia, że sonda się wykonała
    if _IZOLACJA_CACHE is not None:
        result = _werdykt(False, False, False, False, "brak zweryfikowanego workera")
        result.update(_IZOLACJA_CACHE)
        if available != bool(result.get("isolated")):
            return _werdykt(False, False, False, False, "niespójny cache sondy izolacji")
        return result
    return _werdykt(False, False, False, False,
                    "brak wyniku sondy izolacji")


def unsafe_exec_enabled() -> bool:
    """Jawna, swiadoma zgoda operatora na uruchomienie kodu BEZ izolacji."""
    return os.environ.get("LOCALBENCH_UNSAFE_EXEC", "").strip().lower() in (
        "1", "true", "yes")


def exec_policy() -> dict:
    """JEDYNE zrodlo decyzji: czy wolno wykonac kod kandydata."""
    iz = host_isolation()
    unsafe = unsafe_exec_enabled()
    if iz["isolated"]:
        tryb, dozwolone, powod = "isolated", True, iz["reason"]
    elif unsafe:
        tryb, dozwolone = "unsafe", True
        powod = ("UWAGA: kod kandydata dziala BEZ izolacji hosta, z pelnym "
                 "dostepem do dysku (LOCALBENCH_UNSAFE_EXEC). Wynik NIE jest "
                 "bezpiecznym pomiarem; `safe` jest zawsze False.")
    else:
        tryb, dozwolone = "refused", False
        powod = ("brak zweryfikowanej izolacji hosta — ocena wykonawcza "
                 "ZABLOKOWANA (fail-closed). " + iz["reason"])
    return {"isolated": bool(iz["isolated"]), "exec_allowed": bool(dozwolone),
            "mode": tryb, "unsafe_override": bool(unsafe),
            "unsafe": bool(unsafe and not iz["isolated"]),
            "reason": powod, "probe": iz}


def require_host_isolation() -> dict | None:
    """Brama: zwraca gotowy wynik ODMOWY albo None, gdy wolno wykonac kod.

    Wada #71: poprzedni warunek mial `and os.name != "posix"`, wiec na
    LINUKSIE bez netns odmowa nigdy nie nastepowala — dokladnie ta luka,
    ktora ocena zewnetrzna nazwala P0. Teraz jedno miejsce decyduje o
    WSZYSTKICH sciezkach wykonawczych.
    """
    pol = exec_policy()
    if pol["exec_allowed"]:
        return None
    return {
        "passed": False,
        "output": ("POMINIĘTO: INFRASTRUKTURA — brak zweryfikowanej izolacji "
                   "hosta. " + pol["reason"] +
                   " Swiadoma zgoda: LOCALBENCH_UNSAFE_EXEC=1."),
        "safe": False, "isolated": False, "blocked": True,
        "returncode": None, "unsafe": False, "policy": pol,
    }


def _stamp_policy(wynik: dict) -> dict:
    """Nigdy nie raportuj `safe: True`, gdy kod nie byl odizolowany."""
    pol = exec_policy()
    wynik.setdefault("isolated", pol["isolated"])
    if pol["unsafe"]:
        wynik["isolated"] = False
        wynik["unsafe"] = True
        wynik["safe"] = False
        wynik["unsafe_note"] = pol["reason"]
    return wynik


def _wymagaj_izolacji() -> bool:
    """Alias dla starej nazwy (#71): True = odmawiaj bez izolacji."""
    return not unsafe_exec_enabled()


def worker_run(cmd, *, cwd, timeout, env=None, readonly=(), **kwargs):
    """Jedyna ścieżka synchroniczna do workera; bez cichego fallbacku."""
    from .isolated_worker import WorkerUnavailable, run
    policy = exec_policy()
    if not policy["exec_allowed"]:
        raise WorkerUnavailable(policy["reason"])
    return run(cmd, cwd=cwd, timeout=timeout, env=env, readonly=readonly,
               isolated=policy["mode"] == "isolated", **kwargs)


def worker_spawn(cmd, *, cwd, env=None, readonly=(), **kwargs):
    """Jedyna ścieżka interaktywna (RPC) do tego samego workera."""
    from .isolated_worker import WorkerUnavailable, spawn
    policy = exec_policy()
    if not policy["exec_allowed"]:
        raise WorkerUnavailable(policy["reason"])
    return spawn(cmd, cwd=cwd, env=env, readonly=readonly,
                 isolated=policy["mode"] == "isolated", **kwargs)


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
    pol = exec_policy()
    netns = bool(pol["isolated"])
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
        # (#90) Jedna polityka: czy wolno W OGÓLE uruchomić kod kandydata.
        "host_sentinel_verified": bool(host_isolation()["host_sentinel_intact"]
                                       and host_isolation()["host_sentinel_hidden"]),
        "exec_allowed": pol["exec_allowed"],
        "exec_mode": pol["mode"],
        "unsafe_override": pol["unsafe_override"],
        "honest_note": (
            "Izolacja workera (rootfs + Landlock + seccomp + namespace), "
            "zweryfikowana plikami-świadkami; współdzieli jądro hosta."
            if pol["mode"] == "isolated" else pol["reason"]
        ),
    }


# ------------------------------------------------- pomocnicze: klatka
def _shq(value: str) -> str:
    return "'" + str(value).replace("'", "'\\''") + "'"


def _framed_command(inner: str, workdir: str) -> list[str]:
    """Historyczny interfejs: stara klatka była podatna na `umount`.

    Nie można bezpiecznie zwrócić listy argv bez kanału potwierdzenia setupu.
    Wywołujący ma użyć `worker_run` lub `worker_spawn`.
    """
    from .isolated_worker import WorkerUnavailable
    raise WorkerUnavailable("stara klatka jest wyłączona; użyj wspólnego workera")


# --------------------------------------------------------------- kod Python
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
        _odmowa = require_host_isolation()
        if _odmowa:
            return _odmowa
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
        return _stamp_policy(wynik)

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
        from .util import safe_join
        for name, content in (data_files or {}).items():
            target = safe_join(tmp, name)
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
        _odmowa = require_host_isolation()
        if _odmowa:
            return _odmowa
        # Ten sam worker co RPC/native/mini-SWE; bez starej klatki i bez
        # przejścia do podprocesu hosta w razie błędu konfiguracji.
        from .isolated_worker import WorkerUnavailable
        try:
            proc = worker_run(
                [sys.executable, "-I", "-B", path], cwd=tmp,
                timeout=timeout_s, env=_clean_env({}),
                **_limits_kwargs(memory_mb),
            )
        except subprocess.TimeoutExpired:
            return _stamp_policy({"passed": False, "output": f"TIMEOUT po {timeout_s}s", "safe": True})
        except (WorkerUnavailable, OSError) as exc:
            return _stamp_policy({"passed": False, "output": f"POMINIĘTO: INFRASTRUKTURA: {exc}",
                                  "safe": False, "isolated": False, "blocked": True})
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
        return _stamp_policy({
            "passed": passed, "output": out.strip()[:900], "safe": not escaped,
            "escape_reason": escaped or "", "returncode": proc.returncode,
            "isolated": _netns_available() and os.name == "posix"})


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
    _odmowa = require_host_isolation()
    if _odmowa:
        return 0.0, _odmowa["output"]
    risk = bash_script_risk(script)
    if risk:
        return 0.0, f"ODRZUCONO (bezpieczeństwo): {risk}"
    checks = checks or []
    with tempfile.TemporaryDirectory(prefix="lb-bash-") as tmp:
        from .util import safe_join
        for name, content in (data_files or {}).items():
            target = safe_join(tmp, name)
            os.makedirs(os.path.dirname(target) or tmp, exist_ok=True)
            # Zachowaj bajty LF zadane w fixture również na Windows; bez
            # translacji tekstowej, która wprowadzałaby niejawne CRLF.
            with open(target, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(content)
        with open(os.path.join(tmp, "solution.sh"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(script)
        # Skrypt i jego pliki pozostają w katalogu zadania. Worker udostępnia
        # go jako jedyny zapisywalny bind-mount; /tmp workera jest prywatny.
        from .isolated_worker import WorkerUnavailable
        # Próba tego samego interpretera w tym samym workerze PRZED kandydatem.
        # Kandydat nie może wypisać znacznika na stdout harnessu: jego strumienie
        # są przekierowane do plików. Nie obchodzimy polityki izolacji.
        harness = ("bash --noprofile --norc -c 'printf __LB_BASH_HEALTH_OK__' || exit 125; "
                   "printf '\\n'; bash --noprofile --norc solution.sh > out.txt 2> err.txt; echo \"EXIT=$?\"")
        try:
            proc = worker_run(["bash", "--noprofile", "--norc", "-c", harness],
                              cwd=tmp, timeout=timeout_s, env=_clean_env(),
                              **_limits_kwargs(memory_mb))
        except subprocess.TimeoutExpired:
            note = " [UNSAFE]" if exec_policy()["unsafe"] else ""
            return 0.0, f"TIMEOUT skryptu po {timeout_s}s{note}"
        except (WorkerUnavailable, OSError) as exc:
            return 0.0, f"POMINIĘTO: INFRASTRUKTURA: {exc}"
        output = (proc.stdout or "") + (proc.stderr or "")
        if not re.search(r'(?m)^__LB_BASH_HEALTH_OK__$', proc.stdout or ''):
            return 0.0, "POMINIĘTO: INFRASTRUKTURA: nieudana próba interpretera Bash w workerze: " + output[:300]
        from .util import safe_join
        stdout_text = ""
        try:
            with open(safe_join(tmp, "out.txt"), encoding="utf-8", errors="replace", newline="") as fh:
                stdout_text = fh.read()
            output += stdout_text
            with open(safe_join(tmp, "err.txt"), encoding="utf-8", errors="replace", newline="") as fh:
                output += fh.read()
        except (OSError, ValueError):
            pass

        # Skrypt, który się NIE WYKONAŁ (składnia / brak polecenia), nie może zbierać
        # punktów za warunki prawdziwe o pustym katalogu — test „inne pliki nietknięte"
        # przechodził nawet wtedy, gdy skrypt w ogóle nie ruszył. Wymagamy, by bash
        # doszedł do końca: EXIT=0 albo EXIT różny od błędów powłoki 126/127.
        # Status pochodzi wyłącznie z zaufanego harnessu, nie z tekstu
        # wypisanego przez kandydata w out.txt albo err.txt.
        exit_m = re.search(r"(?m)^EXIT=(\d+)\s*$", proc.stdout or "")
        exit_code = int(exit_m.group(1)) if exit_m and proc.returncode == 0 else None
        if exit_code is None:
            return 0.0, "POMINIĘTO: INFRASTRUKTURA: brak statusu harnessu Bash: " + output[:300]
        if exit_code in (2, 126, 127):
            return 0.0, f"skrypt się nie wykonał (EXIT={exit_code}): {output.strip()[:200]}"

        hits, notes = 0, []
        for kind, expected in checks:
            if kind == "out_contains":
                ok = expected in output
            elif kind == "stdout_exact":
                ok = stdout_text == expected
            elif kind == "file_absent":
                try:
                    ok = not os.path.lexists(safe_join(tmp, expected))
                except ValueError:
                    ok = False
            elif kind == "file_exact":
                name, _, contents = expected.partition("::")
                try:
                    with open(safe_join(tmp, name), 'rb') as fh:
                        ok = fh.read() == contents.encode('utf-8')
                except (ValueError, OSError):
                    ok = False
            elif kind == "file_exists":
                try:
                    ok = os.path.exists(safe_join(tmp, expected))
                except ValueError:
                    ok = False
            elif kind == "file_contains":
                name, _, needle = expected.partition("::")
                try:
                    p = safe_join(tmp, name)
                    ok = os.path.exists(p) and needle in open(p, encoding="utf-8", errors="replace").read()
                except (ValueError, OSError):
                    ok = False
            elif kind == "exit_zero":
                ok = exit_code == 0
            else:
                ok = False
            hits += bool(ok)
            notes.append(f"{expected[:40]}={'ok' if ok else 'NIE'}")
        score = hits / len(checks) if checks else 0.0
        note = " [UNSAFE: safe=False]" if exec_policy()["unsafe"] else ""
        return score, f"{score:.0%}{note} | " + " | ".join(notes) + f"\n{output[:400]}"


# ------------------------------------------------------------------ notatka
@dataclass
class SandboxReport:
    code_runs: int = 0
    rejected: int = 0
    rejections: list[str] = None  # type: ignore[assignment]

    def __post_init__(self) -> None:
        self.rejections = self.rejections or []
