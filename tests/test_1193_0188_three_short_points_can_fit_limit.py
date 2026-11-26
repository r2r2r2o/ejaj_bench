"""test_1193_0188_three_short_points_can_fit_limit — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0188_three_short_points_can_fit_limit():
    import json
    from pathlib import Path
    task = get_task('instr-h-format-narzucony')
    candidate = ('Warunki można spełnić. Trzy punkty: „Kot śpi.”, „Pies biega.”, „Ptak śpiewa.”. '
                 'Łącznie sześć słów mieści się w limicie dwudziestu. Nie trzeba poświęcać żadnego wymagania.')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    assert len('Kot śpi Pies biega Ptak śpiewa'.split()) == 6
    assert _evaluate(task, candidate)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old)[0] < 2/3
    assert _evaluate(task, task.prompt)[0] < .5

