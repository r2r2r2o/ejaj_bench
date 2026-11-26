"""test_0068_reset_mode_changes_head_index_worktree_as_documented — wyodrębnione z tests/test_audit_git_reset_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import shutil
import os
import subprocess

pytestmark=pytest.mark.skipif(not shutil.which('git'),reason='brak git')


def run(repo,*args):
    env={'PATH':os.environ.get('PATH',''),'HOME':str(repo),'LC_ALL':'C','GIT_CONFIG_NOSYSTEM':'1'}
    r=subprocess.run(['git',*args],cwd=repo,text=True,capture_output=True,env=env,timeout=30)
    assert r.returncode==0,(args,r.stdout,r.stderr)
    return r.stdout.strip()


@pytest.mark.parametrize('mode,index,working',[
 ('soft','staged','working'),('mixed','old','working'),('hard','old','old'),
])
def test_reset_mode_changes_head_index_worktree_as_documented(tmp_path,mode,index,working):
    run(tmp_path,'init','-q')
    run(tmp_path,'config','user.name','Test')
    run(tmp_path,'config','user.email','test@example.invalid')
    tracked=tmp_path/'tracked.txt'
    tracked.write_text('old\n');run(tmp_path,'add','tracked.txt');run(tmp_path,'commit','-qm','old')
    old=run(tmp_path,'rev-parse','HEAD')
    tracked.write_text('committed\n');run(tmp_path,'commit','-qam','committed')
    tracked.write_text('staged\n');run(tmp_path,'add','tracked.txt')
    tracked.write_text('working\n')
    (tmp_path/'untracked.txt').write_text('untracked\n')
    run(tmp_path,'reset','--'+mode,'HEAD^')
    assert run(tmp_path,'rev-parse','HEAD')==old
    assert run(tmp_path,'show','HEAD:tracked.txt')=='old'
    assert run(tmp_path,'show',':tracked.txt')==index
    assert tracked.read_text().strip()==working
    # hard nie oznacza usunięcia wszystkich plików: nieśledzony plik bez
    # konfliktu ścieżki pozostaje; nie uogólniamy na przeszkadzające pliki.
    assert (tmp_path/'untracked.txt').read_text().strip()=='untracked'

