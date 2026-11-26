"""test_1129_0141_kpi_and_0143_docker_reference_directions — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0141_kpi_and_0143_docker_reference_directions():
    kpi = get_task('dane-u-kpi-nie-monotoniczne')
    assert 110/1200 < 100/1000
    assert 'więc spada' in kpi.solution
    assert _evaluate(kpi, kpi.solution)[0] == 1
    docker = get_task('docker-u-warstwy-a-rozmiar')
    assert 'nie pozostaje w końcowej warstwie' in docker.solution
    assert 'wcześniejsze dane pozostają' in docker.solution
    assert _evaluate(docker, docker.solution)[0] == 1

