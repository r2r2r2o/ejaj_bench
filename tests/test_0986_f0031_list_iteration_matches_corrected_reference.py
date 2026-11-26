"""test_0986_f0031_list_iteration_matches_corrected_reference — wyodrębnione z tests/test_main_reference_runtime_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_f0031_list_iteration_matches_corrected_reference():
    xs=[-1,-2,3]
    for x in xs:
        if x<0: xs.remove(x)
    assert xs==[-2,3]
    assert 'niezdefiniowany wynik' not in get_task('debug-h-mutacja-listy').solution.lower()

