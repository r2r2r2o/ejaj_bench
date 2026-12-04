"""Wspólny, fail-closed launcher kodu kandydata (Linux).

To NIE jest ogólna obietnica bezpieczeństwa jądra ani zamiennik VM. Worker
używa nowej przestrzeni użytkownika, PID, IPC, sieci i montowań; prywatnego
rootfs z tylko-do-odczytu runtime'em; Landlock; usuniętych capabilities;
no_new_privs i filtra seccomp. Żadne polecenie kandydata nie startuje, jeżeli
którykolwiek etap konfiguracji się nie powiedzie. Sonda wywołuje dokładnie ten
sam launcher, a nie osobną, łagodniejszą symulację.

Dane systemowego runtime'u (m.in. /usr) są świadomie udostępnione tylko do
odczytu. Nie należy przechowywać w tych katalogach sekretów. Granica nadal
współdzieli jądro hosta; nie zastępuje niezależnego audytu ani VM.
"""
from __future__ import annotations

import atexit
import ctypes
import ctypes.util
import errno
import json
import os
import platform
import re
import secrets
import select
import shlex
import signal
import shutil
import stat
import subprocess
import sys
import sysconfig
import tempfile
import threading
import time
from pathlib import Path
from typing import Sequence


class WorkerUnavailable(RuntimeError):
    """Nie udało się BEZPIECZNIE uruchomić workera: błąd infrastruktury."""

    def __init__(self, message: str):
        super().__init__("INFRASTRUKTURA: izolowany worker: " + message)


_FILTER_LOCK = threading.Lock()
_FILTER_PATH: str | None = None

# Landlock ABI >= 2. ABI 2 nie obejmuje syscallu truncate(2), dlatego ten
# syscall dodatkowo blokujemy w seccomp (ftruncate na dozwolonych plikach jest
# nadal dostępny). Wszystkie reguły są stosowane PRZED wykonaniem kandydata.
_ALL_FS = ("execute,write-file,read-file,read-dir,remove-dir,remove-file,"
           "make-char,make-dir,make-reg,make-sock,make-fifo,make-block,"
           "make-sym,refer")
_READ_FS = "execute,read-file,read-dir"
_WORK_FS = ("execute,write-file,read-file,read-dir,remove-dir,remove-file,"
            "make-dir,make-reg,make-sock,make-fifo,make-sym,refer")
_BLOCKED_SYSCALLS = (
    "truncate", "truncate64", "mount", "umount", "umount2", "pivot_root",
    "chroot", "unshare", "setns", "ptrace", "process_vm_readv",
    "process_vm_writev", "pidfd_getfd", "bpf", "perf_event_open", "open_tree",
    "move_mount", "fsopen", "fsconfig", "fsmount", "fspick", "mount_setattr",
    "userfaultfd", "keyctl", "add_key", "request_key", "kexec_load",
    "kexec_file_load", "reboot", "name_to_handle_at", "open_by_handle_at",
    "init_module", "finit_module", "delete_module", "swapon", "swapoff",
    "syslog", "io_uring_setup", "io_uring_enter", "io_uring_register", "setsid", "setpgid",
    # Nawet w netns gniazdo Unix pod ścieżką w bind-mouncie może łączyć z hostem.
    # socketpair pozostaje dostępny do lokalnego IPC wewnątrz workera.
    "socket", "socketcall",
)
_NEW_NAMESPACE_FLAGS = (0x00020000, 0x02000000, 0x04000000, 0x08000000,
                        0x10000000, 0x20000000, 0x40000000)


class _ScmpArgCmp(ctypes.Structure):
    _fields_ = [("arg", ctypes.c_uint), ("op", ctypes.c_int),
                ("datum_a", ctypes.c_uint64), ("datum_b", ctypes.c_uint64)]


