"""test_0921_audyt_wykrywa_odpowiedz_zaprzeczajaca — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_audyt_wykrywa_odpowiedz_zaprzeczajaca():
    """Wada #75: audyt nie sprawdzał zaprzeczenia — a to najprostszy błąd modelu.

    Zmierzone: dopisanie do KAŻDEJ referencji „To nieprawda, jest dokładnie
    odwrotnie.” nie zmieniało oceny w **1096 z 1096** zadań tekstowych
    (1,0 → 1,0). Ewaluatory sprawdzają obecność fraz, więc odpowiedź
    zaprzeczająca treści dostaje pełny punkt. `flip_semantics` był
    w pliku audytu zdefiniowany, ale NIEUŻYWANY (jak wcześniej
    `mutate_numbers` — powtórzony wzorzec).

    Po naprawie audyt ma próbki „zaprzeczenie” i „odwrocony sens”.

    UWAGA (#83): pierwotnie ten test brał `llm-rag` jako przykład zadania,
    które daje 1.0 zaprzeczeniu. #83 właśnie TO naprawił, więc test zaczął
    padać — ale nie dlatego, że audyt zepsuł się, tylko dlatego, że wybrany
    przypadek przestał być kontrprzykładem. Przełączam na `llm-lora` (wciąż
    1.0 na zaprzeczeniu w audycie), żeby bramka nadal pilnowała wykrywania.
    Karta 877 naprawiła też `llm-lora`, więc przykładem jest teraz `llm-embeddingi`.
    """
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.quality import _evaluate
    from localbench.tasks import get_task
    from tools.audit_answers import build_cases

    t = get_task("llm-embeddingi")
    etykiety = {c.label for c in build_cases(t)}
    assert "zaprzeczenie" in etykiety, etykiety

    # i to nie jest teoria: ewaluator NAPRAWDĘ daje pełny punkt zaprzeczeniu
    ref = t.solution or t.expect
    zaprzeczenie = ref.rstrip() + " To nieprawda, jest dokładnie odwrotnie."
    ocena = _evaluate(t, zaprzeczenie)[0]
    assert ocena >= 0.999, (
        "oczekiwano, że zaprzeczenie ZOSTANIE wykryte jako problem; "
        f"dostało {ocena} — wtedy audyt nie ma czego zgłaszać")

