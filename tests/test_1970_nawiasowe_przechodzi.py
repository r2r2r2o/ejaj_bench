"""test_1970_nawiasowe_przechodzi — wyodrębnione z tests/test_shard10_f0477_jsonpath_rfc.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-jsonpath")


def test_nawiasowe_przechodzi():
    assert _evaluate(TASK, "JSONPath: $['orders'][?(@['status']=='paid')]['items'][*]['sku']")[0] == 1.0

