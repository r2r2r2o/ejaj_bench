"""test_1115_0115_java_stdout_unordered_preserves_multiplicity_and_failures — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_0115_java_stdout_unordered_preserves_multiplicity_and_failures():
    from localbench.native import check_stdout
    task = get_task('java-hashmap-czestosc')
    assert task.stdout_unordered
    def check(output, rc=0):
        return check_stdout({'passed': rc == 0, 'returncode': rc, 'output': output}, task.expected_stdout, unordered=task.stdout_unordered)[0]
    assert check('a=2\nb=1')
    assert check('b=1\na=2')
    assert not check('a=2\na=2')
    assert not check('a=2\nb=1\nextra')
    assert not check('b=1\na=2', 1)
    assert not check_stdout({'passed': True, 'returncode': 0, 'output': 'b=1\na=2'}, ['a=2', 'b=1'])[0]

