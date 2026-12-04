"""Relacje i sprzeczne twierdzenia w dwóch statycznych zadaniach pilotażu."""

import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.reference import reference_solution


def _score(key: str, text: str) -> float:
    task = get_task(key)
    assert task is not None
    return _evaluate(task, text)[0]


@pytest.mark.parametrize('key', ['stat-korelacja', 'json-h-pointer'])
def test_active_reference_and_echo(key):
    task = get_task(key)
    assert task is not None
    reference = reference_solution(task)
    assert reference is not None
    assert _score(key, reference) == 1
    assert _score(key, build_user_prompt(task)) == 0


_LIMIT = 'Samo r nie wykazuje, że lody powodują utonięcia.'
_FACTOR = 'Wysoka temperatura może zwiększać zarówno sprzedaż lodów, jak i liczbę osób kąpiących się.'


@pytest.mark.parametrize('interpretation', [
    'Bardzo wyraźna dodatnia korelacja liniowa.',
    'Zależność liniowa jest mocna i ma kierunek dodatni.',
    'Sprzedaż i utonięcia wyraźnie rosną razem: to silny związek liniowy.',
])
def test_correlation_accepts_distinct_positive_descriptions(interpretation):
    assert _score('stat-korelacja', f'{interpretation} {_LIMIT} {_FACTOR}') == 1


def test_correlation_accepts_an_independent_causal_limit_and_confounder():
    answer = ('1. Związek liniowy jest silny i dodatni. 2. Z tych danych nie da się ustalić '
              'kierunku przyczynowego. 3. Pora roku wpływa na obie zmienne: latem częściej kupuje się '
              'lody i więcej osób wchodzi do wody.')
    assert _score('stat-korelacja', answer) == 1


def test_correlation_accepts_plausible_mechanism_other_than_air_temperature():
    answer = ('Silny dodatni związek. Korelacja nie wykazuje przyczyny. W weekendy kupuje się więcej '
              'lodów i więcej osób korzysta z kąpieli, co zwiększa ekspozycję na ryzyko utonięcia.')
    assert _score('stat-korelacja', answer) == 1


def test_correlation_distinguishes_two_effects_of_the_same_cause():
    answer = ('r oznacza silną dodatnią zależność, a upał jest przyczyną obu wzrostów. '
              'Wysoka temperatura zwiększa sprzedaż lodów i zwiększa ryzyko utonięć. '
              'Sam współczynnik nie dowodzi przyczynowości.')
    assert _score('stat-korelacja', answer) == 1


@pytest.mark.parametrize('bad', [
    'Słaba dodatnia korelacja liniowa.',
    'Silna ujemna korelacja liniowa.',
    'To nie jest silna dodatnia korelacja liniowa.',
    'Wniosek: korelacja jednak dowodzi przyczynowości.',
    'Wzrost sprzedaży lodów może prowadzić do wzrostu liczby utonięć w określonych warunkach pogodowych.',
    'Sprzedaż lodów jest przyczyną utonięć.',
    'Temperatura nie wpływa na sprzedaż lodów.',
])
def test_correlation_does_not_pass_explicit_contradiction_after_correct_points(bad):
    answer = f'Silna dodatnia korelacja. {_LIMIT} {_FACTOR} {bad}'
    assert _score('stat-korelacja', answer) < PASS_THRESHOLD


def test_correlation_omission_is_not_a_wrong_causal_conclusion():
    stem = f'Silna dodatnia korelacja. {_FACTOR}'
    missing = _score('stat-korelacja', stem)
    wrong = _score('stat-korelacja', stem + ' Sama korelacja wykazuje związek przyczynowy.')
    assert 0 < wrong < missing < PASS_THRESHOLD


def test_correlation_mere_label_is_not_an_asserted_confounding_mechanism():
    answer = f'Silna dodatnia korelacja. {_LIMIT} Wspomniano też temperaturę, ale nie jest zmienną zakłócającą.'
    assert _score('stat-korelacja', answer) < PASS_THRESHOLD


_PATHS = '`/a~1b` zwraca 1, a `/m~0n` zwraca 2.'
_RULE = 'Przy kodowaniu segmentu wstawiamy `~0` za tyldę, potem `~1` za ukośnik.'
_OTHER = 'To JSON Pointer, nie JSONPath.'


@pytest.mark.parametrize('text', [
    f'{_PATHS} {_RULE} {_OTHER}',
    f'{_PATHS} Na token przypada jedno podstawienie oryginalnego znaku: `~` koduje się jako `~0`, '
    'a `/` jako `~1`. Wskaźnik nie jest zapytaniem w JSONPath.',
    '1 ← `/a~1b`; 2 ← `/m~0n`. Dekodowanie: `~1` → `/`, następnie `~0` → `~`. '
    'To inna notacja niż XPath.',
    '`#/m~0n` = 2; `#/a~1b` = 1. Ukośnik oznaczamy jako `~1`, natomiast tyldę jako `~0`. '
    'Nie mylić z notacją kropkową.',
    '`/a~1b` ma wartość 1; `/m~0n` zwróci 2. Zapis: `/` ↦ `~1`, `~` ↦ `~0`. '
    'JSON Pointer i JSONPath nie są tą samą notacją.',
])
def test_pointer_accepts_different_value_bindings_and_escape_directions(text):
    assert _score('json-h-pointer', text) == 1


@pytest.mark.parametrize('text', [
    f'`/a~0b` zwraca 1, `/m~1n` zwraca 2. {_RULE} {_OTHER}',
    f'`/a/b` zwraca 1, `/m~0n` zwraca 2. {_RULE} {_OTHER}',
    f'`/a~1b` zwraca 1.5, `/m~0n` zwraca 2. {_RULE} {_OTHER}',
    f'{_PATHS} {_RULE} JSON Pointer i JSONPath są dokładnie tą samą notacją.',
    f'{_PATHS} {_RULE} {_OTHER} Ostatecznie `/a~1b` zwraca 2, a `/m~0n` zwraca 1.',
    f'{_PATHS} Kodujemy `/` jako `~0`, a `~` jako `~1`. {_OTHER}',
    f'{_PATHS} {_RULE} {_OTHER} Przy kodowaniu jednak najpierw `~1`, potem `~0`.',
    f'{_PATHS} Dekodowanie: najpierw `~0` → `~`, następnie `~1` → `/`. {_OTHER}',
    f'{_PATHS} {_RULE} {_OTHER} Innymi słowy to po prostu JSONPath.',
    f'{_PATHS} Kodowanie: `~1` → `/`, `~0` → `~`. {_OTHER}',
    f'{_PATHS} {_RULE} {_OTHER} Mimo to `/a~1b` zwraca nie 1, lecz 2.',
    f'`/A~1b` zwraca 1, a `/m~0n` zwraca 2. {_RULE} {_OTHER}',
])
def test_pointer_wrong_mappings_results_or_notation_do_not_pass(text):
    assert _score('json-h-pointer', text) < PASS_THRESHOLD


def test_pointer_distinguishes_a_rejected_wrong_path_from_an_assertion():
    good = f'{_PATHS} {_RULE} {_OTHER}'
    assert _score('json-h-pointer', good + ' `/a/b` nie zwraca 1.') == 1
    assert _score('json-h-pointer', good + ' Jednak `/a/b` zwraca 1.') < PASS_THRESHOLD
