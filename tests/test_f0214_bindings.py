import json
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

answers=json.loads((Path(__file__).parent/'f0214_original_answers.json').read_text())
@pytest.mark.parametrize('key',['tool-umask','tool-git-bisect'])
def test_original_counterexample_reference_prompt(key):
 t=get_task(key)
 assert _evaluate(t,answers[key])[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_umask_octal_variant():
 assert _evaluate(get_task('tool-umask'),'plik: 0644, katalog: 0755')[0]==1

def test_git_explicit_head_and_comment():
 text='git bisect start\ngit bisect bad HEAD\ngit bisect good v1.0\ngit bisect reset\n# Nie używaj git bisect good HEAD'
 assert _evaluate(get_task('tool-git-bisect'),text)[0]==1
