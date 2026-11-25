"""Regresja F0410: projekcja wystarcza tylko skalarna; encje są śledzone.

Prompt pyta wprost 'kiedy to nie wystarcza' — stara referencja odpowiadała
'relacje i modyfikacja w kilku krokach', a pomijała główny przypadek:
projekcja materializująca CAŁE ENCJE nadal je śledzi. Nowa referencja + g5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-v-tracking-a-projekcja'
OLD_REFERENCE = ('Domyślnie EF ŚLEDZI pobrane encje, więc każda zmiana właściwości jest wykrywana i przy najbliższym ZAPISIE trafia do bazy — także wtedy, gdy chodziło tylko o raport. Rozwiązanie pierwsze: ASNOTRACKING dla odczytu, który nie ma nic zapisywać. Drugie, mocniejsze: PROJEKCJA do DTO (albo typu anonimowego), która w ogóle nie tworzy encji śledzonych i pobiera tylko potrzebne kolumny. Projekcja bywa jednak niewystarczająca, gdy potrzebne są relacje i modyfikacja w kilku krokach — wtedy lepiej rozdzielić model odczytu od modelu zapisu. Zasada: śledzenie włączać świadomie, a raporty pisać na projekcjach.')

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_reference_names_tracked_entities():
    assert 'CAŁE ENCJE' in (get_task(KEY).solution or '')

def test_old_reference_loses_projection_group():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.8
