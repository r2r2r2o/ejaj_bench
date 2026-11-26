"""test_1279_msbuild_infrastructure_failure_not_model_grade — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_msbuild_infrastructure_failure_not_model_grade(monkeypatch):
    # No SDK invocation is implied by a syntactic XML test.
    task=get_task('msbuild-config')
    assert not getattr(task.evaluator,'requires_exec',False)

