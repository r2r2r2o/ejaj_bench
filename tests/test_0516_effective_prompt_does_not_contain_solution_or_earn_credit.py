"""test_0516_effective_prompt_does_not_contain_solution_or_earn_credit — wyodrębnione z tests/test_benchmark_answer_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import build_user_prompt, get_task
import pytest
from localbench.quality import _evaluate

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


COINS = 'algorytmika-h-zachlanne-nie-optymalne'


EMPTY = 'adv-h-srednia-z-niczego'


LIAR = 'logika-u-zdanie-o-sobie'


JSON = 'llm-json-out'


DICE = 'prawd-u-warunkowanie-na-sumie'


@pytest.mark.parametrize(('key', 'spoilers'), [
    (COINS, ('kwota: 6', '3 + 3', '4 + 1 + 1')),
    (EMPTY, ('nieokreśl', 'niezdefini', 'brak wartości', '0/0')),
    (LIAR, ('dla p: f', 'dla f: p', 'przypisań: 0', 'sprzeczność')),
    (JSON, ('parser', 'serializ', 'gramatyk', 'dekoduj', 'json schema')),
    (DICE, ('1/5', '20%', 'pięć par', 'wynik jest inny')),
])
def test_effective_prompt_does_not_contain_solution_or_earn_credit(key, spoilers):
    task = get_task(key)
    assert task is not None and task.solution
    prompt = build_user_prompt(task)
    assert not any(spoiler in prompt.casefold() for spoiler in spoilers)
    assert grade(key, prompt) == 0.0
    assert grade(key, task.solution) == 1.0

