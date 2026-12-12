"""test_0678_misleading_tasks_reject_naive_answer — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_misleading_tasks_reject_naive_answer():
    """Zadanie „wprowadzające w błąd” musi odrzucić naiwną (błędną) odpowiedź.

    To jest sedno tych zadań: jeśli naiwna odpowiedź też dostaje punkt, zadanie
    nie sprawdza niczego.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    przypadki = [
        # (klucz, odpowiedź naiwna, poprawna)
        ("mat-hard-1-zakup", "Rabat 35%, więc 156 zł, wynik: 156", "163,20 zł"),
        ("mat-hard-2-sklada-sie", "Cena wróciła do początku: 0%", "spadek o -6,25%"),
        ("mat-hard-4-srednia-harmoniczna", "Średnia (30+60)/2 = 45 km/h", "40 km/h"),
        ("mat-hard-5-procent-skladowany", "Po 5 latach (logarytm 5,74)", "po 6 latach, 7092,60 zł"),
        ("mat-vhard-3-szeregi", "0,999", "1"),
        ("dane-pulapka-mediana", "średnia 13000",
         "Średnia 14 550 zł, mediana 4500 zł — mediana jest odporna na wartości skrajne"),
        ("stat-hard-1-bayes-medyczny", "99%", "1,94%"),
        ("stat-hard-3-wartosc-oczekiwana", "wygrana 50 zł", "-1,67 zł"),
        ("rozum-pulapka-wiek", "5 lat", "Córka ma 10 lat, bo 4c + 20 = 2(c + 20)."),
    ]
    for key, naiwna, poprawna in przypadki:
        task = get_tasks(keys=[key])[0]
        zla, _ = _evaluate(task, naiwna)
        dobra, _ = _evaluate(task, poprawna)
        assert zla < 0.5, f"{key}: naiwna odpowiedź dostała {zla} ({naiwna!r})"
        assert dobra >= 0.8, f"{key}: poprawna odpowiedź dostała {dobra} ({poprawna!r})"

