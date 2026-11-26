"""test_0495_soap_rest_requires_more_than_mentioning_rest — wyodrębnione z tests/test_audit_replay_0272_0286.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_soap_rest_requires_more_than_mentioning_rest():
    t=get_task('soap-podstawy')
    answer='Komunikat SOAP to Envelope w XML, opcjonalny Header i obowiązkowy Body, w którym może być Fault. Typowym transportem jest HTTP/HTTPS. REST.'
    assert _evaluate(t,answer)[0]<2/3
    assert _evaluate(t,t.solution)[0]==1

