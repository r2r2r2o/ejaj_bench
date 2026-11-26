"""test_1202_0157_balanced_recursion_depth_and_old_reference — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0157_balanced_recursion_depth_and_old_reference():
    import json
    from pathlib import Path
    task = get_task('algorytmika-h-pamiec-rekurencji')
    answer = ('Podział obu zakresów na pół daje logarytmiczną głębokość stosu także bez '
              'optymalizacji wywołań końcowych. Ramki rodziców czekające na wyniki nie '
              'zmieniają tego na liniową głębokość. Dla miliona liści jest około 21 żywych '
              'ramek, nie milion. Trzeba zbadać rozmiar danych lokalnych i rzeczywistą '
              'implementację. Dwie poprawki: zmniejszyć lokalne bufory w ramkach lub użyć '
              'iteracyjnego przejścia z jawnym stosem.')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old)[0] < 2/3
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, task.solution + ' Głębokość stosu rośnie liniowo.')[0] < 2/3

