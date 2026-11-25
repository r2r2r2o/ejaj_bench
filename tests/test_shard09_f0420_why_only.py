"""Regresja F0420: odpowiedź „dlaczego" bez naprawy dostaje pełne punkty.

Prompt pyta „dlaczego" — stary grader wymagał języka naprawy (none/kopia)
i kompletne wyjaśnienie dostawało 0.5. Po fixie punktuje mechanizm:
obiekt obliczany raz przy definicji + mutacja przeżywająca wywołania.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-v-domyslny-argument-mutowalny'
WHY_ONLY = ('Argumenty domyślne są obliczane RAZ, przy DEFINICJI funkcji — lista z nagłówka '
            'jest JEDNYM WSPÓLNYM obiektem. Dopisanie trwa między wywołaniami, więc drugie '
            'wywołanie widzi dwa elementy.')
FIX_ONLY = 'Użyj None jako wartości domyślnej i twórz nową listę w środku funkcji. Kopiuj argument.'

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0

def test_why_only_full_credit():
    assert _evaluate(get_task(KEY), WHY_ONLY)[0] == 1.0

def test_fix_only_no_credit():
    assert _evaluate(get_task(KEY), FIX_ONLY)[0] == 0.0
