"""Regresja F0513: cs-h-string-vs-rozmiar — Rune to skalar, nie grafem.

Liczenie runów nie daje widocznych znaków (emoji z modyfikatorami to
kilka runów). Tylko StringInfo/elementy graficzne; runes-only do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-h-string-vs-rozmiar")
RUNES_ONLY = ("string.Length liczy jednostki UTF-16 (code units), a znak spoza BMP zajmuje "
              "parę surrogatów. Poprawnie: wyliczyć runy (Rune) — każdy Rune to jeden znak.")
GRAPHEMES = ("string.Length liczy jednostki UTF-16 (code units), a znak spoza BMP zajmuje "
             "parę surrogatów. Poprawnie liczyć elementy graficzne przez "
             "StringInfo.LengthInTextElements — jeden grapheme to czasem kilka skalarów.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_runes_only_nie_przechodzi():
    assert _evaluate(TASK, RUNES_ONLY)[0] < 2 / 3


def test_graphemes_przechodzi():
    assert _evaluate(TASK, GRAPHEMES)[0] == 1.0
