"""test_1100_0098_0104_sdk_directories_and_all_three_api_levels — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0098_0104_sdk_directories_and_all_three_api_levels():
    task = get_task('androidsdk-struktura')
    only_min = ('platforms android.jar; build-tools aapt2; platform-tools adb; '
                'cmdline-tools sdkmanager; minSdk to najmniejszy wspierany poziom API.')
    assert _evaluate(task, only_min)[0] < 1
    names_only = only_min + ' compileSdk targetSdk'
    assert _evaluate(task, names_only)[0] < 1
    assert 'osobny katalog emulator/' in task.expect
    assert _evaluate(task, task.solution)[0] == 1

