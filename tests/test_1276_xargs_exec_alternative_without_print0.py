"""test_1276_xargs_exec_alternative_without_print0 — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_xargs_exec_alternative_without_print0():
    a="Nazwy ze spacjami i nowej linii psują rozdzielanie. `find . -type f -name '*.txt' -exec rm -- {} +`; `find . -maxdepth 1 -type f -name '*.log' -printf x | wc -c`."
    assert _evaluate(get_task('linux-xargs'),a)[0]==1

