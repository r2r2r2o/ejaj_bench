"""test_1092_0083_adapter_and_powershell_references — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0083_adapter_and_powershell_references():
    adapter = get_task('wzorce-h-adapter-ukrywa-semantyke')
    assert 'za wcześnie' in adapter.solution and 'za daleko' not in adapter.solution
    ps = get_task('ps-podstawy')
    assert 'Get-ChildItem -File' in ps.solution and _evaluate(ps, ps.solution)[0] == 1
    bad = ps.solution.replace('Get-ChildItem -File', 'Get-ChildItem')
    assert _evaluate(ps, bad)[0] < 1
    error = get_task('ps-blad-terminating')
    assert 'Sam try/catch nie' in error.solution
    assert _evaluate(error, error.solution)[0] == 1
    quote = get_task('ps-v-cudzyslowy-rozszerzanie')
    assert '${name}:' in quote.solution and '$($object.Property)' in quote.solution
    assert _evaluate(quote, quote.solution)[0] == 1

