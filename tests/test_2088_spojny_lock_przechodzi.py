"""test_2088_spojny_lock_przechodzi — wyodrębnione z tests/test_shard10_f0503_lock_counter.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-thread-safe")


LOCK_COUNTER = """```csharp
public sealed class Counter
{
    private int _value;
    private readonly object _lock = new();
    // counter++ to odczyt, zwiększenie i zapis: trzy osobne kroki.
    public void Increment() { lock (_lock) { _value++; } }
    public int Value { get { lock (_lock) { return _value; } } }
}
```"""


def test_spojny_lock_przechodzi():
    assert _evaluate(TASK, LOCK_COUNTER)[0] == 1.0

