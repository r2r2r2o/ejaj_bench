"""Reprodukcje oryginalnych odpowiedzi; score nie dowodzi ogólnej poprawności."""
import ast
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

cases=json.loads((Path(__file__).parent/'f0034_f0133_original_observations.json').read_text())
EXPECTED={
 'F0034':0,'F0035':0,'F0054':0,'F0063':1,
 'F0121':0,'F0122':1,'F0127':0,'F0129':1,'F0133':0,
}
@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_reproduced_case_and_current_reference(case):
    task=get_task(case['key'])
    if case['finding'] in ('F0105','F0108'):
        expected=1 if case['label']=='valid-alternative' else 0
    else:
        expected=EXPECTED[case['finding']]
    assert _evaluate(task,case['answer'])[0]==expected
    assert _evaluate(task,task.solution)[0]==1


def test_discount_mutant_actually_differs_from_reference():
    source=get_task('kod-test-jednostkowy').test_code
    tree=ast.parse(source)
    funcs={n.name:n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name in ('_reference','broken_2')}
    module=ast.Module(body=[funcs['_reference'],funcs['broken_2']],type_ignores=[])
    namespace={}
    exec(compile(ast.fix_missing_locations(module),'<trusted-test-fixture>','exec'),namespace)
    assert namespace['_reference'](100,False)==namespace['broken_2'](100,False)
    assert namespace['_reference'](100,True)!=namespace['broken_2'](100,True)
    for impl in (namespace['_reference'],namespace['broken_2']):
        with pytest.raises(ValueError):impl(0,True)


def test_discount_submission_is_not_executed_by_the_parent(monkeypatch):
    import builtins

    task = get_task('kod-test-jednostkowy')
    assert task is not None and task.solution
    marker = 'discount_candidate_only_marker'
    submission = marker + ' = True\n' + task.solution
    parent_execs = []
    original = builtins.exec

    def observe(source, *args, **kwargs):
        if isinstance(source, str) and marker in source:
            parent_execs.append(True)
        # Bez podanej przestrzeni nazw zachowujemy domyślny kontekst wywołania.
        if not args and not kwargs:
            import sys
            frame = sys._getframe(1)
            return original(source, frame.f_globals, frame.f_locals)
        return original(source, *args, **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(builtins, 'exec', observe)
        score, detail = _evaluate(task, submission)
    assert score == 1.0, detail
    assert not parent_execs


def test_discount_submission_must_detect_a_mutation():
    task = get_task('kod-test-jednostkowy')
    assert task is not None
    answer = '\n'.join(f'def test_{i}(): assert discount(100, False) is not None' for i in range(4))
    score, detail = _evaluate(task, answer)
    assert score == 0.0
    assert 'nie wykrywają zepsutej implementacji' in detail


@pytest.mark.parametrize('key', ['dane-pandas-grupowanie', 'dane-pandas-sprzedaz', 'dane-pandas-czyszczenie'])
def test_pandas_reference_through_isolated_rpc(key):
    task = get_task(key)
    assert task is not None and task.solution
    score, detail = _evaluate(task, task.solution)
    assert score == 1.0, detail
