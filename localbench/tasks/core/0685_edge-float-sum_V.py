# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-float-sum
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
"""edge-float-sum — Edge case: suma pieniędzy bez błędów zmiennoprzecinkowych

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="edge-float-sum", domain="kod", level=5, lang="pl", tags=["edge"],
         python_require_decimal=True,
         title="Edge case: suma pieniędzy bez błędów zmiennoprzecinkowych",
         prompt=("Napisz funkcję `sum_money(values)`, która sumuje kwoty w złotych (stringi jak '10.55', '0.1'), "
                 "zwraca string z dwoma miejscami po przecinku i NIE ma błędu 0.1+0.2. Użyj `Decimal`.\n"
                 "Zwróć kod w ```python."),
         max_tokens=550, kind="code",
         test_code="""
def _test():
    assert sum_money(['0.10', '0.20']) == '0.30', sum_money(['0.10', '0.20'])
    assert sum_money(['10.55', '4.45']) == '15.00'
    assert sum_money([]) == '0.00'
    # Kwoty z jednym miejscem lub bez części ułamkowej oraz rząd wielkości,
    # przy którym suma we float gubi grosze.
    for values, expected in [
        (['0.1', '0.2'], '0.30'), (['0.1'], '0.10'), (['5'], '5.00'),
        (['0.05', '0.05', '0.05'], '0.15'),
        (['90071992547409.93', '0.01', '0.05'], '90071992547409.99'),
    ]:
        result = sum_money(values)
        assert isinstance(result, str) and result == expected, (values, result)
    print('PASS')

_test()
""",
         solution="""from decimal import Decimal


def sum_money(values):
    total = sum((Decimal(v) for v in values), Decimal('0'))
    return str(total.quantize(Decimal('0.01')))
""",
         expect="""from decimal import Decimal


def sum_money(values):
    total = sum((Decimal(v) for v in values), Decimal('0'))
    return str(total.quantize(Decimal('0.01')))
""",)
]


def fill() -> None:
    register(_T)
