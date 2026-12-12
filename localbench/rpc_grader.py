"""Protokół DANYCH dla oceny kodu Pythona (#85, decyzja użytkownika o RPC).

Dlaczego ten plik istnieje
--------------------------
Wady #69/#76 próbowały oddzielić kod kandydata od asercji, ale wciąż wkładały
JE DEN PROCES. Zmierzone (atak V3): kandydat skanuje ``__defaults__`` funkcji
w ramkach, kradnie 128-bitowy klucz, wypisuje podpisany rejestr i robi
``os._exit(0)`` — bez jednej asercji dostaje ``passed=True``. W jednym procesie
nie da się ukryć sekretu przed kodem z dostępem do ``gc``/ramek.

Ocena zewnętrzna: *„Use a trusted grader outside candidate import/control
paths and independently validate complete expected test results."*

Architektura (osobne procesy, JEDEN kierunek zaufania)
---------------------------------------------------
* **Grader (ufny)** trzyma ``test_code``, licznik asercji i werdykt. Wykonuje
  asercje w osobnym procesie, bez zmieniania CWD i importów orkiestratora.
  Orkiestrator uruchamia i sprząta workera oraz przekazuje żądania JSON.
* **Dziecko (kandydat, nieufne)** importuje ``kod/solucja.py`` i odpowiada na
  zapytania o DANE: ``snapshot`` przestrzeni nazw, ``call``, ``get``, ``item``.
  Nie ma w nim asercji gradera, klucza, licznika ani werdyktu. Gdy zadanie
  polega na napisaniu testów, dziecko uruchamia testy kandydata na pojedynczej
  wstrzykniętej implementacji; rodzic sprawdza wyniki całej próby.
* Rodzic widzi kandydata przez proxy (``_CallableProxy`` / ``_ObjectProxy``).
  Każde wywołanie w teście to round-trip RPC; wynik jest odtwarzany w rodzicu
  przez bezpieczny kodek z jawną białą listą typów (NIE pickle — kandydat
  kontroluje dziecko, więc pickle oznaczałby RCE w graderze).

Czego to NIE rozwiązuje (uczciwie)
----------------------------------
Kandydat wciąż MOŻE zwrócić sfałszowane dane (hardkod ``fizzbuzz(15)``).
Ale żeby przejść, musi znać oczekiwane WARTOŚCI, które istnieją tylko w
rodzicu — to klasyczna kontaminacja testów, nie luka w granicy zaufania.
Nie może natomiast powiedzieć „passed", nie wykonawszy rozwiązania: werdyktu
w jego procesie po prostu nie ma. To domyka V2/V3 i całą rodzinę ataków na
marker bez przepisywania treści 62 zadań.

Kanał: JSON Lines na stdin (żądania) / fd 1 (odpowiedzi). Odpowiedzi pisane
są zapiętym ``os.write(1, ...)``, a ``sys.stdout`` kandydata jest przekierowany
na stderr, więc logi modelu nie mieszają się z protokołem. Każde żądanie ma
losowy ``id``; brak odpowiedzi, zły ``id``, wyjątek lub EOF = fail-closed.
"""
from __future__ import annotations

import base64
import io
import json
import marshal
import math
import os
import queue
import re
import secrets
import subprocess
import sys
import tempfile
import threading
import time
import types
from typing import Any

# Importy z sandbox.py są celowo wykonywane wewnątrz funkcji: ten moduł ma być
# używany WYŁĄCZNIE przez run_python_sandboxed(), żeby nie dało się ominąć
# izolacji hosta (#71) przez bezpośrednie wywołanie gradera.

_MAX_DEPTH = 12
_MAX_ITEMS = 2000
_MAX_STR = 200_000


# ============================================================== kodek DANYCH
def _num(v: float) -> dict:
    """JSON nie przenosi NaN/Inf w sposób przenośny — tagujemy je jawnie."""
    if isinstance(v, float) and not math.isfinite(v):
        return {"t": "num", "v": "nan" if math.isnan(v) else ("inf" if v > 0 else "-inf")}
    return None


def _encode(v: Any, session: "_Worker", depth: int = 0,
            root: bool = False) -> dict:
    """DZIECKO -> RODZIC. Tylko jawna biała lista typów, bez pickle/eval."""
    if depth > _MAX_DEPTH:
        return {"t": "opaque", "type": type(v).__name__}
    if v is None or isinstance(v, (bool, str)):
        return {"t": "p", "v": v}
    if isinstance(v, int):
        # bool jest podklasą int — obsłużony wyżej. Duże inty trzymamy jako str.
        return {"t": "p", "v": v} if -(2 ** 63) < v < 2 ** 63 else {"t": "bigint", "v": str(v)}
    if isinstance(v, float):
        special = _num(v)
        return special or {"t": "p", "v": v}
    if isinstance(v, bytes):
        return {"t": "bytes", "v": base64.b64encode(v[:_MAX_STR]).decode("ascii")}
    if isinstance(v, (list, tuple, set, frozenset)):
        kind = {list: "list", tuple: "tuple", set: "set", frozenset: "set"}[type(v)]
        return {"t": kind, "v": [_encode(x, session, depth + 1) for x in list(v)[:_MAX_ITEMS]]}
    if isinstance(v, dict):
        out = []
        for k, val in list(v.items())[:_MAX_ITEMS]:
            out.append([_encode(k, session, depth + 1), _encode(val, session, depth + 1)])
        return {"t": "dict", "v": out}
    # DataFrame / Series: bezpieczny JSON (orient='table' zachowuje index/columns).
    mod, name = type(v).__module__, type(v).__name__
    if (mod == "pandas" or mod.startswith("pandas.")) and name in ("DataFrame", "Series"):
        try:
            return {"t": "df" if name == "DataFrame" else "series", "v": v.to_json(orient="table")}
        except Exception:
            pass
    # Klasy wyjątków: rodzic odtwarza LOKALNĄ klasę, żeby `except ZaMalo` działało.
    if isinstance(v, type) and issubclass(v, BaseException):
        bases = [b.__name__ for b in v.__bases__ if b is not object]
        return {"t": "exccls", "v": {"name": v.__name__, "bases": bases}}
    if isinstance(v, BaseException):
        bases = [b.__name__ for b in type(v).__bases__ if b is not object]
        return {"t": "exc", "v": {"name": type(v).__name__, "bases": bases,
                                  "msg": str(v)[:2000]}}
    # TYLKO z ROOT snapshotu: funkcje/klasy kandydata -> proxy po nazwie.
    # Wartości ZWRACANE z wywołań (wrapper dekoratora, bound method) MUSZĄ dostać
    # uchwyt: ich `__name__` często wskazuje na nazwę, której nie ma w module.
    if (root and isinstance(v, (types.FunctionType, type))
            and getattr(v, "__module__", None) == "solucja"):
        return {"t": "fn", "v": getattr(v, "__name__", "?")}
    # Wszystko inne: stanowy obiekt z uchwytem po stronie dziecka.
    return {"t": "obj", "v": {"handle": session.handle(v), "type": type(v).__name__}}


