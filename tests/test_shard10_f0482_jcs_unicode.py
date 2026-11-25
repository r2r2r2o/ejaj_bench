"""Regresja F0482: json-v-jcs-kanoniczny — JCS bez NFC, sortowanie UTF-16.

NFC nie jest częścią JCS (RFC 8785): stringi Unicode są zachowane
(dwa kanonicznie równoważne to różne wejścia skrótu), a surowe nazwy
właściwości sortuje się po jednostkach kodu UTF-16.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-v-jcs-kanoniczny")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_teza_nfc_nie_przechodzi():
    odp = ("Skrót zależy od bajtów. Trzeba narzucić sortowanie leksykograficzne kluczy, "
           "minifikację bez białych znaków i spacji, jednolitą reprezentację liczb "
           "(1.0, eksponent) oraz unicode z escapowaniem — JCS stosuje normalizację NFC. "
           "Tak stanowi RFC 8785 (kanoniczna postać, canonicalizacja).")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_wzorzec_mowi_o_utf16_i_zachowaniu():
    sol = (TASK.solution or "").lower()
    assert "utf-16" in sol and "zachowane" in sol


def test_wzorzec_zaprzecza_nfc():
    assert "nie stosuje normalizacji nfc" in (TASK.solution or "").lower()
