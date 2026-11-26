"""test_0824_krotkie_wzorce_nadal_lapia_poprawna_odpowiedz — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_krotkie_wzorce_nadal_lapia_poprawna_odpowiedz():
    """Druga strona: poprawiona fraza MUSI trafiać, gdy pojęcie jest naprawdę.

    Sprawdzamy na tekście wzorcowym zadania (pełny punkt) oraz na zdaniach
    z poprawną formą pojęcia.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zadania = {t.key: t for t in get_tasks()}
    udane = [
        ("yaml-u-kotwica-nie-kopiuje", "mozna sprawdzic przez operator is"),
        ("debug-v-stan-wspoldzielony", "porownac przez operator is"),
        ("pbi-v-kontekst-filtru", "podzial na osi wizualizacji"),
        ("logo-u-drzewo-binarne", "komenda pu bk podnosi pióro"),
        ("aws-u-multiaccount-strategia", "jednostka organizacyjna OU"),
        ("js-u-dziedziczenie-skryptu", "bez dostepu do dom i ciasteczek"),
        ("aws-u-koszty-nat-gateway", "trzy strefy dostepnosci"),
        ("grpc-v-deadline-propagacja", "przekazac najmniejsza wartosc"),
        ("c-h-przeciek-o-jeden-bajt", "undefined behavior to ub w c"),
        ("wniosk-u-zdanie-i-jego-negacja", "ani p ani q nie jest prawdziwe"),
        ("llm-h-temperatura", "temperatura nie dodaje wiedzy"),
        ("aws-u-lambda-cold-start", "każde eni w vpc opoznia start"),
    ]
    zle = []
    for key, tekst in udane:
        zad = zadania[key]
        from localbench.static_eval import _norm, trafienie
        if not any(any(trafienie(a, _norm(tekst)) for a in alts)
                   for alts in getattr(zad.evaluator, "requires", [])):
            zle.append((key, tekst))
    assert not zle, f"poprawna forma pojęcia nie trafia w żadną grupę: {zle}"

