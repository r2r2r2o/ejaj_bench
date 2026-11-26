"""test_1525_executable_text_manifest_never_runs_candidate — wyodrębnione z tests/test_shard08_manifest_exec.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import pytest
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

