"""test_0841_must_have_to_dedukcja_a_nie_obowiazek — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_must_have_to_dedukcja_a_nie_obowiazek():
    """`en-v-modal-perfect`: znaczenie musi stać przy SWOJEJ formie.

    Grupy oparte o podciągi trafiały w treść PROMPTU („pewność", „must have",
    „przeszłość" są w pytaniu), więc odpowiedź twierdząca, że `must have left`
    to „zwykły obowiązek w przeszłości, bez odcienia pewności", dostawała 1,00.

    Bramka przypisuje zdania do formy, o której mówią: nazwa formy otwiera
    sekcję, kolejne zdania bez nazwy należą do niej. Dzięki temu „He must leave"
    w jednej linii i „obowiązek" w linii niżej liczą się RAZEM, a zdanie
    o `had to` nie jest zaliczane formie `must`.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["en-v-modal-perfect"]

    # 1) `must have` opisane jako zwykły obowiązek w przeszłości — nie może dać punktu
    zla = ("He must have left oznacza obowiązek w przeszłości — musiał wyjść, ale to "
           "zwykła konieczność, bez odcienia pewności. He must leave to obowiązek "
           "teraźniejszy, a He had to leave to konieczność w przeszłości.")
    ocena, det = _evaluate(zad, zla)
    assert ocena < 2 / 3, f"must have = obowiązek dostało {ocena:.2f} ({det})"

    # 2) `must have` jako możliwość, nie wysoka pewność — też nie
    mozliwosc = ("MUST HAVE: czas przeszły, nie jesteśmy pewni, czy wyszedł, to możliwość.\n"
                 "MUST: czas teraźniejszy, obowiązek.\nHAD TO: konieczność w przeszłości.")
    ocena, det = _evaluate(zad, mozliwosc)
    assert ocena < 2 / 3, f"może wyszedł dostało {ocena:.2f} ({det})"

    # 3) poprawne — w formacie zadania i w swobodnej prozie
    for poprawna in (
        "MUST HAVE: czas przeszły, wysoka pewność, dedukcja.\n"
        "MUST: czas teraźniejszy, obowiązek.\nHAD TO: konieczność w przeszłości.",
        "„He must have left” to dedukcja o przeszłości — pewnie wyszedł, wysoka pewność; "
        "to nie obowiązek. „He must leave” wyraża obowiązek teraźniejszy. "
        "„He had to leave” to konieczność w przeszłości.",
    ):
        ocena, det = _evaluate(zad, poprawna)
        assert ocena == 1.0, f"poprawna odpowiedź dostała {ocena:.2f} ({det})"

    assert _evaluate(zad, zad.solution)[0] == 1.0
    assert _evaluate(zad, zad.prompt)[0] < 2 / 3

