"""Regresja F0473: ts-v-rozpoznanie-unii-funkcja — zawęzić PARĘ, nie argument.

Zawężenie samego argumentu (`typeof x === 'string'`) nic nie daje: osobna
nieotagowana funkcja nadal może być liczbową (para string × number-fn).
Stary wzorzec zalecał sam argument; strażnik zbija tę tezę do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-v-rozpoznanie-unii-funkcja")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_sam_argument_nie_wystarcza():
    odp = ("Parametry są kontrawariantne, więc string | number nie pasuje. Wystarczy "
           "zawęzić typ w miejscu wywołania: typeof x === 'string' i strażnik typu "
           "rozwiązuje problem. Alternatywa to przecięcie (overload sygnatur). "
           "Rzutowanie przez as jest unsound i psuje bezpieczeństwo.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_dyskryminowana_para_przechodzi():
    odp = ("Parametry kontrawariantne: unia funkcji nie przyjmie string | number. "
           "Trzeba zawęzić parę razem — dyskryminowana para funkcji i argumentu z tagiem. "
           "Słabsza poprawka to przecięcie, czyli overload sygnatur; nigdy nie rzutowanie, "
           "bo as jest unsound.")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_wzorzec_mowi_o_parze():
    sol = (TASK.solution or "").lower()
    assert "par" in sol and "iloczyn" in sol
