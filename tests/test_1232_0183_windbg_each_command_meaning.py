"""test_1232_0183_windbg_each_command_meaning — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0183_windbg_each_command_meaning():
    task = get_task('windbg-komendy')
    good = ('!analyze -v: szczegółowy raport o bieżącej awarii lub bugchecku. '
            'k: wypisuje kolejne ramki wywołań bieżącego wątku. '
            'lm: pokazuje nazwy DLL/EXE oraz zakresy ich adresów w procesie.')
    wrong = ('!analyze -v — lista załadowanych modułów z adresami. '
             'k — stos wywołań. lm — automatyczna analiza zrzutu.')
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, wrong)[0] == 0
    assert _evaluate(task, '!analyze -v — analiza zrzutu. lm — lista modułów.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

