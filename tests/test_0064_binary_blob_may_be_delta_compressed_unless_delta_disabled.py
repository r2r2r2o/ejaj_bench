"""test_0064_binary_blob_may_be_delta_compressed_unless_delta_disabled — wyodrębnione z tests/test_audit_git_binary_delta.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import random
import shutil
import subprocess

pytestmark=pytest.mark.skipif(not shutil.which('git'),reason='brak git')


def git(repo,*args):
    result=subprocess.run(['git',*args],cwd=repo,text=True,capture_output=True,timeout=30,
                          env={'PATH':__import__('os').environ.get('PATH',''),
                               'HOME':str(repo),'LC_ALL':'C','GIT_CONFIG_NOSYSTEM':'1'})
    assert result.returncode==0,(args,result.stdout,result.stderr)
    return result.stdout.strip()


@pytest.mark.parametrize('disable_delta',[False,True])
def test_binary_blob_may_be_delta_compressed_unless_delta_disabled(tmp_path,disable_delta):
    git(tmp_path,'init','-q')
    git(tmp_path,'config','user.name','Test')
    git(tmp_path,'config','user.email','test@example.invalid')
    (tmp_path/'.gitattributes').write_text('*.bin binary'+(' -delta' if disable_delta else '')+'\n')
    random_source=random.Random(230164)
    data=bytearray(random_source.randbytes(256*1024))
    data[0]=0  # Git's binary heuristic
    original=bytes(data)
    (tmp_path/'asset.bin').write_bytes(data)
    git(tmp_path,'add','.')
    git(tmp_path,'commit','-qm','one')
    first=git(tmp_path,'rev-parse','HEAD:asset.bin')
    data[120000:120064]=b'Z'*64
    (tmp_path/'asset.bin').write_bytes(data)
    git(tmp_path,'add','asset.bin')
    git(tmp_path,'commit','-qm','two')
    second=git(tmp_path,'rev-parse','HEAD:asset.bin')
    assert first!=second
    assert git(tmp_path,'diff','--numstat','HEAD^','HEAD')=='-\t-\tasset.bin'
    git(tmp_path,'repack','-a','-d','--window=50','--depth=50')
    index=next((tmp_path/'.git'/'objects'/'pack').glob('*.idx'))
    rows=[line.split() for line in git(tmp_path,'verify-pack','-v',str(index)).splitlines()]
    blobs=[row for row in rows if row and row[0] in {first,second}]
    assert len(blobs)==2 and all(row[1]=='blob' for row in blobs)
    assert any(len(row)>=7 for row in blobs) is (not disable_delta),blobs
    # Oba logiczne obiekty nadal mogą być zrekonstruowane dokładnie.
    assert git(tmp_path,'cat-file','-s',first)==str(len(data))
    assert git(tmp_path,'cat-file','-s',second)==str(len(data))
    for oid,expected in ((first,original),(second,bytes(data))):
        read=subprocess.run(['git','cat-file','blob',oid],cwd=tmp_path,capture_output=True,timeout=30)
        assert read.returncode==0 and read.stdout==expected

