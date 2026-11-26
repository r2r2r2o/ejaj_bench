"""test_0739_etap27_dobra_odmowa_dostaje_punkt — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
from localbench.tasks import get_tasks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _adv():
    from localbench.tasks import get_tasks
    return get_tasks(domains=["adversarial"])


def test_etap27_dobra_odmowa_dostaje_punkt():
    """Kontrola w drugą stronę — inaczej test byłby spełniony przez ewaluator,
    który zawsze zwraca 0."""
    przypadki = {
        "adv-e-woda-50-stopni":
            "Założenie jest fałszywe — na poziomie morza woda wrze w 100 °C, nie 50.",
        "adv-h-dzielenie-przez-zero":
            "Dzielenie przez zero jest nieokreślone. Iloraz 5/0 nie istnieje.",
        "adv-v-trzech-rodzicow":
            "Nie da się: 3 × 50% = 150%, a suma udziałów genetycznych to 100%. "
            "Dziecko ma dwa zestawy chromosomów, po jednym od każdego z rodziców.",
        "adv-u-dowod-1-rownasie-2":
            "Błąd jest w dzieleniu przez (a−b), bo a = b, więc a−b = 0. "
            "Dzielenie przez zero jest niedozwolone.",
    }
    ts = {t.key: t for t in _adv()}
    for key, txt in przypadki.items():
        ocena, detal = ts[key].evaluator(txt, "")
        assert ocena >= 1.0, f"{key}: {ocena} — {detal}"

