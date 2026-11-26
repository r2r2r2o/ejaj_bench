"""test_0826_litera_wyboru_nie_jest_grupa — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_litera_wyboru_nie_jest_grupa():
    """Sama litera opcji nie może dać punktu, gdy model wybrał INNĄ opcję."""
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["stat-hard-6-przedzial"]
    # WZORZEC WADY (zmierzony na realnej odpowiedzi 123120): model wybiera (A),
    # ale w uzasadnieniu WSPOMINA (B) — „Interpretacja B jest częściowo poprawna”.
    # Przy grupie `["(b)", "interpretacja b"]` to wystarczało na 1/3 punktu.
    zla_wspomina_b = (
        "A  Interpretacja A jest poprawna, ponieważ przedział ufności (95%) dla prawdziwej "
        "wartości parametru oznacza, że jeśli proces pobierania prób obliczymy wiele razy, "
        "to 95% z tych przedziałów zawierać będzie prawdziwą wartość parametru.  "
        "Interpretacja B jest częściowo poprawna pod względem technicznym, ale jej "
        "sformułowanie może być mylące."
    )
    zla_markdown = ("Poprawna interpretacja to: **(A)** \u201ePrawdziwa wartość "
                    "z prawdopodobieństwem 95% leży w [12, 18]\u201d. "
                    "Interpretacja B mówi o powtarzanym losowaniu.")
    for tekst in (zla_wspomina_b, zla_markdown):
        ocena, powod = zad.evaluator(tekst, "")
        assert ocena == 0.0, (
            f"zła odpowiedź (A) dostała {ocena} — grupa zaliczyła się od wzmianki o (B): {powod[:70]}")

