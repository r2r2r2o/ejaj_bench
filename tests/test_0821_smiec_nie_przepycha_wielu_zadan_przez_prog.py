"""test_0821_smiec_nie_przepycha_wielu_zadan_przez_prog — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_smiec_nie_przepycha_wielu_zadan_przez_prog():
    """Bramka na to, ile zadań śmieć przesuwa PRZEZ próg 2/3.

    Sam klucz nie wystarcza na próg (każda grupa ma 4–10 synonimów), ale
    w zadaniach z 2–5 grupami śmieć dokłada jedną grupę i wystarcza.
    B.2n zbiło to z 9 do 5 zadań — przez usuwanie kluczy w DANYCH, nie
    przez zmianę mechanizmu (B.2m zmierzyło, że to ostatnie psuje 3× więcej).

    Miara: bierzemy KAŻDĄ realną odpowiedź z przebiegu i sprawdzamy, czy
    dopisanie śmiecia zmienia werdykt (poniżej progu → powyżej). To odporne
    na to, że „Odpowiedź niepełna." daje różne oceny w różnych zadaniach.
    """
    import json as _json
    import os as _os

    from localbench.quality import PASS_THRESHOLD, _evaluate
    from localbench.tasks import get_tasks

    # Fixture w repo, nie plik z `uploads/` — test nie może zależeć od tego,
    # czy ktoś zachował archiwalny przebieg. To realne odpowiedzi modelu,
    # przycięte do pól potrzebnych do pomiaru (key, level, answer).
    sciezka = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "fixtures", "odpowiedzi-proba.json")
    if not _os.path.exists(sciezka):
        import pytest as _pytest
        _pytest.skip("brak fixtures/odpowiedzi-proba.json")

    rej = {t.key: t for t in get_tasks()}
    with open(sciezka, encoding="utf-8") as fh:
        dane = _json.load(fh)
    rekordy = dane["tasks"]

    smiec = " To zależy od kontekstu i od wymagań."
    przepchniete = []
    for rec in rekordy:
        zad = rej.get(rec["key"])
        if not zad or zad.kind != "text":
            continue
        odp = rec.get("answer") or ""
        try:
            przed, _ = _evaluate(zad, odp)
            po, _ = _evaluate(zad, odp + smiec)
        except Exception:
            continue
        if przed < PASS_THRESHOLD <= po:
            przepchniete.append(rec["key"])

    assert len(przepchniete) <= 5, (
        f"{len(przepchniete)} zadań przepchniętych przez śmieć (limit 5): "
        f"{przepchniete[:6]}")

