"""test_2249_missing_or_wrong_required_result — wyodrębnione z tests/test_shard_residual_grading.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize(('key', 'answer'), [
    ('ef-podstawy', 'DbContext daje dostęp do tabel przez DbSet i koordynuje tracking oraz zapis zmian. '
     'Przy zapytaniach tylko do odczytu można wyłączyć śledzenie, aby ograniczyć koszt '
     'przechowywania wpisów o encjach.'),
    ('ef-podstawy', 'DbContext udostępnia DbSet i zapis zmian. Dla odczytu z mniejszym kosztem pamięci '
     'wyłącz tracking metodą UseQueryTrackingBehavior(QueryTrackingBehavior.TrackAll).'),
    ('stat-h-srednia-a-mediana-dochnen', 'Średnia wynosi 7600 zł, a mediana 5000 zł. Po posortowaniu wartość '
     'środkowa lepiej opisuje typową płacę, bo jest odporna na skrajną pensję prezesa.'),
    ('pbi-pulapka-dax-filtr', 'W tym samym kontekście filtru licznik i mianownik sumują identyczne wiersze. '
     'Całkowity mianownik: `Udzial = DIVIDE([Kwota], CALCULATE([Kwota], ALLSELECTED(Produkt[Kategoria])))`; '
     'to daje udział w całej sprzedaży bez względu na segmentator kategorii.'),
    ('pbi-pulapka-dax-filtr', 'Kontekst filtru jest taki sam. Wzór to '
     '`DIVIDE([Kwota], CALCULATE([Kwota], ALLSELECTED(Produkt)))`, a ALL(Produkt) nie używamy.'),
])
def test_missing_or_wrong_required_result(key, answer):
    task = get_task(key)
    assert task is not None
    assert _evaluate(task, answer)[0] < PASS_THRESHOLD