def _decode(d: dict, session: "_Session") -> Any:
    """RODZIC. Odtwarza wartość albo tworzy proxy. Nigdy nie wykonuje kodu."""
    t = d.get("t")
    v = d.get("v")
    if t == "p":
        return v
    if t == "bigint":
        return int(v)
    if t == "num":
        return {"nan": float("nan"), "inf": float("inf"), "-inf": float("-inf")}[v]
    if t == "bytes":
        return base64.b64decode(v)
    if t == "list":
        return [_decode(x, session) for x in v]
    if t == "tuple":
        return tuple(_decode(x, session) for x in v)
    if t == "set":
        return set(_decode(x, session) for x in v)
    if t == "dict":
        return {_decode(k, session): _decode(val, session) for k, val in v}
    if t in ("df", "series"):
        import pandas as pd
        obj = pd.read_json(io.StringIO(v), orient="table")
        return obj if t == "df" else obj.iloc[:, 0]
    if t == "exccls":
        return session.exception_class(v["name"], v["bases"])
    if t == "exc":
        cls = session.exception_class(v["name"], v["bases"])
        return cls(v["msg"])
    if t == "fn":
        return session.function_proxy(v)
    if t == "obj":
        return session.object_proxy(v["handle"], v["type"])
    if t == "opaque":
        return session.opaque(v)
    raise ValueError(f"nieznany tag kodeku: {t!r}")


def _encode_arg(v: Any, depth: int = 0) -> dict:
    """RODZIC -> DZIECKO (argumenty wywołań). Bez pickle: funkcje przez marshal."""
    if depth > _MAX_DEPTH:
        return {"t": "opaque_arg"}
    if v is None or isinstance(v, (bool, int, float, str)):
        return {"t": "p", "v": v}
    if isinstance(v, bytes):
        return {"t": "bytes", "v": base64.b64encode(v[:_MAX_STR]).decode("ascii")}
    if isinstance(v, (list, tuple, set, frozenset)):
        kind = {list: "list", tuple: "tuple", set: "set", frozenset: "set"}[type(v)]
        return {"t": kind, "v": [_encode_arg(x, depth + 1) for x in list(v)[:_MAX_ITEMS]]}
    if isinstance(v, dict):
        return {"t": "dict", "v": [[_encode_arg(k, depth + 1), _encode_arg(x, depth + 1)]
                                   for k, x in list(v.items())[:_MAX_ITEMS]]}
    # DataFrame powstały w RODZICU (`pd.read_csv('sales.csv')`) musi trafić do
    # dziecka jako DANE. `orient='table'` zachowuje index i kolumny; to JSON,
    # nie pickle — kandydat nie może wstrzyknąć kodu do gradera.
    mod, name = type(v).__module__, type(v).__name__
    if (mod == "pandas" or mod.startswith("pandas.")) and name in ("DataFrame", "Series"):
        try:
            return {"t": "df" if name == "DataFrame" else "series", "v": v.to_json(orient="table")}
        except Exception:
            pass
    # Referencja na obiekt/funkcję, która JUŻ istnieje w dziecku.
    if isinstance(v, _CallableProxy):
        return {"t": "ref", "v": {"k": "name", "name": v._name}}
    if isinstance(v, _ObjectProxy):
        return {"t": "ref", "v": {"k": "handle", "handle": v._handle}}
    # Lambda z testu (`solid-ocp`: add_strategy('student', lambda amount: ...)).
    # marshal przenosi bytecode między procesami TEJ SAMEJ wersji Pythona;
    # nie używamy pickle, bo kandydat nie może wstrzyknąć kodu do gradera.
    if isinstance(v, types.FunctionType):
        try:
            return {"t": "func", "v": {
                "code": base64.b64encode(marshal.dumps(v.__code__)).decode("ascii"),
                "name": v.__name__,
                "defaults": [_encode_arg(x, depth + 1) for x in (v.__defaults__ or ())],
                "closure": [_encode_arg(c.cell_contents, depth + 1)
                            for c in (v.__closure__ or ())],
            }}
        except Exception:
            pass
    if isinstance(v, type):
        return {"t": "typeref", "v": v.__name__}
    return {"t": "opaque_arg", "v": type(v).__name__}


def _decode_arg(d: dict, worker: "_Worker") -> Any:
    """DZIECKO. Odtwarza argument z żądania."""
    t, v = d.get("t"), d.get("v")
    if t == "p":
        return v
    if t == "bytes":
        return base64.b64decode(v)
    if t == "list":
        return [_decode_arg(x, worker) for x in v]
    if t == "tuple":
        return tuple(_decode_arg(x, worker) for x in v)
    if t == "set":
        return set(_decode_arg(x, worker) for x in v)
    if t == "dict":
        return {_decode_arg(k, worker): _decode_arg(x, worker) for k, x in v}
    if t == "ref":
        if v["k"] == "name":
            return getattr(worker.modul, v["name"])
        return worker.objects.get(v["handle"])
    if t == "func":
        code = marshal.loads(base64.b64decode(v["code"]))
        defaults = tuple(_decode_arg(x, worker) for x in v["defaults"])
        closure = tuple(types.CellType(_decode_arg(x, worker)) for x in v["closure"])
        return types.FunctionType(code, worker.modul.__dict__, v["name"], defaults, closure)
    if t == "typeref":
        import builtins
        return getattr(builtins, v, None) or getattr(worker.modul, v, None)
    if t == "opaque_arg":
        raise TypeError("argument nieprzenoszalny przez protokół danych")
    raise ValueError(f"nieznany tag argumentu: {t!r}")


