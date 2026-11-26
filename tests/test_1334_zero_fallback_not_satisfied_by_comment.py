"""test_1334_zero_fallback_not_satisfied_by_comment — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


@pytest.mark.parametrize('answer', [
    '0 to falsy, || zwraca 10.\n```js\nfunction getCount(cfg){\n// cfg.count ?? 0\nreturn cfg.count || 10;\n}\n```',
    '0 to falsy, || zwraca 10.\n```js\nfunction getCount(cfg){ /* return cfg.count ?? 0; */ return cfg.count || 10; }\n```',
])
def test_zero_fallback_not_satisfied_by_comment(answer):
    assert score('edge-falsy-zero',answer) < PASS_THRESHOLD

