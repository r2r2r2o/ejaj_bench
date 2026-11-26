"""test_2100_sealed_private_przechodzi — wyodrębnione z tests/test_shard10_f0506_dispose_patterns.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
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


def test_sealed_private_przechodzi():
    assert _evaluate(TASK, SEALED_PRIVATE)[0] == 1.0

