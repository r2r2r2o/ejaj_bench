"""Jedna próbka mechanizmu w pojedynczym manifeście, bez pełnej bramki."""
from localbench import tasks_version
from localbench.tasks import get_task
from localbench.quality import _evaluate
import localbench.tasks as tasks


def test_shared_probe_computed_once_per_manifest(monkeypatch):
    subset=[get_task('kod-fizzbuzz'),get_task('ds-bst-kod'),get_task('ds-topk-kod'),get_task('u-top-sql-mediana')]
    calls=[]
    monkeypatch.setattr(tasks,'get_tasks',lambda:subset)
    monkeypatch.setattr(tasks_version,'_zachowanie_gradera',lambda: calls.append('probe') or ('grader:test=0.0',))
    first=tasks_version.compute_manifest()
    assert calls==['probe']
    assert first['task_count']==4
    tasks_version.compute_manifest()
    assert calls==['probe','probe']


def test_task_specific_grading_in_fingerprint():
    score=lambda *_:(0,'')
    common=('grader:test=0.0',)
    top=tasks_version.sygnatura_zadania(get_task('ds-topk-kod'),score,grader_behaviour=common)
    med=tasks_version.sygnatura_zadania(get_task('u-top-sql-mediana'),score,grader_behaviour=common)
    assert 'python:heapq-static-call-graph-v69-native-and-empty' in top['behaviour']
    assert 'sqlite:median-extra-even-duplicates-v1' in med['behaviour']


def test_f0179_guard_has_specific_fingerprint():
    task=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')
    sig=tasks_version.sygnatura_zadania(task,lambda *_:(0,''),grader_behaviour=('grader:test=0.0',))
    assert 'relation:explicit-arbitrary-composition-claim-v2' in sig['behaviour']


def test_numeric_rejection_change_is_measured_in_manifest():
    from localbench.quality import _evaluate
    task=get_task('basic-dodawanie')
    samples=tasks_version._probki_dla(task)
    assert 'numeric_rejected_answer' in samples
    assert _evaluate(task,samples['numeric_rejected_answer'])[0]==0
    assert _evaluate(task,samples['numeric_double_negation'])[0]==1


def test_f0017_rejected_form_is_in_fingerprint_probe_set():
    from localbench.quality import _evaluate
    task=get_task('rozum-procenty')
    samples=tasks_version._probki_dla(task)
    # The first number of the solution is its asserted result, 6.
    assert _evaluate(task,samples['numeric_rejected_label'])[0]==0
    assert _evaluate(task,samples['numeric_rejected_bare_verb'])[0]==0


def test_context_cut_guard_has_specific_fingerprint():
    task=get_task('llm-kontekst-okno')
    sig=tasks_version.sygnatura_zadania(task,lambda *_:(0,''),grader_behaviour=('grader:test=0.0',))
    assert 'context:comparative-small-reduction-v6' in sig['behaviour']


def test_cs_linq_static_predicate_guard_has_specific_fingerprint():
    task=get_task('cs-linq')
    sig=tasks_version.sygnatura_zadania(task,lambda *_:(0,''),grader_behaviour=('grader:test=0.0',))
    assert 'cs-linq:static-unused-query-v6:optional-dotnet-v2' in sig['behaviour']


def test_rls_identifier_qualifier_and_comment_probes_match_runtime_evaluator():
    task=get_task('pg-rls-statycznie')
    probes=tasks_version._probki_dla(task)
    for name,expected in [
        ('shard04_rls_cudzyslow_wielkosc',0),
        ('shard04_rls_permissive_public',1),
        ('shard04_rls_restrictive',0),
        ('shard04_rls_komentarz_wyjasnienie',1),
    ]:
        assert _evaluate(task,probes[name])[0]==expected


def test_cs_linq_unused_odd_count_probe_matches_runtime_static_evaluator():
    task=get_task('cs-linq')
    assert _evaluate(task,tasks_version._probki_dla(task)['unused_odd_count'])[0]==1