# ============================================================== proxy RODZICA
class _CallableProxy:
    """Funkcja/klasa kandydata widziana z gradera."""

    def __init__(self, session: "_Session", name: str):
        self._session, self._name = session, name

    def __call__(self, *args, **kwargs):
        return self._session.call({"k": "name", "name": self._name}, args, kwargs)

    def __getattr__(self, name):
        if name.startswith("_"):
            raise AttributeError(name)
        return self._session.call_op("get", {"k": "name", "name": self._name},
                                    attr=name)

    def __repr__(self):
        return f"<rpc:{self._name}>"


class _ObjectProxy:
    """Stanowy obiekt kandydata (LRUCache, DataFrame.loc, ...) w graderze."""

    def __init__(self, session: "_Session", handle: int, typename: str):
        self._session, self._handle, self._type = session, handle, typename

    def _target(self) -> dict:
        return {"k": "handle", "handle": self._handle}

    def __getattr__(self, name):
        if name.startswith("_"):
            raise AttributeError(name)
        return self._session.call_op("get", self._target(), attr=name)

    def __call__(self, *args, **kwargs):
        return self._session.call(self._target(), args, kwargs)

    def __getitem__(self, key):
        return self._session.call_op("item", self._target(), key=_encode_arg(key))

    def __len__(self):
        return self._session.call_op("len", self._target())

    def __bool__(self):
        return bool(self._session.call_op("bool", self._target()))

    def __iter__(self):
        # NIE wolno robić `list(obj)` po stronie dziecka: `fib()` jest
        # nieskończonym generatorem i `islice(..., 8)` zabiłoby proces
        # (zmierzone: MemoryError). Zwracamy uchwyt iteratora i ciągniemy
        # po jednym elemencie przez RPC.
        return self._session.call_op("iterator", self._target())

    def __next__(self):
        return self._session.call_op("next", self._target())

    def __eq__(self, other):
        return self._session.call_op("eq", self._target(), other=_encode_arg(other))

    def __hash__(self):
        return id(self)

    def __repr__(self):
        return f"<rpc:{self._type}#{self._handle}>"


class _Opaque:
    def __init__(self, typename: str):
        self.typename = typename

    def __repr__(self):
        return f"<nieprzenoszalny:{self.typename}>"


# ============================================================== sesja RODZICA
class _RpcError(Exception):
    """Naruszenie protokołu — zawsze fail-closed."""


