"""pwsh-erroraction — PowerShell: obsługa błędów i tryb ścisły

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _ps_evaluator(required: list[str], forbidden: list[str] | None = None):
    req = [re.compile(p, re.I | re.S) for p in required]
    forb = [re.compile(p, re.I | re.S) for p in (forbidden or [])]

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        if not body.strip():
            return 0.0, "pusta odpowiedź"
        missing = [rx.pattern for rx in req if not rx.search(body)]
        bad = [rx.pattern for rx in forb if rx.search(body)]
        # Kryterium „nie używa X" jest PRAWDZIWE o dowolnym tekście, więc sam brak
        # zakazanego wzorca nagradzał odpowiedzi bez treści („42" dostawało 0,20,
        # mimo że żadnego wymagania nie spełniało). Punkty za zakazane wzorce
        # przyznajemy TYLKO proporcjonalnie do spełnionych wymagań.
        total = len(req) + len(forb)
        trafione_req = len(req) - len(missing)
        if req and trafione_req == 0:
            return 0.0, ("brak: " + "; ".join(m[:36] for m in missing))
        got = trafione_req + (len(forb) - len(bad))
        return (got / total if total else 0.0), (
            ("ok" if not missing and not bad else "")
            + ("; brak: " + "; ".join(m[:36] for m in missing) if missing else "")
            + ("; niedozwolone: " + "; ".join(b[:36] for b in bad) if bad else "")
        )

    return _ev

_T: list[Task] = [
    Task(
        key="pwsh-erroraction", domain="bash", difficulty=3, lang="pl", tags=["powershell"],
        title="PowerShell: obsługa błędów i tryb ścisły",
        prompt=(
            "Napisz krótki skrypt PowerShell, który (1) ustawia `$ErrorActionPreference = 'Stop'`, "
            "(2) używa `try/catch/finally`, (3) w `catch` zapisuje `$_.Exception.Message` i zwraca kod "
            "wyjścia 1 (`exit 1`)."
        ),
        max_tokens=400,
        evaluator=_ps_evaluator(
            [r"\$ErrorActionPreference\s*=\s*['\"]Stop", r"\btry\b", r"\bcatch\b", r"\bfinally\b", r"exit\s+1"],
        ),
        expect="ErrorActionPreference=Stop, try/catch/finally, exit 1",
    )
]


def fill() -> None:
    register(_T)
