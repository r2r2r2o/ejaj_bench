"""test_1566_linear_algebra_independent_oracle — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest

def test_linear_algebra_independent_oracle():
 np=pytest.importorskip('numpy')
 A=np.array([[2,4],[1,2]])
 assert (A@np.array([-2,1])==0).all()
 assert (A@np.array([2,1])==4*np.array([2,1])).all()
 # A defective Jordan block is not diagonalizable but shares the eigenvector
 # for all positive powers; diagonalizability is not a prerequisite.
 J=np.array([[2,1],[0,2]]);v=np.array([1,0])
 assert (np.linalg.matrix_power(J,5)@v==32*v).all()

