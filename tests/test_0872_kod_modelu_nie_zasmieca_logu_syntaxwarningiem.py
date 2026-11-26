"""test_0872_kod_modelu_nie_zasmieca_logu_syntaxwarningiem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kod_modelu_nie_zasmieca_logu_syntaxwarningiem(monkeypatch, capsys):
    """Kompilowanie kodu modelu nie może pisać `SyntaxWarning` na stderr.

    Wada #21 (zmierzona): `_looks_like_python()` kompiluje tekst z nazwą
    `<odpowiedz>`. Kod typu `x = (1, 2)()` albo z nieprawidłowym backslashem
    kompiluje się POPRAWNIE (więc nie może być odrzucony), ale Python 3.12+
    wypisuje `<odpowiedz>:1: SyntaxWarning: ...` — zmierzone 6 linii śmieci
    przy dwóch zadaniach; przy 1786 zadaniach to setki linii w logu.
    """
    import io
    import contextlib

    from localbench import util as U

    # UWAGA na pulapke pomiaru: `SyntaxWarning` jest emitowane raz na (tekst,
    # nazwa pliku) — Python cache'uje ostrzezenie wewnatrz obiektu kodu i przy
    # drugim `compile()` tego samego zrodla juz go NIE powtarza. Dlatego:
    #  (a) druga probka ma inna tresc, (b) uzywamy `warnings.catch_warnings`
    #  z `simplefilter("always")`, zeby ostrzezenie nie zostalo zduszone.
    import warnings as _warnings

    zrodla = ("x = (1, 2)()", "y = (3, 4)()")
    for zrodlo in zrodla:
        bufor = io.StringIO()
        with _warnings.catch_warnings(record=True) as zebrane:
            _warnings.simplefilter("always")
            with contextlib.redirect_stderr(bufor):
                wynik = U._looks_like_python(zrodlo)
        assert wynik is True, "tekst kompiluje sie, wiec musi byc uznany za kod"
        assert not zebrane, f"{zrodlo!r}: {[str(w.message) for w in zebrane]}"
        assert "SyntaxWarning" not in bufor.getvalue(), bufor.getvalue()

    # proza dalej odrzucana, poprawny kod dalej przyjmowany
    assert U._looks_like_python("To jest zwykla odpowiedz.") is False
    assert U._looks_like_python("def f():\n    return 1") is True

