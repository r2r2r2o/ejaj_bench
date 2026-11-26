"""test_0024_git_explicit_head_and_comment — wyodrębnione z tests/test_audit_cli_bindings.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_git_explicit_head_and_comment():
 text='git bisect start\ngit bisect bad HEAD\ngit bisect good v1.0\ngit bisect reset\n# Nie używaj git bisect good HEAD'
 assert _evaluate(get_task('tool-git-bisect'),text)[0]==1

