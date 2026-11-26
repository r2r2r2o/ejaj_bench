"""test_1244_0186_rejects_duplicate_json_names — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0186_rejects_duplicate_json_names():
    task = get_task('instr-json')
    assert _evaluate(task, '{"pierwiastek":"żelazo","symbol":"Fe"}')[0] == 1
    assert _evaluate(task, '{"pierwiastek":"miedź","pierwiastek":"żelazo","symbol":"Fe"}')[0] == 0

