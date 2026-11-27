"""test_0948 — P0 (2026-11-26): martwy `localbench/tasks.py` nie wraca do drzewa.

Historia: #87 przeniosło nieużywany moduł do `archive/legacy/` z hashem
SHA-256, żeby „nie usuwać nierecenzowanej pracy". Commit 05fd509 („arena
changes") skasował całe `archive/` — ale CI (`test -f archive/legacy/tasks.py`),
ten test i README wciąż go wymagały, więc job `packaging` był czerwony.

Zamiast wskrzeszać martwy kod, uznajemy usunięcie za stan docelowy:
test pilnuje teraz, że stary moduł NIE wrócił obok aktywnego pakietu
`localbench/tasks/`, a archiwum nie jest wskrzeszone pod starą ścieżką.
"""
from __future__ import annotations

import os
import pathlib
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _87_korzen():
    return pathlib.Path(__file__).resolve().parent.parent


def test_87_martwy_tasks_py_nie_wrocil_do_drzewa():
    """Pakiet jest aktywny, martwy moduł i jego archiwum pozostają usunięte."""
    from pathlib import Path
    import localbench.tasks as t

    root = _87_korzen()
    assert hasattr(t, "__path__"), "localbench.tasks przestał być pakietem"
    assert t.__file__ and Path(t.__file__).resolve() == root / "localbench" / "tasks" / "__init__.py"
    assert len(t.TASKS) == 1786

    # 1. Stary, martwy moduł nie może udawać aktywnego rejestru.
    assert not (root / "localbench" / "tasks.py").exists(), \
        "martwy moduł wrócił do drzewa — znów udaje aktywny rejestr"

    # 2. `archive/legacy/` było martwym kodem; nie przywracamy go tylko po to,
    #    żeby zadowolić przestarzałe asercje.
    assert not (root / "archive" / "legacy" / "tasks.py").exists()
    assert not (root / "archive" / "legacy" / "manifest.json").exists()
    assert not (root / "archive" / "README.md").exists()

    # 3. CI nie może już wymagać plików, które zostały usunięte.
    ci = (root / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "test -f archive/legacy" not in ci, \
        "CI znów wymaga usuniętego archiwum — job packaging będzie czerwony"