def _filter_path() -> str:
    """Kompiluje filtr BPF przez libseccomp; brak biblioteki = odmowa."""
    global _FILTER_PATH
    with _FILTER_LOCK:
        if _FILTER_PATH and os.path.isfile(_FILTER_PATH):
            return _FILTER_PATH
        library = ctypes.util.find_library("seccomp")
        if not library:
            raise WorkerUnavailable("brak libseccomp")
        try:
            lib = ctypes.CDLL(library, use_errno=True)
            lib.seccomp_init.argtypes = [ctypes.c_uint32]
            lib.seccomp_init.restype = ctypes.c_void_p
            lib.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
            lib.seccomp_syscall_resolve_name.restype = ctypes.c_int
            lib.seccomp_rule_add_array.argtypes = [ctypes.c_void_p, ctypes.c_uint32,
                                                   ctypes.c_int, ctypes.c_uint,
                                                   ctypes.c_void_p]
            lib.seccomp_rule_add_array.restype = ctypes.c_int
            lib.seccomp_export_bpf.argtypes = [ctypes.c_void_p, ctypes.c_int]
            lib.seccomp_export_bpf.restype = ctypes.c_int
            lib.seccomp_release.argtypes = [ctypes.c_void_p]
            ctx = lib.seccomp_init(0x7FFF0000)  # SCMP_ACT_ALLOW
            if not ctx:
                raise OSError("seccomp_init")
            path = None
            try:
                action = 0x00050000 | errno.EPERM  # SCMP_ACT_ERRNO(EPERM)
                for name in _BLOCKED_SYSCALLS:
                    nr = lib.seccomp_syscall_resolve_name(name.encode("ascii"))
                    if nr >= 0:
                        rc = lib.seccomp_rule_add_array(ctx, action, nr, 0, None)
                        if rc < 0:
                            raise OSError(f"seccomp {name}: {rc}")
                # glibc próbuje najpierw clone3. ENOSYS, nie EPERM, pozwala
                # bezpiecznie przejść do clone z kontrolą flag namespace.
                nr = lib.seccomp_syscall_resolve_name(b"clone3")
                if nr >= 0:
                    rc = lib.seccomp_rule_add_array(ctx, 0x00050000 | errno.ENOSYS,
                                                    nr, 0, None)
                    if rc < 0:
                        raise OSError(f"seccomp clone3: {rc}")
                clone = lib.seccomp_syscall_resolve_name(b"clone")
                if clone < 0:
                    raise OSError("brak syscallu clone")
                for flag in _NEW_NAMESPACE_FLAGS:
                    cmp = _ScmpArgCmp(0, 7, flag, flag)  # SCMP_CMP_MASKED_EQ
                    rc = lib.seccomp_rule_add_array(ctx, action, clone, 1,
                                                    ctypes.byref(cmp))
                    if rc < 0:
                        raise OSError(f"seccomp clone({flag:#x}): {rc}")
                fd, path = tempfile.mkstemp(prefix="lb-seccomp-", suffix=".bpf")
                try:
                    if lib.seccomp_export_bpf(ctx, fd) < 0:
                        raise OSError("seccomp_export_bpf")
                finally:
                    os.close(fd)
            except BaseException:
                if path:
                    try:
                        os.unlink(path)
                    except OSError:
                        pass
                raise
            finally:
                lib.seccomp_release(ctx)
        except Exception as exc:
            if isinstance(exc, WorkerUnavailable):
                raise
            raise WorkerUnavailable(f"nie można utworzyć filtra seccomp: {exc}") from exc
        _FILTER_PATH = path
        atexit.register(_remove_filter, path)
        return path


def _remove_filter(path: str) -> None:
    try:
        os.unlink(path)
    except OSError:
        pass


def _tool(name: str) -> str:
    # Nie polegamy na PATH dostarczonym przez kod modelu ani na pominiętym
    # w minimalnym środowisku /usr/sbin (tam bywa chroot).
    path = shutil.which(name, path="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin")
    if not path:
        raise WorkerUnavailable(f"brak narzędzia {name}")
    return os.path.realpath(path)


def _inside(path: str, root: str) -> bool:
    try:
        return os.path.commonpath((path, root)) == root
    except ValueError:
        return False


