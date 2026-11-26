"""test_0847_kazdy_prompt_zaczyna_sie_od_dyrektywy_jezykowej — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kazdy_prompt_zaczyna_sie_od_dyrektywy_jezykowej():
    """Model musi wiedzieć, w jakim języku odpowiedzieć — na POCZĄTKU promptu.

    Powód: modele (zwłaszcza chińskie) bez wyraźnej prośby mieszają języki —
    zaczynają po polsku, kończą po angielsku albo wstawiają chińskie znaki.
    Prompt napisany po polsku NIE jest wystarczającą instrukcją.

    `task.prompt` zostaje nietknięty (to treść zadania i jej hash idzie do
    manifestu) — dyrektywę dokleja `build_user_prompt()` przy wysyłce.
    """
    from localbench.tasks import build_user_prompt, get_tasks

    zadania = get_tasks()
    z_dyrektywa = [t for t in zadania if t.domain != "instrukcje"]

    for t in z_dyrektywa:
        wysylany = build_user_prompt(t)
        assert wysylany.startswith("[Język:"), f"{t.key}: brak dyrektywy na początku"
        assert t.prompt in wysylany, f"{t.key}: zgubiono treść zadania"

    # zadania kodowe: język PROGRAMOWANIA (z `kind`), nie z domeny
    rej = {t.key: t for t in zadania}
    assert build_user_prompt(rej["kod-fizzbuzz"]).startswith("[Język: kod w Python")
    assert "C#" in build_user_prompt(rej["cs-linq"])
    assert "SQL" in build_user_prompt(rej["pg-podstawy-select"])

    # zadania angielskie: odpowiedź po angielsku, nie po polsku
    assert "angielsku" in build_user_prompt(rej["en-reading"])
    assert "polsku" in build_user_prompt(rej["wiedza-daty"])

    # WYJĄTEK: domena `instrukcje` testuje posłuszeństwo — dyrektywa przed
    # „Instrukcja A: odpowiedz po angielsku" zdradzałaby wynik zadania.
    for t in zadania:
        if t.domain == "instrukcje":
            assert build_user_prompt(t) == t.prompt, f"{t.key}: dyrektywa psuje test instrukcji"

