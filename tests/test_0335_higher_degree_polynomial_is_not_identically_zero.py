"""test_0335_higher_degree_polynomial_is_not_identically_zero — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


def test_higher_degree_polynomial_is_not_identically_zero():
    def term(n): return (n-1)*n*(n-2)*(n+1)*(n-3)
    assert all(term(n)==0 for n in (-1,0,1,2,3))
    assert term(4)!=0

