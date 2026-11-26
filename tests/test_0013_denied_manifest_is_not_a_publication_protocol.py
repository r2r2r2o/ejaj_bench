"""test_0013_denied_manifest_is_not_a_publication_protocol — wyodrębnione z tests/test_audit_atomic_files.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_denied_manifest_is_not_a_publication_protocol():
    answer='Zapis do katalogu tymczasowego, fsync i potem rename plików po kolei. To zapewnia wszystko albo nic, nawet po awarii; rollback zabezpiecza wyjątek. Manifest nie jest używany.'
    assert _evaluate(get_task('kod-u-atomowy-zapis-wielu-plikow'),answer)[0]<2/3

