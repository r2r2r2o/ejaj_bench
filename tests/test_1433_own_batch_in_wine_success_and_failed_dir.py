"""test_1433_own_batch_in_wine_success_and_failed_dir — wyodrębnione z tests/test_shard08_cmd_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.tasks import get_task
import os
import pytest
import subprocess

WINE='/usr/lib/wine/wine64'


PREFIX='/home/user/.cache/wine-cmd'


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

