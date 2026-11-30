# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-async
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
"""cs-async — async/await i ConfigureAwait

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _cs_async_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0496: sam precheck (ThrowIfCancellationRequested) to za mało — token
    # musi dotrzeć do wiszącego I/O (2-argumentowe wywołanie HTTP).
    body = text or ''
    wired = re.search(r'GetStringAsync\s*\(\s*\w+\s*,\s*\w+\s*\)', body, re.I)
    wired = wired or re.search(r'GetAsync\s*\(\s*\w+\s*,\s*\w+\s*\)', body, re.I)
    wired = wired or re.search(r'SendAsync\s*\(', body, re.I)
    base = cs_static(
        required=['async\\s+Task<string>\\s+\\w+\\s*\\(', 'return\\s+await\\s+',
                  '\\.ConfigureAwait\\s*\\(\\s*false\\s*\\)', 'static\\s+async|public\\s+async'],
        required_any=['GetStringAsync\\s*\\(\\s*\\w+\\s*,\\s*\\w+\\s*\\)',
                      'GetAsync\\s*\\(\\s*\\w+\\s*,\\s*\\w+\\s*\\)',
                      'ThrowIfCancellationRequested'],
        forbidden=['\\.Result\\b', '\\.Wait\\s*\\(', 'async\\s+void'],
    )(text, reference)
    if not wired:
        return min(base[0], 0.5), base[1] + ' | token nie dociera do wiszącego I/O'
    return base

CS_ONLY = "Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="cs-async", domain="csharp", level=3, lang="pl",
        title="async/await i ConfigureAwait",
        prompt=(
            "Napisz asynchroniczną metodę `Task<string> GetDataAsync(HttpClient client, string url, "
            "CancellationToken ct)`, która pobiera zawartość URL i zwraca ją jako string, z obsługą anulowania "
            "i prawidłowym `ConfigureAwait(false)`.\n" + CS_ONLY
        ),
        max_tokens=700, kind="cs",
        evaluator=_cs_async_static,
        solution="""
public static async Task<string> GetDataAsync(HttpClient client, string url, CancellationToken ct)
{
    return await client.GetStringAsync(url, ct).ConfigureAwait(false);
}
""",
        expect="""
public static async Task<string> GetDataAsync(HttpClient client, string url, CancellationToken ct)
{
    return await client.GetStringAsync(url, ct).ConfigureAwait(false);
}
""",
    )
]


def fill() -> None:
    register(_T)
