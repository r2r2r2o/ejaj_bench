"""Regresja F0479: json-u-jsonpath — RFC 9535 to standard; `$..*` bez roota.

Stary wzorzec mówił o „braku standardu” i „propozycji RFC”, a `$..*`
opisany był z korzeniem. Poprawna odpowiedź (standard + potomkowie)
dostawała tylko 0.83.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-u-jsonpath")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_stara_teza_braku_standardu_nie_przechodzi():
    odp = ("a) $..c zwraca 1, 2, 3 — wszystkie wartości c rekurencyjnie. "
           "b) Descendant szuka w całym drzewie, a $.a.b[*].c to ścieżka dokładna. "
           "c) $..* zwraca każdy węzeł — skan całego drzewa, kosztowne. "
           "d) Brak standardu: istnieje propozycja RFC, ale implementacje różnią się dialektami.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_standard_i_potomkowie_przechodza():
    odp = ("a) $..c daje 1, 2, 3 — descendant rekurencyjnie na dowolnym poziomie. "
           "b) Ścieżka dokładna tylko w a.b. "
           "c) $..* zwraca wszystkich potomków poza korzeniem — skan całego drzewa, kosztowne. "
           "d) RFC 9535 to standard; starsze implementacje mają dialekty.")
    assert _evaluate(TASK, odp)[0] == 1.0
