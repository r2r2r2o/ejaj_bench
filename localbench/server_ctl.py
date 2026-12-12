"""Automatyczne wykrywanie modeli GGUF i orkiestracja llama-server.

Scenariusz docelowy: Windows, llama.cpp rozpakowany gdziekolwiek, modele w jednym katalogu
(z podkatalogami). Ten modul:
  1) znajduje pliki .gguf (pomija shardy `*-00002-of-00003.gguf`, bierze pierwszy shard),
  2) parsuje metadane z naglowka GGUF (architektura, liczba warstw, liczba ekspertow),
  3) dobiera parametry llama-server: Twoje optymalne flagi stosuje do modeli, ktore na nie zasluguja,
     a dla pozostalych skaluje rozsadne wartosci,
  4) dla kazdego modelu: start serwera -> health -> localbench -> stop serwera,
  5) sklada jeden raport ze wszystkich modeli.
"""
from __future__ import annotations

import json
import os
import platform
import signal
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from typing import Any

import requests

from .config import LAYERS, REASONING_EFFORTS

# ---------------------------------------------------------------- metadane GGUF
GGUF_MAGIC = b"GGUF"


class GGUFParser:
    """Minimalny parser naglowka GGUF (v2/v3) — tylko metadane, bez ladowania wag."""

    def __init__(self, path: str):
        self.path = path
        self.meta: dict[str, Any] = {}
        self.tensor_count = 0

    def parse(self) -> dict[str, Any]:
        with open(self.path, "rb") as fh:
            if fh.read(4) != GGUF_MAGIC:
                raise ValueError("to nie jest plik GGUF (zly magic)")
            version = struct.unpack("<I", fh.read(4))[0]
            if version not in (2, 3):
                raise ValueError(f"nieobslugiwana wersja GGUF: {version}")
            self.tensor_count = struct.unpack("<Q", fh.read(8))[0]
            kv_count = struct.unpack("<Q", fh.read(8))[0]
            for _ in range(kv_count):
                key = self._read_string(fh)
                self.meta[key] = self._read_value(fh)
        return self.meta

    # -- niskopoziomowe czytanie
    @staticmethod
    def _read_string(fh) -> str:
        (length,) = struct.unpack("<Q", fh.read(8))
        return fh.read(length).decode("utf-8", errors="replace")

    def _read_value(self, fh):
        (vtype,) = struct.unpack("<I", fh.read(4))
        return self._read_by_type(fh, vtype)

    def _read_by_type(self, fh, vtype: int):
        if vtype == 0:
            return struct.unpack("<B", fh.read(1))[0]
        if vtype == 1:
            return struct.unpack("<b", fh.read(1))[0]
        if vtype == 2:
            return struct.unpack("<H", fh.read(2))[0]
        if vtype == 3:
            return struct.unpack("<h", fh.read(2))[0]
        if vtype == 4:
            return struct.unpack("<I", fh.read(4))[0]
        if vtype == 5:
            return struct.unpack("<i", fh.read(4))[0]
        if vtype == 6:
            return struct.unpack("<f", fh.read(4))[0]
        if vtype == 7:
            return bool(struct.unpack("<B", fh.read(1))[0])
        if vtype == 8:
            return self._read_string(fh)
        if vtype == 9:
            (etype,) = struct.unpack("<I", fh.read(4))
            (count,) = struct.unpack("<Q", fh.read(8))
            return [self._read_by_type(fh, etype) for _ in range(count)]
        if vtype == 10:
            return struct.unpack("<Q", fh.read(8))[0]
        if vtype == 11:
            return struct.unpack("<q", fh.read(8))[0]
        if vtype == 12:
            return struct.unpack("<d", fh.read(8))[0]
        raise ValueError(f"nieznany typ metadanej GGUF: {vtype}")

    # -- wygoda
    def arch(self) -> str | None:
        a = self.meta.get("general.architecture")
        return str(a) if a else None

    def n_layers(self) -> int | None:
        a = self.arch()
        return int(self.meta.get(f"{a}.block_count") or 0) or None

    def n_expert(self) -> int:
        a = self.arch()
        return int(self.meta.get(f"{a}.expert_count") or 0)

    def n_expert_used(self) -> int:
        a = self.arch()
        return int(self.meta.get(f"{a}.expert_used_count") or 0)

    def name(self) -> str | None:
        return self.meta.get("general.name")

    def ctx_train(self) -> int | None:
        a = self.arch()
        v = self.meta.get(f"{a}.context_length")
        return int(v) if v else None


