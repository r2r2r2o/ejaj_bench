"""test_0526_projection_and_norm_accept_latex_but_keep_labels — wyodrębnione z tests/test_bielik_checkpoint_graders.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


def test_projection_and_norm_accept_latex_but_keep_labels():
    key = 'wektory-h-rzut-a-dlugosc'
    answer = (
        'Długość rzutu wektora na oś \\(x\\) wynosi więc \\(3\\).\n'
        r'\[\text{Długość wektora } \vec{v} = \sqrt{3^2 + 4^2} = 5\]' '\n'
        'Odpowiedź:\n'
        r'- Długość rzutu na oś \(x\): \(\boxed{3}\)' '\n'
        r'- Długość samego wektora: \(\boxed{5}\)'
    )
    assert grade(key, answer) == 1.0
    swapped = answer.replace(r'\boxed{3}', r'\boxed{5}').replace(
        r'wektora: \(\boxed{5}\)', r'wektora: \(\boxed{3}\)'
    )
    assert grade(key, swapped) < PASS_THRESHOLD
    assert grade(key, 'Długość rzutu wynosi 3, a długość wektora wynosi 50.') < PASS_THRESHOLD
    assert grade(key, '3, 4, 5') == 0.0

