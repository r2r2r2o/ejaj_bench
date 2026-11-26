"""test_0951_87_pyproject_pakuje_aplikacje_i_rejestruje_markery — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _87_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_87_pyproject_pakuje_aplikacje_i_rejestruje_markery():
    import tomllib
    root = _87_korzen()
    d = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    assert d["build-system"]["build-backend"] == "setuptools.build_meta"
    assert d["project"]["name"] == "localbench"
    assert d["project"]["scripts"]["localbench"] == "localbench.cli:main"
    assert d["tool"]["setuptools"]["packages"]["find"]["include"] == ["localbench*"]
    # pytest NIE może dostać addopts: pełna bramka ma dawać identyczny wynik.
    assert "addopts" not in d["tool"]["pytest"]["ini_options"]
    markery = "\n".join(d["tool"]["pytest"]["ini_options"]["markers"])
    assert "toolchain" in markery and "slow" in markery
    # `tools/` ma jawny __init__.py — import testów nie zależy od namespace.
    assert (root / "tools" / "__init__.py").exists()
    assert (root / "tools" / "README.md").exists()

