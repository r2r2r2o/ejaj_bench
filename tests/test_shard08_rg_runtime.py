"""Świadek ripgrep uruchamia jedynie własne stałe argumenty na temp fixture."""
from pathlib import Path
import os,shutil,subprocess
import pytest

RG=shutil.which('rg') or '/home/user/.cache/ripgrep/pkg/usr/bin/rg'
pytestmark=pytest.mark.skipif(not Path(RG).is_file(),reason='brak lokalnego ripgrep')

def test_grader_does_not_equate_count_mode_with_lines():
 if not any(Path(p).is_file() for p in ('/usr/local/bin/rg','/usr/bin/rg','/bin/rg')):
  pytest.skip('brak ripgrep w PATH izolowanego workera')
 from localbench.quality import _evaluate
 from localbench.tasks import get_task
 t=get_task('cli-grep-ripgrep')
 assert _evaluate(t,t.solution)[0]==1
 wrong="rg -n --count-matches -g '*.py' -g '!**/venv/**' -e 'TODO:|FIXME:' src/"
 assert _evaluate(t,wrong)[0]<1


def test_two_modes_separate_lines_and_occurrences(tmp_path):
 (tmp_path/'src/venv').mkdir(parents=True)
 (tmp_path/'src/pkg/venv').mkdir(parents=True)
 (tmp_path/'src/main.py').write_text('TODO: a FIXME: b\nnormal\nTODO: c\n')
 (tmp_path/'src/no.txt').write_text('TODO: text\n')
 (tmp_path/'src/venv/a.py').write_text('TODO: ignored\n')
 (tmp_path/'src/pkg/venv/b.py').write_text('FIXME: ignored\n')
 common=[RG,'--no-ignore','--hidden','-g','*.py','-g','!**/venv/**','-e','TODO:|FIXME:','src/']
 normal=subprocess.run(common[:1]+['-n','--with-filename','--color','never']+common[1:],cwd=tmp_path,text=True,capture_output=True)
 count=subprocess.run(common[:1]+['--count-matches','--with-filename']+common[1:],cwd=tmp_path,text=True,capture_output=True)
 assert normal.returncode==count.returncode==0
 assert normal.stdout.splitlines()==['src/main.py:1:TODO: a FIXME: b','src/main.py:3:TODO: c']
 assert count.stdout.splitlines()==['src/main.py:3']
