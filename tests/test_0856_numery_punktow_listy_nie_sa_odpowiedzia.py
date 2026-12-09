"""test_0856_numery_punktow_listy_nie_sa_odpowiedzia — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_numery_punktow_listy_nie_sa_odpowiedzia():
    """„1. ⏎2. ⏎3." — same puste punkty listy — zbierało punkty jako WYNIK.

    Zmierzone: **11 zadań** dawało 0,75–1,00, m.in. `mat-logarytm` (1,00,
    „poprawnie 2"), `fiz-swobodny-spadek` (1,00), `edge-monety` (1,00),
    `mat-vhard-3-szeregi` (1,00). Ewaluatory liczbowe widziały cyfry 1, 2, 3
    i brały je za wynik zadania. To typowy artefakt przerwanego generowania:
    model zaczął listę, ale nie wpisał treści.

    Bramka zdejmuje numerację listy (`1.`, `2)`, `- `) i sprawdza, czy została
    TREŚĆ. Warunek jest wąski celowo — pierwsza wersja wymagała też „litery
    albo liczby 2-cyfrowej" i położyła **17 referencji**, w tym regex `^\\d+$`
    i prawidłowy wynik „3".
    """
    from localbench.quality import _brak_odpowiedzi, _evaluate
    from localbench.tasks import get_tasks

    artefakty = ["1. \n2. \n3. ", "1)\n2)\n3)", "1.\n2.\n3.\n4.", "- \n- \n- "]
    for a in artefakty:
        assert _brak_odpowiedzi(a), f"bramka przepuszcza artefakt: {a!r}"
        for t in get_tasks():
            # Brak toolchainu (INFRASTRUKTURA) to brak pomiaru, nie wynik.
            try:
                ocena, _ = _evaluate(t, a, cs_compile=False)
            except Exception as exc:  # noqa: BLE001
                if "INFRASTRUKTURA" in str(exc) or "Toolchain" in type(exc).__name__:
                    continue
                raise
            assert ocena == 0.0, f"{t.key} daje {ocena:.2f} za {a!r}"

    # KRÓTKIE POPRAWNE odpowiedzi MUSZĄ przechodzić — to nie może być cenzura
    for dobra in ("3", "42", "B", "^\\d+$", "x1=2, x2=3", "Warszawa",
                  "1. x=2\n2. x=3"):
        assert not _brak_odpowiedzi(dobra), f"fałszywie odrzucone: {dobra!r}"

    # …i żadna referencja rejestru nie może przez to stracić punktu
    from localbench.v3.reference import reference_solution

    for t in get_tasks():
        # `reference_solution` to właściciel reguły ogrodzeń (A25) — tej samej,
        # którą stosuje `validate_tasks`. Gołe `solution` łamie zadania z
        # `python_require_single_block` (`kod-fizzbuzz`), nie model.
        ref = reference_solution(t) or ""
        if not ref:
            continue
        try:
            wynik = _evaluate(t, ref, cs_compile=False)[0]
        except Exception as exc:  # noqa: BLE001
            if "INFRASTRUKTURA" in str(exc) or "Toolchain" in type(exc).__name__:
                continue
            raise
        assert wynik >= 0.999, f"referencja padła: {t.key}"

