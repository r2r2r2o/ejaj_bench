"""test_1068_0052_jug_transitions_and_invalid_sequences — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0052_jug_transitions_and_invalid_sequences():
    task = get_task('logika-planowanie')
    correct = ('napełnij(5)\nprzelej(5→3)\nwylej(3)\nprzelej(5→3)\n'
               'napełnij(5)\nprzelej(5→3)\n3 przelewy, 6 operacji; w wiadrze 5 l pozostają 4 l.')
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, correct.replace('wylej(3)', 'wylej(5)'))[0] == 0
    assert _evaluate(task, correct.replace('przelej(5→3)\nnapełnij(5)',
        'przelej(5→3) — w wiadrze 5 l zostają 2 l\nnapełnij(5)'))[0] == 0

