# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-stringbuilder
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
"""cs-stringbuilder — Wydajne składanie stringów

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _cs_stringbuilder_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0500: AppendJoin na pustym builderze poprawnie daje pusty wynik —
    # pętla i jawny guard nie są wtedy wymagane (separator tak).
    body = text or ''
    if re.search(r'\.AppendJoin\s*\(', body, re.I):
        return cs_static(
            required=['new\\s+StringBuilder\\s*\\(', '\\.AppendJoin\\s*\\(\\s*[\'\"],[\'\"]',
                      '\\.ToString\\s*\\(\\s*\\)'],
            forbidden=['\\+\\=\\s*\"', 'ToString\\(\\)\\s*\\.TrimEnd'],
        )(text, reference)
    return cs_static(
        required=['new\\s+StringBuilder\\s*\\(', '\\.Append\\w*\\s*\\(',
                  '\\.ToString\\s*\\(\\s*\\)', 'foreach|for\\s*\\('],
        required_any=['Length\\s*==\\s*0|Count\\s*==\\s*0|numbers\\.Length\\s*==\\s*0'],
        forbidden=['\\+\\=\\s*\"', 'ToString\\(\\)\\s*\\.TrimEnd'],
    )(text, reference)

CS_ONLY = "Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="cs-stringbuilder", domain="csharp", level=1, lang="pl",
        title="Wydajne składanie stringów",
        prompt=(
            "Napisz metodę `string JoinNumbers(int[] numbers)`, która zwraca liczby rozdzielone przecinkiem. "
            "Wymóg: użyj `StringBuilder` (nie konkatenacji w pętli) i obsłuż pustą tablicę.\n" + CS_ONLY
        ),
        max_tokens=600, kind="cs",
        evaluator=_cs_stringbuilder_static,
        solution="""
public static string JoinNumbers(int[] numbers)
{
    if (numbers.Length == 0) return string.Empty;
    var sb = new StringBuilder();
    for (int i = 0; i < numbers.Length; i++)
    {
        if (i > 0) sb.Append(',');
        sb.Append(numbers[i]);
    }
    return sb.ToString();
}
""",
        expect="""
public static string JoinNumbers(int[] numbers)
{
    if (numbers.Length == 0) return string.Empty;
    var sb = new StringBuilder();
    for (int i = 0; i < numbers.Length; i++)
    {
        if (i > 0) sb.Append(',');
        sb.Append(numbers[i]);
    }
    return sb.ToString();
}
""",
    )
]


def fill() -> None:
    register(_T)
