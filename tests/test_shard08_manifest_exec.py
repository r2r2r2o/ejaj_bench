"""Manifest ma identyfikować workery, a nie odpalać ich na losowych próbkach."""
import pytest
from localbench.tasks import get_task
from localbench.tasks_version import sygnatura_zadania

@pytest.mark.parametrize('key',['bash-logi-bledow','bash-przetwarzanie','bash-bezpieczny-skrypt',
                                'cli-jq','cli-xargs','cli-grep-ripgrep','gh-znajdz-konfiguracje','xml-xpath'])
def test_executable_text_manifest_never_runs_candidate(key):
 t=get_task(key)
 assert getattr(t.evaluator,'requires_exec',False)
 def should_not_run(*_):raise AssertionError('manifest attempted execution')
 result=sygnatura_zadania(t,should_not_run)
 assert 'shard08:declared-execution-no-probe-v1' in result['behaviour']
 assert 'EXC:AssertionError' not in result['behaviour']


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


def test_cmd_marker_is_explicit():
 t=get_task('cmd-zmienne')
 result=sygnatura_zadania(t,lambda *_:(0.,''))
 assert 'shard08:cmd-static-control-order-v1' in result['behaviour']
