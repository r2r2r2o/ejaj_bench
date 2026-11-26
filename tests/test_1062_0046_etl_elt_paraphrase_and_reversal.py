"""test_1062_0046_etl_elt_paraphrase_and_reversal — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0046_etl_elt_paraphrase_and_reversal():
    task = get_task('hurtownia-etl-vs-elt')
    correct = ('ETL: najpierw ekstrakcja, potem transformacja, na końcu ładowanie do docelowej bazy. '
               'ELT: najpierw ekstrakcja i załadowanie danych surowych, potem obróbka SQL '
               'w docelowym silniku. Chmura udostępnia elastyczne skalowanie obliczeń.')
    wrong = ('ETL: ładowanie surowych danych, potem transformacja. '
             'ELT: transformacja przed załadowaniem. Chmura zapewnia skalowanie.')
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, wrong)[0] < 1
    assert _evaluate(task, task.solution)[0] == 1

