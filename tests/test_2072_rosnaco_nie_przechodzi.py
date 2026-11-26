"""test_2072_rosnaco_nie_przechodzi — wyodrębnione z tests/test_shard10_f0499_ef_filter_sort.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-ef-core")


ASCENDING = """```csharp
public async Task<List<Order>> GetAsync(int customerId, CancellationToken ct) =>
    await _context.Orders.Include(o => o.Items).AsNoTracking().Where(o => o.CustomerId == customerId).OrderBy(o => o.CreatedAt).ToListAsync(ct);
```"""


def test_rosnaco_nie_przechodzi():
    assert _evaluate(TASK, ASCENDING)[0] < 2 / 3

