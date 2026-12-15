# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-transform
# verifier_kind=exec
# execution_requirement=always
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
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""json-transform — Transformacja JSON (Python)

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

_T: list[Task] = [
    Task(
        key="json-transform", domain="json", level=2, lang="pl",
        title="Transformacja JSON (Python)",
        prompt=(
            "Napisz `total_by_sku(data)` zwracające dict `{sku: suma(qty*price)}` dla wszystkich zamówień.\n"
            "Test używa struktury:\n```json\n" + json.dumps(ORDERS_JSON, ensure_ascii=False) + "\n```\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=700, kind="code",
        test_code="""
import json
DATA = json.loads(open('orders.json').read())

def _test():
    r = total_by_sku(DATA)
    assert abs(r['A1'] - 31.5) < 1e-9, r
    assert abs(r['B2'] - 99.0) < 1e-9, r
    assert abs(r['C3'] - 8.0) < 1e-9, r
    assert len(r) == 3, r
    # karta 227: inne dane i pusta lista zamówień — wynik liczony, nie przepisany z przykładu
    other = {'orders': [{'id': 7, 'status': 'paid', 'items': [{'sku': 'Z9', 'qty': 3, 'price': 1.25},
                                                              {'sku': 'Y8', 'qty': 2, 'price': 4.0}]},
                        {'id': 8, 'status': 'cancelled', 'items': [{'sku': 'Z9', 'qty': 1, 'price': 1.25}]}]}
    r2 = total_by_sku(other)
    assert set(r2) == {'Z9', 'Y8'}, r2
    assert abs(r2['Z9'] - 5.0) < 1e-9 and abs(r2['Y8'] - 8.0) < 1e-9, r2
    assert total_by_sku({'orders': []}) == {}
    print('PASS')

_test()
""",
        data_files={"orders.json": json.dumps(ORDERS_JSON)},
        solution="""
def total_by_sku(data):
    out = {}
    for order in data['orders']:
        for item in order['items']:
            out[item['sku']] = out.get(item['sku'], 0) + item['qty'] * item['price']
    return out
""",
        expect="""
def total_by_sku(data):
    out = {}
    for order in data['orders']:
        for item in order['items']:
            out[item['sku']] = out.get(item['sku'], 0) + item['qty'] * item['price']
    return out
""",
    )
]


def fill() -> None:
    register(_T)
