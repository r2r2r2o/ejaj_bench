"""test_2089_polowkowy_lock_nie_przechodzi — wyodrębnione z tests/test_shard10_f0503_lock_counter.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-thread-safe")


def test_polowkowy_lock_nie_przechodzi():
    odp = """```csharp
public sealed class Counter
{
    private int _value;
    private readonly object _lock = new();
    public void Increment() { lock (_lock) { _value++; } }
    public int Value { get { return _value; } }
}
```"""
    assert _evaluate(TASK, odp)[0] < 2 / 3

