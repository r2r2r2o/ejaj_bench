"""test_0954_87_gates_sh_jest_poprawny_i_szeregowy — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _87_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_87_gates_sh_jest_poprawny_i_szeregowy():
    """Bramka nie może sama produkować fałszywych TIMEOUT-ów (casus #86)."""
    import subprocess
    root = _87_korzen()
    skrypt = (root / "tools" / "gates.sh").read_text(encoding="utf-8")
    assert subprocess.run(["bash", "-n", "tools/gates.sh"], cwd=root,
                          capture_output=True).returncode == 0
    assert "--quick" in skrypt and "not toolchain" in skrypt
    assert "audit_answers.py" in skrypt and "validate_tasks.py" in skrypt
    assert "SZEREGOWO" in skrypt
    # Żadne ciężkie wywołanie nie może iść w tle (`... &`).
    for linia in skrypt.splitlines():
        if any(x in linia for x in ("pytest", "validate_tasks.py",
                                    "audit_answers.py", "localbench.cli")):
            assert not linia.rstrip().endswith("&"), f"równoległa bramka: {linia}"

