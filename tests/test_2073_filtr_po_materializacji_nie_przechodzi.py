"""test_2073_filtr_po_materializacji_nie_przechodzi — wyodrębnione z tests/test_shard10_f0499_ef_filter_sort.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-ef-core")


def test_filtr_po_materializacji_nie_przechodzi():
    odp = """```csharp
public async Task<List<Order>> GetAsync(int customerId, CancellationToken ct) =>
    await _context.Orders.Include(o => o.Items).AsNoTracking().ToListAsync(ct).Where(o => o.CustomerId == customerId);
```"""
    # brak ToListAsync na końcu łańcucha + Where po materializacji
    assert _evaluate(TASK, odp)[0] < 2 / 3

