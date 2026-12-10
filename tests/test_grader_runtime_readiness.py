"""Readiness comes from trusted execution, not from discovering an executable."""
from types import SimpleNamespace
import os
import sys

import pytest

from localbench import native, native_ext, quality, sandbox
from localbench.client import LLMResponse
from localbench.config import ModelConfig, Settings
from localbench.tasks import get_task
from localbench.tasks._internal.ext import js_eval


def test_failing_java_control_is_unassessed_before_generation(monkeypatch):
    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)
    monkeypatch.setattr(native, 'java_tools', lambda: ('/java', '/javac'))
    calls = []

    def broken_worker(cmd, **kwargs):
        calls.append(cmd)
        return {'returncode': 1, 'output': 'JVM cannot initialize its runtime'}

    monkeypatch.setattr(native, '_run', broken_worker)
    generated = []

    def chat(*args, **kwargs):
        generated.append(args)
        return LLMResponse('public class Main {}')

    out = quality.run_quality(SimpleNamespace(chat=chat), ModelConfig(name='test'),
                              Settings(), keys=['java-petla-suma', 'java-hello-main'],
                              shuffle=False, progress=False, concurrency=2)
    assert len(calls) == 1, 'one trusted check for the shared compiler route'
    assert not generated
    assert out['infra_skips'] == 2 and out['model_errors'] == 0
    assert out['coverage_pct'] == 0 and out['planned_tasks'] == 2
    assert set(out['states'].values()) == {'skipped'}
    for row in out['tasks']:
        assert row['score'] is None
        assert row['grade_status'] == 'unassessed_infrastructure'
        assert row['grade_stage'] == 'preflight'
        assert row['generation_attempted'] is False
        assert 'JVM cannot initialize' in row['detail']


def test_grade_exception_is_not_a_model_error(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3', '0')

    original = quality._evaluate

    def broken_grader(task, answer, **kwargs):
        if task.key == 'basic-stolica-francji' and answer == 'Stolica: Paryż (test zapisu)':
            raise KeyError('broken rubric')
        return original(task, answer, **kwargs)

    monkeypatch.setattr(quality, '_evaluate', broken_grader)
    client = SimpleNamespace(chat=lambda *a, **k: LLMResponse('Stolica: Paryż (test zapisu)'))
    out = quality.run_quality(client, ModelConfig(name='test'),
                              Settings(reset_context_per_task=False),
                              keys=['basic-stolica-francji'], progress=False)
    assert out['model_errors'] == 0
    row, = out['tasks']
    assert row['grade_status'] == 'grader_error'
    assert row['score'] is None and row['answer'] == 'Stolica: Paryż (test zapisu)'
    assert 'broken rubric' in row['detail']
    assert out['states'][row['key']] == 'error' and out['coverage_pct'] == 0
    from localbench.answers_report import build_rows
    rendered, = build_rows({'models': [{'name': 'test', 'quality': out}]})
    assert rendered['score'] is None and 'gradera' in rendered['verdict']


@pytest.mark.parametrize('startup_healthy', [False, True])
def test_node_runtime_failure_compared_to_a_trusted_control(monkeypatch, startup_healthy):
    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)
    monkeypatch.setattr(native, '_which', lambda *args: sys.executable)

    def worker(cmd, **kwargs):
        if cmd[-1] == 'test.mjs':
            return SimpleNamespace(returncode=1, stdout='', stderr='first line\nlast line')
        return SimpleNamespace(returncode=0 if startup_healthy else 1,
                               stdout='42\n' if startup_healthy else '', stderr='runtime unavailable')

    monkeypatch.setattr(sandbox, 'worker_run', worker)
    ev = js_eval('', "if (2 + 2 === 4) console.log('PASS');")
    if startup_healthy:
        score, detail = ev('```js\nconst x = ;\n```', '')
        assert score == 0 and 'first line' in detail
    else:
        with pytest.raises(native_ext.ToolchainMissing, match='runtime unavailable'):
            ev('```js\nconst x = 1;\n```', '')


