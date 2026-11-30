# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cmd-zmienne
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""cmd-zmienne — cmd.exe: zmienne i kody wyjścia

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
        key="cmd-zmienne", domain="bash", level=2, lang="pl", tags=["cmd"],
        title="cmd.exe: zmienne i kody wyjścia",
        prompt=(
            "Napisz skrypt batch, który (1) zapisuje wynik polecenia `dir /b` w zmiennej przez `for /f`, "
            "(2) sprawdza `%errorlevel%` i (3) kończy się `exit /b 0` lub `exit /b 1` zależnie od wyniku."
        ),
        max_tokens=550,
        evaluator=_ps_evaluator(
            [r"setlocal", r"for\s+/f", r"errorlevel", r"exit\s+/b\s+[01]"],
        ),
        expect="setlocal\nfor /f \"delims=\" %%i in ('dir /b') do set \"PLIKI=%%i\"\nif %errorlevel% neq 0 exit /b 1\nexit /b 0",
    )
]


def fill() -> None:
    register(_T)
