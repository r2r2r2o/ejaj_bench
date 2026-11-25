"""Regresja F0439: pełne wartości przy etykietach, nie prefiksy podciągów.

Dawne 'mediana:7'/'q1:2.5'/'iqr:4' zaliczały 70, 2,55 i 40.
Token liczbowy jest parsowany w całości i porównywany dokładnie.
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

@pytest.mark.parametrize('answer,exp', [
    ('średnia: 9, mediana: 7, dominanta: 7', 1.0),
    ('średnia: 9.0, mediana: 7, dominanta: 7', 1.0),
    ('średnia: 9, mediana: 70, dominanta: 70', 1/3),
    ('średnia: 9, mediana: 7, dominanta: 70', 2/3),
    ('średnia: 19, mediana: 7, dominanta: 7', 2/3),
])
def test_desc_full_values(answer, exp):
    assert _evaluate(get_task('stat-mediana'), answer)[0] == pytest.approx(exp)


@pytest.mark.parametrize('answer,exp', [
    ('Q1: 2,5, Q3: 6,5, IQR: 4', 1.0),
    ('Q1=2,5, Q3=6,5, IQR=4', 1.0),
    ('Q1: 2,5, Q3: 6,5, IQR: 4.', 1.0),
    ('Q1: 2,55, Q3: 6,55, IQR: 40', 0.0),
    ('Q1: 2,5, Q3: 6,55, IQR: 4', 2/3),
])
def test_iqr_full_values(answer, exp):
    assert _evaluate(get_task('stat-percentyl'), answer)[0] == pytest.approx(exp)
