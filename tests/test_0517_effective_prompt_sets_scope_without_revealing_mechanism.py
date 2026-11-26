"""test_0517_effective_prompt_sets_scope_without_revealing_mechanism — wyodrębnione z tests/test_benchmark_prompt_clarifications.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import build_user_prompt, get_task
import pytest
from localbench.quality import _evaluate

PATCH = 'json-u-diff-patch'


PERMS = 'tool-u-umask-wspoldzielenie'


FORM = 'winforms-h-errorprovider'


LOGIC = 'fil-v-kwant-istnienie'


COMPOSE = 'tool-v-kompozycja-uslug'


def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


@pytest.mark.parametrize(('key', 'required', 'spoilers'), [
    (PATCH, ('json', 'cofn', 'tablic'), ('6902', '7396', '7386', 'merge patch', 'json patch', '`test`')),
    (PERMS, ('linux', 'grup', 'odczyt', 'zapis'), ('setgid', 'umask', 'acl', '2770')),
    (FORM, ('winforms', 'wbudowan', 'usun'), ('errorprovider', 'seterror', 'validating')),
    (LOGIC, ('pegaz istnieje', 'pegaz nie istnieje', 'niepust', 'a:', 'b:'), ('∃', '∀', '¬', 'a: fałsz', 'b: prawda')),
    (COMPOSE, ('docker compose', 'nazw', 'port'), ('getent', 'nslookup', '0.0.0.0', 'localhost', 'wspólna sieć')),
])
def test_effective_prompt_sets_scope_without_revealing_mechanism(key, required, spoilers):
    task = get_task(key)
    assert task is not None and task.solution
    prompt = build_user_prompt(task)
    assert all(token in prompt.casefold() for token in required)
    assert not any(token in prompt.casefold() for token in spoilers)
    assert grade(key, prompt) == 0.0
    assert grade(key, task.solution) == 1.0

