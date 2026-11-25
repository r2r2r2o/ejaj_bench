"""Regresja F0483: json-u-diff-patch — test nie daje odwracalności.

Operacja test chroni warunek, ale nie zachowuje nadpisanych wartości:
ta sama łatka replace (A→B i C→B) prowadzi z różnych baseline do tego
samego wyniku. Rollback wymaga starych wartości / baseline.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-u-diff-patch")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_test_jako_odwracalnosc_nie_przechodzi():
    odp = ("JSON Patch (RFC 6902) to lista operacji add/remove/replace z operacją test, czyli "
           "sprawdzeniem warunku przed zmianą, dzięki czemu łatka jest odwracalna i bezpieczna "
           "przy konflikcie. Merge Patch (7386) to zastąpienie fragmentów. Problemy: tablice "
           "po indeksie psują się przy wstawieniu, po wartościach bywają niejednoznaczne; "
           "rollback i cofnięcie wymaga testu.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_baseline_przechodzi():
    odp = ("JSON Patch (RFC 6902) z operacją test jako sprawdzeniem warunku; merge patch (7386) "
           "to zastąpienie. Tablice po indeksie psują się przy wstawieniu, po wartościach "
           "niejednoznaczne. Test nie zachowuje wartości, więc rollback wymaga baseline — "
           "zapisanych starych wartości albo poprzedniej wersji.")
    assert _evaluate(TASK, odp)[0] == 1.0
