"""test_1415_xargs_alternative_exec_semicolon_and_print0_work — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_xargs_alternative_exec_semicolon_and_print0_work():
    answer = r"Nazwy ze spacjami są dzielone. `find . -name '*.txt' -exec rm -- {} \;`; `find . -maxdepth 1 -name '*.log' -printf x | wc -c`."
    score,detail=_evaluate(get_task('linux-xargs'),answer)
    assert score==1,detail
    answer = "Nazwy ze spacjami są dzielone. `find . -name '*.txt' -print0 | xargs -0 rm --`; `find . -maxdepth 1 -name '*.log' -printf x | wc -c`."
    score,detail=_evaluate(get_task('linux-xargs'),answer)
    assert score==1,detail

