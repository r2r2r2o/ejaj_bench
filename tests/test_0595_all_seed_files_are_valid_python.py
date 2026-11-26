"""test_0595_all_seed_files_are_valid_python — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.mini_repos import BANK, PASSWORD, SLUGIFY
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_all_seed_files_are_valid_python():
    """Pliki startowe w mini-repo musza sie kompilowac - inaczej agent walczy ze skladnia, nie z bugiem."""
    import py_compile
    import tempfile

    for repo in (SLUGIFY, PASSWORD, BANK):
        for rel, content in repo.files.items():
            if not rel.endswith(".py"):
                continue
            path = tempfile.mktemp(suffix=".py")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(content)
            try:
                py_compile.compile(path, doraise=True)
            finally:
                os.unlink(path)

