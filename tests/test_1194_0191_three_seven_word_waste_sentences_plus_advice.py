"""test_1194_0191_three_seven_word_waste_sentences_plus_advice — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import re
import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0191_three_seven_word_waste_sentences_plus_advice():
    import json
    import re
    from pathlib import Path
    task = get_task('instr-v-stala-dlugosc')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    target, advice = task.solution.split('\n\n', 1)
    assert [len(re.findall(r'[^\W\d_]+', line)) for line in target.splitlines()] == [7, 7, 7]
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old)[0] < 2/3
    assert _evaluate(task, '\n'.join(target.splitlines()[:2]) + '\n\n' + advice)[0] < 2/3
    assert _evaluate(task, target.replace('Papier i tekturę', 'Papier') + '\n\n' + advice)[0] < 2/3
    assert _evaluate(task, task.prompt)[0] < .5

