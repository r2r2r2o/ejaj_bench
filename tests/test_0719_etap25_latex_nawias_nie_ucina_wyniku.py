"""test_0719_etap25_latex_nawias_nie_ucina_wyniku — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap25_latex_nawias_nie_ucina_wyniku():
    """`\\(` z LaTeX-a ucinał odpowiedź po ~60 znakach — poprawny wynik był niewidoczny.

    Realny przypadek z przebiegu 2026-11-11 (bielik-4.5b): odpowiedź
    „Cena przed podwyżką wynosiła **80 zł**" + `\\boxed{80}` dostała 0, bo
    ewaluator czytał tylko tekst przed pierwszym `\\(`.
    """
    from localbench.tasks import get_tasks
    from localbench.quality import _evaluate

    task = {t.key: t for t in get_tasks(domains=["matematyka"])}["mat-procent-odwrotny"]
    odpowiedz = (
        "Aby znaleźć cenę sprzed podwyżki, obliczamy wartość początkową (przed wzrostem o 20%).\n\n"
        "**Oznaczenia:**\n- \\( x \\) - cena przed podwyżką\n- \\( 1.2x \\) - cena po wzroście\n\n"
        "Równanie:\n\\[\n1.2x = 96\n\\]\n\nRozwiązujemy dla \\( x \\):\n\\[\nx = \\frac{96}{1.2} = 80\n\\]\n\n"
        "**Odpowiedź:**\nCena przed podwyżką wynosiła **80 zł**.\n\n\\[\n\\boxed{80}\n\\]"
    )
    score, detail = _evaluate(task, odpowiedz)
    assert score == 1.0, f"poprawna odpowiedź dostała {score}: {detail}"

