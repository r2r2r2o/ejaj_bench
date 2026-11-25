"""Regresja F0407: filtrowane Include WPROWADZIŁO EF Core 5 (nie 'brak w 5').

Stara referencja twierdziła, że Where w Include nie działa 'w EF Core 5
i starszych' — fałszywa premisa wersji. Nowa: brak w 3.x, od 5 tłumaczone
z zastrzeżeniem trackerowym (fixup / loaded); lekarstwo to projekcja.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-v-include-i-filtrowanie-nawigacji'
INTRODUCED_IN_FIVE = (
    "Filtrowane Include (Where w Include) wprowadziło dopiero EF Core 5 — w wersji 3 filtr się nie kompilował. "
    "W nowszych filtr działa na poziomie całej kolekcji i wynik zależy od trackera. Właściwe rozwiązanie to projekcja "
    "do DTO (Select), a gdy niemożliwa — filtrowane Include z AsNoTracking i SplitQuery."
)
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

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_prompt_pins_version_three():
    assert 'wersji 3' in (get_task(KEY).prompt or '')

def test_version_correct_alternative_full_credit():
    assert _evaluate(get_task(KEY), INTRODUCED_IN_FIVE)[0] == 1.0

def test_old_reference_loses_version_group():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.8
