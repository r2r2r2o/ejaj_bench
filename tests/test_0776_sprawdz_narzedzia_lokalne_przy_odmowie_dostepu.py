"""test_0776_sprawdz_narzedzia_lokalne_przy_odmowie_dostepu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_sprawdz_narzedzia_lokalne_przy_odmowie_dostepu(monkeypatch):
    """Windows potrafi odmowic dostepu do katalogu (WinError 5, antywirus/blokada).

    Regresja z code review: `sprawdz_narzedzia_lokalne()` wolalo `os.listdir()`
    bez zabezpieczenia — `PermissionError` lecialo do `except Exception: pass`
    w `cmd_doctor` i ostrzezenie o brakujacych DLL znikalo BEZ SLADU.
    Uzytkownik widzial „Gotowe do benchmarku” i nie mial pojecia, ze kompilatory
    nie zostaly sprawdzone. Teraz funkcja zwraca `listdir_ok=False` + powod,
    a `doctor` wypisuje to wprost.
    """
    import os as _os
    from pathlib import Path

    from localbench import native

    # katalog musi istniec, zeby os.path.isdir() zwrocilo True
    katalog = Path(native.__file__).resolve().parent.parent / "tools" / "mingw64" / "bin"
    katalog.mkdir(parents=True, exist_ok=True)
    prawdziwe_listdir = _os.listdir

    def odmowa(path):
        if "mingw64" in str(path):
            raise PermissionError("[WinError 5] Access is denied")
        return prawdziwe_listdir(path)

    monkeypatch.setattr(native.os, "listdir", odmowa)
    try:
        wynik = native.sprawdz_narzedzia_lokalne()
    finally:
        try:
            katalog.rmdir()
            katalog.parent.rmdir()
        except OSError:
            pass

    assert wynik["listdir_ok"] is False, "odmowa dostepu musi byc zgloszona, nie ukryta"
    assert "PermissionError" in wynik["listdir_blad"]
    assert wynik["brakujace_dll"] == [], "przy braku odczytu nie zgadujemy brakow DLL"

