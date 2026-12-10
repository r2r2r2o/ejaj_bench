"""test_0928_77_cli_list_tasks_uzywa_domain — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import os
import sys
from proc_zegar import zegar

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_77_cli_list_tasks_uzywa_domain():
    """#77: `cli.py:443` wołał `t.category` → AttributeError, EXIT=1."""
    import os
    import subprocess
    import sys
    from pathlib import Path

    korzen = Path(__file__).resolve().parent.parent
    env = dict(os.environ)
    env["PYTHONPATH"] = str(korzen)
    p = subprocess.run(
        [sys.executable, "-B", "-m", "localbench.cli", "--models-file",
         "models.demo.yaml", "list", "--tasks"],
        cwd=korzen, env=env, capture_output=True, text=True, timeout=zegar(90),
    )
    assert p.returncode == 0, p.stderr
    assert "AttributeError" not in p.stderr, p.stderr
    assert len(p.stdout.splitlines()) > 1700, len(p.stdout.splitlines())

