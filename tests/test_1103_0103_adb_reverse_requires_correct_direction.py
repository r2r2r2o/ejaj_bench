"""test_1103_0103_adb_reverse_requires_correct_direction — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0103_adb_reverse_requires_correct_direction():
    task = get_task('androidsdk-adb')
    commands = ('adb devices; adb install app.apk; adb shell am start -n com.app/.MainActivity; '
                'adb logcat; adb exec-out screencap -p > screen.png. ')
    bad = commands + 'adb reverse tcp:8080 tcp:8080 udostępnia serwer działający na telefonie pod localhost:8080 komputera.'
    good = commands + 'adb reverse tcp:8080 tcp:8080 mapuje port urządzenia na host, pozwalając aplikacji na dostęp do serwera komputera.'
    assert _evaluate(task, bad)[0] < 1
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1

