"""test_1000_rls_identifier_qualifier_and_comment_probes_match_runtime_evaluator — wyodrębnione z tests/test_manifest_probe_cache_targeted.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench import tasks_version

def test_rls_identifier_qualifier_and_comment_probes_match_runtime_evaluator():
    task=get_task('pg-rls-statycznie')
    probes=tasks_version._probki_dla(task)
    for name,expected in [
        ('shard04_rls_cudzyslow_wielkosc',0),
        ('shard04_rls_permissive_public',1),
        ('shard04_rls_restrictive',0),
        ('shard04_rls_komentarz_wyjasnienie',1),
    ]:
        assert _evaluate(task,probes[name])[0]==expected

