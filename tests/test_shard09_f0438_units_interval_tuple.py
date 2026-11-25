"""Regresja F0438: jednostki (σ=2,00), sens pokrycia przedziału, tupla pozycji.

- `stat-odchylenie`: gołe „2,00" bez σ dostawało kredyt; granica cyfr wymaga „σ = 2,00".
- `stat-hard-6-przedzial`: brak grupy sensu pokrycia (procedura vs parametr).
- `logo-v-pozycja-koncowa`: zwarta tupla (50, 100) + kierunek dostawała 0,6.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

PASS = 2 / 3


def test_sigma_reference_full_credit():
    t = get_task('stat-odchylenie')
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_sigma_bare_number_zero():
    assert _evaluate(get_task('stat-odchylenie'), 'Odchylenie wynosi 2,00.')[0] == 0.0


def test_sigma_wrong_value_zero():
    assert _evaluate(get_task('stat-odchylenie'), 'Odchylenie σ = 2,50.')[0] == 0.0


def test_sigma_prompt_zero():
    t = get_task('stat-odchylenie')
    assert _evaluate(t, t.prompt or '')[0] == 0.0


def test_interval_reference_and_paraphrase():
    t = get_task('stat-hard-6-przedzial')
    assert _evaluate(t, t.solution or '')[0] == 1.0
    para = ('Odpowiedź B. Przedział ufności to własność procedury: parametr jest '
            'ustaloną liczbą, a losowy jest przedział — przy wielokrotnym powtarzaniu '
            '95% tak zbudowanych przedziałów pokryje parametr. To przedział dla '
            'średniej, nie rozstęp obserwacji ani przedział dla pojedynczych wyników.')
    assert _evaluate(t, para)[0] == 1.0


def test_position_tuple_full_credit():
    t = get_task('logo-v-pozycja-koncowa')
    assert _evaluate(t, t.solution or '')[0] == 1.0
    assert _evaluate(t, 'Pozycja końcowa to (50, 100), żółw patrzy na wschód.')[0] == 1.0
