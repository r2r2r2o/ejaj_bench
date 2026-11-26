"""test_0382_multiline_actually_matches_each_numeric_line — wyodrębnione z tests/test_audit_regex_anchors.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import re

def test_multiline_actually_matches_each_numeric_line():
    assert re.findall(r'^\d+$','123\n456',re.M)==['123','456']
    assert re.findall(r'^\d+$','123\n456')==[]

