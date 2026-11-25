"""Regresja F0459: crypto-baza64 — etykietowany token Base64 dekodowany ściśle.

Stare kw miało błędny token 'qwxh' (dekoduje się do innych bajtów niż 'Ala')
i ignorowało wielkość liter. Nowy: Base64 'Ala' to dokładnie QWxh —
token spod etykiety 'Base64:' musi dekodować się do b'Ala'.
"""
import base64

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-baza64")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_stary_bledny_token_qwxh_nie_przechodzi():
    # Świadek: QWXh to NIE 'Ala'.
    assert base64.b64decode("QWXh") != b"Ala"
    odp = "Base64: QWXh — to kodowanie (każdy może odkodować), nie szyfrowanie."
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_wielkosc_liter_znaczy():
    odp = "Base64: QWXH — to kodowanie (każdy może odkodować), nie szyfrowanie."
    assert base64.b64decode("QWXH") != b"Ala"
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_dowolny_token_z_wyjasnieniem_nie_przechodzi():
    odp = ("Base64: SGVsbG8s — Base64 samo w sobie nie zapewnia poufności, "
           "bo to kodowanie, nie szyfrowanie.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_token_bez_wyjasnienia_za_malo():
    assert _evaluate(TASK, "Base64: QWxh")[0] < 2 / 3


def test_parafraza_wzorcowa_przechodzi():
    odp = "Base64: QWxh. To jawne kodowanie — każdy je odkoduje, brak poufności."
    assert _evaluate(TASK, odp)[0] == 1.0


def test_pusta_odpowiedz_zero():
    assert _evaluate(TASK, "")[0] == 0.0
