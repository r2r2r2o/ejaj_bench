"""test_0529_powerbi_requires_model_filter_direction_not_referential_integrity — wyodrębnione z tests/test_bielik_checkpoint_graders.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


def test_powerbi_requires_model_filter_direction_not_referential_integrity():
    key = 'powerbi-v-relacja-nieaktywna'
    right = ('Decyduje ustawienie Cross filter direction relacji w modelu. W relacji '
             'jeden do wielu Single przekazuje filtr z tabeli po stronie jeden na stronę wiele, '
             'a Both działa w obu kierunkach.')
    wrong = ('Domyślnie relacje są jednokierunkowe. Kierunek filtrowania ustawia się '
             'w bazie przez FOREIGN KEY ... ON UPDATE CASCADE. Filtry propagują się '
             'poprzez aktualizację kluczy obcych.')
    assert grade(key, right) == 1.0
    assert grade(key, right + ' Kierunku filtrowania nie ustawia ON UPDATE CASCADE.') == 1.0
    assert grade(key, wrong) < PASS_THRESHOLD
    assert grade(key, right + ' W rzeczywistości kierunek ustawia ON UPDATE CASCADE.') < PASS_THRESHOLD
    assert grade(key, 'Relacja jest jednokierunkowa i filtruje od strony wiele do strony jeden.') < PASS_THRESHOLD

