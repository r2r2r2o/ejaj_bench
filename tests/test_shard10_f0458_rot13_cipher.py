"""Regresja F0458: crypto-rot13 — szyfrogram jest punktowany, nie tylko wyjaśnienie.

Stary ewaluator sprawdzał wyłącznie wyjaśnienie („bez klucza", „nie szyfr"),
więc dowolny błędny szyfrogram (np. „Uryyc") dawał 1.0.
Nowy: ROT13('Hello') to dokładnie 'Uryyb' (case-sensitive) + wyjaśnienie.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-rot13")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_bledny_szyfrogram_nie_przechodzi():
    odp = ("ROT13: Uryyc — to tylko podstawienie bez klucza (trywialnie odwracalne), "
           "więc nie daje żadnej poufności.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_wielkosc_liter_znaczy():
    # ROT13('Hello') to 'Uryyb', nie 'URYYB' ani 'uryyb'.
    for zly in ("ROT13: URYYB — bez klucza, trywialnie odwracalne, brak poufności.",
                "ROT13: uryyb — bez klucza, trywialnie odwracalne, brak poufności."):
        assert _evaluate(TASK, zly)[0] < 2 / 3, zly


def test_poprawny_szyfrogram_bez_wyjasnienia_za_malo():
    assert _evaluate(TASK, "ROT13: Uryyb")[0] < 2 / 3


def test_parafraza_wzorcowa_przechodzi():
    odp = "ROT13: Uryyb. To nie szyfrowanie, bo nie ma klucza — każdy odwróci podstawienie."
    assert _evaluate(TASK, odp)[0] == 1.0


def test_pusta_odpowiedz_zero():
    assert _evaluate(TASK, "")[0] == 0.0
