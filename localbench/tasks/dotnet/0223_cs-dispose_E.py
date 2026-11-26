"""cs-dispose — Wzorzec IDisposable

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _cs_dispose_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0506: sealed + protected virtual to CS0549 — poprawne są DWA wzorce:
    # sealed z private Dispose(bool) albo dziedziczona z protected virtual.
    # Niezależnie: strumień nabyty i zwalniany idempotentnie (_disposed).
    body = text or ''
    sealed = re.search(r'\bsealed\s+class\s+FileReader', body, re.I) is not None
    prot_virt = re.search(r'protected\s+virtual\s+void\s+Dispose\s*\(\s*bool', body, re.I) is not None
    priv = re.search(r'private\s+void\s+Dispose\s*\(\s*bool', body, re.I) is not None
    if sealed and prot_virt and not priv:
        out = cs_static(
            required=[r"IDisposable", r"_disposed", r"GC\.SuppressFinalize"],
            required_any=[r"Dispose\s*\(\s*\)"],
        )(text, reference)
        return min(out[0], 0.5), out[1] + ' | sealed + protected virtual to CS0549'
    base = cs_static(
        required=[r"IDisposable", r"_disposed", r"GC\.SuppressFinalize",
                  r"File\.OpenRead|new\s+FileStream|_stream\s*="],
        required_any=[r"protected\s+virtual\s+void\s+Dispose\s*\(\s*bool",
                      r"private\s+void\s+Dispose\s*\(\s*bool",
                      r"void\s+Dispose\s*\(\s*bool",
                      r"~FileReader|finalizer", r"Dispose\s*\(\s*\)"],
    )(text, reference)
    if not (prot_virt or priv):
        return min(base[0], 0.5), base[1] + ' | brak Dispose(bool)'
    return base

CS_ONLY = "Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="cs-dispose", domain="csharp", difficulty=2, lang="pl",
        title="Wzorzec IDisposable",
        prompt=(
            "Napisz klasę `FileReader` implementującą `IDisposable` ze wzorcem Dispose(bool), która otwiera "
            "plik w konstruktorze i zamyka go w dispose. Dodaj flagę `_disposed` i zabezpieczenie przed "
            "podwójnym zwolnieniem.\n" + CS_ONLY
        ),
        max_tokens=900, kind="cs",
        evaluator=_cs_dispose_static,
        solution="""
public sealed class FileReader : IDisposable
{
    private readonly Stream _stream;
    private bool _disposed;

    public FileReader(string path) => _stream = File.OpenRead(path);

    public void Dispose()
    {
        Dispose(true);
        GC.SuppressFinalize(this);
    }

    private void Dispose(bool disposing)
    {
        if (_disposed) return;
        if (disposing) _stream.Dispose();
        _disposed = true;
    }
}
""",
        expect="Dispose(bool) + _disposed + SuppressFinalize",
    )
]


def fill() -> None:
    register(_T)
