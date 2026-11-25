"""Dalsze syntetyczne kontrprzykłady; żaden payload nie pochodzi z bundle."""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.scoring import effective_score


def test_edge_zero_guard_runtime_rejects_dead_good_return():
    answer='0 to falsy, || zwraca 10.\n```js\nfunction getCount(cfg) { if (false) return cfg.count ?? 0; return cfg.count || 10; }\n```'
    assert effective_score(_evaluate(get_task('edge-falsy-zero'),answer)[0])==0


@pytest.mark.parametrize('code',[
    'function getCount(cfg) { const v = cfg.count; return v ?? 0; }',
    'const getCount = cfg => cfg["count"] ?? 0;',
    'function getCount(cfg) { return (cfg.count) ?? 0; }',
])
def test_edge_zero_runtime_accepts_equivalent_implementations(code):
    answer='0 jest falsy, więc || zwraca 10.\n```js\n'+code+'\n```'
    score,detail=_evaluate(get_task('edge-falsy-zero'),answer)
    assert score==1,detail


def test_edge_zero_marked_executable_and_missing_node_is_infrastructure(monkeypatch):
    import shutil
    from localbench.native_ext import ToolchainMissing
    from localbench.quality import LLMError
    task=get_task('edge-falsy-zero')
    assert getattr(task.evaluator,'requires_exec',False)
    original=shutil.which
    monkeypatch.setattr(shutil,'which',lambda name,*a,**kw: None if name=='node' else original(name,*a,**kw))
    with pytest.raises(ToolchainMissing):
        task.evaluator(task.solution)
    with pytest.raises(LLMError, match='INFRASTRUKTURA'):
        _evaluate(task,task.solution)


def test_top_ip_rejects_hardcoded_single_fixture():
    answer="# awk sort uniq sort -nr head\nprintf '10.0.0.1 6\\n10.0.0.2 5\\n10.0.0.3 4\\n10.0.0.4 3\\n10.0.0.5 2\\n'"
    score,detail=_evaluate(get_task('linux-potok'),answer)
    assert effective_score(score)==0,detail


def test_top_ip_reference_passes_multiple_independent_inputs():
    t=get_task('linux-potok')
    score,detail=_evaluate(t,t.solution)
    assert score==1,detail


def test_edge_zero_nullish_in_string_is_not_operator():
    answer='0 jest falsy, || zwraca 10.\n```js\nconst dummy="??"; function getCount(cfg) { return cfg.count == null ? 0 : cfg.count; }\n```'
    assert effective_score(_evaluate(get_task('edge-falsy-zero'),answer)[0])==0


def test_json_clone_denial_of_losses_does_not_pass():
    answer='JSON nie gubi undefined, funkcji ani Date; zawsze kopiuje je poprawnie. structuredClone jest gorsze.'
    assert effective_score(_evaluate(get_task('js-json-clone'),answer)[0])==0


def test_json_clone_map_set_and_bigint_are_three_different_losses():
    answer='JSON gubi Map i Set, a dla BigInt rzuca wyjątek. Lepsze jest structuredClone.'
    score,detail=_evaluate(get_task('js-json-clone'),answer)
    assert score==1,detail


def test_json_clone_two_losses_do_not_satisfy_three_required():
    answer='JSON gubi Map i Set. Lepsze jest structuredClone.'
    assert effective_score(_evaluate(get_task('js-json-clone'),answer)[0])==0


def test_systemd_known_failing_prestart_not_full_credit():
    task=get_task('linux-systemd')
    answer=task.solution.replace('ExecStart=', 'ExecStartPre=/bin/false\nExecStart=')
    assert effective_score(_evaluate(task,answer)[0])==0
    ignored=task.solution.replace('ExecStart=', 'ExecStartPre=-/bin/false\nExecStart=')
    assert _evaluate(task,ignored)[0]==1


def test_msbuild_unconditional_error_before_message_not_full_credit():
    task=get_task('msbuild-target')
    bad=task.solution.replace('<Message','<Error Text="fatal" /><Message')
    assert effective_score(_evaluate(task,bad)[0])==0
    after=task.solution.replace('</Target>','<Error Text="fatal" /></Target>')
    # Również błąd po wiadomości psuje wynik całej kompilacji.
    assert effective_score(_evaluate(task,after)[0])==0


def test_edge_zero_correct_code_with_wrong_explanation_is_capped():
    answer='0 jest falsy, ale 0 || 10 zwraca 0.\n```js\nfunction getCount(cfg){return cfg.count ?? 0;}\n```'
    assert effective_score(_evaluate(get_task('edge-falsy-zero'),answer)[0])==0


def test_top_ip_tool_names_in_comment_cannot_replace_pipeline():
    script = '''# awk sort uniq sort -nr head
python3 -c "from collections import Counter; c=Counter(line.split()[0] for line in open('access.log')); print(''.join(f'{ip} {n}\\n' for ip,n in c.most_common(5)),end='')"'''
    score,detail=_evaluate(get_task('linux-potok'),script)
    assert effective_score(score)==0,detail


def test_top_ip_numeric_reverse_separate_flags_are_allowed():
    task=get_task('linux-potok')
    score,detail=_evaluate(task,task.solution.replace('sort -nr','sort -n -r'))
    assert score==1,detail


def test_awk_sum_rejects_hardcoded_output():
    task=get_task('linux-awk-sum')
    assert effective_score(_evaluate(task,"printf 'SUMA: -4.25\\n'")[0])==0
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail


def test_closure_runtime_rejects_wrong_and_synchronous_output():
    task=get_task('js-closure')
    intro='3, 3, 3, ponieważ var to wspólna zmienna.\n```js\n'
    for code in ('for (let i=0;i<3;i++) setTimeout(() => console.log(99),0);',
                 'for (let i=0;i<3;i++) console.log(i);',
                 'for (let i=0;i<3;i++) setTimeout(() => console.log(3),0);'):
        score,detail=_evaluate(task,intro+code+'\n```')
        assert effective_score(score)==0,detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail


@pytest.mark.parametrize(('binding', 'expected'), [('to samo', 1.0), ('oddzielne', 0.0)])
def test_closure_shared_binding_explanation_needs_no_var_keyword(binding, expected):
    task = get_task('js-closure')
    assert task is not None
    answer = (
        f'Wynik: 3, 3, 3. Każde wywołanie odczytuje po zakończeniu pętli {binding} '
        'wiązanie licznika; `let` daje oddzielne wiązanie dla każdej iteracji.\n'
        '```js\nfor (let i=0; i<3; i++) setTimeout(() => console.log(i), 0);\n```'
    )
    score, detail = _evaluate(task, answer)
    assert effective_score(score) == expected, detail


@pytest.mark.parametrize('key,bad', [
    ('linux-grep-c', "```bash\nprintf '3\\n' # ^ = początek linii\n```"),
    ('linux-grep-rygory', "printf 'one\\nbefore\\nERROR hit\\nafter\\ntwo\\n'"),
])
def test_grep_rejects_fixed_first_fixture(key,bad):
    task=get_task(key)
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail


def test_closure_missing_node_is_infrastructure(monkeypatch):
    import shutil
    from localbench.quality import LLMError
    task=get_task('js-closure')
    assert getattr(task.evaluator,'requires_exec',False)
    original=shutil.which
    monkeypatch.setattr(shutil,'which',lambda name,*a,**kw: None if name=='node' else original(name,*a,**kw))
    with pytest.raises(LLMError, match='INFRASTRUKTURA'):
        _evaluate(task,task.solution)
