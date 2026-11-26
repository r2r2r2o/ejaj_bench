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
        key="cs-stringbuilder", domain="csharp", difficulty=1, lang="pl",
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
        expect="StringBuilder bez konkatenacji",
    )
]


def fill() -> None:
    register(_T)
