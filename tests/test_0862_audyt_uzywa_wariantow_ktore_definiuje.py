"""test_0862_audyt_uzywa_wariantow_ktore_definiuje — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_audyt_uzywa_wariantow_ktore_definiuje():
    """Funkcje mutujące w audycie nie mogą być martwym kodem.

    `tools/audit_answers.py` definiował `mutate_numbers()` i `flip_semantics()`,
    ale **nigdy ich nie wywoływał** (sprawdzone: zero wystąpień poza definicją).
    Audyt nie sprawdzał więc najprostszej rzeczy: czy model podający ZŁĄ LICZBĘ
    dostaje mniej punktów. Zmierzone: 459 zadań tekstowych dawało 1,00 po
    podmianie każdej liczby w odpowiedzi — i nic tego nie raportowało.

    Warunek: `build_cases()` musi produkować próbkę „podmieniona liczba” dla
    zadań tekstowych z liczbą w wzorcu.
    """
    import importlib
    import os
    import sys

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    # `importlib.util.spec_from_file_location` NIE wystarcza: `@dataclass`
    # w tym module wymaga, by moduł był w `sys.modules` (odwołuje się do
    # `sys.modules[__name__].__dict__`). Bez tego leci AttributeError.
    if os.path.join(root, "tools") not in sys.path:
        sys.path.insert(0, os.path.join(root, "tools"))
    A = importlib.import_module("audit_answers")

    from localbench.tasks import get_task

    # UWAGA: próbka dotyczy oceniaczy typu `keywords` — tylko one mają listę
    # wymaganych konceptów, w której liczba bywa jednym z nich. `mat-rownanie`
    # ma własny oceniacz liczbowy i tędy nie przechodzi.
    t = get_task("llm-tokenizacja")
    assert getattr(t.evaluator, "kind", None) == "keywords"
    assert A.mutate_numbers(A.reference_answer(t)) != A.reference_answer(t)
    etykiety = [c.label for c in A.build_cases(t)]
    assert "podmieniona liczba" in etykiety, etykiety

    # sam mechanizm: podmiana liczb naprawdę zmienia tekst
    assert A.mutate_numbers("x1=2, x2=3") != "x1=2, x2=3"
    assert "15" in A.mutate_numbers("wynik 2")

    # i nie wywraca odpowiedzi bez liczb
    assert A.mutate_numbers("brak liczb tutaj") == "brak liczb tutaj"

