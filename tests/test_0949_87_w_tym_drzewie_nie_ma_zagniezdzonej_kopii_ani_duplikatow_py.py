"""test_0949_87_w_tym_drzewie_nie_ma_zagniezdzonej_kopii_ani_duplikatow_py — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import hashlib
import collections
import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _87_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_87_w_tym_drzewie_nie_ma_zagniezdzonej_kopii_ani_duplikatow_py():
    """Ustalenie wobec oceny: opisywała W:/bench/llm-bench, nie ten workspace.

    „Comparing root localbench/tests Python files against the nested copy: 116
    identical, seven different". Tutaj takiej kopii nie ma; sprawdzamy też,
    że `localbench/` nie ma dwóch identycznych plików źródłowych.
    """
    import collections
    import hashlib
    root = _87_korzen()
    assert not (root / "llm-bench").exists(), "pojawiła się zagnieżdżona kopia"
    hashe = collections.defaultdict(list)
    pliki = [p for p in (root / "localbench").rglob("*.py")
             if "__pycache__" not in p.parts]
    for p in pliki:
        hashe[hashlib.sha256(p.read_bytes()).hexdigest()].append(str(p.relative_to(root)))
    duplikaty = [v for v in hashe.values() if len(v) > 1]
    assert not duplikaty, f"zduplikowane pliki źródłowe: {duplikaty}"
    assert len(pliki) >= 120, len(pliki)
    # `tools/tasks_version.py` to otoczka CLI, nie kopia logiki.
    narzedzie = (root / "tools" / "tasks_version.py").read_text(encoding="utf-8")
    assert "from localbench.tasks_version import" in narzedzie
    assert len(narzedzie.splitlines()) < 200

