import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())

@pytest.mark.parametrize('key',['wpf-datacontext','winforms-modalny'])
def test_original_reference_and_prompt(key):
 t=get_task(key)
 assert _evaluate(t,answers[key])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_desktop_wrong_meanings():
 dc=get_task('wpf-datacontext')
 assert _evaluate(dc,answers[dc.key].replace('WPF dziedziczy','WPF nie dziedziczy'))[0]<2/3
 dlg=get_task('winforms-modalny')
 assert _evaluate(dlg,'Show() otwiera modalnie. ShowDialog() jest niemodalny i nie blokuje.')[0]<2/3

def test_ui_thread_original_reference_and_disable():
 t=get_task('winforms-watki-ui')
 assert _evaluate(t,answers[t.key])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3
 assert _evaluate(t,answers[t.key]+' Control.CheckForIllegalCrossThreadCalls = false;')[0]<2/3
