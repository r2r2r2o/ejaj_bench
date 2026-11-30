"""test_0798_raport_nie_radzi_podnosic_limitu_bez_dowodu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_nie_radzi_podnosic_limitu_bez_dowodu():
    """Sekcja 4.0 nie może twierdzić „te punkty są zaniżone”.

    Regresja z audytu 143 przycięć (przebieg 20261111-214702): generator pisał
    „**Te punkty są zaniżone** — lekarstwo: podnieś `max_tokens`”. Audyt pokazał,
    że w 140/143 przypadków limit NIE był przyczyną — brakująca fraza nie
    pojawiała się nigdzie w odpowiedzi (model pętlił się lub zbaczał z tematu).
    Większy limit dawał dłuższą złą odpowiedź. Rada musi być warunkowa.
    """
    import inspect

    from localbench import report

    zrodlo = inspect.getsource(report.render_markdown)  # po refactoringu sekcja 4.0 jest w render_markdown; write_markdown to 3-liniowa nakladka
    # Porównujemy tylko CIAŁO funkcji, bez komentarzy — komentarz może cytować
    # starą radę (i celowo to robi, żeby ostrzec przed powrotem do niej).
    cialo = "\n".join(
        linia.split("#", 1)[0] for linia in zrodlo.splitlines()
    )
    assert "Te punkty są zaniżone" not in cialo, \
        "wróciła błędna rada „te punkty są zaniżone”"
    assert "sprawdź, czy brakująca treść" in zrodlo, \
        "brak warunkowej rady w sekcji 4.0"
    # nowa rada mówi, KIEDY podnosić limit
    assert "w środku bloku kodu" in zrodlo

