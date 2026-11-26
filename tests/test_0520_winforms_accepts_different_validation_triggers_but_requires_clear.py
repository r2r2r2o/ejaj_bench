"""test_0520_winforms_accepts_different_validation_triggers_but_requires_clear — wyodrębnione z tests/test_benchmark_prompt_clarifications.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

FORM = 'winforms-h-errorprovider'


def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


def test_winforms_accepts_different_validation_triggers_but_requires_clear():
    for trigger in ('TextChanged', 'kliknięciu Zapisz'):
        right = (f'Po {trigger} sprawdzam wartość. ErrorProvider.SetError(txt, "Błąd") '
                 'wyświetla ikonę przy polu; ErrorProvider.SetError(txt, "") usuwa błąd.')
        assert grade(FORM, right) == 1.0
        assert grade(FORM, right.replace('SetError(txt, "")', 'SetError(txt, "OK")')) < 1.0
    assert grade(FORM, 'Wyświetl komunikat obok pola przez HTML i CSS.') < PASS_THRESHOLD

