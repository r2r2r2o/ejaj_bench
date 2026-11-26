"""test_1526_other_executable_text_manifest_never_runs_candidate — wyodrębnione z tests/test_shard08_manifest_exec.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import pytest
from localbench.tasks_version import sygnatura_zadania

@pytest.mark.parametrize('key', [
    'edge-falsy-zero', 'git-cherry-pick', 'git-commit-amend', 'git-real-ignore',
    'git-real-merge-branch', 'git-real-przygotowanie-pr', 'git-real-tag', 'git-rebase-interactive',
    'js-array-metody', 'js-closure', 'js-debounce', 'js-flatten', 'linux-awk-sum',
    'linux-awk-suma', 'linux-bash-real-parse', 'linux-bash-real-rename', 'linux-bash-real-sum',
    'linux-grep-c', 'linux-grep-rygory', 'linux-potok', 'linux-sed-zamiana', 'linux-sort-top3',
])
def test_other_executable_text_manifest_never_runs_candidate(key):
    task = get_task(key)
    assert task is not None and getattr(task.evaluator, 'requires_exec', False)
    calls = []

    def scorer(*args):
        calls.append(args)
        return 1.0, ''

    result = sygnatura_zadania(task, scorer)
    assert not calls
    assert 'declared-execution-no-probe-v1' in result['behaviour']

