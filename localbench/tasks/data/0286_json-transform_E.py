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
        key="json-transform", domain="json", difficulty=2, lang="pl",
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
        expect="A1=31.5, B2=99.0, C3=8.0",
    )
]


def fill() -> None:
    register(_T)
