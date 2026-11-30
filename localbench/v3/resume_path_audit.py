"""Ograniczony odczyt metadanych ścieżek: potencjalne aliasy, nie ochrona zapisu."""
from __future__ import annotations

import os
from pathlib import Path
import stat
from typing import Any

_NOTE = (
    "Jednorazowa kontrola wybranych aliasów ścieżek; nie chroni przed wyścigiem "
    "ani zmianami po sprawdzeniu, nie gwarantuje wykrycia na każdym systemie "
    "plików, nie sprawdza prawa zapisu, treści, atomowości ani pochodzenia. "
    "Argumenty i liczniki mogą być wrażliwe; sprawdzenie nie uruchamia resume."
)


def _incomplete(reason: str) -> dict[str, Any]:
    return {"status": "niepelne_dane", "powod": reason, "uwaga": _NOTE}


def _path_info(value: Any, *, must_exist: bool) -> tuple[str, tuple[int, int] | None]:
    raw = os.fspath(value)
    if not isinstance(raw, str) or not raw or os.path.basename(raw) in ("", ".", ".."):
        raise ValueError("unsupported path spelling")
    # Sprawdź rodzica pierwotnej pisowni przed normalizacją: plik/../wyjście
    # wygląda po resolve jak poprawny rodzic, ale rzeczywisty open kończy ENOTDIR.
    original_parent = os.stat(os.path.dirname(raw) or ".")
    if not stat.S_ISDIR(original_parent.st_mode):
        raise ValueError("original parent")
    path = Path(raw).resolve(strict=False)
    parent = path.parent.stat()
    if not stat.S_ISDIR(parent.st_mode):
        raise ValueError("resolved parent")
    try:
        entry = path.stat()
    except FileNotFoundError:
        if must_exist:
            raise
        return os.path.normcase(str(path)), None
    if not stat.S_ISREG(entry.st_mode) or not entry.st_ino:
        raise ValueError("type or inode")
    return os.path.normcase(str(path)), (entry.st_dev, entry.st_ino)


def _same(a: tuple[str, tuple[int, int] | None], b: tuple[str, tuple[int, int] | None]) -> bool:
    return a[0] == b[0] or (a[1] is not None and b[1] is not None and a[1] == b[1])


def audit_resume_paths(inputs: Any, output: Any, report: Any = None) -> dict[str, Any]:
    """Porównuje pliki wyjściowe z wejściami i sobą, bez odczytu ich treści."""
    if not isinstance(inputs, list) or not 1 <= len(inputs) <= 9:
        return _incomplete("liczba_wejsc")
    try:
        source = [_path_info(value, must_exist=True) for value in inputs]
        result = _path_info(output, must_exist=False)
        md = _path_info(report, must_exist=False) if report is not None else None
    except (OSError, RuntimeError, TypeError, ValueError):
        return _incomplete("nieczytelna_lub_nieobslugiwana_sciezka")
    collisions = {
        "wynik_wejscie": sum(_same(result, entry) for entry in source),
        "raport_wejscie": sum(_same(md, entry) for entry in source) if md else 0,
        "wynik_raport": int(md is not None and _same(result, md)),
    }
    return {"status": "sygnaly" if any(collisions.values()) else "ograniczony",
            "powod": None, "kolizje": collisions, "uwaga": _NOTE}
