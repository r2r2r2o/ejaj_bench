#!/usr/bin/env python3
"""Wąska diagnostyka sygnałów ryzyka w jednym jawnym RunSpec, bez redakcji.

Nie jest wykrywaczem sekretów ani certyfikatem bezpieczeństwa. Nie przeszukuje
katalogów, nie zapisuje plików ani nie wpływa na spec_id, resume i ranking.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

MAX_BYTES = 20 * 1024 * 1024
_WARNING = (
    "Brak sygnałów NIE dowodzi braku sekretów; sygnał NIE dowodzi obecności sekretu. "
    "Sprawdzono tylko strukturalne cechy model.base_url, model.server_args i "
    "obecność model.api_key. Ścieżki, prompty, inne pola, logi i wyjątki "
    "mogą zawierać dane wrażliwe; plik nie został zredagowany."
)


def audit(document: Any) -> dict[str, Any]:
    """Nie zwraca wartości ani nazw z dokumentu, nawet w razie błędu."""
    if not isinstance(document, dict) or not isinstance(document.get("model"), dict):
        return {"status": "nieznany", "zastrzezenie": _WARNING}
    model = document["model"]
    signals: dict[str, bool | None] = {"userinfo": None, "query": None, "fragment": None,
                                       "server_args": None, "api_key": False}
    url = model.get("base_url")
    if (isinstance(url, str) and url and not any(ord(c) < 32 or ord(c) == 127 for c in url)):
        try:
            parsed = urlsplit(url)
            if parsed.scheme.lower() in {"http", "https"} and parsed.netloc and parsed.hostname:
                _ = parsed.port  # ValueError dla niepoprawnego lub zbyt dużego portu.
                # Obecność @ w netloc oznacza userinfo, nie wykrywa sekretów w ścieżce.
                signals["userinfo"] = "@" in parsed.netloc
                signals["query"] = bool(parsed.query)
                signals["fragment"] = bool(parsed.fragment)
        except (ValueError, UnicodeError):
            pass
    args = model.get("server_args")
    if "server_args" in model:
        if args is None:
            signals["server_args"] = False
        elif isinstance(args, str):
            signals["server_args"] = bool(args.strip())
    if "api_key" in model:
        key = model["api_key"]
        if key is None:
            signals["api_key"] = False
        elif isinstance(key, str):
            signals["api_key"] = bool(key)
        else:
            signals["api_key"] = None
    detected = any(value is True for value in signals.values())
    incomplete = any(value is None for value in signals.values())
    status = "sygnaly" if detected else "niepelne" if incomplete else "ograniczony"
    return {"status": status, "sygnaly": signals, "niepelne": incomplete, "zastrzezenie": _WARNING}


def _unique(pairs: list[tuple[str, Any]]) -> dict:
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError("duplikat JSON")
        out[k] = v
    return out


def _bad_constant(_value: str) -> None:
    raise ValueError("niefinitywna liczba")


def _finite_float(value: str) -> float:
    result = float(value)
    if not math.isfinite(result):
        raise ValueError("niefinitywna liczba")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plik", type=Path, help="jawny plik RunSpec JSON")
    args = parser.parse_args()
    try:
        if not args.plik.is_file():
            raise ValueError("brak zwyklego pliku")
        with args.plik.open("rb") as handle:
            data = handle.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("plik za duzy")
        document = json.loads(data.decode("utf-8"), object_pairs_hook=_unique,
                              parse_constant=_bad_constant, parse_float=_finite_float)
        result = audit(document)
    except (OSError, UnicodeError, ValueError, TypeError, OverflowError, RecursionError):
        # Z żadnego wyjątku nie emitujemy jego treści, ścieżki ani kluczy JSON.
        result = {"status": "nieznany", "zastrzezenie": _WARNING}
    print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))
    return {"ograniczony": 0, "sygnaly": 1}.get(result["status"], 2)


if __name__ == "__main__":
    raise SystemExit(main())
