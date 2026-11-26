"""test_1119_0125_streaming_csv_requires_spill_or_disk_plan — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0125_streaming_csv_requires_spill_or_disk_plan():
    task = get_task('csv-u-streaming-duzy-plik')
    unbounded = ('Czytać strumieniowo w kawałkach, nie wczytywać całości do pamięci. '
                 'Agregat suma / licznik to średnia. Top 10 liczy heapq ze słownika wszystkich '
                 'kontrahentów; stała pamięć poza słownikiem.')
    assert _evaluate(task, unbounded)[0] < 2 / 3
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

