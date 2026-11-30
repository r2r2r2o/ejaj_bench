# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-dispose
# verifier_kind=exec
# execution_requirement=if_cs_compile
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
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
        key="cs-dispose", domain="csharp", level=2, lang="pl",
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
        expect="""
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
    )
]


def fill() -> None:
    register(_T)
