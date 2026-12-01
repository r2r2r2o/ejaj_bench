"""Uruchom localbench w WSL. Kod modelu nadal wykonuje wyłącznie worker localbench."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path, PurePosixPath
import re
import selectors
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import uuid


SCRIPT = Path(__file__).resolve()
ROOT = SCRIPT.parent.parent
RUN_ID = re.compile(r"\d{8}T\d{6}Z-[0-9a-f]{12}")
PGLITE_HELPER = "tools/pg/plan_polynomial.mjs"
V3_RUNTIME_EXTRAS = (
    "localbench/cli_types.py", "localbench/quality_deps.py", "localbench/result_reader.py",
    "localbench/resume_coverage.py", "localbench/score_audit.py", "manifest/task-spec-v3.json",
    "localbench/answer_fields.py", "localbench/grader_preflight.py",
)
DEFAULT_VENV = ".venvs/localbench"
# Tak jak _tool() workera: szukamy systemowego setpriv, nie pliku z kopiowanego repo.
WORKER_PATH = "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
PATH_MARK = "__LOCALBENCH_PATH__"

def usable_dir(entry: str, source: Path | None = None) -> bool:
    if not entry.startswith("/") or entry == "/mnt" or entry.startswith("/mnt/"):
        return False  # binarki Windows nie nadają się do linuksowej piaskownicy
    path = Path(entry)
    if source is not None and (path == source or path.is_relative_to(source)):
        return False
    return path.is_dir()
    
def shell_path() -> list[str]:
    """PATH, jaki widzi użytkownik w terminalu WSL (nvm, SDKMAN, profile.d...)."""
    import pwd
    shell = pwd.getpwuid(os.getuid()).pw_shell or "/bin/bash"
    if os.path.basename(shell) not in {"bash", "zsh"}:
        shell = "/bin/bash"
    try:
        # -l: profile, -i: .bashrc/.zshrc (nvm/SDKMAN zwykle są tylko tam)
        p = subprocess.run([shell, "-lic", f'printf "{PATH_MARK}%s{PATH_MARK}" "$PATH"'],
                           stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL, timeout=30, start_new_session=True)
    except (OSError, subprocess.TimeoutExpired):
        return []
    m = re.search(re.escape(PATH_MARK) + "(.*?)" + re.escape(PATH_MARK),
                  p.stdout.decode("utf-8", errors="replace"), re.S)
    return m.group(1).split(":") if m else []
    
def build_path(current: str, extra: list[str], use_shell: bool, source: Path) -> str:
    result: list[str] = []
    for entry in [*extra, *(shell_path() if use_shell else []), *current.split(":"),
                  *WORKER_PATH.split(":")]:
        entry = entry.rstrip("/") or "/"
        if entry not in result and usable_dir(entry, source):
            result.append(entry)
    return ":".join(result)


def relative_path(text: str) -> PurePosixPath:
    path = PurePosixPath(text.replace("\\", "/"))
    if not path.parts or path.is_absolute() or ".." in path.parts or any(":" in p for p in path.parts):
        raise ValueError(f"ścieżka musi być względna wobec repo: {text!r}")
    return path


def repo_path(root: Path, rel: PurePosixPath) -> Path:
    path = root.joinpath(*rel.parts)
    if path.resolve() != path:
        raise ValueError(f"nie używam dowiązania/junction: {path}")
    return path


def excluded(rel: PurePosixPath) -> bool:
    parts = {p.lower() for p in rel.parts}
    return bool(parts & {".git", ".backup", ".venv", "venv", "node_modules", "__pycache__",
                         ".pytest_cache", "results", "results-demo", "api_key.txt", "credentials.json",
                         ".ssh", ".aws", ".netrc"}
                or any(p == ".env" or p.startswith(".env.") for p in parts)
                or rel.suffix.lower() in {".pem", ".key", ".pfx", ".gguf", ".exe", ".dll"}
                or rel.parts[0].lower() in {"implementacja_v3", "raporty_wsl"}
                or rel.parts[:2] in {("tools", "node"), ("tools", "mingw64"),
                                     ("tools", "jdk"), ("tools", "kotlinc")})


def source_files(root: Path, includes: list[str]) -> list[str]:
    tracked = subprocess.check_output(["git", "ls-files", "--cached", "-z"], cwd=root)
    files = {p for p in tracked.decode("utf-8").split("\0") if p}
    explicitly_added = {relative_path(p) for p in includes}
    if (root / PGLITE_HELPER).is_file():
        files.add(PGLITE_HELPER)  # wymagany import runnera, nawet gdy jeszcze nie jest śledzony
    # Launcher kopiuje bieżącą zawartość plików śledzonych. Podczas pracy nad
    # v3 może więc już kopiować nowe importy, ale indeks nadal nie zna pakietu.
    # Dołącz wyłącznie pliki źródłowe pakietu i jawne zależności tej migracji.
    v3 = PurePosixPath("localbench/v3")
    package_dir = repo_path(root, v3)
    if package_dir.is_dir() and (package_dir / "__init__.py").is_file():
        additions = [v3 / p.name for p in package_dir.glob("*.py") if p.stem.isidentifier()]
        additions.extend(PurePosixPath(p) for p in V3_RUNTIME_EXTRAS)
        for rel in additions:
            if not repo_path(root, rel).is_file():
                raise ValueError(f"Niekompletne źródła v3 dla WSL: brak {rel}")
            files.add(rel.as_posix())
    for rel in explicitly_added:
        if excluded(rel) or not repo_path(root, rel).is_file():
            raise ValueError(f"--include: brak zwykłego pliku projektu albo plik wykluczony: {rel}")
        files.add(rel.as_posix())
    return sorted(p for p in files if not excluded(relative_path(p)))


def plan_args(args: list[str], run_id: str) -> tuple[str, list[str]]:
    """Output jest jedynym argumentem zmienianym przez launcher."""
    if not args or args[0] not in {"run", "autobench"}:
        raise ValueError("po -- podaj run albo autobench oraz argumenty localbench")
    output = None
    forwarded = []
    bench_args = False
    it = iter(args[1:])

    def output_flag(flag):
        return flag.startswith("--o") and "--output".startswith(flag)

    for arg in it:
        flag, eq, value = arg.partition("=")
        # argparse przyjmuje skróty długich opcji. Nie pozwól nimi ominąć kontroli outputu.
        if output_flag(flag):
            if bench_args or flag != "--output" or output is not None:
                raise ValueError("--output można podać raz i tylko przed --bench-args")
            output = relative_path(value if eq else next(it, ""))
        else:
            if flag.startswith("--b") and "--bench-args".startswith(flag):
                bench_args = True
                if eq and output_flag(value.partition("=")[0]):
                    raise ValueError("--output nie może znajdować się w --bench-args")
            forwarded.append(arg)
    dest = ((output or PurePosixPath("results/wsl")) / run_id).as_posix()
    return dest, [args[0], f"--output={dest}", *forwarded]


def copy_snapshot(source: Path, repo: Path, files: list[str], cancelled) -> None:
    for filename in files:
        if cancelled():
            break
        rel = relative_path(filename)
        if excluded(rel):
            continue
        src = repo_path(source, rel)
        if not src.is_file():  # m.in. śledzony plik usunięty w bieżącym drzewie
            continue
        dst = repo.joinpath(*rel.parts)
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix == ".sh":
            dst.write_bytes(src.read_bytes().replace(b"\r\n", b"\n"))
            dst.chmod(0o755)
        else:
            shutil.copyfile(src, dst)


def mirror(local: Path, remote: Path) -> None:
    """Tylko zwykłe pliki wynikowe; atomowa publikacja pojedynczego pliku na /mnt."""
    for src in local.rglob("*"):
        if src.name.endswith(".tmp") or src.name.startswith(".") or src.is_symlink() or not src.is_file():
            continue
        if src.resolve() != src:
            continue
        dst = repo_path(remote, PurePosixPath(src.relative_to(local).as_posix()))
        dst.parent.mkdir(parents=True, exist_ok=True)
        try:
            state = src.stat()
            if dst.is_file():
                old = dst.stat()
                if (old.st_size, old.st_mtime_ns // 1000) == (state.st_size, state.st_mtime_ns // 1000):
                    continue
            with tempfile.NamedTemporaryFile(dir=dst.parent, prefix=".lb-copy-", delete=False) as fh:
                tmp = Path(fh.name)
            try:
                shutil.copy2(src, tmp)
                now = src.stat()
                if (state.st_ino, state.st_size, state.st_mtime_ns) == (now.st_ino, now.st_size, now.st_mtime_ns):
                    os.replace(tmp, dst)
            finally:
                tmp.unlink(missing_ok=True)
        except FileNotFoundError:
            # Benchmark może wykonać os.replace() albo usunąć plik roboczy w czasie kopiowania.
            if src.exists():
                raise


class ConsoleLog:
    """Zachowaj bajty UTF-8 i sekwencje ANSI bez przetwarzania linii."""

    def __init__(self, path: Path):
        self.path = path
        self.forward = True

    def write(self, data: bytes) -> None:
        with self.path.open("ab") as log:
            log.write(data)
        if self.forward:
            try:
                sys.stdout.buffer.write(data)
                sys.stdout.buffer.flush()
            except BrokenPipeError:
                self.forward = False  # zamknięcie czytnika nie powinno zrywać zapisu
                fd = os.open(os.devnull, os.O_WRONLY)
                try:
                    os.dup2(fd, sys.stdout.fileno())
                finally:
                    os.close(fd)

    def line(self, text: str) -> None:
        self.write((text + "\n").encode("utf-8"))


def supervised(argv: list[str], cwd: Path, env: dict[str, str], cancelled, sync,
               console: ConsoleLog, *, stdout=None) -> int:
    if sys.platform != "linux":
        raise RuntimeError("supervisor runs on Linux")
    if cancelled():
        return 130
    proc = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE if stdout is None else stdout,
                            stderr=subprocess.STDOUT if stdout is None else subprocess.PIPE,
                            start_new_session=True)
    pipe = proc.stdout if stdout is None else proc.stderr
    assert pipe is not None
    interrupted = None
    sent = set()
    next_sync = 0.0
    try:
        with pipe, selectors.DefaultSelector() as sel:
            sel.register(pipe, selectors.EVENT_READ)
            while True:
                running = proc.poll() is None
                now = time.monotonic()
                if running and interrupted is None and cancelled():
                    interrupted = now
                if running and interrupted is not None:
                    elapsed = now - interrupted
                    sig = (signal.SIGKILL if elapsed >= 25 else
                           signal.SIGTERM if elapsed >= 20 else signal.SIGINT)
                    if sig not in sent:
                        sent.add(sig)
                        try:
                            os.killpg(proc.pid, sig)
                        except ProcessLookupError:
                            pass
                if now >= next_sync:
                    sync()
                    next_sync = now + 2
                if sel.select(timeout=.15 if running else 0):
                    data = os.read(pipe.fileno(), 65536)
                    if data:
                        console.write(data)
                    else:
                        sel.unregister(pipe)
                elif not running:
                    break  # potomek spoza run może nadal trzymać otwarty uchwyt
    finally:
        if proc.poll() is None:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            proc.wait()
    rc = proc.wait()
    return 130 if interrupted is not None else rc if rc >= 0 else 128 - rc


def linux_worker(payload: dict) -> int:
    if sys.platform != "linux":
        raise RuntimeError("worker runs on Linux")
    import fcntl

    source = Path(payload["source"]).resolve(strict=True)
    recover = payload.get("recover")
    run_id = recover or payload["run_id"]
    if not RUN_ID.fullmatch(run_id):
        raise ValueError("nieprawidłowy identyfikator przebiegu")
    state = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state").resolve()
    base = state / "localbench-wsl"
    if not base.is_absolute() or base.is_relative_to("/mnt") or base.is_relative_to(source):
        raise ValueError("stan WSL musi być w linuksowym systemie plików poza repo Windows")
    work = repo_path(state, PurePosixPath("localbench-wsl") / run_id)
    repo = work / "repo"
    if not recover:
        base.mkdir(mode=0o700, parents=True, exist_ok=True)
        work.mkdir(mode=0o700)
    with (work / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        meta = work / "output-path"
        rel = relative_path(meta.read_text(encoding="utf-8") if recover else payload["output"])
        if rel.name != run_id:
            raise ValueError("ścieżka wyników nie kończy się identyfikatorem przebiegu")
        dest = repo_path(source, rel)
        out = repo.joinpath(*rel.parts)
        if recover:
            dest.mkdir(parents=True, exist_ok=True)
            mirror(out, dest)
            print(f"Odzyskano: {dest}")
            return 0

        meta.write_text(rel.as_posix(), encoding="utf-8")
        signalled = False

        def handle_signal(_sig, _frame):
            nonlocal signalled
            signalled = True

        for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
            signal.signal(sig, handle_signal)

        def cancelled():
            return signalled or (dest / ".cancel").exists()

        def sync():
            try:
                mirror(out, dest)
            except (OSError, ValueError) as exc:
                # Windows może tymczasowo blokować plik. Ponów; kopia w WSL pozostaje.
                print(f"Synchronizacja wyników: {exc}", file=sys.stderr, flush=True)

        tmp = work / "tmp"
        tmp.mkdir(mode=0o700)
        env = {**os.environ, "PYTHONUNBUFFERED": "1", "PYTHONUTF8": "1", "TMPDIR": str(tmp),
               # P4: przebiegi z WSL nie tworzą plików `latest*`. Są nadpisywane
               # przy każdym uruchomieniu i kłócą się z mirrorowaniem na /mnt.
               "LOCALBENCH_NO_LATEST": "1"}
        env["PATH"] = build_path(env.get("PATH", ""), payload.get("tool_path", []), payload.get("shell_path", True), source)
        
        for name in ("LOCALBENCH_UNSAFE_EXEC", "PYTHONPATH", "PYTHONHOME"):
            env.pop(name, None)
        if payload.get("color") == "always":
            env.pop("NO_COLOR", None)
            env["FORCE_COLOR"] = "1"
        else:
            env.pop("FORCE_COLOR", None)
            env["NO_COLOR"] = "1"
        runtime = payload["python"]
        rc = 2
        try:
            out.mkdir(parents=True, exist_ok=True)
            console = ConsoleLog(out / "wsl-console.log")
            
            console.line(f"PATH: {env['PATH']}")
            # Świadomie BEZ wypisywania ścieżek node/kotlinc/java: `PATH:` powyżej
            # niesie tę samą informację, a trzy dodatkowe linie przy każdym
            # `--prepare` tylko zaśmiecają konsolę (zgłoszenie z Windows/WSL).

            copy_snapshot(source, repo, payload["files"], cancelled)
            if cancelled():
                rc = 130
            else:
                if payload["prepare"]:
                    if (venv_path := payload.get("create_venv")) and not os.access(runtime, os.X_OK):
                        venv = repo_path(Path.home().resolve(), PurePosixPath(DEFAULT_VENV))
                        if str(venv) != venv_path or venv.is_relative_to("/mnt"):
                            raise ValueError("domyślny venv musi być w linuksowym katalogu domowym")
                        console.line(f"Tworzę środowisko Python w WSL: {venv}")
                        rc = supervised(["python3", "-m", "venv", str(venv)], repo, env,
                                        cancelled, sync, console)
                        if rc:
                            return rc
                    rc = supervised([runtime, "tools/przygotuj_narzedzia.py"], repo, env, cancelled, sync, console)
                    if rc == 1:
                        console.line("[uwaga] Nie wszystkie narzędzia są gotowe. Sprawdzam izolację; "
                                     "zadania wymagające brakujących narzędzi mogą być pominięte.")
                    elif rc:
                        return rc
                # Nawet 0 z CLI nie oznacza gotowości: `refused` też może zwrócić 0.
                probe = out / "wsl-sandbox.json"
                staging = out / "wsl-sandbox.json.tmp"
                with staging.open("wb") as fh:
                    rc = supervised([runtime, "-m", "localbench", "sandbox", "--json"],
                                    repo, env, cancelled, sync, console, stdout=fh)
                staging.replace(probe)
                if rc == 130:
                    return rc
                try:
                    status = json.loads(probe.read_bytes())["status"]
                    mode = status["exec_mode"]
                    reason = status.get("honest_note", "")
                except (KeyError, TypeError, ValueError):
                    mode, reason = "nieznany", "brak poprawnego raportu sondy"
                if rc or mode != "isolated":
                    console.line(f"[blokada] WSL: {mode} — {reason}. Szczegóły w wsl-sandbox.json.")
                    rc = 2
                else:
                    console.line(f"Piaskownica WSL: {mode}")
                    rc = supervised([runtime, "-m", "localbench", *payload["args"]],
                                    repo, env, cancelled, sync, console)
            if cancelled():
                rc = 130
        finally:
            out.mkdir(parents=True, exist_ok=True)
            (out / "wsl-status.json").write_text(json.dumps({"run_id": run_id, "exit_code": rc}) + "\n",
                                                 encoding="utf-8")
            try:
                mirror(out, dest)
            except (OSError, ValueError) as exc:
                print(f"Nie skopiowano wszystkich wyników: {exc}\nPonów z --recover {run_id}", file=sys.stderr)
                # Nie podmieniaj rzeczywistego błędu przebiegu, ale nie zwracaj fałszywego sukcesu.
                if rc == 0:
                    raise
        return rc


def select_wsl_python(wsl: list[str], runtime: str | None, prepare: bool) -> tuple[str, str | None]:
    if runtime is not None and not runtime.startswith("~/"):
        return runtime, None
    home = PurePosixPath(subprocess.check_output([*wsl, "/usr/bin/printenv", "HOME"], timeout=30)
                         .decode("utf-8").strip())
    if not home.is_absolute():
        raise ValueError("nie udało się ustalić katalogu domowego w WSL")
    if runtime is not None:
        return str(home / runtime[2:]), None
    venv = home / DEFAULT_VENV
    python = str(venv / "bin/python")
    if subprocess.run([*wsl, "/usr/bin/test", "-x", python], timeout=30).returncode == 0:
        return python, None
    return (python, str(venv)) if prepare else ("python3", None)


def check_wsl(wsl: list[str], runtime: str) -> list[str]:
    def output(*args: str) -> str:
        p = subprocess.run([*wsl, *args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           timeout=30)
        return p.stdout.decode("utf-8", errors="replace").strip()

    errors = []
    version = output(runtime, "--version")
    m = re.fullmatch(r"Python (\d+)\.(\d+)\.\d+\S*", version)
    if not m:
        errors.append(f"nie można uruchomić {runtime}: {version or 'brak interpretera'}. "
                      "Sprawdź --python (możesz użyć ~/...) albo pomiń tę opcję i dodaj --prepare.")
    elif tuple(map(int, m.groups())) < (3, 13):
        errors.append(f"{runtime}: {version}; wymagany Python 3.13+")
    help_text = output("/usr/bin/env", f"PATH={WORKER_PATH}", "setpriv", "--help")
    missing = [flag for flag in ("--landlock-access", "--seccomp-filter") if flag not in help_text]
    if missing:
        errors.append(f"setpriv nie obsługuje: {', '.join(missing)}")
    return errors


def windows_color(option: str) -> str:
    if option == "never" or (option == "auto" and (os.environ.get("NO_COLOR") or not sys.stdout.isatty())):
        return "never"
    if sys.platform != "win32" or not sys.stdout.isatty():
        return "always" if option == "always" else "never"
    import ctypes
    from ctypes import wintypes

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.GetStdHandle.argtypes = (wintypes.DWORD,)
    kernel.GetStdHandle.restype = wintypes.HANDLE
    kernel.GetConsoleMode.argtypes = (wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD))
    kernel.SetConsoleMode.argtypes = (wintypes.HANDLE, wintypes.DWORD)
    handle = kernel.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
    mode = wintypes.DWORD()
    if kernel.GetConsoleMode(handle, ctypes.byref(mode)) and kernel.SetConsoleMode(handle, mode.value | 4):
        return "always"  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
    return "always" if option == "always" else "never"


def windows_main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     epilog="Przykład: py tools/uruchom_wsl.py -- run --layers quality")
    parser.add_argument("--distro", help="dystrybucja WSL2 (domyślnie domyślna w WSL)")
    parser.add_argument("--python", help="interpreter w WSL, np. ~/.venvs/localbench/bin/python")
    parser.add_argument("--include", action="append", default=[], help="dodatkowy plik roboczy z repo")
    parser.add_argument("--prepare", action="store_true", help="utwórz domyślny venv, jeśli brak, i przygotuj narzędzia")
    parser.add_argument("--color", choices=("auto", "always", "never"), default="auto",
                        help="kolorowanie logu konsoli (domyślnie auto)")
    parser.add_argument("--recover", metavar="RUN_ID", help="skopiuj pozostałe wyniki bez startu nowego benchmarku")
    parser.add_argument("--tool-path", action="append", default=[], metavar="DIR",
                        help="dodatkowy katalog w WSL dla PATH, np. ~/.sdkman/candidates/kotlin/current/bin")
    parser.add_argument("--no-shell-path", action="store_true",
                        help="nie importuj PATH z powłoki logowania WSL")
                        
    pos = argv.index("--") if "--" in argv else len(argv)
    opt = parser.parse_args(argv[:pos])
    args = argv[pos + 1:]
    if sys.version_info < (3, 13):
        parser.error("launcher wymaga Pythona 3.13 lub nowszego na Windows")
    if opt.recover:
        if not RUN_ID.fullmatch(opt.recover) or args or opt.prepare or opt.include:
            parser.error("--recover wymaga ID przebiegu i nie przyjmuje argumentów benchmarku")
    elif not args:
        parser.error("podaj polecenie po -- (run albo autobench)")
    if sys.platform != "win32":
        parser.error("uruchom launcher z Windows (py tools/uruchom_wsl.py)")
    wsl = ["wsl.exe", *(["--distribution", opt.distro] if opt.distro else []), "--exec"]
    source = subprocess.check_output([*wsl, "wslpath", "-a", "-u", str(ROOT)],
                                     timeout=30).decode("utf-8").strip()
    if not source.startswith("/mnt/"):
        raise ValueError(f"oczekiwano repo Windows pod /mnt, otrzymano: {source!r}")
    payload: dict[str, object] = {"source": source}
    cancel = None
    if opt.recover:
        payload["recover"] = opt.recover
    else:
        runtime, venv = select_wsl_python(wsl, opt.python, opt.prepare)
        errors = check_wsl(wsl, "python3" if venv else runtime)
        if errors:
            for error in errors:
                print(f"[blokada] WSL: {error}", file=sys.stderr)
            return 2
        run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ-") + uuid.uuid4().hex[:12]
        output, forwarded = plan_args(args, run_id)
        files = source_files(ROOT, opt.include)
        dest = repo_path(ROOT, relative_path(output))
        dest.mkdir(parents=True)
        cancel = dest / ".cancel"
        payload.update(run_id=run_id, output=output, files=files, args=forwarded,
                       python=runtime, prepare=opt.prepare, create_venv=venv,
                       color=windows_color(opt.color))
        print(f"Przebieg: {run_id}\nWyniki Windows: {dest}", flush=True)
    # Transport stdin zamiast interpretacji argumentów benchmarku przez cmd/bash/WSL.
    code = SCRIPT.read_bytes() + b"\nraise SystemExit(entry_worker(json.loads(" + ascii(json.dumps(payload)).encode() + b")))\n"
    interrupted = False

    def handle_interrupt(_sig, _frame):
        nonlocal interrupted
        interrupted = True

    previous = signal.signal(signal.SIGINT, handle_interrupt)
    try:
        with subprocess.Popen([*wsl, "/usr/bin/python3", "-u", "-"], stdin=subprocess.PIPE,
                              creationflags=subprocess.CREATE_NEW_PROCESS_GROUP) as proc:
            assert proc.stdin is not None
            with proc.stdin as fh:
                try:
                    fh.write(code)
                    fh.flush()
                except BrokenPipeError:
                    pass  # WSL wypisał błąd startu; zachowaj jego kod.
            notified = False
            while proc.poll() is None:
                if interrupted and cancel is not None and not notified:
                    cancel.touch()
                    notified = True
                    print("Przerwano: czekam na zapis i kopiowanie wyników…", flush=True)
                time.sleep(.15)
            if notified and cancel is not None:
                cancel.unlink(missing_ok=True)
            return 130 if interrupted else proc.wait()
    finally:
        signal.signal(signal.SIGINT, previous)


def entry_worker(payload: dict) -> int:
    try:
        return linux_worker(payload)
    except (OSError, ValueError) as exc:
        print(f"WSL: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__" and sys.argv[0] != "-":
    if sys.platform == "linux" and sys.argv[1:] == ["--linux-worker"]:
        raise SystemExit(entry_worker(json.load(sys.stdin)))
    try:
        raise SystemExit(windows_main(sys.argv[1:]))
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"WSL: {exc}", file=sys.stderr)
        raise SystemExit(2) from None
    except KeyboardInterrupt:
        raise SystemExit(130) from None