# ---------------------------------------------------------- wykrywanie plikow
SHARD_RE = re.compile(r"-(\d{5})-of-(\d{5})\.gguf$", re.IGNORECASE)


@dataclass
class DiscoveredModel:
    path: str
    stem: str
    size_gb: float
    derived: dict[str, Any] = field(default_factory=dict)
    is_moe: bool = False
    n_layers: int | None = None
    n_expert: int = 0
    arch: str | None = None
    meta_name: str | None = None
    shards: list[str] = field(default_factory=list)
    parse_error: str | None = None

    @property
    def parent(self) -> str:
        return os.path.basename(os.path.dirname(self.path))


def find_ggufs(models_dir: str) -> list[DiscoveredModel]:
    """Rekurencyjnie znajduje GGUF-y; z shardow bierze tylko pierwszy plik serii."""
    found: list[DiscoveredModel] = []
    shard_groups: dict[str, list[str]] = {}
    for root, _dirs, files in os.walk(models_dir):
        for name in sorted(files):
            if not name.lower().endswith(".gguf"):
                continue
            full = os.path.join(root, name)
            m = SHARD_RE.search(name)
            if m:
                group_key = os.path.join(root, SHARD_RE.sub("", name))
                shard_groups.setdefault(group_key, []).append(full)
                continue
            found.append(_describe(full))
    for group_key, shards in shard_groups.items():
        shards.sort()
        # pomijamy plik `*-00001-of-...` jako osobny model, ale liczymy calosc
        model = _describe(shards[0])
        model.size_gb = round(sum(os.path.getsize(s) for s in shards) / 1024**3, 2)
        model.shards = shards
        found.append(model)
    return sorted(found, key=lambda d: d.path)


def _describe(path: str) -> DiscoveredModel:
    stem = os.path.splitext(os.path.basename(path))[0]
    size_gb = round(os.path.getsize(path) / 1024**3, 2)
    model = DiscoveredModel(path=path, stem=stem, size_gb=size_gb)
    try:
        parser = GGUFParser(path)
        parser.parse()
        model.arch = parser.arch()
        model.meta_name = parser.name()
        model.n_layers = parser.n_layers()
        model.n_expert = parser.n_expert()
        model.is_moe = model.n_expert > 0
        model.derived["n_expert_used"] = parser.n_expert_used() or None
        model.derived["ctx_train"] = parser.ctx_train()
    except Exception as exc:
        model.parse_error = str(exc)
        low = stem.lower()
        model.is_moe = "moe" in low or bool(re.search(r"-a\d+b", low))
        m = re.search(r"(\d+)b(?![a-z])", low)
        model.derived["params_hint"] = int(m.group(1)) if m else None
    return model


QUANT_RE = re.compile(
    r"[-_.](IQ\d[_A-Z0-9]*|Q\d+[_A-Z0-9]*|BF16|F16|F32|FP16|Q8_0)$", re.IGNORECASE
)


def clean_name(model: DiscoveredModel, with_parent: bool = False) -> str:
    """Czytelna nazwa do raportu: bez sufiksu sharda i bez tokenu kwantyzacji."""
    base = re.sub(r"-\d{5}-of-\d{5}$", "", model.stem)   # czlon serii shardow
    base = QUANT_RE.sub("", base)
    base = re.sub(r"[-_.](UD|GGUF|IMATRIX)$", "", base, flags=re.IGNORECASE)
    base = re.sub(r"[^A-Za-z0-9._-]+", "-", base)
    base = re.sub(r"-{2,}", "-", base).strip("-.")
    if with_parent and model.parent and model.parent.lower() not in base.lower():
        base = f"{model.parent}-{base}"
    return base[:80] or "model"


