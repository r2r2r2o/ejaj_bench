"""F0086–F0089: zaufane, lokalne świadki PowerShell 7 na Linux.

Testy wymagają pwsh w PATH albo PWSH=/ścieżka/do/pwsh. To nie jest uruchomienie
Windows PowerShell 5.1, zdalnego środowiska ani cudzych odpowiedzi.
"""
import json
import os
import shutil
import subprocess
import pytest

PWSH=os.environ.get('PWSH') or shutil.which('pwsh')
pytestmark=pytest.mark.skipif(not PWSH,reason='brak opcjonalnego pwsh')


def command(code,mode='-Command'):
    return subprocess.run([PWSH,'-NoLogo','-NoProfile','-NonInteractive',mode,code],
                          text=True,capture_output=True,timeout=30)


def test_f0086_try_catch_does_not_promote_nonterminating_error():
    r=command("try { Write-Error 'oops'; 'continued' } catch { 'caught' }; 'end'")
    assert r.returncode==0
    assert r.stdout.splitlines()==['continued','end']
    assert 'oops' in r.stderr
    promoted=command("try { Write-Error 'oops' -ErrorAction Stop; 'continued' } catch { 'caught' }; 'end'")
    assert promoted.returncode==0
    assert promoted.stdout.splitlines()==['caught','end']
    rethrow=command("try { Write-Error 'oops' -ErrorAction Stop } catch { throw }")
    assert rethrow.returncode!=0


def test_f0087_variable_braces_are_not_member_subexpression():
    r=command('''$obj=[pscustomobject]@{Property='Ada'}
$name='N'
[pscustomobject]@{ simple="$name"; delimiter="${name}:"; braces="${obj.Property}"; subexpression="$($obj.Property)" } | ConvertTo-Json -Compress''')
    assert r.returncode==0,r.stderr
    values=json.loads(r.stdout)
    assert values=={'simple':'N','delimiter':'N:','braces':'','subexpression':'Ada'}


def test_f0088_unhandled_process_exit_and_caught_exception(tmp_path):
    cmd=command("throw 'oops'")
    assert cmd.returncode!=0 and 'oops' in cmd.stderr
    script=tmp_path/'failure.ps1';script.write_text("throw 'oops'\n")
    by_file=command(str(script),mode='-File')
    assert by_file.returncode!=0 and 'oops' in by_file.stderr
    caught=command("try { throw 'oops' } catch { 'handled' }")
    assert caught.returncode==0 and caught.stdout.strip()=='handled'
    explicit=command("try { throw 'oops' } catch { exit 7 }")
    assert explicit.returncode==7


def test_f0089_process_singleton_has_count_index_and_foreach():
    r=command('''$x = Get-Process -Id $PID
[pscustomobject]@{ scalarNotArray= -not ($x -is [array]); count=$x.Count; indexId=$x[0].Id; foreachId=$x.ForEach({$_.Id}); expected=$PID; wrappedArray=(@($x) -is [array]) } | ConvertTo-Json -Compress''')
    assert r.returncode==0,r.stderr
    val=json.loads(r.stdout)
    assert val['scalarNotArray'] and val['wrappedArray'] and val['count']==1
    assert val['indexId']==val['expected']
    assert val['foreachId']==[val['expected']]  # ForEach zwraca kolekcję
