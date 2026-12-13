"""test_0830_poprawna_odpowiedz_w_innej_formie_nie_jest_karana — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_poprawna_odpowiedz_w_innej_formie_nie_jest_karana():
    """Ta sama treść zapisana inaczej musi dać ten sam wynik."""
    from localbench.tasks import get_tasks

    zadania = {t.key: t for t in get_tasks()}
    przypadki = [
        # (zadanie, odpowiedź w innej formie, minimalna oczekiwana grupa trafiona)
        # wniosk-h-sprzecznosc-warunkow: karta 82 core-v1 zastąpiła grupy słów
        # wiązaniem osoba–zawód; ta sama lista jest w tests/test_core_extension_76_100.py.

        ("docker-v-siec-kontenerow",
         "kontenery komunikują się po nazwie usługi w tej samej sieci",
         ["nazwa"]),
        ("dane-pulapka-mediana",
         "Mediana = \\(4500\\) zł, a średnia 14550 zł. Mediana jest odporna na skrajne wartości.",
         ["mediana"]),
    ]
    from localbench.static_eval import _norm, trafienie

    zle = []
    for key, tekst, grupy in przypadki:
        zad = zadania[key]
        b = _norm(tekst)
        for prefiks in grupy:
            grupa = next((g for g in zad.evaluator.requires
                          if any(_norm(a).startswith(prefiks) for a in g)), None)
            assert grupa is not None, f"{key}: brak grupy zaczynającej się od {prefiks!r}"
            if not any(trafienie(a, b) for a in grupa):
                zle.append((key, prefiks, tekst[:40]))
    assert not zle, f"poprawna odpowiedź w innej formie nie trafiła: {zle}"

    from localbench.quality import _evaluate
    task = zadania['json-h-null-vs-brak']
    answer = ('a) Obiekt z kluczem "a" ma wartość null; drugi to pusty obiekt bez żadnych kluczy. '
              'b) W obu przypadkach get zwraca None. '
              'c) Przy zapisie aktualizacji null usuwa pole, a brak pola zostawia je bez zmian.')
    assert _evaluate(task, answer)[0] == 1

