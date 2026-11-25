"""Regresja F0421: rzutowanie wymagane składniowo, nie tylko stdout.

Prompt wymaga castu, a wzorzec używał literałów 7.0/2.0. Po fixie wzorzec
ma jawny (double), a nowy mechanizm require_in_code (istotny kod C: bez
komentarzy/napisów/białych znaków) odrzuca sam poprawny stdout.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'c-pulapka-dzielenie'

def _ocen(src):
    return _evaluate(get_task(KEY), '```c\n' + src + '\n```')

def test_reference_full_credit():
    t = get_task(KEY)
    assert '(double)' in (t.solution or '')
    assert _ocen(t.solution or '')[0] == 1.0

def test_float_cast_accepted():
    t = get_task(KEY)
    assert _ocen((t.solution or '').replace('(double)7 / 2', '(float)7 / 2'))[0] == 1.0

def test_literals_without_cast_rejected():
    t = get_task(KEY)
    assert _ocen((t.solution or '').replace('(double)7 / 2', '7.0 / 2.0'))[0] == 0.0

def test_cast_in_comment_does_not_count():
    t = get_task(KEY)
    fake = (t.solution or '').replace('(double)7 / 2', '7.0 / 2.0') + '\n/* (double) */'
    assert _ocen(fake)[0] == 0.0
