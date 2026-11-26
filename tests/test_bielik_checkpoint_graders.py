"""Regresje statycznych graderów z audytu checkpointu 20261125-225611."""

import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task


def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


@pytest.mark.parametrize(('key', 'fraction', 'wrong'), [
    ('prob-sum-2-kostki', r'\frac{5}{36}', r'\frac{5}{30}'),
    ('stat-rozklad-dwumianowy', r'\frac{1}{4}', r'\frac{1}{40}'),
])
def test_final_latex_fraction_is_graded_as_a_fraction(key, fraction, wrong):
    calculation = rf'W obliczeniach wyszło {fraction}.'
    for make_answer in (
        lambda value: rf'{calculation} Odpowiedź: \({value}\).',
        lambda value: f'{calculation}\n**Ostateczna odpowiedź**\n' + rf'\[\boxed{{{value}}}\]',
    ):
        assert grade(key, make_answer(fraction)) == 1.0
        assert grade(key, make_answer(wrong)) == 0.0
    assert grade(key, rf'Odpowiedź: nie {fraction}, lecz {wrong}.') == 0.0


def test_projection_and_norm_accept_latex_but_keep_labels():
    key = 'wektory-h-rzut-a-dlugosc'
    answer = (
        'Długość rzutu wektora na oś \\(x\\) wynosi więc \\(3\\).\n'
        r'\[\text{Długość wektora } \vec{v} = \sqrt{3^2 + 4^2} = 5\]' '\n'
        'Odpowiedź:\n'
        r'- Długość rzutu na oś \(x\): \(\boxed{3}\)' '\n'
        r'- Długość samego wektora: \(\boxed{5}\)'
    )
    assert grade(key, answer) == 1.0
    swapped = answer.replace(r'\boxed{3}', r'\boxed{5}').replace(
        r'wektora: \(\boxed{5}\)', r'wektora: \(\boxed{3}\)'
    )
    assert grade(key, swapped) < PASS_THRESHOLD
    assert grade(key, 'Długość rzutu wynosi 3, a długość wektora wynosi 50.') < PASS_THRESHOLD
    assert grade(key, '3, 4, 5') == 0.0


def test_stairs_only_requires_the_requested_count():
    key = 'edge-schody'
    assert grade(key, 'Kondygnacje: 4') == 1.0
    assert grade(key, 'Kondygnacje: 3') == 0.0
    assert grade(key, 'Kondygnacje: 4,5') == 0.0
    assert grade(key, 'Kondygnacje: 4\nKondygnacje: 3') == 0.0


def test_salary_binds_values_and_credits_plain_language_explanation():
    key = 'stat-h-srednia-a-mediana-dochnen'
    explanation = ('Mediana lepiej opisuje typowe wynagrodzenie, ponieważ większość '
                   'osób (9 z 10) zarabia mniej niż średnia.')
    right = ('Średnia wynagrodzenia wynosi **7600 zł**.\n'
             'Mediana wynagrodzeń wynosi **4000 zł**.\n' + explanation)
    assert grade(key, right) == 1.0
    wrong = right.replace('4000 zł', '5000 zł').replace('Mediana lepiej', 'Po posortowaniu wartość środkowa lepiej')
    assert 0 < grade(key, wrong) < PASS_THRESHOLD
    unbound = 'Pensje to 7600 i 4000. ' + explanation
    assert grade(key, unbound) < PASS_THRESHOLD


def test_powerbi_requires_model_filter_direction_not_referential_integrity():
    key = 'powerbi-v-relacja-nieaktywna'
    right = ('Decyduje ustawienie Cross filter direction relacji w modelu. W relacji '
             'jeden do wielu Single przekazuje filtr z tabeli po stronie jeden na stronę wiele, '
             'a Both działa w obu kierunkach.')
    wrong = ('Domyślnie relacje są jednokierunkowe. Kierunek filtrowania ustawia się '
             'w bazie przez FOREIGN KEY ... ON UPDATE CASCADE. Filtry propagują się '
             'poprzez aktualizację kluczy obcych.')
    assert grade(key, right) == 1.0
    assert grade(key, right + ' Kierunku filtrowania nie ustawia ON UPDATE CASCADE.') == 1.0
    assert grade(key, wrong) < PASS_THRESHOLD
    assert grade(key, right + ' W rzeczywistości kierunek ustawia ON UPDATE CASCADE.') < PASS_THRESHOLD
    assert grade(key, 'Relacja jest jednokierunkowa i filtruje od strony wiele do strony jeden.') < PASS_THRESHOLD


