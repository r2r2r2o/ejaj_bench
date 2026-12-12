"""test_1241_0162_functions_and_stdout_both_required — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0162_functions_and_stdout_both_required():
    cases = [
        ('v-top-lcs-python', "print('4')", 0),
        ('v-top-jozefat-python', "print('31\\n50')", 0),
        ('u-top-python-suma-cyfr', "print('1366')", 0),
        ('u-top-python-hanoi', "print('1\\n1023\\n18446744073709551615')", 0.5),
    ]
    for key, bad, expected in cases:
        t = get_task(key)
        assert _evaluate(t, t.solution)[0] == 1, key
        assert _evaluate(t, '```python\n' + bad + '\n```')[0] == expected, key
    t = get_task('u-top-python-hanoi')
    assert _evaluate(t, t.solution.replace('print(hanoi(10))', 'print(999)'))[0] == 0.5
    mutants = [
        ('v-top-lcs-python', 'def lcs(a,b): return 4\nprint(4)', 0),
        ('v-top-jozefat-python', 'def jozefat(n,k): return 31 if n==41 else 50\nprint(31)\nprint(50)', 0),
        ('u-top-python-hanoi', 'def hanoi(n): return {1:1,10:1023,64:18446744073709551615}.get(n,0)\nprint(1)\nprint(1023)\nprint(18446744073709551615)', 0.5),
    ]
    for key, code, expected in mutants:
        assert _evaluate(get_task(key), '```python\n' + code + '\n```')[0] == expected, key