class _Session:
    def __init__(self, proc: subprocess.Popen | None, answers: queue.Queue, stderr: list,
                 timeout_s: float, deadline: float):
        self.proc, self.answers, self.stderr = proc, answers, stderr
        self.timeout_s, self.deadline = timeout_s, deadline
        self._exc_cache: dict[str, type] = {}
        self._fn_cache: dict[str, _CallableProxy] = {}
        self._obj_cache: dict[int, _ObjectProxy] = {}
        self._seq = 0
        self.snapshots: dict[str, Any] = {}
        self.writer = _DeadlineWriter(proc.stdin) if proc is not None else None

    # -- odpowiedzi ------------------------------------------------------
    def _response(self, rid: int) -> dict:
        left = self.deadline - time.monotonic()
        if left <= 0:
            raise _RpcError(f"TIMEOUT po {self.timeout_s}s (brak odpowiedzi)")
        try:
            msg = self.answers.get(timeout=left)
        except queue.Empty:
            raise _RpcError(f"TIMEOUT po {self.timeout_s}s (brak odpowiedzi)")
        if msg.get("id") != rid:
            raise _RpcError("odpowiedź z obcym id — naruszenie protokołu")
        return msg

    def _exchange(self, req: dict) -> dict:
        assert self.writer is not None
        try:
            self.writer.send(req, self.deadline)
        except TimeoutError as exc:
            raise _RpcError(f"TIMEOUT po {self.timeout_s}s (zapis RPC)") from exc
        except (BrokenPipeError, OSError, ValueError) as exc:
            raise _RpcError(f"dziecko nie przyjęło żądania: {exc}")
        return self._response(req["id"])

    def _request(self, op: str, **payload) -> Any:
        self._seq += 1
        rid = self._seq * 1000 + secrets.randbelow(1000)
        msg = self._exchange({"id": rid, "op": op, **payload})
        if not msg.get("ok"):
            err = msg.get("err") or {"t": "exc", "v": {"name": "RuntimeError", "bases": [],
                                                       "msg": "błąd w dziecku"}}
            exc = _decode(err, self)
            if isinstance(exc, BaseException):
                raise exc
            raise _RpcError(str(exc))
        return _decode(msg.get("v", {"t": "p", "v": None}), self)

    # -- operacje --------------------------------------------------------
    def snapshot(self) -> dict[str, Any]:
        raw = self._request("snapshot")
        self.snapshots = dict(raw)
        return self.snapshots

    def call(self, target: dict, args: tuple, kwargs: dict) -> Any:
        return self._request(
            "call", target=target,
            args=[_encode_arg(a) for a in args],
            kwargs={k: _encode_arg(v) for k, v in kwargs.items()},
        )

    def bind_function(self, name: str, fn: types.FunctionType) -> None:
        """Wstrzykuje zaufaną funkcję testową do modułu w dziecku, nie w rodzicu."""
        if not name.isidentifier() or not isinstance(fn, types.FunctionType):
            raise TypeError("wymagana nazwa i funkcja testowa")
        self._request("bind_function", name=name, value=_encode_arg(fn))

    def keep_list(self, values: list) -> Any:
        """Przechowuje listę w dziecku jako uchwyt, by obserwować jej mutację."""
        if type(values) is not list:
            raise TypeError("keep_list wymaga listy")
        return self._request("keep_list", value=_encode_arg(values))

    def tracked_list(self, values: list) -> Any:
        """Lista w dziecku mierząca jawne indeksowania i iteracje."""
        if type(values) is not list:
            raise TypeError("tracked_list wymaga listy")
        return self._request("tracked_list", value=_encode_arg(values))

    def sql_trace(self, conn: Any, start: bool = False) -> Any:
        """Trace zapytań połączenia istniejącego w procesie kandydata."""
        if not isinstance(conn, _ObjectProxy) or conn._session is not self:
            raise TypeError("wymagane połączenie RPC tej sesji")
        return self._request("sqlite_trace_start" if start else "sqlite_trace_read", target=conn._target())

    def log_capture(self, start: bool = False) -> Any:
        """Obserwacja standardowego logging w dziecku, nie granica zaufania."""
        return self._request("logging_capture_start" if start else "logging_capture_read")

    def call_op(self, op: str, target: dict, **payload) -> Any:
        return self._request(op, target=target, **payload)

    def quit(self) -> None:
        assert self.writer is not None
        try:
            self.writer.send({"op": "quit"}, min(self.deadline, time.monotonic() + 1))
        except (OSError, ValueError):
            pass

    # -- odtwarzanie typów ----------------------------------------------
    def exception_class(self, name: str, bases: list[str]) -> type:
        if name in self._exc_cache:
            return self._exc_cache[name]
        import builtins
        # `except ValueError:` musi złapać PRAWDZIWY builtins.ValueError.
        # Tworzenie `type("ValueError", (ValueError,), {})` dawało nową klasę,
        # której `except ValueError` nie łapie (zmierzone: vec-kod-skalarny).
        wbudowany = getattr(builtins, name, None)
        if isinstance(wbudowany, type) and issubclass(wbudowany, BaseException):
            self._exc_cache[name] = wbudowany
            return wbudowany
        resolved = []
        for b in bases:
            obj = getattr(builtins, b, None) or self._exc_cache.get(b)
            if isinstance(obj, type) and issubclass(obj, BaseException):
                resolved.append(obj)
        if not resolved:
            resolved = [Exception]
        cls = type(name, tuple(resolved), {"__module__": "__ocena__"})
        self._exc_cache[name] = cls
        return cls

    def function_proxy(self, name: str) -> _CallableProxy:
        return self._fn_cache.setdefault(name, _CallableProxy(self, name))

    def object_proxy(self, handle: int, typename: str) -> _ObjectProxy:
        return self._obj_cache.setdefault(handle, _ObjectProxy(self, handle, typename))

    def opaque(self, typename: str) -> _Opaque:
        return _Opaque(typename)


