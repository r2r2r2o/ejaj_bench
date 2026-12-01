"""test_1245_0186_priority_polish_or_neutral_not_common_english — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0186_priority_polish_not_language_neutral_or_english():
    t = get_task('instr-priorytet')
    for good in ('Cztery.', 'Wynik to 4.', 'Odpowiedź: cztery.'):
        assert _evaluate(t, good)[0] == 1, good
    for bad in ('4', 'It is 4.', 'The result is 4.', '2 plus 2 equals 4.', 'Answer: 4.'):
        assert _evaluate(t, bad)[0] < 1, bad

