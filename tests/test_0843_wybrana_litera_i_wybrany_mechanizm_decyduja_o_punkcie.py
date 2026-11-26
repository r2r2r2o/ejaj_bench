"""test_0843_wybrana_litera_i_wybrany_mechanizm_decyduja_o_punkcie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wybrana_litera_i_wybrany_mechanizm_decyduja_o_punkcie():
    """Dwie poprawki z audytu FP/FN (B.2x) — każda w obie strony.

    `stat-hard-6-przedzial`: odpowiedź, która WYBIERA (A) i tylko wspomina (B)
    („Interpretacja B jest częściowo poprawna, ale myląca"), dostawała 1/3 punktu.
    Litera stoi w odpowiedzi także wtedy, gdy model ją odrzuca — liczy się
    DEKLARACJA na początku, nie wzmianka.

    `csv-u-streaming-duzy-plik`: odpowiedź poprawna dostawała 0,50, bo grupy
    wymagały dosłownych fraz („średnia z sumy", „stała pamięć"), których nikt
    nie pisze. Rozluźnione do wariantów prozatorskich — ale nadal po jednym
    mechanizmie każda.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    rej = {t.key: t for t in get_tasks()}

    # ── stat-hard-6-przedzial ────────────────────────────────────────────
    stat = rej["stat-hard-6-przedzial"]
    wybiera_a = ("A\n\nInterpretacja A jest poprawna. Interpretacja B jest częściowo "
                 "poprawna, ale jej sformułowanie może być mylące. C jest błędna — myli "
                 "przedział ufności z rozstępem obserwacji, a wartość jest stała.")
    ocena, det = _evaluate(stat, wybiera_a)
    assert ocena < 2 / 3, f"wybór (A) dostał {ocena:.2f} ({det})"

    wybiera_b = ("B\n\n(B) jest poprawna: przy powtarzanym losowaniu 95% takich "
                 "przedziałów pokrywa prawdziwą wartość. (A) myli się — wartość jest stała, "
                 "nie jest zmienną losową. (C) myli przedział ufności z rozstępem obserwacji.")
    assert _evaluate(stat, wybiera_b)[0] == 1.0
    assert _evaluate(stat, stat.solution)[0] == 1.0, "referencja nie dostaje pełnego punktu"
    assert _evaluate(stat, stat.prompt)[0] < 2 / 3

    # ── csv-u-streaming-duzy-plik ────────────────────────────────────────
    csv = rej["csv-u-streaming-duzy-plik"]
    proza = ("Czytaj plik strumieniowo, kawałek po kawałku (chunksize), bo nie można "
             "wczytać całego pliku do pamięci. Sumę i licznik agreguj na bieżąco — średnia "
             "to średnia z sumy / licznik. Top 10 trzymaj w heapq. Nie uśredniaj średnich; "
             "agreguj klucze zewnętrznie na dysku, by ograniczyć pamięć niezależnie od liczby kontrahentów.")
    ocena, det = _evaluate(csv, proza)
    assert ocena == 1.0, f"poprawna odpowiedź dostała {ocena:.2f} ({det})"

    # brak jednego mechanizmu (top-N) musi kosztować punkt
    bez_top = ("Czytaj strumieniowo chunksize, nie można wczytać całego pliku do pamięci. "
               "Agreguj na bieżąco: suma i licznik — średnia z sumy / licznik. Pamięć stała.")
    ocena, _ = _evaluate(csv, bez_top)
    assert ocena < 1.0, "brak top-N nie został zauważony"

    assert _evaluate(csv, csv.solution)[0] == 1.0
    for smiec in ("qwerty", "Nie wiem."):
        assert _evaluate(csv, smiec)[0] == 0.0