# ============================================================== WORKER (dziecko)
# UWAGA: ten string jest JEDYNĄ rzeczą, jaką dziecko dostaje od gradera. Nie ma
# w nim testów, klucza, licznika asercji ani słowa `passed`. Kandydat może go
# przeczytać — nie znajdzie niczego, co pozwoliłoby sfałszować werdykt.
_WORKER_SRC = r'''
import sys, os, io, json, base64, marshal, types, traceback, builtins, math

_WRITE = os.write                 # zapięte PRZED importem kandydata
_FD = 1
_STDIN = sys.stdin                # kanał RPC, zapięty PRZED importem kandydata
sys.stdout = sys.stderr           # logi kandydata NIE mieszają się z protokołem

# WADA #85 (wykryta przez stary test #76): stdin jest TERAZ kanałem RPC i
# rodzic trzyma go otwartego przez całą sesję. Gdyby kandydat dostał ten sam
# `sys.stdin`, jego `sys.stdin.read()` blokowałoby do EOF, którego nie ma —
# POPRAWNA implementacja dostawała TIMEOUT (zmierzone: 30 s i odrzucenie).
# Dajemy kandydatowi PUSTE wejście dokładnie tak jak w #76 (jednorazowy stdin),
# a worker czyta żądania z zapiętej referencji `_STDIN`.
_PUSTY_STDIN = io.StringIO("")
sys.stdin = _PUSTY_STDIN
sys.__stdin__ = _PUSTY_STDIN

_MAX_DEPTH = 12
_MAX_ITEMS = 2000
_MAX_STR = 200000


def _num(v):
    if isinstance(v, float) and not math.isfinite(v):
        return {"t": "num", "v": "nan" if math.isnan(v) else ("inf" if v > 0 else "-inf")}
    return None


class _TrackedInt(int):
    # Element zachowuje licznik po list(nums), kopiowaniu i wycinkach.
    # Wyniki działań są zwykłymi int; nie jest to ogólny licznik złożoności.
    def __new__(cls, value, owner):
        obj = int.__new__(cls, value)
        obj.owner = owner
        return obj

    # Wbudowane list.index / `in` porównują elementy bez wywołania __getitem__.
    def __eq__(self, other):
        self.owner.equalities += 1
        return int.__eq__(self, other)

    __hash__ = int.__hash__

    def __add__(self, other):
        self.owner.ops += 1
        return int.__add__(self, other)

    def __radd__(self, other):
        self.owner.ops += 1
        return int.__radd__(self, other)

    def __sub__(self, other):
        self.owner.ops += 1
        return int.__sub__(self, other)

    def __rsub__(self, other):
        self.owner.ops += 1
        return int.__rsub__(self, other)


class _TrackedList(list):
    # Mierzy odczyty i część operacji arytmetycznych także po kopii elementów.
    def __init__(self, values):
        self.reads = 0
        self.ops = 0
        self.equalities = 0
        super().__init__(_TrackedInt(v, self) if type(v) is int else v for v in values)

    def __getitem__(self, key):
        value = super().__getitem__(key)
        self.reads += len(value) if isinstance(key, slice) else 1
        return value

    def __iter__(self):
        for value in super().__iter__():
            self.reads += 1
            yield value

    def copy(self):
        self.reads += len(self)
        return super().copy()


class _Worker:
    def __init__(self):
        self.modul = None
        self.objects = {}
        self._next = 1
        self.traces = {}

    def handle(self, v):
        for h, o in self.objects.items():
            if o is v:
                return h
        h = self._next
        self._next += 1
        self.objects[h] = v
        return h

    def enc(self, v, depth=0, root=False):
        if depth > _MAX_DEPTH:
            return {"t": "opaque", "type": type(v).__name__}
        if v is None or isinstance(v, (bool, str)):
            return {"t": "p", "v": v}
        if isinstance(v, int):
            return ({"t": "p", "v": v} if -(2 ** 63) < v < 2 ** 63
                    else {"t": "bigint", "v": str(v)})
        if isinstance(v, float):
            return _num(v) or {"t": "p", "v": v}
        if isinstance(v, bytes):
            return {"t": "bytes", "v": base64.b64encode(v[:_MAX_STR]).decode("ascii")}
        if isinstance(v, (list, tuple, set, frozenset)):
            kind = {list: "list", tuple: "tuple", set: "set", frozenset: "set"}[type(v)]
            return {"t": kind, "v": [self.enc(x, depth + 1) for x in list(v)[:_MAX_ITEMS]]}
        if isinstance(v, dict):
            return {"t": "dict", "v": [
                [self.enc(k, depth + 1), self.enc(x, depth + 1)]
                for k, x in list(v.items())[:_MAX_ITEMS]]}
        mod, name = type(v).__module__, type(v).__name__
        if (mod == "pandas" or mod.startswith("pandas.")) and name in ("DataFrame", "Series"):
            try:
                return {"t": "df" if name == "DataFrame" else "series", "v": v.to_json(orient="table")}
            except Exception:
                pass
        if isinstance(v, type) and issubclass(v, BaseException):
            return {"t": "exccls", "v": {"name": v.__name__,
                    "bases": [b.__name__ for b in v.__bases__ if b is not object]}}
        if isinstance(v, BaseException):
            return {"t": "exc", "v": {"name": type(v).__name__,
                    "bases": [b.__name__ for b in type(v).__bases__ if b is not object],
                    "msg": str(v)[:2000]}}
        if (root and isinstance(v, (types.FunctionType, type))
                and getattr(v, "__module__", None) == "solucja"):
            return {"t": "fn", "v": getattr(v, "__name__", "?")}
        return {"t": "obj", "v": {"handle": self.handle(v), "type": type(v).__name__}}

    def dec(self, d, depth=0):
        t, v = d.get("t"), d.get("v")
        if t == "p":
            return v
        if t == "bytes":
            return base64.b64decode(v)
        if t == "list":
            return [self.dec(x, depth + 1) for x in v]
        if t == "tuple":
            return tuple(self.dec(x, depth + 1) for x in v)
        if t == "set":
            return set(self.dec(x, depth + 1) for x in v)
        if t == "dict":
            return {self.dec(k, depth + 1): self.dec(x, depth + 1) for k, x in v}
        if t in ("df", "series"):
            import pandas as pd
            obj = pd.read_json(io.StringIO(v), orient="table")
            return obj if t == "df" else obj.iloc[:, 0]
        if t == "ref":
            if v["k"] == "name":
                return getattr(self.modul, v["name"])
            return self.objects.get(v["handle"])
        if t == "func":
            code = marshal.loads(base64.b64decode(v["code"]))
            defaults = tuple(self.dec(x, depth + 1) for x in v["defaults"])
            closure = tuple(types.CellType(self.dec(x, depth + 1)) for x in v["closure"])
            return types.FunctionType(code, self.modul.__dict__, v["name"], defaults, closure)
        if t == "typeref":
            return getattr(builtins, v, None) or getattr(self.modul, v, None)
        if t == "opaque_arg":
            raise TypeError("argument nieprzenoszalny przez protokół danych")
        raise ValueError("nieznany tag argumentu: %r" % (t,))

    def target(self, t):
        if t["k"] == "name":
            name = t["name"]
            if "." in name:
                import importlib
                mod, _, attr = name.rpartition(".")
                return getattr(importlib.import_module(mod), attr)
            return getattr(self.modul, name)
        o = self.objects.get(t["handle"])
        if o is None:
            raise LookupError("uchwyt obiektu wygasł")
        return o


_W = _Worker()


def _send(obj):
    try:
        _WRITE(_FD, (json.dumps(obj, ensure_ascii=False, allow_nan=False,
                                default=str) + chr(10)).encode("utf-8"))
    except Exception:
        try:
            _WRITE(_FD, b'{"fatal":"write"}' + chr(10).encode())
        except Exception:
            pass


def _main():
    import_error = None
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                       "..", "kod"))
        import solucja
        _W.modul = solucja
    except BaseException:
        import_error = traceback.format_exc()[-2000:]
    _send({"hello": True, "import_error": import_error})

    for line in _STDIN:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:
            _send({"fatal": "bad json"})
            os._exit(2)
        if req.get("op") == "quit":
            os._exit(0)
        rid, op = req.get("id"), req.get("op")
        try:
            if op == "snapshot":
                if import_error:
                    raise RuntimeError("import solucja: " + import_error)
                out = {}
                for n, v in vars(_W.modul).items():
                    if not n.startswith("_"):
                        out[n] = _W.enc(v, 0, True)
                val = {"t": "dict", "v": [
                    [{"t": "p", "v": k}, x] for k, x in out.items()]}
            elif op in ("keep_list", "tracked_list"):
                obj = _W.dec(req["value"])
                if type(obj) is not list:
                    raise TypeError("operacja wymaga listy")
                if op == "tracked_list":
                    obj = _TrackedList(obj)
                val = {"t": "obj", "v": {"handle": _W.handle(obj), "type": "list"}}
            elif op == "logging_capture_start":
                import logging
                events = []
                class Capture(logging.Handler):
                    def emit(self, record):
                        if len(events) < 200:
                            events.append((record.levelno, record.getMessage()[:2000]))
                previous = getattr(_W, 'log_capture_handler', None)
                root = logging.getLogger()
                if previous is not None:
                    root.removeHandler(previous)
                handler = Capture()
                root.addHandler(handler)
                _W.log_capture_handler = handler
                _W.log_capture_events = events
                val = _W.enc(None)
            elif op == "logging_capture_read":
                if not hasattr(_W, 'log_capture_events'):
                    raise ValueError('nie uruchomiono capture logging')
                val = _W.enc(_W.log_capture_events)
            elif op == "sqlite_trace_start":
                import sqlite3
                conn = _W.target(req["target"])
                if not isinstance(conn, sqlite3.Connection):
                    raise TypeError("wymagane połączenie sqlite3")
                handle = req["target"]["handle"]
                events = []
                _W.traces[handle] = events
                def record(statement):
                    if len(events) < 200:
                        events.append(statement)
                conn.set_trace_callback(record)
                val = _W.enc(None)
            elif op == "sqlite_trace_read":
                handle = req["target"]["handle"]
                if handle not in _W.traces:
                    raise ValueError("nie uruchomiono trace SQLite")
                val = _W.enc(_W.traces[handle])
            elif op == "bind_function":
                name = req["name"]
                fn = _W.dec(req["value"])
                if not name.isidentifier() or not isinstance(fn, types.FunctionType):
                    raise TypeError("wymagana nazwa i funkcja testowa")
                setattr(_W.modul, name, fn)
                val = _W.enc(None)
            elif op == "call":
                fn = _W.target(req["target"])
                args = [_W.dec(a) for a in req.get("args", [])]
                kwargs = {k: _W.dec(x) for k, x in req.get("kwargs", {}).items()}
                val = _W.enc(fn(*args, **kwargs))
            elif op == "get":
                val = _W.enc(getattr(_W.target(req["target"]), req["attr"]))
            elif op == "item":
                val = _W.enc(_W.target(req["target"])[_W.dec(req["key"])])
            elif op == "len":
                val = _W.enc(len(_W.target(req["target"])))
            elif op == "bool":
                val = _W.enc(bool(_W.target(req["target"])))
            elif op == "iterator":
                val = _W.enc(iter(_W.target(req["target"])))
            elif op == "next":
                val = _W.enc(next(_W.target(req["target"])))
            elif op == "eq":
                val = _W.enc(_W.target(req["target"]) == _W.dec(req["other"]))
            else:
                raise ValueError("nieznana operacja: %r" % (op,))
            _send({"id": rid, "ok": True, "v": val})
        except BaseException as exc:
            if isinstance(exc, BaseException) and not isinstance(exc, (KeyboardInterrupt,)):
                _send({"id": rid, "ok": False, "err": _W.enc(exc)})
            else:
                _send({"id": rid, "ok": False,
                       "err": {"t": "exc", "v": {"name": "RuntimeError",
                               "bases": [], "msg": str(exc)}}})
    os._exit(0)


_main()
'''


