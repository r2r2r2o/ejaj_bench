"""Regresja F0436: kontrprzykład cov=0 nie wymaga nośnika {-1,0,1}.

Symetryczna trójka {-a,0,a} z Y=X² daje cov=0 przy pełnej zależności dla każdego
a≠0 (E[X]=E[X³]=0 z symetrii). Grupa nośnika to regex z backreferencją, nie literał.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci'
PASS = 2 / 3


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_prompt_partial():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] < PASS


def test_scaled_support_full_credit():
    valid = ('Kowariancja zero oznacza jedynie brak związku liniowego, nie brak zależności. '
             'Kontrprzykład: X przyjmuje wartości -2, 0, 2 z prawdopodobieństwem 1/3 każde, '
             'a Y = X^2. Wtedy E[X]=0, E[XY]=E[X^3]=0, więc cov=0, a znając X znasz Y dokładnie '
             '— zależność nieliniowa (kwadrat) jest zgodna z zerową kowariancją. Niezależność '
             'pociąga za sobą zerową kowariancję, ale nie odwrotnie.')
    assert _evaluate(get_task(KEY), valid)[0] == 1.0


def test_asymmetric_triple_loses_support_group():
    wrong = ('Kowariancja to brak liniowego. Weź X o wartościach -1, 0, 2 i Y=X²: cov wychodzi '
             'zero, zależność nieliniowa kwadratowa, niezależność nie wynika.')
    assert _evaluate(get_task(KEY), wrong)[0] < 1.0


def test_symmetry_witness():
    # E[X]=E[X^3]=0 dla symetrycznej trójki przy równych p-stwach (dowolne a).
    for a in (1, 2, 0.5):
        xs = [-a, 0.0, a]
        assert sum(xs) / 3 == 0.0
        assert abs(sum(x ** 3 for x in xs) / 3) < 1e-12
