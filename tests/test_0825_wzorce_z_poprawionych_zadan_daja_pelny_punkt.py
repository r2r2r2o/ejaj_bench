"""test_0825_wzorce_z_poprawionych_zadan_daja_pelny_punkt — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wzorce_z_poprawionych_zadan_daja_pelny_punkt():
    """Bramka domykająca: tekst wzorcowy każdego poprawionego zadania = 1.0."""
    klucze = [
        "llm-h-temperatura", "yaml-u-kotwica-nie-kopiuje", "logo-u-drzewo-binarne",
        "logo-u-rozeta", "js-u-dziedziczenie-skryptu", "aws-u-lambda-cold-start",
        "aws-u-multiaccount-strategia", "wniosk-u-zdanie-i-jego-negacja",
        "debug-v-stan-wspoldzielony", "pbi-v-kontekst-filtru",
        "grpc-v-deadline-propagacja", "c-h-przeciek-o-jeden-bajt",
        "aws-u-koszty-nat-gateway", "logo-podstawy",
    ]
    zadania = {t.key: t for t in get_tasks()}
    zle = []
    for k in klucze:
        zad = zadania[k]
        ref = zad.solution or zad.expect or ""
        ocena, powod = zad.evaluator(ref, "")
        if ocena != 1.0:
            zle.append((k, ocena, powod[:80]))
    assert not zle, f"wzorzec nie daje 1.0 po poprawce: {zle}"