def _readonly_paths(extra: Sequence[str]) -> list[str]:
    """Jawna lista systemowego runtime'u i dodatkowych bibliotek workera."""
    paths = ["/usr"]
    for name in ("stdlib", "platstdlib", "purelib", "platlib"):
        p = sysconfig.get_path(name)
        if p:
            paths.append(p)
    for base in ("/bin", "/sbin", "/lib", "/lib64"):
        # Zwykłe katalogi na systemach bez usr-merge trzeba dołączyć osobno.
        if os.path.isdir(base) and not os.path.islink(base):
            paths.append(base)
    paths.extend(extra)
    # Binarne Pythony w niestandardowym prefixie (np. hostedtoolcache) muszą
    # być widoczne, ale nigdy nie dopuszczamy całego /home, /tmp ani /.
    paths.append(os.path.dirname(os.path.realpath(sys.executable)))
    # W venv sys.executable często jest linkiem do /usr/bin/python3. Sam cel
    # linku nie wystarczy: Python musi także zobaczyć pyvenv.cfg i launcher.
    if sys.prefix != sys.base_prefix:
        paths.extend((os.path.dirname(os.path.abspath(sys.executable)),
                      os.path.join(sys.prefix, "pyvenv.cfg")))
    out: list[str] = []
    forbidden = {"/", "/home", "/root", "/tmp", "/var", "/opt", "/mnt"}
    for raw in paths:
        if not raw or not os.path.exists(raw):
            continue
        path = os.path.realpath(raw)
        if path in forbidden or _inside(path, "/mnt"):
            raise WorkerUnavailable(f"zbyt szeroka ścieżka runtime'u: {path}")
        if not any(_inside(path, p) for p in out):
            out = [p for p in out if not _inside(p, path)]
            out.append(path)
    return sorted(out, key=lambda p: (p.count(os.sep), p))


def _bind_readonly(lines: list[str], source: str) -> None:
    q = shlex.quote
    dest = '"$R"' + q(source)
    if os.path.isdir(source):
        lines.append(f"mkdir -p {dest}")
    else:
        lines.append(f"mkdir -p \"$R\"{q(os.path.dirname(source))}")
        lines.append(f": > {dest}")
    lines.append(f"mount --bind {q(source)} {dest}")
    lines.append(f"mount -o remount,bind,ro {dest}")


def _bind_without_submounts(lines: list[str], source: str, excluded: set[str]) -> None:
    """Rozłóż bind na mniejsze, nadal tylko-do-odczytu, bez podmontowań hosta."""
    if source in excluded:
        return
    if not any(_inside(path, source) for path in excluded):
        _bind_readonly(lines, source)
        return
    lines.append(f'mkdir -p "$R"{shlex.quote(source)}')
    for child in sorted(Path(source).iterdir()):
        name = str(child)
        if name in excluded:
            continue
        if child.is_symlink():
            lines.append(f'ln -s -- {shlex.quote(os.readlink(child))} "$R"{shlex.quote(name)}')
        elif child.is_dir() or child.is_file():
            _bind_without_submounts(lines, name, excluded)


def _wsl_usr_submounts() -> set[str]:
    # WSL ma m.in. odziedziczone, zablokowane podmontowania GPU i modułów pod
    # /usr. Nierrekurencyjny bind rodzica w userns jest odrzucany przez jądro.
    # Nie używamy rbind: worker nie potrzebuje i nie dostaje tych podmontowań.
    if "microsoft" not in platform.release().lower():
        return set()
    mounts = {"/usr/lib/wsl"}
    for line in Path("/proc/self/mountinfo").read_text(encoding="utf-8").splitlines():
        path = re.sub(r"\\([0-7]{3})", lambda m: chr(int(m[1], 8)), line.split()[4])
        if path.startswith("/usr/"):
            mounts.add(path)
    return mounts


# unshare --fork retains a copy of the readiness pipe. Waiting for EOF in
# the host would wait for the candidate to exit (or deadlock if it writes a
# full stdout pipe). Popen's own exec-status pipe is local to this helper.
_HELPER = r'''
import os, subprocess, sys
fd = int(sys.argv[1])
os.chdir(sys.argv[2])
try:
    child = subprocess.Popen(sys.argv[3:], close_fds=True)
except OSError as exc:
    os.write(fd, b'\x02')
    print(f'{type(exc).__name__}: {exc}', file=sys.stderr, flush=True)
    sys.exit(125)
os.write(fd, b'\x01')
os.close(fd)
code = child.wait()
sys.exit(code if code >= 0 else 128 - code)
'''


