"""rest-status-codes — REST: dobór kodów odpowiedzi

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _status_codes(text: str) -> tuple[float, str]:
    """F0488: kody wiązane z ETYKIETOWANYMI przypadkami, nie z kolejnością.

    Stare `matches(201.*(400|422).*(400|422)...)` pozwalało na 422 przy
    niepoprawnym JSON — a 422 zakłada poprawną składniowo treść (walidacja
    semantyczna PO udanym parsowaniu). Tu: slot JSON przyjmuje tylko 400,
    jawne 422 w tym slocie tnie do 0.5.
    """
    from localbench.util import fold_diacritics

    def _slot(label: str) -> str:
        lab = fold_diacritics(label.lower())
        if "uwierzyteln" in lab or "auth" in lab:
            return "auth"
        if "pol" in lab or "wymagan" in lab:  # pole/pola/polu…
            return "pole"
        if "json" in lab or "niepoprawny" in lab or "skladni" in lab:
            return "json"
        if "konflikt" in lab or "duplikat" in lab:
            return "konflikt"
        if "limit" in lab or "przekrocz" in lab or "throttl" in lab or "ratelimit" in lab:
            return "limit"
        if "sukces" in lab or "success" in lab or "ok" in lab:
            return "sukces"
        return ""

    oczekiwane = {"sukces": {201}, "pole": {400, 422}, "json": {400},
                  "konflikt": {409}, "auth": {401}, "limit": {429}}
    dane: dict[str, int] = {}
    for m in re.finditer(r"([^:,\n]{2,40}?):\s*(\d{3})", text or ""):
        slot = _slot(m.group(1))
        if slot and slot not in dane:
            dane[slot] = int(m.group(2))
    traf = {s: (dane.get(s) in dozw) for s, dozw in oczekiwane.items()}
    score = sum(traf.values()) / len(oczekiwane)
    if dane.get("json") == 422:
        score = min(score, 0.5)  # 422 wymaga poprawnej składni
    notes = [f"{s}={dane.get(s, '?')}({'ok' if ok else 'NIE'})" for s, ok in traf.items()]
    return round(score, 2), " | ".join(notes)

_T: list[Task] = [
    Task(
        key="rest-status-codes", domain="rest", difficulty=2, lang="pl",
        title="REST: dobór kodów odpowiedzi",
        prompt=(
            "Dla operacji `POST /invoices` wskaż kod sukcesu i kod dla: brak pola wymaganego, niepoprawny JSON, "
            "konflikt (duplikat numeru), brak uwierzytelnienia i przekroczenie limitu. "
            "Format: `sukces: XXX, brak pola: XXX, ...`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _status_codes(text),
        expect="201 / 400 lub 422 / 400 / 409 / 401 / 429",
    )
]


def fill() -> None:
    register(_T)
