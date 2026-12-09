"""test_0857_wzorzec_regex_dopasowujacy_pustke_nie_zbiera_punktow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import re
from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wzorzec_regex_dopasowujacy_pustke_nie_zbiera_punktow():
    r"""`()()()` „pasuje" do wszystkiego — i dostawało punkty.

    `rx()` testuje `re.search`, więc wzorzec dopasowujący PUSTY ciąg dopasowuje
    każdy tekst, także ten, gdzie odpowiedź miała NIE pasować. Zmierzone:
    `()()()` dawało **0,75** w `rx-slowa-palindrom` i **0,60** w
    `rx-pulapka-cena`. To samo robiła odpowiedź-markdown „| Kolumna | Wartość |"
    (znaki `|` i `()` trafiały jako wzorzec). Taki wzorzec nic nie znaczy —
    nie jest rozwiązaniem zadania.

    UWAGA: nie da się tego naprawić `re.fullmatch` — prawdziwy wzorzec
    `\b(\w+)\s+\1\b` NIE dopasowuje całego tekstu „to to jest", więc
    `fullmatch` zabiłby poprawne odpowiedzi (sprawdzone).
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_task, get_tasks

    # 1) artefakty nie zbierają punktów
    for key in ("rx-slowa-palindrom", "rx-pulapka-cena"):
        t = get_task(key)
        for artefakt in ("()()()", "| Kolumna | Wartość |\n|---|---|", ".*", "()"):
            ocena, detal = _evaluate(t, artefakt, cs_compile=False)
            assert ocena == 0.0, f"{key} daje {ocena:.2f} za {artefakt!r}"

    # 2) PRAWDZIWE wzorce nadal działają (nie może to być cenzura)
    for key, wzor in (("rx-slowa-palindrom", r"\b(\w+)\s+\1\b"),
                      ("basic-regex-cyfry", r"^\d+$"),
                      ("rx-ipv4", r"^((25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}"
                                  r"(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)$")):
        t = get_task(key)
        assert _evaluate(t, wzor, cs_compile=False)[0] == 1.0, f"poprawny wzorzec padł: {key}"

    # 3) żadna referencja w rejestrze nie straciła punktu
    from localbench.v3.reference import reference_solution

    for t in get_tasks():
        # Wzorzec oceniamy przez `reference_solution` — jedynego właściciela reguły
        # ogrodzeń (A25), którego używa `validate_tasks` i cross-grade. Gołe
        # `t.solution` omija tę regułę: dla zadań z `python_require_single_block`
        # (`kod-fizzbuzz`, `kod-statystyki`) dawało 0,00 z „wymagany jeden kompletny
        # blok”, choć referencja jest poprawna. Semantika pętli bez zmian: tylko
        # `solution`, bez zamiany na `expect`.
        ref = reference_solution(t) if getattr(t, "solution", None) else ""
        if not ref:
            continue
        try:
            wynik = _evaluate(t, ref, cs_compile=False)[0]
        except Exception as exc:  # noqa: BLE001
            if "INFRASTRUKTURA" in str(exc) or "Toolchain" in type(exc).__name__:
                continue
            raise
        assert wynik >= 0.999, f"referencja padła: {t.key}"

