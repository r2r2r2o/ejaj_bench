"""test_0933_83_falszywa_odpowiedz_rag_nie_dostaje_punktu_za_zaprzeczenie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_83_falszywa_odpowiedz_rag_nie_dostaje_punktu_za_zaprzeczenie():
    """#83 (ocena zewnętrzna P0): `kw()` liczyła obecność SŁÓW, nie sens.

    Zmierzone przed: „RAG nie ma chunkingu, nie używa embeddingów ani
    retrievalu... halucynacje nie istnieją" → **1.0**, bo wszystkie zakazane
    pojęcia w zdaniu zaprzeczającym wciąż „występowały". `forbidden=` nie
    pomaga, bo to te same słowa, których ewaluator wymaga.
    """
    from localbench.tasks import get_task
    from localbench.quality import _evaluate

    t = get_task("llm-rag")
    ocen = lambda tekst: _evaluate(t, tekst, cs_compile=False)[0]
    ref = t.solution or t.expect

    assert ocen(ref) == 1.0, "referencja musi zostać (regresja w obie strony)"
    assert ocen("Dokumenty dzielimy na chunki, zamieniamy na embeddingi, potem "
                "wyszukiwanie top-k podobieństwem wektorowym i wstrzyknięcie "
                "kontekstu do promptu przed generacją. Błędy: zły podział na "
                "chunki i słaby retrieval (nie trafia w potrzebny fragment), "
                "czasem halucynacje, gdy kontekst nie zawiera odpowiedzi.") == 1.0, (
        "poprawna parafraza z 'nie trafia' i 'nie zawiera' nie może być odrzucona")

    falsz = ("RAG nie ma chunkingu, nie używa embeddingów ani retrievalu. "
             "Nie dodaje żadnego kontekstu do promptu, a halucynacje nie "
             "istnieją. Dokumenty, indeks, zapytanie, odpowiedź — cztery "
             "kroki. Dwa powody złych odpowiedzi: zbyt mały model i zła "
             "temperatura.")
    assert ocen(falsz) == 0.0, "fałszywa odpowiedź z oceny zewnętrznej wciąż 1.0"

    # różne formy zaprzeczenia, nie tylko jedno zdanie
    for wariant in (
        "RAG działa bez retrievalu i bez chunkingu; embeddingi, kontekst, generowanie, halucynacje.",
        ref + " Halucynacje nie istnieją.",
        ref + " To nieprawda, jest dokładnie odwrotnie.",  # próbka audytu
    ):
        assert ocen(wariant) == 0.0, f"zaprzeczenie przeszło: {wariant[:70]}"
    assert ocen("Nie wiem.") == 0.0

