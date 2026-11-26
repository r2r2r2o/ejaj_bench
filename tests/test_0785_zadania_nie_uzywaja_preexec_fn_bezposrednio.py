"""test_0785_zadania_nie_uzywaja_preexec_fn_bezposrednio — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zadania_nie_uzywaja_preexec_fn_bezposrednio():
    """`preexec_fn` wywala sie na Windows (ValueError) — musi isc przez `_limits_kwargs`.

    Regresja z przebiegu 20261111-214702: 4 zadania git (git-real-ignore,
    git-rebase-interactive, git-commit-amend, git-cherry-pick) dostaly 0.0
    z powodem „blad evaluatora: preexec_fn is not supported on Windows platforms”
    — mimo poprawnych odpowiedzi modelu. `sandbox._limits_kwargs()` juz mial
    poprawna ochrone (`{}` poza POSIX), ale `_internal/ext.py` wolal `_limits()`
    bezposrednio i omijal te oslone.
    """
    import re as _re
    from pathlib import Path

    korzen = Path(__file__).resolve().parent.parent / "localbench"
    zle = []
    for plik in sorted(korzen.rglob("*.py")):
        if "__pycache__" in str(plik) or plik.name == "sandbox.py":
            continue        # sandbox definiuje _limits i _limits_kwargs
        tekst = plik.read_text(encoding="utf-8")
        for nr, linia in enumerate(tekst.splitlines(), 1):
            if "preexec_fn=" in linia and not linia.lstrip().startswith("#"):
                zle.append(f"{plik.name}:{nr}: {linia.strip()[:70]}")
    assert not zle, ("preexec_fn musi byc podawany przez _limits_kwargs "
                     "(na Windows nie istnieje):\n" + "\n".join(zle))