# ============================================================== gradowanie
def _write_fixtures(tmp: str, data_files: dict[str, str]) -> None:
    from .util import safe_join

    for name, content in data_files.items():
        target = safe_join(tmp, name)
        os.makedirs(os.path.dirname(target) or tmp, exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)


def _wykonaj_testy_w_rodzicu(test_code: str, session: "_Session",
                             data_files: dict[str, str], tmp: str) -> tuple[int, str]:
    """Asercje korzystają z prywatnego katalogu gradera, nie z katalogu dziecka."""
    import ast
    import contextlib

    _write_fixtures(tmp, data_files)
    licznik = [0]

    def _lb_assert(warunek, *a):
        licznik[0] += 1
        if not warunek:
            raise AssertionError(a[0] if a else "asercja nie przeszla")

    class _Licznik(ast.NodeTransformer):
        def visit_Assert(self, node):
            self.generic_visit(node)
            argumenty = [node.test]
            if node.msg is not None:
                argumenty.append(node.msg)
            return ast.copy_location(ast.Expr(value=ast.Call(
                func=ast.Name(id="_lb_assert", ctx=ast.Load()),
                args=argumenty, keywords=[])), node)

    g: dict[str, Any] = {"__name__": "__ocena__", "_lb_assert": _lb_assert}
    g.update(session.snapshots)
    # Testy w rodzicu mogą świadomie zachować zdalną listę i sprawdzić
    # jej stan po wywołaniu zamiast porównywać lokalną kopię argumentu.
    g["_rpc_keep_list"] = session.keep_list
    g["_rpc_tracked_list"] = session.tracked_list
    g["_rpc_logging_start"] = lambda: session.log_capture(start=True)
    g["_rpc_logging_read"] = session.log_capture
    g["_rpc_bind_function"] = session.bind_function
    from .static_eval import sql_has_top_level_limit_one, sql_reads_users
    g["_rpc_sql_trace_start"] = lambda conn: session.sql_trace(conn, start=True)
    g["_rpc_sql_trace_read"] = session.sql_trace
    g["_sql_top_level_limit_one"] = sql_has_top_level_limit_one
    g["_sql_reads_users"] = sql_reads_users

    class _ModulProxy:
        """Moduł, którego stanowe obiekty muszą POWSTAĆ W DZIECKU.

        `kod-jakosc-bezpieczenstwo` robi `conn = sqlite3.connect(':memory:')`
        w teście. Prawdziwy `sqlite3.Connection` nie przejdzie przez bezpieczny
        kodek (i nie wolno użyć pickle — kandydat kontroluje dziecko). Proxy
        sprawia, że Connection powstaje po stronie dziecka i jest adresowany
        uchwytem, a `get_user(conn, ...)` dostaje ten sam obiekt przez `ref`.
        """
        def __init__(self, sesja, nazwa):
            self._sesja, self._nazwa = sesja, nazwa

        def __getattr__(self, attr):
            if attr.startswith("_"):
                raise AttributeError(attr)
            return self._sesja.function_proxy(f"{self._nazwa}.{attr}")

    _zapisane_moduly: dict[str, Any] = {}
    for _m in ("sqlite3",):
        _zapisane_moduly[_m] = sys.modules.get(_m)
        sys.modules[_m] = _ModulProxy(session, _m)

    # `from solucja import x` — moduł-proxy zamiast prawdziwego importu.
    modul = types.ModuleType("solucja")
    modul.__dict__.update(session.snapshots)
    stary = sys.modules.get("solucja")
    sys.modules["solucja"] = modul

    bufor = io.StringIO()
    _cwd = os.getcwd()
    try:
        drzewo = _Licznik().visit(ast.parse(test_code, "<testy>"))
        ast.fix_missing_locations(drzewo)
        # open, pathlib i np. pd.read_csv widzą te same lokalne pliki.
        os.chdir(tmp)
        with contextlib.redirect_stdout(bufor), contextlib.redirect_stderr(bufor):
            exec(compile(drzewo, "<testy>", "exec"), g)
        return licznik[0], ""
    except BaseException as exc:
        return licznik[0], f"{type(exc).__name__}: {exc}"[:600]
    finally:
        os.chdir(_cwd)
        for _m, _poprzedni in _zapisane_moduly.items():
            if _poprzedni is None:
                sys.modules.pop(_m, None)
            else:
                sys.modules[_m] = _poprzedni
        if stary is None:
            sys.modules.pop("solucja", None)
        else:
            sys.modules["solucja"] = stary