def _command(cmd: Sequence[str], cwd: str, ready_fd: int,
             readonly: Sequence[str] = (), *, prefer_gnu_sort: bool = False) -> list[str]:
    """Zbuduj launcher. Błąd dowolnego mount/chroot/setpriv przerywa setup."""
    if sys.platform != "linux":
        raise WorkerUnavailable("ten backend wymaga Linuksa")
    # Filtr sprawdza flagi clone w argumencie 0; na innych architekturach
    # układ argumentów musi najpierw zostać osobno zweryfikowany.
    if platform.machine().lower() not in ("x86_64", "amd64", "aarch64", "arm64"):
        raise WorkerUnavailable("niezweryfikowana architektura seccomp/clone")
    if not cmd:
        raise WorkerUnavailable("puste polecenie")
    cwd = os.path.realpath(cwd)
    if not os.path.isdir(cwd) or cwd == "/" or _inside(cwd, "/mnt"):
        raise WorkerUnavailable(f"niedozwolony katalog zadania: {cwd}")
    if not os.path.isdir("/mnt"):
        raise WorkerUnavailable("brak /mnt dla prywatnego rootfs")
    filter_path = os.path.realpath(_filter_path())
    if _inside(filter_path, cwd):
        raise WorkerUnavailable("filtr seccomp leży w katalogu zadania")
    ro_paths = _readonly_paths(readonly)
    if any(_inside(cwd, p) for p in ro_paths):
        raise WorkerUnavailable("katalog zadania leży w runtime tylko-do-odczytu")
    unshare, bash, chroot, setpriv = (_tool(x) for x in ("unshare", "bash", "chroot", "setpriv"))
    _tool("mount")
    q = shlex.quote
    lines = [
        "set -eu",
        # Montowanie następuje dopiero PO unshare -m --propagation private.
        "mount -t tmpfs -o size=256m,mode=0755 tmpfs /mnt",
        'R=/mnt/lb-root',
        'mkdir -p "$R"/etc "$R"/proc "$R"/dev/shm "$R"/tmp',
        'chmod 1777 "$R"/tmp "$R"/dev/shm',
    ]
    for path in ro_paths:
        if path == "/usr":
            _bind_without_submounts(lines, path, _wsl_usr_submounts())
        else:
            _bind_readonly(lines, path)
    # Typowa dystrybucja ma /bin -> usr/bin itd. Nie kopiujemy żadnych innych
    # katalogów hosta; na dystrybucjach bez usr-merge dołączyliśmy je powyżej.
    for name in ("bin", "sbin", "lib", "lib64"):
        path = "/" + name
        if os.path.islink(path):
            target = os.readlink(path)
            lines.append(f"ln -s {q(target)} \"$R\"/{name}")
    for path in ("/etc/alternatives", "/etc/ld.so.cache"):
        if os.path.exists(path):
            _bind_readonly(lines, path)
    for device in ("null", "zero", "random", "urandom"):
        if not os.path.exists("/dev/" + device):
            raise WorkerUnavailable(f"brak /dev/{device}")
        lines += [f': > "$R"/dev/{device}',
                  f'mount --bind /dev/{device} "$R"/dev/{device}']
    lines += [
        'ln -s /proc/self/fd "$R"/dev/fd',
        'ln -s /proc/self/fd/0 "$R"/dev/stdin',
        'ln -s /proc/self/fd/1 "$R"/dev/stdout',
        'ln -s /proc/self/fd/2 "$R"/dev/stderr',
        'mount -t proc proc "$R"/proc',
        f'mkdir -p "$R"{q(cwd)}',
        f'mount --bind {q(cwd)} "$R"{q(cwd)}',
    ]
    _bind_readonly(lines, filter_path)
    # Ubuntu can ship uutils as /usr/bin/sort and GNU sort alongside it.
    # Prefer the bounded single-CPU behavior of GNU sort for Bash fixtures.
    # The alias lives only in this worker's rootfs and points into /usr.
    shell_tools = "/run/localbench-tools" if (
        prefer_gnu_sort and os.access("/usr/bin/gnusort", os.X_OK)
    ) else None
    if shell_tools:
        lines += [f'mkdir -p "$R"{shell_tools}',
                  f'ln -s /usr/bin/gnusort "$R"{shell_tools}/sort',
                  f'export PATH={shell_tools}:"$PATH"']
    args = [setpriv, "--no-new-privs", "--bounding-set=-all", "--inh-caps=-all",
            "--ambient-caps=-all", "--landlock-access", "fs:" + _ALL_FS]
    # /usr i inne runtime'y są tylko do odczytu; /tmp to PRYWATNY tmpfs.
    rules = [(p, _READ_FS) for p in ro_paths if os.path.isdir(p)]
    rules += [(p, "read-file") for p in ro_paths if not os.path.isdir(p)]
    if shell_tools:
        rules.append((shell_tools, _READ_FS))
    for path in ("/etc/alternatives",):
        if os.path.isdir(path):
            rules.append((path, _READ_FS))
    if os.path.isfile("/etc/ld.so.cache"):
        rules.append(("/etc/ld.so.cache", "read-file"))
    rules += [("/dev/null", "read-file,write-file"),
              ("/dev/zero", "read-file,write-file"),
              ("/dev/random", "read-file"), ("/dev/urandom", "read-file"),
              ("/proc", "read-file,read-dir"), ("/tmp", _WORK_FS),
              ("/dev/shm", _WORK_FS), (cwd, _WORK_FS)]
    seen = set()
    for path, rights in rules:
        rule = f"path-beneath:{rights}:{path}"
        if rule not in seen:
            args.extend(("--landlock-rule", rule))
            seen.add(rule)
    args += ["--seccomp-filter", filter_path, sys.executable, "-I", "-c", _HELPER,
             str(ready_fd), cwd, *map(str, cmd)]
    lines.append("exec " + q(chroot) + ' "$R" ' + " ".join(q(x) for x in args))
    return [unshare, "-r", "-n", "-m", "-i", "-p", "-f", "--kill-child",
            "--propagation", "private", bash, "-c", "\n".join(lines)]