# --------------------------------------------------------------- parametry
@dataclass
class ServeParams:
    ngl: int | None = 99
    ncmoe: int | None = None
    fa: int | None = 1
    batch: int | None = 4096
    ubatch: int | None = 2048
    ctx: int = 16384
    threads: int | None = None
    reasons: list[str] = field(default_factory=list)
    # Flagli z `--base-args`, ktorych nie znamy (np. `-ctk q8_0`, `--no-mmap`,
    # `--flash-attn`, `--cache-type-k`). Wczesniej `parse_flags()` bral z wejscia
    # tylko 7 znanych opcji, a reszte **po cichu wyrzucal**: uzytkownik podawal
    # `--base-args "-ngl 99 --no-mmap"`, plan pokazywal "-ngl 99", a serwer
    # startowal bez `--no-mmap` — bez zadnej informacji. Teraz nieznane tokeny
    # sa zachowywane w oryginalnej postaci i dopisywane na koniec.
    extra: list[str] = field(default_factory=list)

    def to_flags(self) -> list[str]:
        flags: list[str] = []
        for name, value in (
            ("-ngl", self.ngl),
            ("-ncmoe", self.ncmoe),
            ("-fa", self.fa),
            ("-b", self.batch),
            ("-ub", self.ubatch),
            ("-c", self.ctx),
            ("-t", self.threads),
        ):
            if value is not None:
                flags += [name, str(value)]
        return flags + list(self.extra)

    def as_text(self) -> str:
        flags = self.to_flags()
        return " ".join(flags)


def _physical_cores() -> int | None:
    """Liczba rdzeni fizycznych (Windows: przez PowerShell, Linux: lscpu)."""
    try:
        if platform.system() == "Windows":
            out = subprocess.run(
                ["powershell", "-NoProfile", "-Command",
                 "(Get-CimInstance Win32_Processor).NumberOfCores"],
                capture_output=True, text=True, timeout=15,
            ).stdout.strip()
            value = int(out.splitlines()[0]) if out else 0
            return value or None
        out = subprocess.run(["lscpu"], capture_output=True, text=True, timeout=10).stdout
        core_socket = re.search(r"Core\(s\) per socket:\s+(\d+)", out)
        sockets = re.search(r"Socket\(s\):\s+(\d+)", out)
        if core_socket and sockets:
            return int(core_socket.group(1)) * int(sockets.group(1)) or None
    except Exception:
        return None
    return None


def derive_params(model: DiscoveredModel, base_args: str | None, threads: int | None = None,
                  ctx: int | None = None, for_moe_only: bool = True) -> ServeParams:
    """Jesli model jest MoE, uzywamy Twoich sprawdzonych flag; inaczej skalujemy."""
    hw_threads = threads or _physical_cores() or "?"
    if model.is_moe:
        params = parse_flags(base_args or "")
        params.reasons.append("model MoE -> użyto sprawdzonych flag")
        if ctx:
            params.ctx = ctx
        return params

    n_layers = model.n_layers or 32
    ctx_limit = int(model.derived.get("ctx_train") or 32768)
    size = model.size_gb
    ncmoe = None if size <= 20 else max(1, int(n_layers * 0.4))
    base = parse_flags(base_args)
    params = ServeParams(
        ngl=99,
        ncmoe=ncmoe,
        fa=1,
        batch=2048 if size <= 20 else 4096,
        ubatch=512 if size <= 20 else 1024,
        ctx=ctx or min(16384, ctx_limit),
        threads=threads or base.threads or _physical_cores(),
        # Flagi, ktorych nie znamy (`--no-mmap`, `-ctk q8_0`, ...), przechodza tez
        # do modeli gestych. Wczesniej ten blok budowal ServeParams OD ZERA i bral
        # z `base` tylko `threads` — wiec dla kazdego modelu gestego nieznane flagi
        # z `--base-args` przepadaly (dla MoE dzialalo, bo tam zwracany jest `base`).
        extra=list(base.extra),
    )
    params.reasons.append(
        f"model gęsty ({size} GB, {n_layers} warstw) -> -ncmoe={'brak' if ncmoe is None else ncmoe}, "
        f"-b={params.batch}, -ub={params.ubatch}, -c={params.ctx}, -t={params.threads}; "
        f"-ncmoe dotyczy tylko MoE, więc dla modeli gęstych go nie podajemy"
    )
    if base.extra:
        params.reasons.append(
            f"zachowano flagi z --base-args: {' '.join(base.extra)}")
    return params


