"""test_2275_launcher_help_explains_forwarded_args_without_starting_wsl — wyodrębnione z tests/test_wsl_launcher.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "uruchom_wsl.py"


if __name__ == "__main__":
    unittest.main()


def test_launcher_help_explains_forwarded_args_without_starting_wsl():
    result = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPT), "--help"],
                            capture_output=True, encoding="utf-8", timeout=10)
    assert result.returncode == 0, result.stderr
    assert "--recover" in result.stdout
    assert "--color" in result.stdout
    assert "-- run" in result.stdout

