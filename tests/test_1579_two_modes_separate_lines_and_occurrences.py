"""test_1579_two_modes_separate_lines_and_occurrences — wyodrębnione z tests/test_shard08_rg_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
import pytest
import subprocess
import shutil

RG=shutil.which('rg') or '/home/user/.cache/ripgrep/pkg/usr/bin/rg'


pytestmark=pytest.mark.skipif(not Path(RG).is_file(),reason='brak lokalnego ripgrep')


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

