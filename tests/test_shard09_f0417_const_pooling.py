"""Regresja F0417: 257 w jednej linii vs osobne wejścia.

Jedna jednostka kompilacji może użyć literału 257 raz (constant pooling),
osobne wejścia dają osobne obiekty. Prompt pokazuje osobne linie jawnie,
a grader wymaga rozróżnienia pooling/jednostka — sam „constant folding"
już nie wystarcza.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-h-is-a-rowne'
FOLDING_ONLY = ('is porównuje tożsamość, ten sam obiekt (id). Małe liczby od -5 do 256 są internowane. '
                'Dla 257: a = 257; b = 257 to dwa osobne obiekty, stąd False. W pliku .py kompilator '
                'robi constant folding stałych w bytecode. Do wartości używaj ==, to równość.')

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0

def test_same_unit_reuses_but_separate_units_dont():
    ns: dict = {}
    exec('a = 257; b = 257', ns)
    assert ns['a'] is ns['b']
    exec('a = 257', ns)
    exec('b = 257', ns)
    assert ns['a'] is not ns['b']

def test_prompt_shows_separate_inputs():
    assert 'OSOBNYCH' in (get_task(KEY).prompt or '')

def test_folding_only_loses_pooling_group():
    assert _evaluate(get_task(KEY), FOLDING_ONLY)[0] == 0.83
