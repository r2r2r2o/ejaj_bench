"""test_1170_0011_success_requires_all_parent_assertions — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_0011_success_requires_all_parent_assertions():
    from localbench.sandbox import run_python_sandboxed
    code = 'def answer(x):\n return x\n'
    passing = 'assert answer(1) == 1\nassert answer(2) == 2\n'
    failing = 'assert answer(1) == 1\nassert answer(2) == 999\n'
    good = run_python_sandboxed(code, passing, None, timeout_s=20)
    bad = run_python_sandboxed(code, failing, None, timeout_s=20)
    assert good['passed'] and good.get('grader') == 'rpc', good
    assert not bad['passed'] and bad.get('grader') == 'rpc', bad

