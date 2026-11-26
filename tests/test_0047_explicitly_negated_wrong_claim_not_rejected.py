"""test_0047_explicitly_negated_wrong_claim_not_rejected — wyodrębnione z tests/test_audit_ds_guard.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.review_semantic_guard import guard
import pytest

@pytest.mark.parametrize('case,wrong',[
 ('index','indeks złożony działa tylko wtedy, gdy warunek korzysta z jego prefiksu'),
 ('ranking','bufora odświeżanego okresowo'),
 ('load','po dodaniu 100 000 — 10'),
])
def test_explicitly_negated_wrong_claim_not_rejected(case,wrong):
    evaluator=guard(lambda *_:(1.0,'bazowy'),case)
    assert evaluator('Nie jest prawdą, że '+wrong)[0]==1
    assert evaluator(wrong)[0]==.5

