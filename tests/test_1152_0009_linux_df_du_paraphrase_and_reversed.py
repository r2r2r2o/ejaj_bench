"""test_1152_0009_linux_df_du_paraphrase_and_reversed — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0009_linux_df_du_paraphrase_and_reversed():
    task = get_task('linux-df-du')
    good = 'df -h raportuje wolne i zajęte miejsce na zamontowanych woluminach; du -sh podsumowuje zużycie przestrzeni pod wskazaną ścieżką.'
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'df pokazuje rozmiar katalogów; du pokazuje wolne miejsce systemu plików.')[0] == 0
    assert _evaluate(task, task.prompt)[0] < .5

