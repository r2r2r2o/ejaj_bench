"""test_0631_infra_skips_are_not_model_errors — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_infra_skips_are_not_model_errors():
    """„21 zadań bez odpowiedzi” było nieprawdą: model odpowiedział, brakło narzędzi.

    W przebiegu 20261111 wiersz mówił „21 zadań bez odpowiedzi (błąd serwera/timeout)”,
    a wszystkie 21 miały pełną odpowiedź — 10×C, 8×C++, 3×PostgreSQL — i zostały
    pominięte z braku kompilatora. Model nie zawinił, więc nie może to iść do tej
    samej kolumny co timeout serwera.
    """
    from localbench.quality import summarize

    records = [
        {"key": "a", "domain": "git", "difficulty": 1, "score": 1.0},
        {"key": "b", "domain": "c", "difficulty": 3, "score": 0.0, "error": True,
         "detail": "POMINIĘTO: INFRASTRUKTURA: brak kompilatora c (gcc/g++) w PATH"},
        {"key": "c", "domain": "cpp", "difficulty": 3, "score": 0.0, "error": True,
         "detail": "POMINIĘTO: INFRASTRUKTURA: brak kompilatora cpp (gcc/g++) w PATH"},
        {"key": "d", "domain": "logika", "difficulty": 2, "score": 0.0, "error": True,
         "detail": "BLAD: timeout serwera"},
    ]
    s = summarize(records)
    assert s["infra_skips"] == 2, s["infra_skips"]
    assert s["model_errors"] == 1, s["model_errors"]      # tylko prawdziwy błąd modelu
    assert s["answered_tasks"] == 1                      # pominięcia i błędy poza mianownikiem
    assert s["infra_reasons"] == {"c": 1, "cpp": 1}