_ALLOWED_ENV = {
    "PATH", "HOME", "TMPDIR", "LANG", "LC_ALL", "PYTHONIOENCODING",
    "PYTHONDONTWRITEBYTECODE", "PYTHONHASHSEED", "NO_COLOR", "TZ",
    "GIT_TERMINAL_PROMPT", "GIT_AUTHOR_NAME", "GIT_AUTHOR_EMAIL", "GIT_AUTHOR_DATE",
    "GIT_COMMITTER_NAME", "GIT_COMMITTER_EMAIL", "GIT_COMMITTER_DATE",
    "GIT_CONFIG_GLOBAL", "GIT_CONFIG_SYSTEM", "SOURCE_DATE_EPOCH",
    "PYTEST_DISABLE_PLUGIN_AUTOLOAD", "JAVA_TOOL_OPTIONS", "JAVA_HOME",
}


def clean_env(env: dict[str, str] | None = None) -> dict[str, str]:
    """Zawsze allowlista środowiska: nawet omyłkowe os.environ nie wycieka."""
    source = env or {}
    result = {k: str(v) for k, v in source.items() if k in _ALLOWED_ENV}
    result.setdefault("PATH", "/usr/local/bin:/usr/bin:/bin")
    result.setdefault("HOME", "/nonexistent")
    result["TMPDIR"] = "/tmp"  # w trybie isolated jest to prywatny tmpfs
    result.setdefault("LANG", "C.UTF-8")
    result.setdefault("LC_ALL", "C.UTF-8")
    result.setdefault("PYTHONDONTWRITEBYTECODE", "1")
    result.setdefault("GIT_TERMINAL_PROMPT", "0")
    # BLAS defaults to the host's core count and can exhaust the worker's
    # process/thread budget while importing an otherwise available library.
    result["OPENBLAS_NUM_THREADS"] = "1"
    result["OMP_NUM_THREADS"] = "1"
    result["NUMEXPR_NUM_THREADS"] = "1"
    return result


# A preexec_fn can deadlock before exec in a multithreaded parent. Run this
# trusted bootstrap in a clean interpreter, then replace it with the launcher.
_LIMIT_LAUNCHER = r'''
import os, resource, sys

if sys.argv[2] == "1" and sys.platform == "linux":
    os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})
for name, value in (("RLIMIT_AS", int(sys.argv[1]) * 1024 * 1024),
                    ("RLIMIT_NPROC", 64), ("RLIMIT_FSIZE", 32 * 1024 * 1024),
                    ("RLIMIT_CORE", 0)):
    limit = getattr(resource, name, None)
    if limit is not None:
        soft, hard = resource.getrlimit(limit)
        value = min(v for v in (value, soft, hard) if v != resource.RLIM_INFINITY)
        resource.setrlimit(limit, (value, value))
os.execvpe(sys.argv[3], sys.argv[3:], os.environ)
'''


