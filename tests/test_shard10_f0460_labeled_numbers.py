"""Regresja F0460: liczby muszą stać przy swoich etykietach.

nums_all sprawdzał tylko obecność liczb — permutacja etykiet
(n↔phi w RSA, A↔B w Diffie-Hellmanie) dawała 1.0.
Nowy _labeled_nums weryfikuje każdą wartość przy jej etykiecie.
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

RSA = get_task("crypto-rsa-wykladniki")
DH = get_task("crypto-dh")


def test_rsa_wzorzec_przechodzi():
    assert _evaluate(RSA, RSA.solution or "")[0] == 1.0


def test_rsa_prompt_ponizej_progu():
    assert _evaluate(RSA, RSA.prompt or "")[0] < 2 / 3


def test_rsa_permutacja_etykiet_nie_przechodzi():
    assert _evaluate(RSA, "n = 3120, phi = 3233, d = 2753")[0] < 2 / 3


def test_rsa_zla_wartosc_czesciowo():
    # Konwencja F0439: proporcjonalnie — 2/3 poprawnych to 2/3 (próg).
    assert _evaluate(RSA, "n = 3233, phi = 3120, d = 19")[0] == pytest.approx(2 / 3)


def test_dh_wzorzec_przechodzi():
    assert _evaluate(DH, DH.solution or "")[0] == 1.0


def test_dh_prompt_ponizej_progu():
    assert _evaluate(DH, DH.prompt or "")[0] < 2 / 3


def test_dh_zamiana_kluczy_nie_przechodzi():
    assert _evaluate(DH, "A = 19, B = 8, K = 2")[0] < 2 / 3


def test_dh_gole_liczby_bez_etykiet_nie_przechodza():
    assert _evaluate(DH, "8 19 2")[0] < 2 / 3
