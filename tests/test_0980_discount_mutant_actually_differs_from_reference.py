"""test_0980_discount_mutant_actually_differs_from_reference — wyodrębnione z tests/test_main_executable_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import ast
from localbench.tasks import get_task
import pytest

def test_discount_mutant_actually_differs_from_reference():
    source=get_task('kod-test-jednostkowy').test_code
    tree=ast.parse(source)
    funcs={n.name:n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name in ('_reference','broken_2')}
    module=ast.Module(body=[funcs['_reference'],funcs['broken_2']],type_ignores=[])
    namespace={}
    exec(compile(ast.fix_missing_locations(module),'<trusted-test-fixture>','exec'),namespace)
    assert namespace['_reference'](100,False)==namespace['broken_2'](100,False)
    assert namespace['_reference'](100,True)!=namespace['broken_2'](100,True)
    for impl in (namespace['_reference'],namespace['broken_2']):
        with pytest.raises(ValueError):impl(0,True)