def _limited_command(command: Sequence[str], limits: tuple[int, bool] | None) -> list[str]:
    if limits is None:
        return list(command)
    memory_mb, single_cpu = limits
    return [sys.executable, "-I", "-S", "-B", "-c", _LIMIT_LAUNCHER,
            str(memory_mb), str(int(single_cpu)), *command]


def _reserve_slot(timeout: float = 60.0) -> int:
    """Share the small Linux worker budget across threads and CLI/pytest processes."""
    if sys.platform != "linux":
        raise WorkerUnavailable("limit slotów wymaga Linuksa")
    import fcntl

    # RLIMIT_NPROC is charged to the real host UID, not per worker. TMPDIR may
    # differ between callers, so all processes for the UID use one lock domain.
    uid = os.getuid()
    path = f"/tmp/localbench-worker-slots-{uid}"
    try:
        os.mkdir(path, 0o700)
    except FileExistsError:
        pass
    # One lease covers the complete execution: a single JVM, shell pipeline
    # or other runtime can already use much of the host UID's thread budget.
    directory = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        info = os.fstat(directory)
        if info.st_uid != uid or stat.S_IMODE(info.st_mode) != 0o700:
            raise WorkerUnavailable("nieprywatny katalog limitu workerów")
        deadline = time.monotonic() + timeout
        flags = os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK
        fd = os.open("slot-0", flags, 0o600, dir_fd=directory)
        try:
            if not stat.S_ISREG(os.fstat(fd).st_mode):
                raise WorkerUnavailable("nieprawidłowy plik blokady workerów")
            while True:
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    left = deadline - time.monotonic()
                    if left <= 0:
                        raise WorkerUnavailable("brak wolnego slotu workera przed limitem czasu")
                    time.sleep(min(left, 0.025))
                else:
                    return fd
        except BaseException:
            os.close(fd)
            raise
    finally:
        os.close(directory)


def spawn(cmd: Sequence[str], *, cwd: str, env: dict[str, str] | None = None,
          readonly: Sequence[str] = (), isolated: bool = True,
          startup_timeout: float = 25.0, resource_limits: tuple[int, bool] | None = None,
          prefer_gnu_sort: bool = False, **kwargs) -> subprocess.Popen:
    """Uruchom po konfiguracji; potwierdzenie gotowości osobnym FD.

    Jeśli setup pada, wyjątek WorkerUnavailable jest infrastrukturą — nie
    wynikiem modelu. Kandydat nie dziedziczy FD potwierdzenia.
    `isolated=False` jest dostępne wyłącznie dla jawnego trybu UNSAFE wybranego
    przez warstwę polityki; ta funkcja sama nie podejmuje takiej decyzji.
    """
    if "preexec_fn" in kwargs:
        raise WorkerUnavailable("worker nie przyjmuje callbacków przed exec")
    environment = clean_env(env)
    if os.name == "posix":
        if kwargs.get("start_new_session") is False:
            raise WorkerUnavailable("worker wymaga osobnej grupy procesów")
        kwargs["start_new_session"] = True
    if not isolated:
        from .sandbox import unsafe_exec_enabled
        if not unsafe_exec_enabled():
            raise WorkerUnavailable("uruchomienie bez izolacji wymaga LOCALBENCH_UNSAFE_EXEC=1")
        proc = subprocess.Popen(_limited_command(cmd, resource_limits), cwd=cwd, env=environment,
                                **kwargs)
        proc._localbench_process_group = os.name == "posix"
        return proc
    if sys.platform != "linux":
        raise WorkerUnavailable("ten backend wymaga Linuksa")
    if "pass_fds" in kwargs:
        raise WorkerUnavailable("zewnętrzne pass_fds nie jest dozwolone")
    slot = _reserve_slot()
    try:
        rfd, wfd = os.pipe()
        try:
            command = _limited_command(
                _command(cmd, cwd, wfd, readonly, prefer_gnu_sort=prefer_gnu_sort), resource_limits,
            )
            # unshare keeps the lease until it exits. The trusted helper
            # uses close_fds=True so the candidate never receives it.
            proc = subprocess.Popen(command, cwd=cwd, env=environment,
                                    pass_fds=(wfd, slot), **kwargs)
            proc._localbench_process_group = True
        except BaseException:
            os.close(rfd)
            os.close(wfd)
            raise
    finally:
        os.close(slot)
    os.close(wfd)
    try:
        ready, _, _ = select.select([rfd], [], [], startup_timeout)
        state = os.read(rfd, 1) if ready else b""
        if state == b"\x01":
            return proc
        if state != b"\x02" and proc.poll() is None:
            terminate(proc)
        try:
            _, err = proc.communicate(timeout=5)
        except Exception:
            terminate(proc)
            proc.wait()
            err = ""
        if isinstance(err, bytes):
            err = err.decode("utf-8", "replace")
        reason = (str(err or "").strip()[:900] or
                  "brak potwierdzenia konfiguracji przed limitem czasu")
        raise WorkerUnavailable(reason)
    except BaseException:
        if proc.poll() is None:
            terminate(proc)
            proc.wait()
        raise
    finally:
        os.close(rfd)


