"""B137: ograniczenie tożsamości planu względem autodetekcji transportu."""
from copy import deepcopy
from pathlib import Path

from localbench import runspec
from localbench.config import ModelConfig, Settings
from localbench.tasks import get_task
from tools.audits.runspec_pair_audit import audit_runspec_pair


def _warn_mentions_endpoint_and_detection(text):
    text=text.lower()
    assert 'endpoint' in text
    assert 'detek' in text


def test_audit_warns_about_endpoint_not_in_plan(monkeypatch):
    fake={'task_count':1786,'interface_version':'task-spec-v3','content_hash':'a'*64,
          'rubric_hash':'b'*64,'set_hash':'c'*64,'set_label':'fake','grader_version':'fake',
          'tasks':{'mat-godzina':{'content':'d'*64,'rubric':'e'*64}}}
    monkeypatch.setattr(runspec,'_registry_snapshot',lambda:fake)
    spec=runspec.build_runspec(model=ModelConfig(name='fikcyjny'),settings=Settings(),
         tasks=[get_task('mat-godzina')],cs_compile=False,max_tokens_cap=1000,concurrency=1,shuffle=False).as_dict()
    result=audit_runspec_pair(spec,deepcopy(spec))
    assert result['status']=='brak_wykrytych_roznic'
    _warn_mentions_endpoint_and_detection(result['zastrzezenie'])


def test_readme_and_runspec_docstring_warn():
    readme=(Path(__file__).parents[1]/'README.md').read_text(encoding='utf8')
    start=readme.index('Opcjonalna diagnostyka **dwóch jawnych plików RunSpec**')
    end=readme.index('Checkpoint i RunSpec',start)
    _warn_mentions_endpoint_and_detection(readme[start:end])
    _warn_mentions_endpoint_and_detection(runspec.__doc__)
