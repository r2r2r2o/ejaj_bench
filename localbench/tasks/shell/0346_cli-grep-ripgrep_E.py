"""cli-grep-ripgrep — CLI: wyszukiwanie w kodzie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _rg(text: str) -> tuple[float, str]:
    body = text or ""
    checks = {
        "rg": "rg " in body or body.strip().startswith("rg"),
        "glob py": "*.py" in body or "-t py" in body,
        "wykluczenie venv": "venv" in body,
        "TODO/FIXME": "todo" in body.lower() and "fixme" in body.lower(),
        "numery linii": "-n" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="cli-grep-ripgrep", domain="bash", difficulty=2, lang="pl",
        title="CLI: wyszukiwanie w kodzie",
        prompt=(
            "Napisz polecenie `rg` (ripgrep), które znajdzie w katalogu `src/` wszystkie wystąpienia "
            "`TODO:` lub `FIXME:` w plikach `.py`, pokaże numery linii, pominie katalog `venv` i wypisze "
            "tylko policzone wystąpienia per plik."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _rg(text),
        expect="rg -n -g '*.py' -g '!venv' -e 'TODO:|FIXME:' --count-matches src/",
    )
]


def fill() -> None:
    register(_T)
