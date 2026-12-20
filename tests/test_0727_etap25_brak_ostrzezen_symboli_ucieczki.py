"""test_0727_etap25_brak_ostrzezen_symboli_ucieczki — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap25_brak_ostrzezen_symboli_ucieczki():
    """Żaden plik projektu nie może zgłaszać SyntaxWarning.

    Powód: w docstringach opisujących LaTeX piszemy `\\(` — w zwykłym stringu to
    nieprawidłowa sekwencja ucieczki. Python 3.12+ ostrzega (`SyntaxWarning:
    invalid escape sequence '\\('`), a w przyszłości zrobi z tego błąd.
    Rozwiązanie: docstring raw (prefiks `r`).

    Test kompiluje KAŻDY plik .py w projekcie i pilnuje, żeby ostrzeżeń było zero —
    dzięki temu kolejny docstring z backslashem nie przejdzie po cichu.
    """
    import pathlib
    import warnings

    root = pathlib.Path(__file__).resolve().parents[1]
    problemy = []
    for p in sorted(root.rglob("*.py")):
        if "__pycache__" in p.parts or ".venv" in p.parts:
            continue
        # build/ i dist/ (w .gitignore) to kopie robione przez pip/setuptools; test_0970
        # buduje tam pakiet w trakcie pelnego przebiegu i pliki znikaja w czasie odczytu.
        if p.relative_to(root).parts[0] in ("build", "dist"):
            continue
        src = p.read_text(encoding="utf-8", errors="replace")
        with warnings.catch_warnings(record=True) as zebrane:
            warnings.simplefilter("always")
            try:
                compile(src, str(p), "exec")
            except SyntaxError as exc:
                problemy.append(f"{p.relative_to(root)}: SyntaxError: {exc}")
                continue
            for w in zebrane:
                if issubclass(w.category, SyntaxWarning):
                    problemy.append(
                        f"{p.relative_to(root)}:{w.lineno}: {w.category.__name__}: {w.message}"
                    )
    assert not problemy, "ostrzeżenia w kodzie:\n" + "\n".join(problemy)

