"""test_1679_old_reference_loses_binding_group — wyodrębnione z tests/test_shard09_f0408_streaming.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-h-asenumerable-przed-where'


OLD_REFERENCE = (
    "`AsEnumerable()` zmienia typ na IEnumerable i kończy tłumaczenie: dalej pracuje "
    "LINQ to Objects, więc `Where` wykonuje się W PAMIĘCI, na obiektach już "
    "pobranych. EF Core nie ma jak zobaczyć lambdy, bo to zwykły delegat, a nie "
    "DRZEWO WYRAŻEŃ — nie da się jej PRZETŁUMACZYĆ na SQL. Efekt: `SELECT * FROM "
    "Klienci` bez żadnego filtra, potem 2 mln obiektów w RAM (3 GB), a filtr "
    "działa na koniec. `AsQueryable()`/`IQueryable` zachowuje drzewo wyrażeń, więc "
    "`Where` ląduje w klauzuli WHERE i SERVER zwraca kilkaset wierszy — stąd "
    "natychmiastowy wynik. Ten sam efekt wywołuje każda operacja, która "
    "MATERIALIZUJE dane przed filtrem: `ToList()` w środku łańcucha, `AsEnumerable`, "
    "`ToArray`, iterowanie po `foreach` w połowie zapytania, wywołanie metody "
    "C#-owej w predykacie (nie do przetłumaczenia → wyjątek albo ciche przejście "
    "do pamięci), a także `SELECT`-owanie całych encji zamiast PROJEKCJI "
    "(`Select` tylko potrzebnych pól). Do tego brak `AsNoTracking()` w odczycie "
    "dokłada narzut change trackera. Reguła: filtr i projekcja przed "
    "materializacją; `AsEnumerable` ma sens wyłącznie na samym końcu."
)


def test_old_reference_loses_binding_group():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.83

