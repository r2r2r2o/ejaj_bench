"""test_0984_f0014_report_function_and_active_prompt — wyodrębnione z tests/test_main_reference_runtime_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_f0014_report_function_and_active_prompt():
    def bez_parzystych(xs):
        for x in xs:
            if x % 2 == 0: xs.remove(x)
        return xs
    assert bez_parzystych([2,4,6])==[4]
    assert bez_parzystych([2,4,5])==[4,5]
    t=get_task('prog-h-usuwanie-z-listy-w-petli')
    assert '`[2, 4, 6]` wynik to `[4]`' in t.prompt

