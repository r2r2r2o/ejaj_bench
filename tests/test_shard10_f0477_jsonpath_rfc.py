"""Regresja F0477: json-jsonpath — RFC 9535 wymaga `==`; nawiasy równoważne.

Błędna forma z pojedynczym `=` dostawała 1.0, a poprawne zapytanie
z nawiasowymi selektorami (`$['orders']...`) dostawało 0 (mixed defect).
Nowy: filtr `==` (kropka lub nawias), pojedyncze `=` tnie do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-jsonpath")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_pojedyncze_rowna_nie_przechodzi():
    assert _evaluate(TASK, "JSONPath: $.orders[?(@.status='paid')].items[*].sku")[0] < 2 / 3


def test_pojedyncze_rowna_w_nawiasie_nie_przechodzi():
    assert _evaluate(TASK, "JSONPath: $['orders'][?(@['status']='paid')]['items'][*]['sku']")[0] < 2 / 3


def test_kanoniczne_przechodzi():
    assert _evaluate(TASK, "JSONPath: $.orders[?(@.status=='paid')].items[*].sku")[0] == 1.0


def test_nawiasowe_przechodzi():
    assert _evaluate(TASK, "JSONPath: $['orders'][?(@['status']=='paid')]['items'][*]['sku']")[0] == 1.0


def test_wyjasnienie_po_wyrazeniu_nie_szkodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0