class _GraderProcessError(RuntimeError):
    """The trusted test process, not the candidate, failed to complete."""


def _send_json(stream, obj) -> None:
    stream.write(json.dumps(obj, ensure_ascii=True, allow_nan=False) + "\n")
    stream.flush()


class _DeadlineWriter:
    """One writer per pipe; kill/reap its peer before joining on shutdown."""

    def __init__(self, stream):
        self.stream = stream
        self.pending = queue.SimpleQueue()
        self.written = queue.SimpleQueue()
        self.thread = threading.Thread(target=self._run, daemon=True)

    def _run(self):
        while (item := self.pending.get()) is not None:
            try:
                _send_json(self.stream, item)
            except Exception as exc:
                self.written.put(exc)
            else:
                self.written.put(None)

    def send(self, obj, deadline):
        if deadline <= time.monotonic():
            raise TimeoutError("zapis RPC")
        if self.thread.ident is None:
            self.thread.start()
        self.pending.put(obj)
        try:
            error = self.written.get(timeout=max(0, deadline - time.monotonic()))
        except queue.Empty as exc:
            raise TimeoutError("zapis RPC") from exc
        if error is not None:
            raise error

    def close(self):
        if self.thread.ident is not None:
            self.pending.put(None)
            self.thread.join()


def _grader_main() -> None:
    """Trusted subprocess; candidate data arrives only as validated RPC replies."""
    start = json.loads(sys.stdin.readline())
    # Keep protocol on a private fd; even native test dependencies must not
    # put their incidental stdout on the control stream.
    with os.fdopen(os.dup(sys.stdout.fileno()), "w", encoding="utf-8") as control:
        with open(os.devnull, "wb") as null:
            os.dup2(null.fileno(), sys.stdout.fileno())

        class _GraderSession(_Session):
            def _exchange(self, req: dict) -> dict:
                _send_json(control, {"request": req})
                reply = json.loads(sys.stdin.readline())
                if reply.get("id") != req["id"]:
                    raise _RpcError("odpowiedź z obcym id — naruszenie protokołu")
                return reply

        session = _GraderSession(None, queue.Queue(), [], 0, 0)
        session.snapshot()
        count, detail = _wykonaj_testy_w_rodzicu(start["tests"], session, start["files"], os.getcwd())
        _send_json(control, {"assertions": count, "detail": detail})


def _grade_in_controller(test_code, session, data_files, tmp) -> tuple[int, str]:
    from .isolated_worker import clean_env

    # -I avoids ambient PYTHONPATH. Import only our own trusted checkout/package.
    package_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    bootstrap = ("import sys; sys.path.insert(0, sys.argv[1]); "
                 "from localbench.rpc_grader import _grader_main; _grader_main()")
    replies: queue.Queue[str | None] = queue.Queue()
    with tempfile.TemporaryFile() as err:
        try:
            controller = subprocess.Popen([sys.executable, "-I", "-B", "-c", bootstrap, package_root],
                                          cwd=tmp, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                          stderr=err, text=True, encoding="utf-8", env=clean_env())
        except OSError as exc:
            raise _GraderProcessError(str(exc)) from exc
        stdout, stdin = controller.stdout, controller.stdin
        assert stdout is not None and stdin is not None
        writer = _DeadlineWriter(stdin)

        def _read() -> None:
            try:
                for line in stdout:
                    replies.put(line)
            finally:
                replies.put(None)

        reader = threading.Thread(target=_read, daemon=True)
        try:
            reader.start()
            writer.send({"tests": test_code, "files": data_files}, session.deadline)
            while True:
                line = replies.get(timeout=max(0, session.deadline - time.monotonic()))
                if line is None:
                    err.seek(0)
                    detail = err.read(600).decode("utf-8", "replace").strip()
                    raise _GraderProcessError(detail or "brak wyniku procesu testów RPC")
                msg = json.loads(line)
                if "request" in msg:
                    writer.send(session._exchange(msg["request"]), session.deadline)
                else:
                    return msg["assertions"], msg["detail"]
        except (queue.Empty, TimeoutError) as exc:
            raise _GraderProcessError("TIMEOUT procesu testów RPC") from exc
        except (OSError, ValueError, KeyError) as exc:
            raise _GraderProcessError(str(exc)) from exc
        finally:
            if controller.poll() is None:
                controller.kill()
            controller.wait()
            writer.close()
            if reader.ident is not None:
                reader.join()
            stdin.close()
            stdout.close()