def parse_flags(text: str | None) -> ServeParams:
    """Parsuje '-ngl 99 -ncmoe 40 ...' na ServeParams."""
    params = ServeParams(ngl=None, ncmoe=None, fa=None, batch=None, ubatch=None, ctx=16384, threads=None)
    if not text:
        return params
    tokens = text.replace("=", " ").split()
    i = 0
    mapping = {"-ngl": "ngl", "-ncmoe": "ncmoe", "-fa": "fa", "-b": "batch", "-ub": "ubatch", "-c": "ctx", "-t": "threads"}
    while i < len(tokens):
        token = tokens[i]
        if token in mapping and i + 1 < len(tokens):
            attr = mapping[token]
            try:
                setattr(params, attr, int(float(tokens[i + 1])))
            except ValueError:
                # Wartosc nie jest liczba (`-t abc`) — zostawiamy pare w `extra`,
                # zeby nie zniknela niezauwazenie; llama-server sam zglosi blad.
                params.extra += [token, tokens[i + 1]]
            i += 2
        else:
            # Nieznana flaga: zachowaj razem z jej wartoscia (jesli wyglada na wartosc).
            params.extra.append(token)
            if i + 1 < len(tokens) and not tokens[i + 1].startswith("-"):
                params.extra.append(tokens[i + 1])
                i += 2
            else:
                i += 1
    return params


# ------------------------------------------------------------- serwer: proces
def free_port(start: int = 18080) -> int:
    port = start
    while port < start + 200:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
        port += 1
    raise RuntimeError("brak wolnego portu")


def default_server_bin(for_windows: bool | None = None) -> str:
    """Szuka binarki llama-server w PATH albo w typowych miejscach."""
    for name in ("llama-server", "llama-server.exe"):
        found = shutil.which(name)
        if found:
            return found
    is_win = platform.system() == "Windows" if for_windows is None else for_windows
    candidates = []
    if is_win:
        base = os.path.expanduser("~")
        candidates = [
            os.path.join(base, "llama.cpp", "build", "bin", "llama-server.exe"),
            os.path.join(base, "llama.cpp", "build", "bin", "Release", "llama-server.exe"),
            os.path.join(base, "llama-bin", "llama-server.exe"),
            r"C:\llama.cpp\build\bin\llama-server.exe",
        ]
        for root in ("C:" + os.sep + "Users", "C:" + os.sep):  # plytkie przeszukanie
            if not os.path.isdir(root):
                continue
            for dirpath, dirnames, filenames in os.walk(root):
                depth = dirpath[len(root):].count(os.sep)
                if depth > 3:
                    dirnames[:] = []
                    continue
                if "llama-server.exe" in filenames:
                    candidates.append(os.path.join(dirpath, "llama-server.exe"))
                    break
    else:
        candidates = ["/usr/local/bin/llama-server", "/usr/bin/llama-server", os.path.expanduser("~/llama.cpp/build/bin/llama-server")]
    for candidate in candidates:
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError(
        "Nie znaleziono llama-server. Podaj ścieżkę przez --llama-server "
        "(Windows: zwykle ...\\llama.cpp\\build\\bin\\Release\\llama-server.exe)"
    )


def _tail(path: str, limit: int = 3000) -> str:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            data = fh.read()
        return data[-limit:]
    except OSError:
        return ""


def start_server(binary: str, model_path: str, port: int, flags: list[str],
                 extra: list[str] | None = None) -> tuple[subprocess.Popen, str, str]:
    """Uruchamia llama-server z logiem do pliku. Zwraca (proces, sciezka logu, komenda)."""
    log_path = os.path.join(tempfile.mkdtemp(prefix="llama-server-log-"), "server.log")
    cmd = [binary, "-m", model_path, "--host", "127.0.0.1", "--port", str(port)] + flags + (extra or [])
    log_fh = open(log_path, "w", encoding="utf-8", errors="replace")
    kwargs: dict[str, Any] = {"stdout": log_fh, "stderr": subprocess.STDOUT, "stdin": subprocess.DEVNULL}
    if platform.system() == "Windows":
        kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
    else:
        kwargs["start_new_session"] = True
    # nowa grupa procesów: po zakończeniu benchmarku zabijamy CAŁĄ rodzinę procesów serwera
    if platform.system() == "Windows":
        kwargs.setdefault("creationflags", subprocess.CREATE_NEW_PROCESS_GROUP)
    else:
        kwargs.setdefault("start_new_session", True)
    proc = subprocess.Popen(cmd, **kwargs)
    return proc, log_path, " ".join(f'"{c}"' if " " in c else c for c in cmd)


