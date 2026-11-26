"""test_1135_0128_selected_forbidden_python_constructs — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0128_selected_forbidden_python_constructs():
    candidates = {
        'kod-statystyki': "import statistics\ndef stats(nums):\n return None if not nums else {'min':min(nums),'max':max(nums),'mean':round(statistics.mean(nums),2)}",
        'edge-druga-najwieksza': "def second_max(xs):\n ys=sorted(set(xs))\n return ys[-2] if len(ys)>1 else None",
    }
    for key, bad in candidates.items():
        task = get_task(key)
        assert _evaluate(task, bad)[0] == 0, key
        assert _evaluate(task, task.solution)[0] == 1, key
    assert _evaluate(get_task('edge-druga-najwieksza'), 'def second_max(xs):\n # Nie sortuj danych\n a=b=None\n for n in xs:\n  if a is None or n>a: b,a=a,n\n  elif n!=a and (b is None or n>b): b=n\n return b')[0] == 1

