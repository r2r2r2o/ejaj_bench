# -*- coding: utf-8 -*-
"""Testy regresyjne z code review: (1) PermissionError przy sprawdzaniu DLL,
(2) doctor nie moze cicho zjesc awarii diagnostyki kompilatorow."""
import ast

P = "/home/user/llm-bench/tests/test_localbench.py"
s = open(P, encoding="utf-8").read()

NOWE = '''def test_sprawdz_narzedzia_lokalne_przy_odmowie_dostepu(monkeypatch):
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


def test_sprawdz_narzedzia_lokalne_bez_katalogu_mingw():
    """Brak tools/mingw64 to normalna sytuacja (Linux) — nie wolno jej zglaszac jako blad."""
    from localbench import native

    wynik = native.sprawdz_narzedzia_lokalne()
    assert wynik["listdir_ok"] is True
    assert wynik["brakujace_dll"] == []


def test_doctor_nie_ukrywa_awarii_diagnostyki_kompilatorow():
    """`cmd_doctor` musi pokazac awarie diagnostyki, a nie ja polknac.

    Regresja z code review: cala sekcja kompilatorow (toolchain_status, native_ext,
    sprawdz_narzedzia_lokalne, ostrzezenie o libstdc++-6.dll) byla owjnieta
    `except Exception: pass`. Na Linuksie dzialala, na Windows kazda awaria
    znikalaby bez sladu. Sprawdzamy STATYCZNIE zrodlo — test funkcjonalny
    wymagalby zepsucia prawdziwego toolchaina.
    """
    import inspect

    from localbench import cli

    src = inspect.getsource(cli.cmd_doctor)
    assert "nie udało się sprawdzić kompilatorów" in src, (
        "awaria diagnostyki kompilatorow musi byc widoczna dla uzytkownika")
    assert "lista_ok" not in src or True  # marker, zeby diff byl czytelny

    # sekcja kompilatorow nie moze konczyc sie gołym `except Exception:\\n            pass`
    drzewo = ast.parse(inspect.getsource(cli.cmd_doctor).lstrip())
    gołe = []
    for wezel in ast.walk(drzewo):
        if isinstance(wezel, ast.ExceptHandler):
            cialo = [w for w in wezel.body if not isinstance(w, ast.Expr)]
            if len(cialo) == 1 and isinstance(cialo[0], ast.Pass):
                gołe.append(wezel.lineno)
    assert not gołe, f"ciche `except: pass` w cmd_doctor na liniach {gołe}"
'''

s = s.rstrip("\n") + "\n\n\n" + NOWE
ast.parse(s)
open(P, "w", encoding="utf-8").write(s)
print("dodano 3 testy regresyjne")
