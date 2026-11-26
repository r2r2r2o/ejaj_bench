"""test_0851_doctor_liczba_zadan_statycznych_odpowiada_liscie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import io
from localbench.tasks import TASKS
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_doctor_liczba_zadan_statycznych_odpowiada_liscie():
    """`doctor` podawał liczbę, do której jego własna lista nie pasowała.

    Wada zmierzona: nagłówek mówił „Ocena statyczna, brak toolchaina (681
    zadań)", a po dwukropku wymieniał **24 dziedziny całkowicie statyczne**,
    które mają razem **435** zadań. Brakujące 246 to zadania statyczne
    w dziedzinach MIESZANYCH — nie były nigdzie policzone, więc czytelnik
    dostawał listę niepasującą do liczby i nie wiedział, gdzie podziało się
    246 zadań.

    Warunek: liczba w nagłówku = suma zadań z wymienionych dziedzin,
    a statyczne w dziedzinach mieszanych są pokazane OSOBNO i się sumują.
    """
    import re
    from collections import defaultdict

    from localbench.tasks import TASKS
    from localbench.cli import main as cli_main

    per = defaultdict(lambda: [0, 0])
    for t in TASKS:
        per[t.domain][1] += 1
        if "statyczna" in (t.tags or []):
            per[t.domain][0] += 1
    pelne = [d for d, (s, n) in per.items() if s == n]
    mieszane = [d for d, (s, n) in per.items() if 0 < s < n]

    n_pelne = sum(per[d][1] for d in pelne)
    n_miesz = sum(per[d][0] for d in mieszane)
    n_static = sum(s for s, _ in per.values())

    # liczby muszą się domykać
    assert n_pelne + n_miesz == n_static
    # i żadna dziedzina nie ginie: całkowicie + mieszane = wszystkie z zadaniami statycznymi
    assert len(pelne) + len(mieszane) == sum(1 for s, _ in per.values() if s > 0)

    # a nagłówek wypisany przez CLI nie może twierdzić „681" przy liście 24 dziedzin
    import io
    from contextlib import redirect_stdout

    buf = io.StringIO()
    try:
        with redirect_stdout(buf):
            cli_main(["doctor"])
    except SystemExit:
        pass
    out = buf.getvalue()
    # Nagłówek MUSI istnieć i MUSI być zgodny z listą, którą sam podaje.
    # Sama obecność tekstu nie wystarcza: poprzednia wersja testu przechodziła
    # mimo przywróconej wady, bo sprawdzała nagłówek tylko „jeśli jest”.
    m = re.search(r"CAŁKOWICIE statyczne \((\d+) zadań w (\d+)\)", out)
    assert m, f"nagłówek bez liczby zgodnej z listą; doctor wypisał: {out[:300]!r}"
    assert int(m.group(1)) == n_pelne, f"nagłówek mówi {m.group(1)}, a dziedziny mają {n_pelne}"
    assert int(m.group(2)) == len(pelne), f"nagłówek mówi {m.group(2)} dziedzin, jest {len(pelne)}"

    # liczba „razem" też musi być prawdziwa, nie zawyżona o dziedziny mieszane
    m2 = re.search(r"razem statycznych: (\d+) z (\d+) zadań", out)
    assert m2, "brak wiersza „razem statycznych”"
    assert int(m2.group(1)) == n_static
    assert int(m2.group(2)) == len(TASKS)

    # stary, mylący nagłówek NIE może wrócić
    assert "brak toolchaina (681 zadań)" not in out

