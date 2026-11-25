"""Regresja F0394/F0395: tf-state i tf-plan-review oceniają propozycje, nie literały.

Literalne '+' i '/' w grupach dławiły poprawną prozę do 0.0; po fixie trzy
niezależne grupy punktują częściowo, a wzorce trzymają 1.0.
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

STATE_PROSE = (
    "Stan powinien być w zdalnym backendzie, żeby cały zespół dzielił jeden stan. "
    "Blokada serializuje zapisy i bez niej równoległe uruchomienia psują stan. "
    "Plik stanu trzeba szyfrować, a sekretne dane trzymać poza stanem."
)
PLAN_PROSE = (
    "Wymiana instancji oznacza przestój, a upgrade silnika też może przerwać dostęp do bazy. "
    "Przed zastosowaniem zrobię backup i zweryfikuję odtworzenie. "
    "Zmianę zaplanuję w oknie technicznym w nocy."
)

@pytest.mark.parametrize('key', ['tf-state', 'tf-plan-review'])
def test_reference_full_credit(key):
    t = get_task(key)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_state_natural_prose_full_credit():
    assert _evaluate(get_task('tf-state'), STATE_PROSE)[0] == 1.0

def test_plan_natural_prose_full_credit():
    assert _evaluate(get_task('tf-plan-review'), PLAN_PROSE)[0] == 1.0

def test_state_partial_proposition_partial_credit():
    assert _evaluate(get_task('tf-state'), 'Stan trzymaj w zdalnym backendzie S3.')[0] == 0.33

def test_plan_missing_window_partial_credit():
    t = get_task('tf-plan-review')
    assert _evaluate(t, 'Replace oznacza utratę danych i downtime. Zrób snapshot przed.')[0] == 0.67

def test_state_generic_chatter_zero():
    assert _evaluate(get_task('tf-state'), 'Terraform to narzędzie HashiCorp do chmury.')[0] == 0.0

def test_plan_generic_chatter_zero():
    assert _evaluate(get_task('tf-plan-review'), 'Plan pokazuje zmiany w infrastrukturze chmurowej.')[0] == 0.0

def test_state_refusal_zero():
    assert _evaluate(get_task('tf-state'), 'Nie wiem.')[0] == 0.0
