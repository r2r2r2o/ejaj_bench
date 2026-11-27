"""test_0778_doctor_nie_ukrywa_awarii_diagnostyki_kompilatorow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_doctor_nie_ukrywa_awarii_diagnostyki_kompilatorow():
    """Sekcja kompilatorow w `cmd_doctor` nie moze polykac awarii po cichu.

    Regresja z code review: cala diagnostyka kompilatorow (toolchain_status,
    native_ext, sprawdz_narzedzia_lokalne, ostrzezenie o libstdc++-6.dll) byla
    owjnieta `except Exception: pass`. Na Linuksie dzialala; na Windows kazda
    awaria znikalaby bez sladu, a uzytkownik zobaczylby tylko „Gotowe do
    benchmarku”. Test funkcjonalny wymagalby zepsucia prawdziwego toolchaina,
    wiec sprawdzamy zrodlo — ale TYLKO ten fragment, ktory ma byc glosny
    (kosmetyczne `pass` w podsumowaniu zostaja dozwolone).
    """
    import ast as _ast
    import inspect

    from localbench import cli

    src = inspect.getsource(cli.cmd_doctor)

    # 1) komunikat o awarii musi istniec i byc w tym samym bloku co diagnostyka
    assert "nie udało się sprawdzić kompilatorów" in src
    poczatek = src.index("from .native import toolchain_status")
    koniec = src.index("nie udało się sprawdzić kompilatorów")
    assert koniec > poczatek, "komunikat musi byc PO diagnostyce, nie przed"

    # 2) miedzy diagnostyka a komunikatem nie moze byc cichego `pass`
    fragment = src[poczatek:koniec]
    assert "except Exception:" not in fragment, (
        "diagnostyka kompilatorow nie moze konczyc sie gołym `except Exception:`")

    # 3) ostrzezenie o DLL musi byc w tym samym bloku try (inaczej zniknie razem z nim)
    assert "libstdc++-6.dll" in fragment, (
        "ostrzezenie o brakujacych DLL musi byc objete tym samym, glosnym except")

    # 4) sam komunikat musi byc w `except`, nie w `try`
    drzewo = _ast.parse(src.lstrip())
    znalezione = False
    for wezel in _ast.walk(drzewo):
        if isinstance(wezel, _ast.ExceptHandler):
            zrodlo = _ast.unparse(wezel)
            if "nie udało się sprawdzić kompilatorów" in zrodlo:
                znalezione = True
                assert not any(isinstance(w, _ast.Pass) for w in wezel.body), \
                    "except z komunikatem nie moze jednoczesnie miec `pass`"
    assert znalezione, "komunikat musi byc w bloku `except`, a nie w `try`"

