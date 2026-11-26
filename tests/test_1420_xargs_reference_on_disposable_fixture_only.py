"""test_1420_xargs_reference_on_disposable_fixture_only — wyodrębnione z tests/test_shard08_bash_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_xargs_reference_on_disposable_fixture_only():
 from localbench.sandbox import run_bash_sandboxed
 task=get_task('cli-xargs')
 files={f'build/name {i}.tmp':'x'*i for i in range(1,13)}
 files['build/keep.txt']='other';files['build/folder.tmp/keep.txt']='nested'
 checks=[('exit_zero',''),('stdout_exact',''.join(f'build/name {i}.tmp\n' for i in range(12,2,-1))),
         ('file_exists','build/name 1.tmp'),('file_exists','build/name 2.tmp'),
         ('file_exists','build/keep.txt'),('file_exists','build/folder.tmp/keep.txt')]
 checks += [('file_absent',f'build/name {i}.tmp') for i in range(3,13)]
 score,detail=run_bash_sandboxed(task.solution,files,checks)
 assert score==1,detail

