"""test_1298_s3_two_causes_do_not_require_authorization_claim — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_s3_two_causes_do_not_require_authorization_claim():
    answer='S3 ma strong consistency. Powodem może być inny prefiks lub inny bucket. Sprawdź HeadObject.'
    assert _evaluate(get_task('aws-v-s3-spójność'),answer)[0]==1

