"""test_0948_87_martwy_tasks_py_zostal_zarchiwizowany_nie_usuniety — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import hashlib
import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _87_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_87_martwy_tasks_py_zostal_zarchiwizowany_nie_usuniety():
    """`localbench.tasks` to PAKIET; stary moduł jest w archive/, z hashem.

    Ocena: „an obsolete localbench/tasks.py alongside the active
    localbench/tasks/ package" i „without deleting unreviewed work".
    """
    import hashlib
    import json as _json
    from pathlib import Path
    import localbench.tasks as t

    root = _87_korzen()
    assert hasattr(t, "__path__"), "localbench.tasks przestał być pakietem"
    assert t.__file__ and Path(t.__file__).resolve() == root / "localbench" / "tasks" / "__init__.py"
    assert len(t.TASKS) == 1786
    assert not (root / "localbench" / "tasks.py").exists(), \
        "martwy moduł wrócił do drzewa — znów udaje aktywny rejestr"

    arch = root / "archive" / "legacy" / "tasks.py"
    manifest = _json.loads((root / "archive" / "legacy" / "manifest.json").read_text(
        encoding="utf-8"))
    assert arch.exists(), "niezrecenzowana praca została USUNIĘTA, a nie przeniesiona"
    dane = arch.read_bytes()
    assert hashlib.sha256(dane).hexdigest() == manifest["sha256"], \
        "zawartość archiwum różni się od zapisanego manifestu"
    assert manifest["dawna_sciezka"] == "localbench/tasks.py"
    assert manifest["linie"] == len(dane.decode("utf-8").splitlines())
    assert (root / "archive" / "README.md").exists()

