# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-thread-safe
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
"""cs-thread-safe — Współbieżność: thread-safe licznik

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _cs_counter_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0503: dysjunkcja strategii — Interlocked (atomowo) albo lock
    # na OBU ścieżkach (Increment i Value) z TYM SAMYM monitorem.
    # `++` w spójnym locku jest legalne; goły/połówkowy lock nie.
    body = text or ''
    locks = re.findall(r'lock\s*\(\s*(\w+)\s*\)', body)
    lock_spojny = len(locks) >= 2 and len(set(locks)) == 1
    if lock_spojny:
        return cs_static(
            required=['lock\\s*\\(\\s*\\w+\\s*\\)', '(private|internal)\\s+\\w*int\\s+_\\w+',
                      'public\\s+int\\s+Value', 'void\\s+Increment\\s*\\(\\s*\\)'],
        )(text, reference)
    out = cs_static(
        required=['Interlocked\\.\\w+\\s*\\(\\s*ref\\s+\\w+', '(private|internal)\\s+\\w*int\\s+_\\w+',
                  'public\\s+int\\s+Value', 'void\\s+Increment\\s*\\(\\s*\\)'],
        required_any=['Volatile\\.Read', 'Interlocked\\.CompareExchange', 'lock\\s*\\(\\s*\\w+\\s*\\)'],
        forbidden=['_value\\s*\\+\\+\\s*;', '_value\\s*\\+=\\s*1\\s*;'],
    )(text, reference)
    if re.search(r'Interlocked\.\w+\s*\(\s*ref\s+\w+', body) is None:
        return min(out[0], 0.5), out[1] + ' | ani Interlocked, ani spójny lock'
    return out

CS_ONLY = "Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="cs-thread-safe", domain="csharp", level=3, lang="pl",
        title="Współbieżność: thread-safe licznik",
        prompt=(
            "Napisz klasę `Counter` z metodą `void Increment()` i `int Value { get; }`, bezpieczną "
            "wielowątkowo. Użyj `Interlocked` lub `lock` — nie `volatile int++`. Wyjaśnij w komentarzu, "
            "dlaczego `counter++` nie jest atomowe.\n" + CS_ONLY
        ),
        max_tokens=1000, kind="cs",
        evaluator=_cs_counter_static,
        solution="""
public sealed class Counter
{
    private int _value;
    // i++ to odczyt, inkrementacja i zapis — trzy operacje, które mogą się przeplatać.
    public void Increment() => Interlocked.Increment(ref _value);
    public int Value => Volatile.Read(ref _value);
}
""",
        expect="""
public sealed class Counter
{
    private int _value;
    // i++ to odczyt, inkrementacja i zapis — trzy operacje, które mogą się przeplatać.
    public void Increment() => Interlocked.Increment(ref _value);
    public int Value => Volatile.Read(ref _value);
}
""",
    )
]


def fill() -> None:
    register(_T)
