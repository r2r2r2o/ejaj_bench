"""test_1676_old_reference_loses_version_group — wyodrębnione z tests/test_shard09_f0407_filtered_include.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-v-include-i-filtrowanie-nawigacji'


OLD_REFERENCE = (
    "Są dwie rzeczy naraz. W EF Core 5 i starszych `Where` wewnątrz `Include` nie "
    "było w ogóle WSPIERANE — stąd błąd kompilacji, bo `Include` przyjmował "
    "wyrażenie zwracające kolekcję, a nie zapytanie; kompilator nie miał jak "
    "przyjąć filtru w tym miejscu. Nowsze wersje dopuszczają FILTROWANE INCLUDE, "
    "ale z ważnym zastrzeżeniem: filtr działa także na poziomie ładownia CAŁEJ "
    "KOLEKCJI, więc jeśli ta sama encja Zamowienie jest już śledzona w kontekście "
    "(np. wcześniej pobrana gdzie indziej), EF może zwrócić ją z już załadowanymi "
    "wszystkimi pozycjami albo — odwrotnie — z częścią, w zależności od tego, co "
    "trafiło pierwsze. To skutek identity map: encja istnieje raz, a Include "
    "dokłada do niej to, co znajdzie. Właściwe rozwiązanie: PROJEKCJA do DTO "
    "(`Select` z anonimowym typem), bo wtedy filtrujesz jawnie i dostajesz dokładnie "
    "te kolumny, które potrzebujesz — filtr siedzi w SQL i nie zależy od stanu "
    "kontekstu. Gdy projekcja jest niemożliwa, użyć filtrowanego Include świadomie "
    "(z `AsNoTracking()` i `AsSplitQuery()`, żeby uniknąć efektu kartezjańskiego "
    "przy wielu kolekcjach) i nie łączyć tego z wcześniej śledzonymi encjami. "
    "Reguła: Include służy do ładowania CAŁYCH relacji, a filtrowanie danych to "
    "zadanie projekcji — mieszanie tych dwóch celów zawsze kończy się danymi, "
    "których nikt nie potrafi przewidzieć."
)


def test_old_reference_loses_version_group():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.8

