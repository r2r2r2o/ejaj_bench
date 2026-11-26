"""test_0416_config_rolls_back_without_third_version — wyodrębnione z tests/test_audit_replay_0029_0062.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_config_rolls_back_without_third_version():
    before=['v1','v2','v2'];after=['v1','v1','v2']
    assert set(before)==set(after)=={'v1','v2'}
    assert 'nie tworzy trzeciej wersji' in get_task('bledy-u-konfiguracja-na-dwoch-maszynach').solution

