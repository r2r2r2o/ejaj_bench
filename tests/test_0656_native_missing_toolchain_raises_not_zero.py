"""test_0656_native_missing_toolchain_raises_not_zero — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import pytest
import sys
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_native_missing_toolchain_raises_not_zero(monkeypatch):
    """Brak kompilatora to błąd środowiska, nie odpowiedź modelu — nie może dać 0 pkt."""
    import localbench.native as native

    monkeypatch.setattr(native, "toolchain_status",
                        lambda: {"c": {"ok": False, "path": None},
                                 "cpp": {"ok": False, "path": None},
                                 "java": {"ok": False, "path": None}})
    with pytest.raises(native.ToolchainMissing):
        native.run_native("c", "int main(){return 0;}")

