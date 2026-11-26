"""test_0524_compose_distinguishes_name_resolution_from_service_reachability — wyodrębnione z tests/test_benchmark_prompt_clarifications.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

COMPOSE = 'tool-v-kompozycja-uslug'


def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


@pytest.mark.parametrize(('dns', 'connection'), [
    ('Z klienta uruchom getent hosts backend.', 'Jeśli dostaniesz IP, sprawdź nc -vz backend 8080 i nasłuch serwera.'),
    ('Sprawdź rozwiązywanie nazwy usługi przez nslookup w kontenerze klienta.', 'Potem sprawdź curl na porcie kontenera i adres nasłuchu aplikacji.'),
])
def test_compose_distinguishes_name_resolution_from_service_reachability(dns, connection):
    topology = ('Usługi we wspólnej sieci mogą użyć nazwy usługi przez wewnętrzny DNS. '
                'Compose tworzy domyślną sieć projektu, jeśli nie zmieniono konfiguracji. ')
    answer = topology + dns + ' ' + connection
    assert grade(COMPOSE, answer) == 1.0
    assert grade(COMPOSE, answer + ' Aby DNS działał, trzeba opublikować port na hoście.') < PASS_THRESHOLD
    assert grade(COMPOSE, topology + dns) < 1.0

