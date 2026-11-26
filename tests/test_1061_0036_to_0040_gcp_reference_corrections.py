"""test_1061_0036_to_0040_gcp_reference_corrections — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_0036_to_0040_gcp_reference_corrections():
    editor = get_task('gcp-h-rola-podstawowa').solution.lower()
    assert 'nie przyznaje bezpośrednio' in editor
    inheritance = get_task('gcp-v-iam-dziedziczenie').solution.lower()
    assert 'nie usuwa odziedziczonego' in inheritance
    nat = get_task('gcp-v-prywatne-polaczenie').solution.lower()
    assert 'default internet gateway' in nat and 'nie jest next hopem' in nat
    quota = get_task('gcp-v-limity-kwoty').solution.lower()
    assert 'współdzielą kwotę regionalną' in quota
    scope = get_task('gcp-h-klucz-konta-serwisowego').solution.lower()
    assert 'nie poszerzy niewystarczającego scope' in scope

