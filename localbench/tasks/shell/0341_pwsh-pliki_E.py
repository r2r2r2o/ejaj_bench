"""pwsh-pliki — PowerShell: filtrowanie plików po dacie

Poziom E (easy). Plik wygenerowany w podziale P3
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
        key="pwsh-pliki", domain="bash", difficulty=2, lang="pl", tags=["powershell"],
        title="PowerShell: filtrowanie plików po dacie",
        prompt=(
            "Napisz polecenie PowerShell, które znajdzie w `C:\\logs` pliki `.log` starsze niż 30 dni "
            "i wypisze ich nazwy oraz rozmiar. Użyj `Get-ChildItem`, `Where-Object` i porównania z `(Get-Date).AddDays(-30)`."
        ),
        max_tokens=400,
        evaluator=_ps_evaluator(
            [r"Get-ChildItem", r"-Filter\s+\"?\*\.log", r"Where-Object|Where-Object|\?", r"AddDays\s*\(\s*-30\s*\)"],
            [r"Remove-Item"],
        ),
        expect="Get-ChildItem C:\\logs -Filter *.log | Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-30) }",
    )
]


def fill() -> None:
    register(_T)
