"""test_1696_reference_examples_compile — wyodrębnione z tests/test_shard09_f0414_closure_binding.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'py-u-domkniecie-petla-pozniej'


def test_reference_examples_compile():
    sol = get_task(KEY).solution or ''
    assert 'lambda i=[], i=i' not in sol
    compile('f = lambda i=i: i', '<t>', 'exec')
    compile('def f(x=[]):\n    pass', '<t>', 'exec')
    assert 'kopię wartości' not in sol

