"""test_0453_incremental_gnu_tar_deletion — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import shutil
import subprocess

@pytest.mark.skipif(not shutil.which('tar'),reason='tar niedostępny')
def test_incremental_gnu_tar_deletion(tmp_path):
    if 'GNU tar' not in subprocess.run(['tar','--version'],capture_output=True,text=True,check=True).stdout:
        pytest.skip('test dotyczy wyłącznie GNU tar')
    src=tmp_path/'src';src.mkdir(); (src/'keep').write_text('keep'); (src/'gone').write_text('gone')
    restore=tmp_path/'restore';restore.mkdir(); snap=tmp_path/'state.snar'
    full=tmp_path/'full.tar'; inc=tmp_path/'inc.tar'
    def tar(*args):
        subprocess.run(['tar',*map(str,args)],check=True,capture_output=True,timeout=10)
    tar('--listed-incremental='+str(snap),'-cf',full,'-C',src,'.')
    (src/'gone').unlink();(src/'new').write_text('new')
    tar('--listed-incremental='+str(snap),'-cf',inc,'-C',src,'.')
    tar('--listed-incremental=/dev/null','-xf',full,'-C',restore)
    assert sorted(p.name for p in restore.iterdir())==['gone','keep']
    (restore/'unrelated').write_text('only inside test temporary directory')
    tar('--listed-incremental=/dev/null','-xf',inc,'-C',restore)
    assert sorted(p.name for p in restore.iterdir())==['keep','new']

