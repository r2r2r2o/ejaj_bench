"""Regresja F0408: AsEnumerable zmienia wiązanie (strumień), nie buforuje.

Stara referencja zaliczała AsEnumerable do operacji 'materializujących dane
przed filtrem' i dowodziła konkretne 3 GB. Nowa: wiązanie LINQ-to-Objects,
strumień (nadal śledzony), buforuje dopiero ToList/ToArray (g6).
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

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_reference_denies_buffering():
    assert 'NIE MATERIALIZUJE' in (get_task(KEY).solution or '')

def test_old_reference_loses_binding_group():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.83