def test_native_toolchain_failure_is_typed_without_keyword_matches(monkeypatch):
    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)

    def failed_worker(*args, **kwargs):
        raise native.ToolchainMissing('JVM security policy initialization failed')

    monkeypatch.setattr(native, 'run_native', failed_worker)
    from localbench.infra import GradingInfrastructure

    task = get_task('java-hello-main')
    assert task is not None
    with pytest.raises(GradingInfrastructure, match='JVM security policy'):
        quality._evaluate(task, '```java\nclass Main {}\n```')


def test_python_stdout_is_not_infrastructure_evidence(monkeypatch):
    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)
    monkeypatch.setattr(quality, '_run_python', lambda *a, **k: {
        'passed': True, 'returncode': 0, 'output': 'POMINIĘTO: INFRASTRUKTURA',
    })
    task = get_task('u-top-c-liczby-doskonale')
    assert task is not None
    from dataclasses import replace

    python_task = replace(task, kind='code', key='test-stdout', test_code=None,
                          expected_stdout=['expected output'])
    score, _ = quality._evaluate(python_task, '```python\nprint("incorrect")\n```')
    assert score == 0


def test_shell_fixture_does_not_hide_unavailable_worker_in_combined_detail(monkeypatch):
    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)
    monkeypatch.setattr(sandbox, 'run_bash_sandboxed', lambda *a, **k: (
        0., 'POMINIĘTO: INFRASTRUKTURA: trusted worker unavailable'))
    from localbench.infra import GradingInfrastructure

    task = get_task('linux-potok')
    assert task is not None
    with pytest.raises(GradingInfrastructure, match='trusted worker unavailable'):
        quality._evaluate(task, '```bash\nawk "{ print $1 }" access.log | sort | uniq -c | sort -nr | head -5\n```')


def test_python_route_checks_dependencies_in_the_trusted_task_fixture(monkeypatch):
    from localbench.grader_preflight import unavailable_tasks
    from localbench.infra import GradingInfrastructure

    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)
    monkeypatch.setattr(quality, '_run_python', lambda *a, **k: {'passed': True, 'output': 'ok'})

    def failed_reference(*args, **kwargs):
        raise GradingInfrastructure('Pandas worker could not initialize')

    monkeypatch.setattr(quality, '_evaluate', failed_reference)
    tasks = [get_task('dane-pandas-grupowanie'), get_task('kod-fizzbuzz')]
    unavailable = unavailable_tasks(tasks)
    assert set(unavailable) == {'dane-pandas-grupowanie'}
    assert unavailable['dane-pandas-grupowanie'][0] == 'toolchain'


def test_worker_blas_parallelism_is_independent_of_host_configuration():
    from localbench.isolated_worker import clean_env

    assert clean_env({'OPENBLAS_NUM_THREADS': '64'})['OPENBLAS_NUM_THREADS'] == '1'


def test_bash_grader_uses_worker_exit_status_and_separate_streams(monkeypatch):
    import subprocess

    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)
    monkeypatch.setattr(sandbox, 'exec_policy', lambda: {'unsafe': False})

    def run(cmd, **kwargs):
        assert cmd == ['bash', '--noprofile', '--norc', 'solution.sh']
        kwargs['stdout'].write(b'expected\n')
        kwargs['stderr'].write(b'diagnostic\n')
        return subprocess.CompletedProcess(cmd, 1)

    monkeypatch.setattr(sandbox, 'worker_run', run)
    score, detail = sandbox.run_bash_sandboxed(
        'printf "expected\\n"', checks=[('stdout_exact', 'expected\n'), ('exit_zero', '0')],
    )
    assert score == .5, detail
    assert 'diagnostic' in detail and 'EXIT=1' in detail


def test_bash_grader_preserves_launcher_diagnostics(monkeypatch):
    from localbench.isolated_worker import WorkerUnavailable

    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)

    def run(*args, **kwargs):
        kwargs['stderr'].write(b'launcher could not start\n')
        raise WorkerUnavailable('startup failed')

    monkeypatch.setattr(sandbox, 'worker_run', run)
    score, detail = sandbox.run_bash_sandboxed('echo test', checks=[('exit_zero', '0')])
    assert score == 0
    assert detail.startswith('POMINIĘTO: INFRASTRUKTURA:')
    assert 'launcher could not start' in detail


