"""Regresja F0464: CBC — XOR szyfrogramów NIE daje XOR jawnych.

Stary wzorzec twierdził, że „różnica dwóch szyfrogramów ujawnia RÓŻNICĘ
(XOR) bloków jawnych, bo IV się skraca" — to własność szyfrów
strumieniowych/CTR, nie CBC: szyfr blokowy E niszczy liniowość.
Strażnik reject_specific_claim zbija takie twierdzenie poniżej progu.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-v-iv-wielokrotny")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_teza_xor_szyfrogramow_zbita():
    odp = ("W CBC przy stałym IV ten sam jawny blok daje identyczny pierwszy blok "
           "szyfrogramu, więc różnica szyfrogramów ujawnia różnicę bloków jawnych, "
           "bo IV się skraca. Trzeba nowy IV za każdym razem.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_wzorzec_nie_zawiera_blednej_tezy():
    sol = (TASK.solution or "").lower()
    assert "iv się skraca" not in sol and "iv sie skraca" not in sol


def test_poprawne_wyjasnienie_prefiksu_przechodzi():
    odp = ("CBC: pierwszy blok to E(IV xor P1). Stały IV sprawia, że ten sam początek "
           "jawny daje identyczny początek szyfrogramu — widać wspólny prefiks. "
           "Dlatego IV musi być unikalny, nowy IV za każdym razem.")
    assert _evaluate(TASK, odp)[0] == 1.0
