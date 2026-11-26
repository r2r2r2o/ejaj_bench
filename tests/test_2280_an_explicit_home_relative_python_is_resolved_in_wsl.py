"""test_2280_an_explicit_home_relative_python_is_resolved_in_wsl — wyodrębnione z tests/test_wsl_launcher.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
from unittest.mock import patch
import unittest

if __name__ == "__main__":
    unittest.main()


def test_an_explicit_home_relative_python_is_resolved_in_wsl():
    from tools.uruchom_wsl import select_wsl_python

    with patch("tools.uruchom_wsl.subprocess.check_output", return_value=b"/home/actual\n"):
        runtime, create = select_wsl_python(["wsl.exe", "--exec"], "~/my venv/bin/python", False)
    assert (runtime, create) == ("/home/actual/my venv/bin/python", None)

