"""Regresja F0484: json-v-duze-liczby — ciągłość, nie „wszystkie tracą".

Powyżej 2^53 znika CIĄGŁOŚĆ dokładnych całkowitych, ale większe parzyste
(2^53+2, 2^54) nadal są dokładne. Świadkowie: 9007199254740993 traci,
9007199254740994 nie.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-v-duze-liczby")


def test_swiadkowie():
    assert float(9007199254740993) == 9007199254740992.0  # nieparzysta traci
    assert float(2 ** 53 + 2) == 2 ** 53 + 2  # parzysta dokładna
    assert float(2 ** 54) == 2 ** 54


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_teza_wszystkie_traca_nie_przechodzi():
    odp = ("To nie jest błąd serializacji: specyfikacja JSON nie rozróżnia liczb, a JS trzyma je "
           "jako double IEEE 754, gdzie wszystkie całkowite powyżej 2^53 tracą precyzję i się "
           "zaokrąglają. Rozwiązanie: identyfikatory jako string w cudzysłowach (ciąg znaków), "
           "konwersja na BigInt dopiero potem.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_wzorzec_mowi_o_ciaglosci():
    assert "ciągło" in (TASK.solution or "").lower()
