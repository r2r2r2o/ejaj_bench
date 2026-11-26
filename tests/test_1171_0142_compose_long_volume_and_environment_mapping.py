"""test_1171_0142_compose_long_volume_and_environment_mapping — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0142_compose_long_volume_and_environment_mapping():
    task = get_task('docker-compose-uslugi')
    answer = '''```yaml
services:
  app:
    image: example/app
    environment:
      DB_HOST: db
    depends_on:
      db:
        condition: service_healthy
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - type: volume
        source: pgdata
        target: /var/lib/postgresql/data
    healthcheck:
      test: [CMD-SHELL, "pg_isready -U app"]
volumes:
  pgdata:
```
Wbudowany DNS pozwala użyć nazwy usługi jako hosta. service_healthy czeka na bazę, a nazwany wolumen zachowuje dane.'''
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, answer.replace('target: /var/lib/postgresql/data', 'target: /var/lib/postgresqlFake'))[0] < 2/3
    assert _evaluate(task, answer.replace('POSTGRES_PASSWORD: ${DB_PASSWORD}', 'POSTGRES_PASSWORD: hardcoded'))[0] < 2/3
    assert _evaluate(task, answer.replace('POSTGRES_PASSWORD: ${DB_PASSWORD}', 'POSTGRES_PASSWORD: hardcoded').replace('image: postgres:16', 'image: postgres:16\n    env_file: .env'))[0] < 2/3
    assert _evaluate(task, answer.replace('DB_HOST: db', 'DB_HOST: wrong'))[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1

