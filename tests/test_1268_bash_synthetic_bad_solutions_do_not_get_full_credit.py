"""test_1268_bash_synthetic_bad_solutions_do_not_get_full_credit — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,script', [
    ('linux-bash-real-sum', "awk -F, 'NR>1{s+=$3;if($3>m){m=$3;id=$1}} END{printf \"SUMA: %.2f\\nMAX: %s\\n\",s,id}' data.csv"),
    ('linux-bash-real-rename', 'for f in raport-*.txt; do d=${f#raport-}; cp "$f" "${d%.txt}-raport.txt"; done'),
    ('linux-bash-real-parse', "awk '{print $3}' app.log | sort | uniq -c | sort -n | awk '{print $2, $1}'"),
])
def test_bash_synthetic_bad_solutions_do_not_get_full_credit(key, script):
    score, detail = _evaluate(get_task(key), script)
    assert score < 1, detail

