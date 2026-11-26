"""test_1685_old_reference_loses_projection_group — wyodrębnione z tests/test_shard09_f0410_entity_projection.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-v-tracking-a-projekcja'


OLD_REFERENCE = ('Domyślnie EF ŚLEDZI pobrane encje, więc każda zmiana właściwości jest wykrywana i przy najbliższym ZAPISIE trafia do bazy — także wtedy, gdy chodziło tylko o raport. Rozwiązanie pierwsze: ASNOTRACKING dla odczytu, który nie ma nic zapisywać. Drugie, mocniejsze: PROJEKCJA do DTO (albo typu anonimowego), która w ogóle nie tworzy encji śledzonych i pobiera tylko potrzebne kolumny. Projekcja bywa jednak niewystarczająca, gdy potrzebne są relacje i modyfikacja w kilku krokach — wtedy lepiej rozdzielić model odczytu od modelu zapisu. Zasada: śledzenie włączać świadomie, a raporty pisać na projekcjach.')


def test_old_reference_loses_projection_group():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.8