def test_datacontext_accepts_equivalent_description_and_window_xaml():
    key = 'wpf-datacontext'
    explanation = ('DataContext przechowuje dane dla elementów UI, umożliwiając powiązanie '
                   'danych z widokami. Dane są dziedziczone przez elementy potomne.')
    xaml = '\n<Window.DataContext><local:MainViewModel /></Window.DataContext>'
    assert grade(key, explanation + xaml) == 1.0
    assert grade(key, explanation.replace('są dziedziczone', 'nie są dziedziczone') + xaml) < PASS_THRESHOLD
    assert grade(key, explanation + '\n<Button.DataContext><local:MainViewModel /></Button.DataContext>') < 1.0


def test_httpx_question_and_grade_are_bound_to_the_historical_tag():
    key = 'gh-znajdz-zmienna-srodowiskowa'
    task = get_task(key)
    assert task is not None and '0.23.3' in task.prompt
    command = "gh api 'repos/encode/httpx/contents/httpx/_utils.py?ref=0.23.3'"
    answer = (
        f'```bash\n{command}\n```\n'
        'W `httpx/_utils.py` funkcja `get_logger` czyta `os.environ.get("HTTPX_LOG_LEVEL", "").upper()`. '
        'Przed importem ustaw `HTTPX_LOG_LEVEL=DEBUG`.'
    )
    assert grade(key, answer) == 1.0
    assert grade(key, answer.replace('_utils.py', '_config.py')) < PASS_THRESHOLD
    assert grade(key, answer.replace('?ref=0.23.3', '?ref=main')) < PASS_THRESHOLD
    assert grade(key, answer.replace('os.environ.get("HTTPX_LOG_LEVEL", "")', 'os.getenv("OTHER_VAR")')) < PASS_THRESHOLD


def test_variance_requires_the_condition_for_13_separately_from_the_extrema():
    key = 'prob-v-wariancja-sumy-i-korelacja'
    formula = 'Var(X+Y) = 4 + 9 + 2·Cov(X,Y) = 13+12ρ. '
    tail = ('Przy korelacji −1 otrzymujemy 1, a przy +1 otrzymujemy 25, więc zakres to [1, 25]. '
            'Dywersyfikacja obniża ryzyko względem pełnej dodatniej korelacji dla ρ < 1.')
    assert grade(key, formula + 'Wynik 13 zachodzi tylko przy zerowej kowariancji. ' + tail) == 1.0
    assert grade(key, formula + 'Nie zawsze wynosi 13: przy kowariancji 0 wynosi 13. ' + tail) == 1.0
    wrong = formula + 'Student ma rację: wariancja sumy zawsze wynosi 13. ' + tail
    assert 0 < grade(key, wrong) < PASS_THRESHOLD
    wrong_range = formula + 'Przy kowariancji 0 wynik wynosi 13. Zakres to od 0 do 13. ' + tail
    assert grade(key, wrong_range) < 1.0


def test_dotnet_reference_uses_value_semantics_and_allocation_is_conditional():
    key = 'cs-dotnet-pojecia'
    task = get_task(key)
    assert task is not None and task.solution
    assert len(task.solution.splitlines()) == 3
    assert 'typ wartościowy' in task.solution and 'typ referencyjny' in task.solution
    assert 'zawsze alokuje' not in task.solution and 'trzymany na stosie' not in task.solution
    assert grade(key, task.solution) == 1.0
    wrong = task.solution + ' Task zawsze alokuje, a struct zawsze jest na stosie.'
    assert grade(key, wrong) < PASS_THRESHOLD
