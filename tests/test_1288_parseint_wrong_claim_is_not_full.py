"""test_1288_parseint_wrong_claim_is_not_full — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_parseint_wrong_claim_is_not_full():
    a="sort porównuje stringi. sort((a,b) => a - b). parseInt('08') daje 0 z powodu radix 10."
    assert _evaluate(get_task('js-pulapka-parseint'),a)[0]<1

