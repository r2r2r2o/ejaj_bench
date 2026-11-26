"""test_0070_f0170_distinct_refs_succeed_then_shared_ref_rejects_and_can_merge — wyodrębnione z tests/test_audit_git_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import shutil
import os
import subprocess

pytestmark=pytest.mark.skipif(not shutil.which('git'),reason='brak git')


def git(cwd,*args,ok=True):
    env={'PATH':os.environ.get('PATH',''), 'HOME':str(cwd), 'LC_ALL':'C',
         'GIT_CONFIG_NOSYSTEM':'1', 'GIT_TERMINAL_PROMPT':'0'}
    r=subprocess.run(['git',*map(str,args)],cwd=cwd,env=env,text=True,capture_output=True,timeout=30)
    if ok: assert r.returncode==0,(args,r.stdout,r.stderr)
    return r


def setup_repo(tmp_path):
    remote=tmp_path/'remote.git'; seed=tmp_path/'seed'; seed.mkdir()
    git(tmp_path,'init','--bare','--initial-branch=main',remote)
    git(seed,'init','--initial-branch=main')
    identity(seed)
    (seed/'file.txt').write_text(''.join(f'line {i}\n' for i in range(1,41)))
    git(seed,'add','file.txt');git(seed,'commit','-qm','base')
    git(seed,'remote','add','origin',remote);git(seed,'push','-q','origin','main')
    return remote,seed


def identity(repo):
    git(repo,'config','user.name','Test')
    git(repo,'config','user.email','test@example.invalid')


def clone(tmp_path,remote,name):
    git(tmp_path,'clone','-q',remote,name)
    repo=tmp_path/name;identity(repo);return repo


def test_f0170_distinct_refs_succeed_then_shared_ref_rejects_and_can_merge(tmp_path):
    remote,_=setup_repo(tmp_path)
    alice=clone(tmp_path,remote,'alice');bob=clone(tmp_path,remote,'bob')
    for repo,line,replacement in ((alice,0,'alice first line\n'),(bob,39,'bob last line\n')):
        lines=(repo/'file.txt').read_text().splitlines(keepends=True)
        lines[line]=replacement
        (repo/'file.txt').write_text(''.join(lines))
        git(repo,'commit','-qam','change')
    git(alice,'push','-q','origin','HEAD:refs/heads/alice')
    git(bob,'push','-q','origin','HEAD:refs/heads/bob')
    git(alice,'push','-q','origin','HEAD:refs/heads/main')
    rejected=git(bob,'push','origin','HEAD:refs/heads/main',ok=False)
    assert rejected.returncode!=0 and ('rejected' in rejected.stderr or 'fetch first' in rejected.stderr)
    git(bob,'fetch','-q','origin','main')
    git(bob,'merge','--no-edit','origin/main')
    merged=(bob/'file.txt').read_text().splitlines()
    assert merged[0]=='alice first line' and merged[-1]=='bob last line'
    git(bob,'push','-q','origin','HEAD:refs/heads/main')

