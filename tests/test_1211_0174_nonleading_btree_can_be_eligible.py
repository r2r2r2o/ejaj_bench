"""test_1211_0174_nonleading_btree_can_be_eligible — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0174_nonleading_btree_can_be_eligible():
    import json
    from pathlib import Path
    task = get_task('postgres-u-kolejnosc-kolumn-w-indeksie')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    correct = ('B-tree jest uporządkowane od pierwszej kolumny, ale lewy prefiks wpływa na '
               'wydajność, nie na samą możliwość użycia: indeks (status,data_utworzenia) może '
               'filtrować po dacie, choć może wymagać pełnego skanu indeksu. W PG18 przy '
               'niewielu statusach możliwy jest skip scan. Drugi indeks zwiększa koszt zapisu '
               'i rozmiar; zwykle jeden indeks na samej dacie będzie mniejszy. Kolejność i '
               'wybór należy oprzeć na selektywności oraz EXPLAIN.')
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old)[0] < 2/3
    assert _evaluate(task, task.prompt)[0] < .5

