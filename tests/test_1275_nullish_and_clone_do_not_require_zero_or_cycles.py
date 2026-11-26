"""test_1275_nullish_and_clone_do_not_require_zero_or_cycles — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_nullish_and_clone_do_not_require_zero_or_cycles():
    answer="?? wybiera prawą stronę tylko dla null lub undefined; || dla każdej wartości falsy. false ?? 3 daje false, false || 3 daje 3."
    assert _evaluate(get_task('js-nullish'),answer)[0]==1
    assert _evaluate(get_task('js-json-clone'),'JSON gubi undefined, funkcje i zmienia Date. Lepsze structuredClone.')[0]==1

