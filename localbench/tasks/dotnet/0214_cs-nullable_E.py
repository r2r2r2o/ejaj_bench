# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-nullable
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
"""cs-nullable — Nullable reference types

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _cs_nullable_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0497: dwie strategie łączenia — Join/Where (wzorzec) albo guardy
    # z koalescencją i interpolacją; obie honorują 4 przypadki obecności.
    body = text or ''
    laczenie = (re.search(r'string\.Join', body, re.I) is not None
                or re.search(r'\$"', body) is not None
                or re.search(r'\+\s*" "\s*\+', body) is not None)
    base = cs_static(
        required=[r'string\?\s+first\s*,\s*string\?\s+last',
                  r'\.Trim\s*\(\s*\)',
                  r'IsNullOrWhiteSpace|IsNullOrEmpty|\.Where\s*\(|==\s*""|""\s*==|string\.Empty|\.Length\s*==\s*0\b',
                  r'static\s+string|public\s+string'],
        required_any=[r'string\.Join', r'\?\?.*\bif\b', r'Where\s*\(\s*\w+\s*=>', r'\$"'],
        forbidden=[r'first\s*==\s*null\s*\?\s*""\s*\+\s*last'],
    )(text, reference)
    if not laczenie:
        return min(base[0], 0.5), base[1] + ' | brak łączenia imion (Join/interpolacja)'
    return base

CS_ONLY = "Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="cs-nullable", domain="csharp", level=2, lang="pl",
        title="Nullable reference types",
        prompt=(
            "Napisz metodę `string FormatName(string? first, string? last)`, która zwraca imię i nazwisko "
            "rozdzielone spacją, pomija braki (null/whitespace) i zwraca pusty string, gdy oba są puste. "
            "Użyj nullable reference types i operatorów `?.` / `??` / `is not null`.\n" + CS_ONLY
        ),
        max_tokens=600, kind="cs",
        evaluator=_cs_nullable_static,
        solution="""
public static string FormatName(string? first, string? last)
{
    var parts = new[] { first?.Trim(), last?.Trim() }
        .Where(p => !string.IsNullOrWhiteSpace(p));
    return string.Join(' ', parts);
}
""",
        expect="""
public static string FormatName(string? first, string? last)
{
    var parts = new[] { first?.Trim(), last?.Trim() }
        .Where(p => !string.IsNullOrWhiteSpace(p));
    return string.Join(' ', parts);
}
""",
    )
]


def fill() -> None:
    register(_T)
