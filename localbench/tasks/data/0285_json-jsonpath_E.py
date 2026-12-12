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

import json
import re

from localbench.tasks import Task, register

ORDERS_JSON = {
    "orders": [
        {"id": 1, "status": "paid", "items": [{"sku": "A1", "qty": 2, "price": 10.5}]},
        {"id": 2, "status": "refunded", "items": [{"sku": "B2", "qty": 1, "price": 99.0}]},
        {"id": 3, "status": "paid", "items": [{"sku": "A1", "qty": 1, "price": 10.5},
                                              {"sku": "C3", "qty": 4, "price": 2.0}]},
    ]
}

def _member(name: str) -> str:
    return rf"""(?:\.{name}\b|\[\s*(?:'{name}'|"{name}")\s*\])"""


_STATUS = rf'@\s*{_member("status")}'
_PAID = r"""(?:'paid'|"paid")"""
_EQUALITY = rf'(?:{_STATUS}\s*==\s*{_PAID}|{_PAID}\s*==\s*{_STATUS})'
_ORDERS = rf'\$\s*{_member("orders")}\s*\[\s*\?\s*(?:{_EQUALITY}|\(\s*{_EQUALITY}\s*\))\s*\]'
_ITEMS = rf'{_member("items")}\s*(?:\.\*|\[\s*(?:\*|0?\s*:\s*(?::\s*1\s*)?)\])\s*{_member("sku")}'
_PATH = re.compile(rf'{_ORDERS}\s*{_ITEMS}')
_FILTER_PREFIX = re.compile(_ORDERS)
_ITEM_SUFFIX = re.compile(rf'{_ITEMS}$')
_LABEL = re.compile(r'^[ \t]*JSONPath[ \t]*:[ \t]*(.+)$', re.I | re.M)


def _jsonpath(text: str) -> tuple[float, str]:
    # Znak `$` jest składnią JSONPath, a nie znacznikiem wzoru matematycznego.
    body = re.sub(r'(?m)^[ \t]*```[\w+-]*[ \t]*$', '', text or '')
    body = body.replace('`', '').replace('**', '').strip()
    declared = _LABEL.findall(body)
    expressions = [re.split(r'\s+[–—]\s+', part, maxsplit=1)[0].strip()
                   for part in declared or [body]]
    if all(_PATH.fullmatch(expr) for expr in expressions):
        return 1.0, 'filtr opłaconych zamówień i sku wszystkich ich pozycji'
    if len(expressions) == 1 and (_FILTER_PREFIX.match(expressions[0]) or _ITEM_SUFFIX.search(expressions[0])):
        return 0.5, 'poprawny filtr lub wybór pozycji, ale nie pełna ścieżka'
    return 0.0, 'brak poprawnej części ścieżki albo sprzeczne wyrażenia'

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
