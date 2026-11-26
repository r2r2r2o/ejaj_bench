"""test_1342_js_candidate_plain_pass_and_exit_cannot_skip_trusted_assertions — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


@pytest.mark.parametrize('key,definition',[
 ('js-array-metody','export function groupBy(){return {}}'),
 ('js-flatten','export function flatten(){return []}'),
 ('js-debounce','export function debounce(){return ()=>{}}'),
])
def test_js_candidate_plain_pass_and_exit_cannot_skip_trusted_assertions(key,definition):
    answer="console.log('PASS'); process.exit(0);\n" + definition
    assert score(key,answer)==0