def stop_server(proc: subprocess.Popen, port: int, client_base: str | None = None) -> None:
    """Najpierw prosi o zamkniecie endpointem, potem terminate/kill na cale drzewo procesow."""
    if client_base:
        try:
            requests.post(f"{client_base}/shutdown", timeout=3)
        except Exception:
            pass
    time.sleep(1.0)
    if proc.poll() is not None:
        return
    try:
        if platform.system() == "Windows":
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                           capture_output=True, timeout=20)
        else:
            # najpierw cała grupa (dzieci llama-server też muszą zniknąć), potem pojedynczy proces
            try:
                os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
            except (ProcessLookupError, PermissionError, OSError):
                proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
                except (ProcessLookupError, PermissionError, OSError):
                    proc.kill()
    except Exception:
        pass


def wait_healthy(base_url: str, timeout_s: float = 420, proc: subprocess.Popen | None = None,
                 log_path: str | None = None) -> tuple[bool, str | None]:
    """Czeka na /health == ok. Przy bledzie zwraca fragment logu serwera."""
    deadline = time.time() + timeout_s
    last_error: str | None = None
    while time.time() < deadline:
        if proc is not None and proc.poll() is not None:
            return False, f"serwer zakończył się kodem {proc.returncode}.\n{_tail(log_path or '')}"
        try:
            r = requests.get(f"{base_url}/health", timeout=3)
            if r.ok:
                status = r.json().get("status")
                if status == "ok":
                    return True, None
                last_error = f"health={status}"
        except Exception as exc:
            last_error = str(exc)
        # czesc buildow zwraca 503 z {"status":"loading model"} — to normalne
        time.sleep(1.5)
    return False, f"timeout {timeout_s:.0f}s (ostatni błąd: {last_error})\n{_tail(log_path or '')}"


def estimate_load_s(vram_gb: float | None, ram_gb: float | None, disk_gb: float) -> int:
    """Zgrubny limit czasu na start serwera (mmap + inicjalizacja)."""
    slowest = 240
    if ram_gb:
        slowest = max(slowest, int(disk_gb * 12))
    return min(900, slowest)


# --------------------------------------------------------------- orkiestracja
def read_budget(path: str | None) -> dict[str, Any]:
    if not path or not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh) or {}


def write_budget(path: str, budget: dict[str, Any]) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(budget, fh, ensure_ascii=False, indent=2)


class BenchManagedArgumentError(ValueError):
    """Niepoprawne argumenty zarządzane przez autobench."""


def validate_bench_layers(layers: list[str]) -> None:
    """Nie interpretuj elementów warstw z API jako opcji procesu dziecka."""
    if (not isinstance(layers, (list, tuple)) or not layers
            or any(not isinstance(layer, str) or layer not in LAYERS for layer in layers)):
        raise BenchManagedArgumentError("warstwy muszą być niepustą listą: speed, quality, swe")


def validate_bench_args(extra_args: list[str]) -> None:
    """Nie dopuszczaj opcji zarządzanych ani ich skrótów argparse."""
    for arg in extra_args:
        flag = arg.partition("=")[0]
        if flag.startswith("--o") and "--output".startswith(flag):
            raise BenchManagedArgumentError(
                "--output nie może znajdować się w --bench-args; "
                "ustaw katalog wyników opcją --output autobench")
        if flag.startswith("--m") and "--models-file".startswith(flag):
            raise BenchManagedArgumentError(
                "--models-file nie może znajdować się w --bench-args; "
                "autobench wybiera model z katalogu modeli")
        if flag.startswith("--l") and "--layers".startswith(flag):
            raise BenchManagedArgumentError(
                "--layers nie może znajdować się w --bench-args; "
                "wybierz warstwy opcją --layers autobench")


# Jawna lista: tylko pola liczbowe/bool Settings. Nie kopiujemy ścieżek ani
# nieznanych pól z dokumentu dziecka do zbiorczego wyniku.
_CHILD_INT_SETTINGS = frozenset({
    "timeout_s", "seed", "max_tokens_quality", "answer_chars", "concurrency",
    "shuffle_seed", "swe_budget_steps", "swe_test_timeout_s", "max_tokens_cap",
    "sandbox_timeout_s", "sandbox_memory_mb",
})
_CHILD_BOOL_SETTINGS = frozenset({"shuffle", "reset_context_per_task", "continue_on_errors"})
_CHILD_NULLABLE = frozenset({"seed", "shuffle_seed"})
_CHILD_ALLOWED = _CHILD_INT_SETTINGS | _CHILD_BOOL_SETTINGS | {"temperature"}


