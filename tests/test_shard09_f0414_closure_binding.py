"""Regresja F0414: poprawna lambda i wiązanie (nie kopia) w domknięciach.

Wzorzec zawierał niekompilującą się lambdę (`lambda i=[], i=i: i` —
duplicate argument) i twierdził, że domyślny argument kopiuje wartość.
Po fixie: osobne poprawne przykłady, domyślny argument WIĄŻE referencję
do obiektu obliczonego przy definicji, a `defaultdict` nie punktuje jako
naprawa domknięcia.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-u-domkniecie-petla-pozniej'
COPY_TALK = ('Późne wiązanie: domknięcie pamięta zmienną i ze wspólnego zakresu, więc daje 4. '
             'lambda i=i działa, bo każda dostaje własną kopię wartości. '
             'Domyślna lista jest mutowalna i współdzielona między wywołaniami. '
             'Alternatywa: fabryka funkcji albo partial.')
DEFAULTDICT_REPAIR = ('Późne wiązanie: domknięcie pamięta zmienną i ze wspólnego zakresu. '
                      'Domyślny argument obliczany od razu przy tworzeniu zamraża wartość. '
                      'Domyślna lista jest mutowalna i współdzielona między wywołaniami. '
                      'Jako naprawę proponuję defaultdict.')

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0

def test_reference_examples_compile():
    sol = get_task(KEY).solution or ''
    assert 'lambda i=[], i=i' not in sol
    compile('f = lambda i=i: i', '<t>', 'exec')
    compile('def f(x=[]):\n    pass', '<t>', 'exec')
    assert 'kopię wartości' not in sol

def test_copy_talk_loses_binding_group():
    assert _evaluate(get_task(KEY), COPY_TALK)[0] == 0.8

def test_defaultdict_not_a_closure_repair():
    assert _evaluate(get_task(KEY), DEFAULTDICT_REPAIR)[0] == 0.8
