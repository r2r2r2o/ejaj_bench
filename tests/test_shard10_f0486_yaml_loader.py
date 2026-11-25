"""Regresja F0486: yaml-safe-load — pin PyYAML 6, SafeLoader vs FullLoader, limity.

Niejawny domyślny Loader to przeszłość (od wersji 6 brak Loader to TypeError).
Wzorzec rozróżnia SafeLoader (tylko proste typy) od FullLoader (rozszerzone)
i dokłada politykę zasobów przeciw rozwinięciu aliasów.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("yaml-safe-load")
STARY = "yaml.load może tworzyć obiekty Pythona; safe_load = tylko typy; billion laughs = rozwinięcie aliasów"


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_stary_bez_wersji_i_limitow_nie_przechodzi():
    assert _evaluate(TASK, STARY)[0] < 2 / 3


def test_wzorzec_pinuje_wersje_i_loader():
    sol = (TASK.solution or "").lower()
    assert "wersji 6" in sol and "typeerror" in sol


def test_wzorzec_rozroznia_loadery_i_limity():
    sol = (TASK.solution or "").lower()
    assert "safeloader" in sol and "fullloader" in sol
    assert "limit" in sol and "alias" in sol
