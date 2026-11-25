"""Statyczne sprawdzenie odpowiedzi; nie uruchamia Android SDK."""
import json
from pathlib import Path
from localbench.tasks import get_task
from localbench.quality import _evaluate

def test_original_one_api_level_is_insufficient():
    case=json.loads((Path(__file__).parent/'f0104_original.json').read_text())
    t=get_task(case['key'])
    assert _evaluate(t,case['answer'])[0]<2/3
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

def test_both_reference_fields_place_emulator_separately():
    t=get_task('androidsdk-struktura')
    assert 'Emulator ma osobny katalog emulator/' in t.expect
    assert 'sdkmanager, avdmanager, emulator' not in t.expect

def test_independent_api_meanings():
    t=get_task('androidsdk-struktura')
    answer=('platforms zawiera android.jar; build-tools to aapt2; platform-tools to adb; '
            'cmdline-tools to sdkmanager. compileSdk to poziom kompilacji, '
            'minSdk najstarszy wspierany system, targetSdk deklaruje zachowanie aplikacji.')
    assert _evaluate(t,answer)[0]==1
    assert _evaluate(t,answer.replace('targetSdk deklaruje zachowanie aplikacji','targetSdk'))[0]<2/3