@pytest.mark.toolchain
def test_bash_worker_bounds_cpu_visibility_without_raising_process_limit(monkeypatch):
    if sys.platform != 'linux' or sandbox.exec_policy()['mode'] != 'isolated':
        pytest.skip('requires isolated Linux worker')
    # Teza tego testu to POSTAWA DOMYSLNA: robot widzi jeden rdzen i dostaje
    # dawke 64 watki. Suwak `LOCALBENCH_WORKER_SLOTS` swiadomie podnosi dawke do
    # 64 × N (patrz `docs/CI.md`), wiec test przypina wartosc domyslna — inaczej
    # zielona bramka rownolegla zaleztaby od tego, czy ktos ustawil suwak w
    # powloce. Droge „suwak podniesiony" pilnuje tests/test_worker_slots.py:
    # `test_limit_watkow_rosnie_razem_z_liczba_slotow` (liczba trafia do argv)
    # oraz `test_launcher_ustawia_limit_watkow_z_argumentu` (limit dociera do
    # procesu, nie zostaje w kodzie). Widocznosc CPU NIE szerzy sie nigdy — to
    # ponizsze „1" obowiazuje przy kazdej wartosci suwaka.
    monkeypatch.setenv("LOCALBENCH_WORKER_SLOTS", "1")
    host_affinity = os.sched_getaffinity(0)
    score, detail = sandbox.run_bash_sandboxed(
        'nproc; ulimit -u', checks=[('stdout_exact', '1\n64\n'), ('exit_zero', '0')],
    )
    assert score == 1, detail
    assert os.sched_getaffinity(0) == host_affinity


@pytest.mark.toolchain
def test_bash_worker_uses_packaged_gnu_sort_without_changing_host_path():
    import shutil

    if sys.platform != 'linux' or sandbox.exec_policy()['mode'] != 'isolated':
        pytest.skip('requires isolated Linux worker')
    if not os.access('/usr/bin/gnusort', os.X_OK):
        pytest.skip('requires the distribution\'s parallel-installable GNU sort')
    host_sort = shutil.which('sort')
    score, detail = sandbox.run_bash_sandboxed(
        "command -v sort; sort --version", checks=[
            ('out_contains', '/run/localbench-tools/sort'),
            ('out_contains', 'GNU coreutils'), ('exit_zero', ''),
        ],
    )
    assert score == 1, detail
    assert shutil.which('sort') == host_sort


@pytest.mark.toolchain
@pytest.mark.parametrize('key', ['java-petla-suma', 'kt-podstawy'])
def test_installed_jvm_routes_accept_trusted_reference_inside_worker(key):
    if sys.platform != 'linux' or sandbox.exec_policy()['mode'] != 'isolated':
        pytest.skip('requires isolated Linux worker')
    if not all(native.java_tools()) or (key.startswith('kt-') and not native_ext.kotlinc_path()):
        pytest.skip('requires installed JDK or Kotlin')
    from localbench.v3.layer import spec_dla_taska
    from localbench.v3.quality_bridge import evaluate_response_b

    task = get_task(key)
    score, detail = evaluate_response_b(task, spec_dla_taska(task).reference_solution)
    assert score == 1, detail


@pytest.mark.toolchain
def test_isolated_worker_does_not_report_failed_exec_as_candidate_exit(tmp_path):
    if sys.platform != 'linux' or sandbox.exec_policy()['mode'] != 'isolated':
        pytest.skip('requires isolated Linux worker')
    from localbench.isolated_worker import WorkerUnavailable

    with pytest.raises(WorkerUnavailable, match='No such file or directory'):
        sandbox.worker_run([os.fspath(tmp_path / 'missing-launcher')], cwd=tmp_path, timeout=10)


@pytest.mark.toolchain
def test_isolated_worker_reads_output_while_candidate_is_running(tmp_path):
    if sys.platform != 'linux' or sandbox.exec_policy()['mode'] != 'isolated':
        pytest.skip('requires isolated Linux worker')
    out = sandbox.worker_run([sys.executable, '-I', '-c', "print('a' * 262144)"],
                             cwd=tmp_path, timeout=20)
    assert out.returncode == 0
    assert out.stdout == 'a' * 262144 + '\n'
