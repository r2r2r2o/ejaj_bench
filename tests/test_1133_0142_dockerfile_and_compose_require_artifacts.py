"""test_1133_0142_dockerfile_and_compose_require_artifacts — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0142_dockerfile_and_compose_require_artifacts():
    docker = get_task('dockerfile-multistage')
    prose = 'Do runtime trafia tylko artefakt, bez toolchaina; jest to niezmienny szablon read-only, a USER to nie-root i mniejsza powierzchnia ataku, zaś etap końcowy daje mniejszy obraz.'
    assert _evaluate(docker, prose)[0] < 2/3
    assert _evaluate(docker, docker.solution)[0] == 1
    compose = get_task('docker-compose-uslugi')
    prose = 'Wbudowany DNS rozwiązuje nazwę db: nazwa serwisu jest hostem aplikacji; service_healthy czeka na zdrowie bazy, a nazwany wolumen przechowuje dane.'
    assert _evaluate(compose, prose)[0] < 2/3
    assert _evaluate(compose, compose.solution)[0] == 1
    assert _evaluate(compose, compose.solution.replace('condition: service_healthy', 'condition: service_started'))[0] < 2/3
    assert _evaluate(compose, compose.solution.replace('env_file: .env', 'environment: [POSTGRES_PASSWORD=hardcoded]'))[0] < 2/3

