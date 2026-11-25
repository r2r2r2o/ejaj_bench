"""Regresja F0499: cs-ef-core — filtr i kierunek sortowania osobno.

Jedna grupa traktowała Where/OrderBy/ThenInclude jako zamienniki: brak
filtra (cała tabela) i sortowanie rosnące dawały 1.0. Oba twarde.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-ef-core")
UNFILTERED = """```csharp
public async Task<List<Order>> GetAsync(int customerId, CancellationToken ct) =>
    await _context.Orders.Include(o => o.Items).AsNoTracking().OrderByDescending(o => o.CreatedAt).ToListAsync(ct);
```"""
ASCENDING = """```csharp
public async Task<List<Order>> GetAsync(int customerId, CancellationToken ct) =>
    await _context.Orders.Include(o => o.Items).AsNoTracking().Where(o => o.CustomerId == customerId).OrderBy(o => o.CreatedAt).ToListAsync(ct);
```"""


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_bez_filtra_nie_przechodzi():
    assert _evaluate(TASK, UNFILTERED)[0] < 2 / 3


def test_rosnaco_nie_przechodzi():
    assert _evaluate(TASK, ASCENDING)[0] < 2 / 3


def test_filtr_po_materializacji_nie_przechodzi():
    odp = """```csharp
public async Task<List<Order>> GetAsync(int customerId, CancellationToken ct) =>
    await _context.Orders.Include(o => o.Items).AsNoTracking().ToListAsync(ct).Where(o => o.CustomerId == customerId);
```"""
    # brak ToListAsync na końcu łańcucha + Where po materializacji
    assert _evaluate(TASK, odp)[0] < 2 / 3
