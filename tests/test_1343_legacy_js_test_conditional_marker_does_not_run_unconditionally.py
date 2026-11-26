"""test_1343_legacy_js_test_conditional_marker_does_not_run_unconditionally — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_legacy_js_test_conditional_marker_does_not_run_unconditionally():
    from localbench.tasks._internal.ext import js_eval
    ev=js_eval('', "if (f() === 2) console.log('PASS');")
    assert ev("console.log('PASS'); function f(){return 1;}")[0]==0
    assert ev('function f(){return 2;}')[0]==1

