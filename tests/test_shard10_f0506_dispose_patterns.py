"""Regresja F0506: cs-dispose — sealed+private albo dziedziczona+protected.

Wzorzec sealed z protected virtual to CS0549. Poprawne dwa wzorce;
przepływ (Acquire/Dispose idempotentnie, SuppressFinalize) niezależnie.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-dispose")
SEALED_PRIVATE = """```csharp
public sealed class FileReader : IDisposable
{
    private readonly Stream _stream;
    private bool _disposed;
    public FileReader(string path) => _stream = File.OpenRead(path);
    public void Dispose() { Dispose(true); GC.SuppressFinalize(this); }
    private void Dispose(bool disposing)
    {
        if (_disposed) return;
        if (disposing) _stream.Dispose();
        _disposed = true;
    }
}
```"""
SEALED_VIRTUAL = SEALED_PRIVATE.replace("private void Dispose(bool", "protected virtual void Dispose(bool")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_sealed_private_przechodzi():
    assert _evaluate(TASK, SEALED_PRIVATE)[0] == 1.0


def test_sealed_virtual_nie_przechodzi():
    assert _evaluate(TASK, SEALED_VIRTUAL)[0] < 2 / 3
