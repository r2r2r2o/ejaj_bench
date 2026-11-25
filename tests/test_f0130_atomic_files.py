import json
import os
from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_original_per_file_renames_do_not_earn_pass():
    case=json.loads((Path(__file__).parent/'f0130_original.json').read_text())
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

def test_one_replace_leaves_mixed_generation(tmp_path):
    a=tmp_path/'a';b=tmp_path/'b';an=tmp_path/'a.new';bn=tmp_path/'b.new'
    for path,value in ((a,'oldA'),(b,'oldB'),(an,'newA'),(bn,'newB')):path.write_text(value)
    os.replace(an,a)
    assert (a.read_text(),b.read_text())==('newA','oldB')
    assert bn.read_text()=='newB'
    # Ten stan między operacjami nie symuluje faktycznej utraty zasilania.

def test_rename_per_file_without_publication_protocol_is_insufficient():
    answer='Zapis do katalogu tymczasowego, fsync i potem rename plików po kolei. To zapewnia wszystko albo nic, nawet po awarii; rollback zabezpiecza wyjątek.'
    assert _evaluate(get_task('kod-u-atomowy-zapis-wielu-plikow'),answer)[0]<2/3

def test_valid_atomic_protocol_example():
    t=get_task('kod-u-atomowy-zapis-wielu-plikow')
    assert _evaluate(t,t.solution)[0]==1

def test_denied_manifest_is_not_a_publication_protocol():
    answer='Zapis do katalogu tymczasowego, fsync i potem rename plików po kolei. To zapewnia wszystko albo nic, nawet po awarii; rollback zabezpiecza wyjątek. Manifest nie jest używany.'
    assert _evaluate(get_task('kod-u-atomowy-zapis-wielu-plikow'),answer)[0]<2/3
