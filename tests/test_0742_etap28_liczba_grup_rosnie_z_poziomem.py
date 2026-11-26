"""test_0742_etap28_liczba_grup_rosnie_z_poziomem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap28_liczba_grup_rosnie_z_poziomem():
    from localbench.tasks import get_tasks, level_letter
    domeny = ("csv", "hurtownia", "olap", "xml")
    progi = {"H": [], "V": [], "U": []}
    for d in domeny:
        for t in get_tasks(domains=[d]):
            L = level_letter(t.level)
            if L in progi:
                # Zadania wykonywane (kind="code") ocenia uruchomienie testów,
                # nie lista fraz — trudność rośnie tam przez trudniejszy test_code.
                if t.kind == "code":
                    continue
                req = getattr(t.evaluator, "requires", None)
                assert req, f"{t.key} nie ma listy wymaganych grup"
                progi[L].append(len(req))
    for L, vals in progi.items():
        assert vals, f"brak zadań poziomu {L}"
    sr = {L: sum(v) / len(v) for L, v in progi.items()}
    # Średnia musi ROSNĄĆ z poziomem — to jest cały sens mechanizmu trudności.
    assert sr["H"] < sr["V"] < sr["U"], sr
    # Dodatkowo: żadne zadanie nie może mieć mniej grup niż dolna granica poziomu
    # (H - 4, V - 5, U - 6). Wcześniej test wymagał RÓWNOŚCI średniej, co wywalało
    # się, gdy któreś zadanie miało o jedną grupę więcej (wciąż trudniejsze).
    minimum = {"H": 4, "V": 5, "U": 6}
    for L, vals in progi.items():
        assert min(vals) >= minimum[L], (L, sorted(vals)[:5])
    assert sr["H"] >= 4 and sr["V"] >= 5 and sr["U"] >= 6, sr

