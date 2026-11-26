"""test_0008_independent_api_meanings — wyodrębnione z tests/test_audit_android_sdk_static.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_independent_api_meanings():
    t=get_task('androidsdk-struktura')
    answer=('platforms zawiera android.jar; build-tools to aapt2; platform-tools to adb; '
            'cmdline-tools to sdkmanager. compileSdk to poziom kompilacji, '
            'minSdk najstarszy wspierany system, targetSdk deklaruje zachowanie aplikacji.')
    assert _evaluate(t,answer)[0]==1
    assert _evaluate(t,answer.replace('targetSdk deklaruje zachowanie aplikacji','targetSdk'))[0]<2/3

