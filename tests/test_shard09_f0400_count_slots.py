"""Regresja F0400: count — zachowane sloty dostają nowe atrybuty, ostatni znika.

Stare referencje ('instancja z index 2 dostaje index 1', automatyczna
przebudowa) myliły mechanizm: adresy [0],[1] zostają zadeklarowane ze
zmienionymi atrybutami, slot [2] znika, a aktualizacja-vs-wymiana zależy
od zasobu/atrybutu (ForceNew). 4 zadania, wspólny dyskryminator.
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEYS = ['terraform-u-for-each-pulapka', 'terraform-h-licznik-indeks',
        'terraform-v-licznik-a-for-each', 'terraform-h-licznik-na-mapie']

OLD_REFS = {
    'terraform-u-for-each-pulapka': (
        'a) `count` wiąże zasoby z INDEKSEM. Usunięcie środkowej nazwy przesuwa '
        'indeksy: instancja z index 2 dostaje index 1, więc Terraform widzi zmianę atrybutów i PRZEBUDOWUJE '
        'zasoby (destroy+create) — groźne dla danych i ruchu.\nb) `for_each` wiąże zasób z KLUCZEM (np. nazwą), '
        'nie z pozycją — usunięcie jednego elementu usuwa tylko jego, reszta zostaje nietknięta.\nc) Zmiana klucza = '
        'usunięcie starego zasobu i utworzenie nowego (klucz JEST tożsamością).\nd) `count` jest lepszy dla zasobów '
        '„0 albo 1” (warunkowe włączanie) i dla nieuporządkowanych zbiorów o równej konfiguracji, gdzie kolejność nie ma znaczenia.'),
    'terraform-h-licznik-indeks': (
        '`count` identyfikuje zasoby INDEKSEM (0, 1, 2) — po usunięciu środkowego elementu '
        'PRZESUWA się numeracja pozostałych, więc Terraform widzi zmianę tożsamości zasobów (nowy INDEKS) i planuje '
        'przebudowę. Rozwiązanie: użyć `for_each` z MAPĄ (klucz nazwowy), bo wtedy IDENTYFIKACJA idzie po nazwie, '
        'a usunięcie jednego elementu nie rusza pozostałych.'),
    'terraform-v-licznik-a-for-each': (
        '`count` jest dobry, gdy liczba jest pochodną WARUNKU (włącz/wyłącz zasób: '
        '`count = var.enabled ? 1 : 0`) — to warunkowe tworzenie 0 albo 1 sztuki. Używanie `count` nad listą jest błędem, '
        'bo tożsamość opiera się na INDEKSIE: USUNIĘCIE elementu PRZESUWA numery i powoduje przebudowę sąsiadów. Reguła: '
        'dla kolekcji identyfikowanych po KLUCZU (nazwie) używaj `for_each` z mapą lub zbiorem — tożsamość jest wtedy '
        'STABILNA i niezmiennicza względem kolejności.'),
    'terraform-h-licznik-na-mapie': (
        'Skutek: count adresuje zasoby po INDEKSIE NUMEROWANYM (element[0], element[1]…), więc po '
        'usunięciu elementu ze środka listy WSZYSTKIE kolejne elementy przesuwają się o jeden i Terraform widzi „zmienił się '
        'zasób pod indeksem” — planuje wtedy USUNIĘCIE i ponowne utworzenie zasobów, które nie powinny się zmienić (a przy bazach '
        'danych to utrata danych). for_each adresuje zasoby KLUCZEM (element["k1"]), więc usunięcie jednego klucza dotyczy tylko '
        'tego zasobu. Powrót zrobisz BEZPIECZNIE przez terraform state mv (przemapowanie adresów pojedynczo) albo terraform import — '
        'nie przez samo przepisanie kodu. Wniosek: count do jednorodnych kopii; wszystko, co ma tożsamość, powinno używać for_each z mapy.'),
}
OLD_SCORES = {'terraform-u-for-each-pulapka': 0.86, 'terraform-h-licznik-indeks': 0.8,
              'terraform-v-licznik-a-for-each': 0.86, 'terraform-h-licznik-na-mapie': 0.8}

@pytest.mark.parametrize('key', KEYS)
def test_reference_full_credit(key):
    t = get_task(key)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

@pytest.mark.parametrize('key', KEYS)
def test_reference_mentions_forcenew(key):
    t = get_task(key)
    assert 'ForceNew' in (t.solution or '')

@pytest.mark.parametrize('key', KEYS)
def test_old_reference_loses_discriminator(key):
    assert _evaluate(get_task(key), OLD_REFS[key])[0] == OLD_SCORES[key]

def test_corrected_concept_full_credit():
    t = get_task('terraform-h-licznik-indeks')
    ans = ('count identyfikuje indeksem; adresy 0 i 1 zostają, ale dostają nowe atrybuty sąsiada; '
           'slot 2 znika; skoro atrybut wymusza wymianę (ForceNew), planuje przebudowę; '
           'rozwiązanie for_each z mapą, identyfikacja po nazwie.')
    assert _evaluate(t, ans)[0] == 1.0
