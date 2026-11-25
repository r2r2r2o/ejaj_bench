"""Regresja F0503: cs-thread-safe — spójny lock to pełna strategia.

Prompt jawnie dopuszcza lock; licznik z tym samym prywatnym monitorem
na obu ścieżkach (Increment i Value) dostawał 0.71 za brak Interlocked
i `++` w monitorze. Dysjunkcja strategii: Interlocked albo spójny lock.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-thread-safe")
LOCK_COUNTER = """```csharp
public sealed class Counter
{
    private int _value;
    private readonly object _lock = new();
    public void Increment() { lock (_lock) { _value++; } }
    public int Value { get { lock (_lock) { return _value; } } }
}
```"""


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_spojny_lock_przechodzi():
    assert _evaluate(TASK, LOCK_COUNTER)[0] == 1.0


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