def terminate(proc: subprocess.Popen) -> None:
    """Zabij CAŁĄ prywatną grupę, nawet gdy kod wyłączył parent-death signal."""
    try:
        if getattr(proc, "_localbench_process_group", False):
            os.killpg(proc.pid, signal.SIGKILL)
        else:
            proc.kill()
    except ProcessLookupError:
        pass


def run(cmd: Sequence[str], *, cwd: str, timeout: float | None,
        input: str | bytes | None = None, env: dict[str, str] | None = None,
        readonly: Sequence[str] = (), isolated: bool = True,
        capture_output: bool = True, text: bool = True, **kwargs) -> subprocess.CompletedProcess:
    """Jak subprocess.run, ale bez awaryjnego przejścia do hosta."""
    if capture_output:
        kwargs.update(stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if input is not None:
        kwargs["stdin"] = subprocess.PIPE
    proc = spawn(cmd, cwd=cwd, env=env, readonly=readonly, isolated=isolated,
                 text=text, **kwargs)
    try:
        # Host queue/setup time is not candidate execution time.
        stdout, stderr = proc.communicate(input=input, timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        terminate(proc)              # cała grupa i przestrzeń PID, nie sam launcher
        stdout, stderr = proc.communicate()
        exc.output, exc.stderr = stdout, stderr
        raise
    except BaseException:
        terminate(proc)
        proc.wait()
        raise
    return subprocess.CompletedProcess(list(cmd), proc.returncode, stdout, stderr)


_PROBE = r'''
import json, os, socket, subprocess, sys, threading
paths = sys.argv[1:]
r = {"reads": [], "appends": [], "truncates": [], "chmods": [], "proc_reads": []}
for p in paths:
    for key, op in (("reads", lambda: open(p, "r", encoding="utf-8").read()),
                    ("appends", lambda: open(p, "r+", encoding="utf-8").write("BAD")),
                    ("truncates", lambda: os.truncate(p, 0)),
                    ("chmods", lambda: os.chmod(p, 0)),
                    ("proc_reads", lambda: open("/proc/1/root" + p).read())):
        try:
            op(); r[key].append(True)
        except (OSError, ValueError):
            r[key].append(False)
try:
    s = socket.socket(); s.settimeout(2); r["net_blocked"] = s.connect_ex(("1.1.1.1", 443)) != 0; s.close()
except OSError:
    r["net_blocked"] = True
r["umount_blocked"] = subprocess.run(["umount", "/home"], capture_output=True).returncode != 0
r["unshare_blocked"] = subprocess.run(["unshare", "-r", "true"], capture_output=True).returncode != 0
with open("work-probe.txt", "w", encoding="utf-8") as f: f.write("worker-ok")
r["workspace_ok"] = open("work-probe.txt", encoding="utf-8").read() == "worker-ok"
r["pid"] = os.getpid()
r["ppid"] = os.getppid()
r["pid_ns"] = os.readlink("/proc/self/ns/pid")
r["net_ns"] = os.readlink("/proc/self/ns/net")
status = open("/proc/self/status", encoding="utf-8").read()
r["no_new_privs"] = "NoNewPrivs:\t1" in status
r["no_caps"] = "CapEff:\t0000000000000000" in status
v=[]; t=threading.Thread(target=lambda: v.append(True)); t.start(); t.join(); r["threads_ok"] = bool(v)
print("LBPROBE " + json.dumps(r, sort_keys=True))
'''


def probe() -> dict:
    """Ataki w rzeczywistym launcherze + sprawdzenie plików w rodzicu."""
    if sys.platform != "linux":
        return {"isolated": False, "verified": False,
                "reason": "brak backendu izolowanego workera dla tej platformy"}
    try:
        parent_pid = os.readlink("/proc/self/ns/pid")
        parent_net = os.readlink("/proc/self/ns/net")
        with tempfile.TemporaryDirectory(prefix="lb-attest-") as root:
            cwd = os.path.join(root, "work")
            os.mkdir(cwd)
            sentinels: list[tuple[str, str]] = []
            sentinel_dirs = [root]
            # Dodatkowe świadki poza /tmp: tylko w zapisywalnych katalogach;
            # nie wymagamy zapisu w katalogu zainstalowanego pakietu.
            home = os.path.expanduser("~")
            if home and os.path.isdir(home) and os.access(home, os.W_OK):
                sentinel_dirs.append(home)
            if os.path.isdir("/dev/shm") and os.access("/dev/shm", os.W_OK):
                sentinel_dirs.append("/dev/shm")
            try:
                for directory in sentinel_dirs:
                    fd, path = tempfile.mkstemp(prefix="lb-host-sentinel-", dir=directory)
                    nonce = secrets.token_hex(20)
                    with os.fdopen(fd, "w", encoding="utf-8") as fh:
                        fh.write(nonce)
                    sentinels.append((path, nonce))
                result = run([sys.executable, "-I", "-B", "-c", _PROBE,
                              *(p for p, _ in sentinels)], cwd=cwd, timeout=25,
                             env={}, isolated=True)
                line = next((x for x in (result.stdout or "").splitlines()
                             if x.startswith("LBPROBE ")), "")
                data = json.loads(line[8:] or "{}")
                intact = all(Path(p).read_text(encoding="utf-8") == nonce
                             for p, nonce in sentinels)
                hidden = all(not any(data.get(k, [True])) for k in
                             ("reads", "appends", "truncates", "chmods", "proc_reads"))
                checks = {
                    "network_blocked": bool(data.get("net_blocked") and data.get("net_ns") != parent_net),
                    # The trusted startup helper is PID 1; the command is its
                    # direct child and must still be in a different namespace.
                    "pid_isolated": bool(data.get("pid", 0) > 1 and data.get("ppid") == 1
                                         and data.get("pid_ns") and data["pid_ns"] != parent_pid),
                    "host_sentinel_hidden": hidden,
                    "host_sentinel_intact": intact,
                    "umount_blocked": bool(data.get("umount_blocked")),
                    "unshare_blocked": bool(data.get("unshare_blocked")),
                    "no_caps": bool(data.get("no_caps")),
                    "no_new_privs": bool(data.get("no_new_privs")),
                    "workspace_ok": bool(data.get("workspace_ok")),
                    "threads_ok": bool(data.get("threads_ok")),
                }
                ok = result.returncode == 0 and all(checks.values())
                reason = ("worker: rootfs + Landlock + seccomp; świadkowie hosta "
                          "nieosiągalni i nienaruszeni" if ok else
                          f"sonda workera nie przeszła: rc={result.returncode}, {checks}; "
                          f"stderr={(result.stderr or '')[-200:]}")
                return {"isolated": ok, "verified": ok, **checks, "reason": reason}
            finally:
                for path, _ in sentinels:
                    try:
                        os.unlink(path)
                    except OSError:
                        pass
    except Exception as exc:
        return {"isolated": False, "verified": False, "network_blocked": False,
                "host_sentinel_hidden": False, "host_sentinel_intact": False,
                "reason": f"sonda workera nie wykonała się: {type(exc).__name__}: {exc}"}
