"""test_0023_umask_octal_variant — wyodrębnione z tests/test_audit_cli_bindings.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_umask_octal_variant():
 assert _evaluate(get_task('tool-umask'),'plik: 0644, katalog: 0755')[0]==1

