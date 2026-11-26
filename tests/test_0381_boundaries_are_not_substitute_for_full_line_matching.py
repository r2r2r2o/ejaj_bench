"""test_0381_boundaries_are_not_substitute_for_full_line_matching — wyodrębnione z tests/test_audit_regex_anchors.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import re

def test_boundaries_are_not_substitute_for_full_line_matching():
    assert re.search(r'\b\d+\b','123 abc')
    assert not re.search(r'^\d+$','123 abc',re.M)
    t=get_task('regex-h-kotwica-wielolinijkowa')
    assert 'zamiast kotwic granice' not in t.solution
    assert 'albo użyj \\b' not in t.expect

