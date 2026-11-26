"""test_0332_three_probe_polynomial_has_real_value_dependency — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


def test_three_probe_polynomial_has_real_value_dependency():
    def term(n):
        return (n-1)*n*(n-2)
    assert [term(n) for n in (0,1,2,3)] == [0,0,0,6]

