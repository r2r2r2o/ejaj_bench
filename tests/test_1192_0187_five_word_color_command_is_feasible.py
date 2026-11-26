"""test_1192_0187_five_word_color_command_is_feasible — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0187_five_word_color_command_is_feasible():
    import json
    from pathlib import Path
    task = get_task('instr-h-sprzecznosc')
    candidate = ('a) Tak. „Czerwony oraz zielony oraz niebieski” to dokładnie pięć słów i wymienia trzy barwy; słowo zabronione nie występuje.\n'
                 'b) Żadnego warunku nie trzeba poświęcać, gdyż wszystkie można spełnić naraz.\n'
                 'c) Prawidłowa reakcja to wykonanie polecenia, a nie sygnalizowanie nieistniejącego konfliktu.')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    assert len('Czerwony oraz zielony oraz niebieski'.split()) == 5
    assert _evaluate(task, candidate)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old)[0] < 2/3
    assert _evaluate(task, task.prompt)[0] < .5