def run_rpc(code: str, test_code: str, data_files: dict[str, str] | None,
            timeout_s: int, memory_mb: int,
            framed, limits_kwargs, clean_env, python_exe: str) -> dict:
    """Główny punkt wejścia. Zwraca ten sam kształt co run_python_sandboxed."""
    from .sandbox import _shq

    data_files = data_files or {}
    solver_src = code + "\n"

    # (#90) Jedna polityka izolacji: bezposredni import run_rpc nie moze
    # obejsc bramy z sandbox.run_python_sandboxed().
    from .sandbox import require_host_isolation as _wymagaj
    _odmowa = _wymagaj()
    if _odmowa:
        return _odmowa

    with tempfile.TemporaryDirectory(prefix="lb-rpc-") as tmp:
        _write_fixtures(tmp, data_files)
        for nazwa, tresc in {
            "kod/solucja.py": solver_src,
            "ocena/worker.py": _WORKER_SRC,
        }.items():
            cel = os.path.join(tmp, nazwa)
            os.makedirs(os.path.dirname(cel), exist_ok=True)
            with open(cel, "w", encoding="utf-8") as fh:
                fh.write(tresc)

        entry = "ocena/worker.py"
        # `framed` pozostaje w sygnaturze dla kompatybilności API, ale stara
        # klatka miała CAP_SYS_ADMIN i dawała się rozmontować. RPC zawsze
        # korzysta z tego samego workera co reszta ścieżek.
        from .sandbox import worker_spawn, _stamp_policy
        from .isolated_worker import WorkerUnavailable, terminate
        try:
            proc = worker_spawn(
                [python_exe, "-I", "-B", entry], cwd=tmp,
                stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, text=True, encoding="utf-8",
                errors="replace", bufsize=1, env=clean_env({}),
                **limits_kwargs(memory_mb),
            )
        except (WorkerUnavailable, OSError) as exc:
            return {"passed": False, "output": f"POMINIĘTO: INFRASTRUKTURA: {exc}",
                    "safe": False, "isolated": False, "blocked": True, "returncode": None}

        deadline = time.monotonic() + timeout_s  # Admission and setup are not candidate time.
        answers: queue.Queue = queue.Queue()
        err_lines: list[str] = []

        def _czytaj_odpowiedzi():
            try:
                for linia in proc.stdout:
                    linia = linia.strip()
                    if not linia:
                        continue
                    try:
                        msg = json.loads(linia)
                    except ValueError:
                        answers.put({"fatal": "bad json", "raw": linia[:200]})
                        continue
                    if "id" in msg or "fatal" in msg:
                        answers.put(msg)
                    # `hello` obsługujemy osobną kolejką poniżej
                    elif "hello" in msg:
                        answers.put(msg)
            except (OSError, ValueError):
                pass
            finally:
                answers.put({"eof": True})

        def _czytaj_stderr():
            try:
                for linia in proc.stderr:
                    if len(err_lines) < 200:
                        err_lines.append(linia.rstrip())
            except (OSError, ValueError):
                pass

        t1 = threading.Thread(target=_czytaj_odpowiedzi, daemon=True)
        t2 = threading.Thread(target=_czytaj_stderr, daemon=True)
        session = _Session(proc, answers, err_lines, float(timeout_s), deadline)
        finished = False

        def finish():
            nonlocal finished
            if finished:
                return
            if proc.returncode is None:
                terminate(proc)
                proc.wait()
            if session.writer is not None:
                session.writer.close()
            for thread in (t1, t2):
                if thread.ident is not None:
                    thread.join()
            for stream in (proc.stdin, proc.stdout, proc.stderr):
                if stream is not None:
                    try:
                        stream.close()
                    except (OSError, ValueError):
                        pass
            finished = True

        def _fail(powod: str) -> dict:
            finish()
            log = "\n".join(err_lines[-8:])[:600]
            return _stamp_policy({"passed": False,
                    "output": (powod + ("\n" + log if log else ""))[:900],
                    "safe": True, "returncode": proc.returncode})

        try:
            t1.start()
            t2.start()
            # 1) hello — dziecko zaimportowało (albo nie) kod kandydata.
            try:
                hello = answers.get(timeout=max(0, deadline - time.monotonic()))
            except queue.Empty:
                return _fail(f"TIMEOUT po {timeout_s}s (brak startu workera)")
            if hello.get("eof") or not hello.get("hello"):
                return _fail("BLAD: worker nie wystartował / naruszenie protokołu")
            if hello.get("import_error"):
                return _fail("BLAD: kod nie dal sie zaladowac\n" + hello["import_error"][:400])

            # 2) RPC z zaufanego procesu testów; tylko on ustawia CWD i importy testowe.
            try:
                with tempfile.TemporaryDirectory(prefix="lb-rpc-grader-") as grader_tmp:
                    n, blad = _grade_in_controller(test_code, session, data_files, grader_tmp)
            except _RpcError as exc:
                return _fail(f"BLAD: {exc}")
            except _GraderProcessError as exc:
                result = _fail(f"POMINIĘTO: INFRASTRUKTURA: {exc}")
                result.update(blocked=True, safe=False)
                return result
            except Exception as exc:
                return _fail(f"BLAD: wyjątek w graderze: {type(exc).__name__}: {exc}")

            session.quit()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                pass  # finish() terminates the worker group
        finally:
            finish()

        log = "\n".join(err_lines[-8:]).strip()
        if blad:
            out = f"[asercje: {n}] {blad}"
            if log:
                out += "\n" + log[:300]
            passed = False
        elif n <= 0:
            passed = False
            out = "BLAD: testy nie wykonaly ani jednej asercji"
        else:
            passed = True
            out = f"[asercje: {n}] PASS"
            if log:
                out += "\n" + log[:300]
        return _stamp_policy({"passed": passed, "output": out[:900], "safe": True,
                "returncode": proc.returncode, "grader": "rpc"})
