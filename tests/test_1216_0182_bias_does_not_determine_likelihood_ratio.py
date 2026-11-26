"""test_1216_0182_bias_does_not_determine_likelihood_ratio — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0182_bias_does_not_determine_likelihood_ratio():
    import json
    from pathlib import Path
    task = get_task('wniosk-h-swiadomy-blad')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    answer = ('Nie da się tego rozstrzygnąć z samych danych. Jednostronny błąd nie oznacza '
              'zerowej informacji. Przykład: wśród 500 niewinnych wszyscy są wskazywani jako '
              'niewinni, a wśród 500 winnych tylko 50 jest błędnie wskazywanych jako niewinni; '
              'błędy to 5% ogółu i zawsze sprzyjają oskarżonemu. Zeznanie na korzyść daje '
              'stosunek wiarygodności 10 na korzyść niewinności i prawdopodobieństwo 500/550. '
              'Deklarowane 90% pewności nie dostarcza brakujących prawdopodobieństw warunkowych '
              'ani częstości winy.')
    assert 50 / 1000 == .05 and (500 / 500) / (50 / 500) == 10
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3

