"""test_0432_two_vat_rounding_conventions — wyodrębnione z tests/test_audit_replay_0111_0138.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from decimal import Decimal, ROUND_HALF_UP

def test_two_vat_rounding_conventions():
    q=Decimal('.01');rate=Decimal('.23');one=Decimal('.035')
    assert (one*rate).quantize(q,rounding=ROUND_HALF_UP)*100==Decimal('1.00')
    assert (one*100*rate).quantize(q,rounding=ROUND_HALF_UP)==Decimal('.81')

