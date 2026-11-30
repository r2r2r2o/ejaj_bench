"""A25: JEDNA mapa ogrodzeń dla wzorca referencyjnego.

Do tej pory `tools/validate_tasks.py` i `v3/self_grade.py` trzymały dwie
kopie `_FENCES`/`FENCES` oraz dwie wersje reguł domenowych. Przy dodaniu
nowego `kind` jedna z nich mogła zacząć zwracać goły kod, a druga kod
w ogrodzeniu — cross-grade oceniałby wtedy inny wzorzec niż autotest.

Ten moduł jest jedynym właścicielem reguły. Nie importuje `tasks` ani
`quality`, więc może być używany przez rejestr, narzędzia i warstwę v3.
"""
from __future__ import annotations

from typing import Any

FENCES: dict[str, str] = {
    "code": "python", "sql": "sql", "cs": "csharp", "tf": "hcl",
    "ts": "ts", "js": "js", "c": "c", "cpp": "cpp",
    "java": "java", "postgres": "sql", "kotlin": "kotlin",
}
LOGO_DOMAINS = frozenset({"logo"})
BASH_DOMAINS = frozenset({"narzedzia", "linux", "bash", "narzedzia_os"})


def reference_solution(task: Any) -> str | None:
    """Wzorzec: `solution` w ogrodzeniu wg `kind`/domeny albo `expect`.

    Kolejność reguł jest zamrożona i wspólna dla autotestu (`validate_tasks`)
    oraz cross-grade (`self_grade`). Rozwiązanie już ogrodzone nie jest
    owijane powtórnie — inaczej `extract_code` nie znajdzie kodu.
    """
    sol = getattr(task, "solution", None)
    if not sol:
        return getattr(task, "expect", None)
    text = str(sol)
    if text.lstrip().startswith("```"):
        return text
    kind = getattr(task, "kind", "text")
    domain = getattr(task, "domain", "") or ""
    if kind in FENCES:
        return f"```{FENCES[kind]}\n{text}\n```"
    if domain in LOGO_DOMAINS:
        return f"```logo\n{text}\n```"
    if domain in BASH_DOMAINS:
        return f"```bash\n{text}\n```"
    # Zadanie tekstowe, ale wzorzec jest kodem (JS/regex/bash/funkcja).
    if "\n" in text and ("def " in text or "function " in text
                         or "=>" in text or text.lstrip().startswith("set ")):
        return f"```\n{text}\n```"
    return text
