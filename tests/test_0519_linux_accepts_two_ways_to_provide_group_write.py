"""test_0519_linux_accepts_two_ways_to_provide_group_write — wyodrębnione z tests/test_benchmark_prompt_clarifications.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

PERMS = 'tool-u-umask-wspoldzielenie'


def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


@pytest.mark.parametrize('access', [
    'Każdy proces tworzący pliki ustawia umask 007; zwykłe pliki tworzone z trybem 0666 otrzymują 0660.',
    'W procesach tworzących pliki zmieniam umask z 022 na 002.',
    'Nadaję domyślne ACL (setfacl -d) z prawami rwx dla grupy i efektywną maską rwx; zwykłe pliki powstają z rw dla grupy.',
])
def test_linux_accepts_two_ways_to_provide_group_write(access):
    setup = 'Katalog należy do grupy projektu, a chmod 2770 ustawia setgid oraz dostęp dla członków grupy. '
    assert grade(PERMS, setup + access) == 1.0
    assert grade(PERMS, setup + 'Proces ma umask 022; nowe pliki nie mają zapisu dla grupy.') < PASS_THRESHOLD
    assert grade(PERMS, setup + 'Uruchamiam chmod g+w na istniejących plikach.') < PASS_THRESHOLD
    assert grade(PERMS, setup + 'Domyślne ACL: d:g:projekt:rwx,d:m::r--.') < PASS_THRESHOLD

