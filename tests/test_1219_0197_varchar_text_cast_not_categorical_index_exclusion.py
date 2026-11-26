"""test_1219_0197_varchar_text_cast_not_categorical_index_exclusion — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0197_varchar_text_cast_not_categorical_index_exclusion():
    task = get_task('postgres-h-indeks-nieuzywany')
    answer = ('Planner wybiera Seq Scan, gdy koszt jest niższy: mała tabela lub niska selektywność '
              'oznaczają dużo pasujących wierszy. Nieaktualne statystyki wymagają ANALYZE. '
              'Funkcja na kolumnie, np. lower, może wymagać indeksu wyrażeniowego, a niezgodne '
              'typy lub operator mogą blokować dostęp indeksowy. Nie każde rzutowanie szkodzi: '
              'varchar i text są binarnie zgodne, więc samo kol::text nie wyklucza indeksu B-tree '
              'na varchar. LIKE z początkowym procentem i collation również trzeba sprawdzić.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'samo kol::text nie wyklucza' in task.solution

