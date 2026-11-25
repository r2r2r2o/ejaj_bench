"""Regresja F0428: bariera górna 20 (stan końcowy) i zaokrąglenie do 12%.

„Wygra 20 zł" było dwuznaczne (stan 20 vs zysk netto +20 → 1,57%).
Przy barierach 0/20: P = 0,1185 ≈ 11,9% ≈ 12%, nie 11%.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'prawd-u-ruina-gracza'
POPR = ('Błądzenie z barierami pochłaniającymi 0 i 20 (ruina gracza, absorb). q/p = 0,55/0,45 ≈ 1,22; '
        'P = (1-1,222^10)/(1-1,222^20) ≈ 0,1185, czyli około 12% (11,9%). Potęga rośnie wykładniczo, '
        'więc wynik zależy od kapitału startowego — mały bufor szybko wypada.')

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0

def test_prompt_states_upper_barrier():
    assert 'bariera' in (get_task(KEY).prompt or '').lower()

def test_correct_rounding_full_credit():
    assert _evaluate(get_task(KEY), POPR)[0] == 1.0

def test_ruin_formula_witness():
    r = 0.55 / 0.45
    assert abs((1 - r**10) / (1 - r**20) - 0.1185) < 1e-3
