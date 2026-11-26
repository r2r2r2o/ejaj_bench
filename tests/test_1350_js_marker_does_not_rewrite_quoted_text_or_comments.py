"""test_1350_js_marker_does_not_rewrite_quoted_text_or_comments — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_js_marker_does_not_rewrite_quoted_text_or_comments():
    from localbench.tasks._internal.ext import js_eval
    harness='''const text = "console.log('PASS')"; // console.log('PASS')
if (text !== "console.log('PASS')") throw Error('altered string');
if (f() === 2) console.log('PASS');'''
    assert js_eval('',harness)('function f(){return 2;}')[0]==1

