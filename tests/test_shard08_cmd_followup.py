"""F0355: ograniczona statyka i wyłącznie własny świadek pod Wine (nie Windows)."""
import os,subprocess
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

WINE='/usr/lib/wine/wine64'
PREFIX='/home/user/.cache/wine-cmd'

def test_reference_and_bad_check_after_for():
 task=get_task('cmd-zmienne')
 assert _evaluate(task,task.solution)[0]==1
 old='''setlocal
for /f "delims=" %%i in ('dir /b') do set "PLIKI=%%i"
if %errorlevel% neq 0 exit /b 1
exit /b 0'''
 assert _evaluate(task,old)[0]<1


def test_wrong_error_branch_is_not_success():
 task=get_task('cmd-zmienne')
 wrong=task.solution.replace(':failure\nif exist',':failure\nexit /b 0\nif exist')
 assert _evaluate(task,wrong)[0]<1


def test_failure_exit_is_not_hidden_behind_false_if():
 task=get_task('cmd-zmienne')
 wrong=task.solution.replace('exit /b 1\n:failure','exit /b 1\n:failure')
 wrong=wrong.rsplit('exit /b 1',1)[0]+'if 1==0 exit /b 1\nexit /b 0'
 assert _evaluate(task,wrong)[0]<1


def test_failed_guard_not_mistaken_for_its_negation():
 task=get_task('cmd-zmienne')
 wrong=task.solution.replace('if errorlevel 1 goto :failure','if not errorlevel 1 goto :failure')
 assert _evaluate(task,wrong)[0]<1

@pytest.mark.skipif(not Path(WINE).is_file() or not Path(PREFIX).is_dir(), reason='brak Wine lub lokalnego prefixu')
def test_own_batch_in_wine_success_and_failed_dir(tmp_path):
 # Nie uruchamiamy nieznanych skryptów. Wine jest emulatorem, nie Windows CMD.
 work=tmp_path/'work';work.mkdir();directory=work/'target';directory.mkdir()
 (directory/'alpha one.txt').write_text('a');(directory/'beta.txt').write_text('b')
 script=work/'solution.bat';script.write_bytes(get_task('cmd-zmienne').solution.replace('\n','\r\n').encode('ascii'))
 env={**os.environ,'WINEPREFIX':PREFIX,'WINEARCH':'win64','WINEDEBUG':'-all'}
 def run(argument):
  return subprocess.run([WINE,'cmd','/c','solution.bat',argument],cwd=work,env=env,capture_output=True,text=True,timeout=60)
 ok=run('target');bad=run('absent')
 assert ok.returncode==0,(ok.stdout,ok.stderr)
 line=next(x for x in ok.stdout.splitlines() if x.startswith('PLIKI='))
 assert sorted(line.removeprefix('PLIKI=').split('|'))==['alpha one.txt','beta.txt']
 assert bad.returncode==1,(bad.stdout,bad.stderr)
