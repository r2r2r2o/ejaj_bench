"""instr-format-tabela — Ścisły format markdown

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _eval_markdown_table(text: str) -> tuple[float, str]:
    import re
    lines = [line.strip() for line in (text or '').strip().splitlines() if line.strip()]
    if len(lines) != 5:
        return 0.0, "wymagany nagłówek, separator i dokładnie trzy wiersze"
    def cells(line):
        if not line.startswith('|') or not line.endswith('|'):
            return []
        return [cell.strip() for cell in line[1:-1].split('|')]
    rows = [cells(line) for line in lines]
    if any(len(row) != 2 for row in rows):
        return 0.0, "wymagane dokładnie dwie kolumny"
    if [c.casefold() for c in rows[0]] != ['narzędzie', 'zastosowanie']:
        return 0.0, "niepoprawny nagłówek"
    if not all(re.fullmatch(r':?-{3,}:?', c) for c in rows[1]):
        return 0.0, "niepoprawny separator tabeli"
    names = [r[0].casefold() for r in rows[2:]]
    if sorted(names) != ['docker', 'git', 'pytest'] or any(not r[1] for r in rows[2:]):
        return 0.0, "wymagane wiersze git, docker i pytest z zastosowaniami"
    return 1.0, "wymiary i nazwy wierszy poprawne"

_T: list[Task] = [
    Task(
        key="instr-format-tabela", domain="instrukcje", difficulty=2,
        title="Ścisły format markdown",
        prompt=(
            "Zwróć markdownową tabelę z dokładnie 2 kolumnami: `Narzędzie` i `Zastosowanie`, "
            "z 3 wierszami danych: git, docker, pytest. Bez tekstu poza tabelą."
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_markdown_table(text),
        expect="| Narzędzie | Zastosowanie |\n|---|---|\n| git | kontrola wersji |\n| docker | konteneryzacja |\n| pytest | testy jednostkowe |",
    )
]


def fill() -> None:
    register(_T)
