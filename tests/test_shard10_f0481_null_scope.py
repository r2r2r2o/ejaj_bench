"""Regresja F0481: json-v-merge-patch-null — null usuwa tylko pole w łatce.

Stara reguła („null nigdy nie ustawia wartości, to zawsze usunięcie klucza”)
była za szeroka: null na root zastępuje cały dokument, a w tablicy-podmianie
zostaje elementem. Strażnik zbija absolutną tezę do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-v-merge-patch-null")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_absolutna_regula_nie_przechodzi():
    odp = ("Patch przetwarzamy rekurencyjnie, klucz po kluczu. Zagnieżdżony obiekt łączy się: "
           'x ustawione na null usuwa klucz, a "y" pozostaje 2. Tablica to wartość atomowa — '
           'array zostaje całkowicie zastąpiony. Powstaje nowy klucz "c": 5. Uwaga: null nigdy '
           "nie ustawia wartości null — to zawsze usunięcie klucza.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_zakresowa_regula_przechodzi():
    odp = ("Patch rekurencyjnie łączy zagnieżdżone obiekty: x na null usuwa klucz, "
           '"y" zostaje 2. Tablica zastępowana całkowicie. Nowy klucz "c": 5. '
           "Null usuwa tylko jako wartość pola w obiekcie łatki — na root zastępuje "
           "cały dokument, a w tablicy zostaje elementem.")
    assert _evaluate(TASK, odp)[0] == 1.0
