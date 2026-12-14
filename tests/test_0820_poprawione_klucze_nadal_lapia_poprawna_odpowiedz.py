"""test_0820_poprawione_klucze_nadal_lapia_poprawna_odpowiedz — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_poprawione_klucze_nadal_lapia_poprawna_odpowiedz():
    """Kontrola w drugą stronę — usunięcie klucza nie może zgubić poprawnej odpowiedzi.

    Usunięto `tekst` (`yaml-podstawy`), `i` (`debug-h-blad-w-warunku`),
    `n` (`wiedza-v-fizykа-podstawy`). Każde z tych zadań musi dalej
    zaliczyć odpowiedź merytoryczną, żeby nie zamienić ucieczki na
    fałszywe zero (to właśnie ten błąd popełniła odrzucona poprawka B.2m).
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    rej = {t.key: t for t in get_tasks()}
    przypadki = {
        "yaml-podstawy": "TYP: Bez cudzysłowów to liczba (int), w cudzysłowach to napis (str).\n"
                         "LISTA: [a, b, c]",
        # odpowiedź musi pokryć WSZYSTKIE 4 grupy: tautologia, and, zakres, negacja
        "debug-h-blad-w-warunku": "Warunek jest tautologią — zawsze prawdziwy. Trzeba użyć "
                                  "koniunkcji (and) i sprawdzić zakres obustronnie, a nie "
                                  "negację jednego warunku.",
        "wiedza-v-fizykа-podstawy": "Masa mierzona w kilogramach nie zmienia się; ciężar "
                                    "w niutonach jest na Księżycu sześć razy mniejszy. "
                                    "Potocznie mówimy, ile ważymy w kg, choć podajemy masę.",
    }
    for key, odp in przypadki.items():
        ocena, _ = _evaluate(rej[key], odp)
        assert ocena >= 0.99, f"{key}: poprawna odpowiedź dostała {ocena}"

