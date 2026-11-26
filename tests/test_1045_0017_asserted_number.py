"""test_1045_0017_asserted_number — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.util import has_asserted_number
import pytest

@pytest.mark.parametrize('text,expected', [
    ('Wynik: nie 43, lecz 44.', False),
    ('43 to błędny wynik. Poprawna odpowiedź: 44.', False),
    ('Nie 44, lecz 43.', True),
    ('Nie 44. Wynik: 43.', True),
    ('43', True),
])
def test_0017_asserted_number(text, expected):
    assert has_asserted_number(text, 43) is expected

