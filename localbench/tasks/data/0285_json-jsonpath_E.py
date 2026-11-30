# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-jsonpath
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""json-jsonpath — JSONPath: wybór danych

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import json

ORDERS_JSON = {
    "orders": [
        {"id": 1, "status": "paid", "items": [{"sku": "A1", "qty": 2, "price": 10.5}]},
        {"id": 2, "status": "refunded", "items": [{"sku": "B2", "qty": 1, "price": 99.0}]},
        {"id": 3, "status": "paid", "items": [{"sku": "A1", "qty": 1, "price": 10.5},
                                              {"sku": "C3", "qty": 4, "price": 2.0}]},
    ]
}

def _jsonpath(text: str) -> tuple[float, str]:
    import re as _re

    raw = text or ""
    # Wyrażenie spod etykiety (format) albo cała odpowiedź.
    m = _re.search(r"JSONPath\s*:\s*(.+)", raw, _re.I | _re.S)
    expr = (m.group(1).strip().splitlines()[0] if m else raw).strip(" `")
    nospace = expr.replace(" ", "")
    lowered = nospace.lower()
    filtr_kropka = bool(_re.search(r"@\.status\s*==\s*['\"]paid['\"]", expr, _re.I))
    filtr_nawias = bool(_re.search(r"@\[['\"]status['\"]\]\s*==\s*['\"]paid['\"]", expr, _re.I))
    checks = {
        # uwaga: napis „status=paid" to PODCIĄG „status==paid", więc trzeba sprawdzać
        # w kolejności od najdłuższego — inaczej `status=='paid'` nie jest tu łapane
        # F0477: RFC 9535 wymaga `==`; pojedyncze `=` to błąd dialektu.
        "filtr statusu == paid": filtr_kropka or filtr_nawias,
        "items": "items" in lowered,
        "wszystkie elementy [*]": "[*]" in nospace,
        # „sku na końcu" = koniec WYRAŻENIA, nie całej odpowiedzi: wzorzec ma po nim
        # jeszcze zdanie wyjaśnienia, przez co poprawna odpowiedź dostawała 0,80.
        # Po sku nie może być dalszej składni (. lub [); wyjaśnienie słowne może.
        "sku na końcu": bool(_re.search(r"\.\s*sku\b(?![\s]*[\.\[])|"
                                        r"\['sku'\](?![\s]*[\.\[])|"
                                        r'\["sku"\](?![\s]*[\.\[])', expr, _re.I)),
        "$ na początku": expr.startswith("$.") or expr.startswith("$["),
    }
    score = sum(checks.values()) / len(checks)
    # Pojedyncze `=` w filtrze (nie-RFC) tnie do 0.5, choćby reszta grała.
    if _re.search(r"status\s*=(?!=)|@\[['\"]status['\"]\]\s*=(?!=)", expr):
        score = min(score, 0.5)
        checks["pojedyncze = (nie-RFC)"] = False
    return round(score, 2), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="json-jsonpath", domain="json", level=2, lang="pl",
        title="JSONPath: wybór danych",
        prompt=(
            "Masz dokument JSON:\n```json\n" + json.dumps(ORDERS_JSON, ensure_ascii=False, indent=2) + "\n```\n"
            "Napisz wyrażenie **JSONPath**, które zwróci `sku` wszystkich pozycji z zamówień o statusie `paid`.\n"
            "Format: `JSONPath: <wyrażenie>`."
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _jsonpath(text),
        expect="$.orders[?(@.status=='paid')].items[*].sku",
    )
]


def fill() -> None:
    register(_T)
