# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pwsh-procesy
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""pwsh-procesy — PowerShell: top procesy po pamięci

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
        key="pwsh-procesy", domain="bash", level=2, lang="pl", tags=["powershell"],
        title="PowerShell: top procesy po pamięci",
        prompt=(
            "Napisz polecenie PowerShell, które wypisze 5 procesów zużywających najwięcej pamięci "
            "(`Name`, `WS` w MB), posortowane malejąco. Użyj `Get-Process`, `Sort-Object` i `Select-Object`."
        ),
        max_tokens=300,
        evaluator=_ps_evaluator(
            [r"Get-Process", r"Sort-Object\s+WS\s+-Descending|Sort-Object\s+-Property\s+WS"],
            [r"\bwrite-host\b"],
        ),
        expect="Get-Process | Sort-Object WS -Descending | Select-Object -First 5 Name, WS",
    )
]


def fill() -> None:
    register(_T)