def _child_settings_snapshot(meta: object) -> dict[str, Any] | None:
    """Wybrane deklaracje z meta dziecka; nie są dowodem wykonanych żądań."""
    import math

    if not isinstance(meta, dict) or not isinstance(meta.get("settings"), dict):
        return None
    settings = meta["settings"]
    values = {}
    for key in sorted(_CHILD_ALLOWED):
        if key not in settings:
            continue
        value = settings[key]
        if key in _CHILD_BOOL_SETTINGS:
            valid = type(value) is bool
        elif key in _CHILD_INT_SETTINGS:
            valid = type(value) is int or (value is None and key in _CHILD_NULLABLE)
        else:
            try:
                valid = type(value) in (int, float) and math.isfinite(value)
            except OverflowError:
                valid = False
        if valid:
            values[key] = value
    complete = len(values) == len(_CHILD_ALLOWED)
    # Pola opcjonalne: bez nadpisania nowszy RunSpec też ich nie zapisuje.
    effort = settings.get("reasoning_effort")
    if effort in REASONING_EFFORTS:
        values["reasoning_effort"] = effort
        budget = settings.get("reasoning_budget_tokens")
        if type(budget) is int and budget > 0:
            values["reasoning_budget_tokens"] = budget
    return {"source": "child.meta.settings", "scope": "original_child_only",
            "selected_fields_complete": complete, "values": values}


def run_one_bench(models_file: str, outdir: str, layers: list[str], extra_args: list[str]) -> dict[str, Any] | None:
    """Uruchom dziecko w osobnym trwałym katalogu i odczytaj jego jeden wynik.

    Katalog zachowujemy także po przerwaniu lub błędzie, aby nie usuwać
    checkpointów. To nie jest ochrona przed nieufnym katalogiem wyników.
    """
    validate_bench_args(extra_args)
    validate_bench_layers(layers)
    models_file = os.path.abspath(models_file)
    parent = os.path.abspath(outdir)
    os.makedirs(parent, exist_ok=True)
    child_dir = tempfile.mkdtemp(prefix="podproces-", dir=parent)
    cmd = [sys.executable, "-u", "-m", "localbench", "run",
           "--models-file", models_file, "--output", child_dir, "--layers", *layers, *extra_args]
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    env = {**os.environ, "PYTHONPATH": project_root, "PYTHONIOENCODING": "utf-8"}
    # Także po Ctrl+C katalog z częściowymi plikami pozostaje do ręcznego odczytu.
    print(f"  pliki podprocesu: {child_dir}", flush=True)
    # Dziedzicz wyjście: postęp i diagnostyka mają być widoczne także podczas autobench.
    sys.stdout.flush()
    proc = subprocess.run(cmd, cwd=project_root, env=env)
    if proc.returncode != 0:
        return None
    bench_files = [f for f in os.listdir(child_dir) if f.startswith("bench-") and f.endswith(".json")]
    if len(bench_files) != 1:
        return None
    result_path = os.path.join(child_dir, bench_files[0])
    try:
        with open(result_path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"  !! nie można odczytać wyniku podprocesu ({type(exc).__name__}): {result_path}")
        return None
    models = data.get("models") if isinstance(data, dict) else None
    if (not isinstance(models, list) or len(models) != 1 or not isinstance(models[0], dict)
            or not isinstance(models[0].get("name"), str) or not models[0]["name"].strip()):
        print(f"  !! wynik podprocesu nie zawiera jednego nazwanego modelu: {result_path}")
        return None
    entry = dict(models[0])
    # Nazwa zarezerwowana dla danych odczytanych z meta, nie od samego modelu.
    entry.pop("child_settings_snapshot", None)
    entry.pop("child_run_options", None)
    child_meta = data.get("meta")
    child_settings = _child_settings_snapshot(child_meta)
    if child_settings is not None:
        entry["child_settings_snapshot"] = child_settings
    options = child_meta.get("requested_run_options") if isinstance(child_meta, dict) else None
    if (isinstance(options, dict) and options.get("scope") == "original_run_only"
            and "swe_steps" in options):
        steps = options["swe_steps"]
        if steps is None or type(steps) is int:
            entry["child_run_options"] = {
                "source": "child.meta.requested_run_options", "scope": "original_child_only",
                "values": {"swe_steps": steps},
            }
    return entry
