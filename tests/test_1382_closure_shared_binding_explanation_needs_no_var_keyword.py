"""test_1382_closure_shared_binding_explanation_needs_no_var_keyword — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize(('binding', 'correct'), [('to samo', True), ('oddzielne', False)])
def test_closure_shared_binding_explanation_needs_no_var_keyword(binding, correct):
    task = get_task('js-closure')
    assert task is not None
    answer = (
        f'Wynik: 3, 3, 3. Każde wywołanie odczytuje po zakończeniu pętli {binding} '
        'wiązanie licznika; `let` daje oddzielne wiązanie dla każdej iteracji.\n'
        '```js\nfor (let i=0; i<3; i++) setTimeout(() => console.log(i), 0);\n```'
    )
    score, detail = _evaluate(task, answer)
    assert (score == 1.0 if correct else score < PASS_THRESHOLD), detail

