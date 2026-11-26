"""test_0016_good — wyodrębnione z tests/test_audit_big_o_notation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location('localbench.tasks._structure_probe', Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/structure_review.py')


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


@pytest.mark.parametrize('answer',[
 'a: O(1), b: O(log n), c: O(n)',
 'a: O(1), b: O(log(n)), c: O(n)',
 'a: O(1), b: O(log_2(n)), c: O(n)',
 'a: O(1), b: O(log₂ n), c: O(n)',
 'a: O(1), b: O(ln(n)), c: O(n)',
])
def test_good(answer):
    assert m.complexity(answer)[0]==1

