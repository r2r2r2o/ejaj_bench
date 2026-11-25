"""Regresja F0401: workspaces to nazwane stany w JEDNYM backendzie.

Stara referencja żądała 'osobnego BACKENDU (workspaces albo osobne katalogi)'
— sprzecznie, bo workspaces dzielą jedną konfigurację backendu (i poświadczenia).
Nowa: osobny STAN zawsze; osobny backend/katalog = izolacja uprawnień (g7).
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'terraform-u-srodowiska-jeden-kod'
OLD_REFERENCE = (
    "Wspólny MODUŁ z parametrami (zmienne/`tfvars`) i osobne wywołanie na każde środowisko — "
    "dzięki temu kod jest jeden, a różnice są danymi. Każde środowisko musi mieć OSOBNY STAN i osobny "
    "BACKEND (workspaces albo osobne katalogi), bo wspólny stan miesza środowiska. Różnice między "
    "środowiskami wyrażaj ZMIENNYMI, a nie kopiowaniem modułu; unikaj rozgałęzień `if` w środku modułu. "
    "Ryzyka: DRYF między środowiskami (dev bywa „ręcznie poprawiany”), więc `plan` w CI na każdym "
    "środowisku i okresowa kontrola NIEZMIENNOŚCI."
)

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_reference_distinguishes_state_from_isolation():
    t = get_task(KEY)
    assert 'RAMACH JEDNEJ' in (t.solution or '')
    assert 'IZOLACJ' in (t.solution or '')

def test_old_reference_loses_discriminator():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.86
