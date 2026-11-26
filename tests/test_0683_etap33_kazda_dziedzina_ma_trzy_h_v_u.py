"""test_0683_etap33_kazda_dziedzina_ma_trzy_h_v_u — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap33_kazda_dziedzina_ma_trzy_h_v_u():
    """Etap 33: każda dziedzina ma co najmniej TRZY zadania H, V i U.

    Dwa zadania to nadal cienka próbka: jeden przypadkowy sukces przesuwa wynik
    dziedziny o 50 punktów procentowych. Etap 33 dodał 57 zadań (22×H, 17×V,
    18×U) w dziedzinach, które miały ich dokładnie dwa. Test pilnuje progu i
    tego, że nowe zadania mają wzorzec oceniany na 1,00, a ich treść poniżej progu.
    """
    from collections import Counter

    from localbench.quality import PASS_THRESHOLD, _evaluate
    from localbench.tasks import DOMAINS, get_tasks

    cienkie = {"H": [], "V": [], "U": []}
    for d in DOMAINS:
        poziomy = Counter(t.level for t in get_tasks(domains=[d]))
        for poziom, litera in ((4, "H"), (5, "V"), (6, "U")):
            ile = poziomy.get(poziom, 0)
            if ile < 3:
                cienkie[litera].append(f"{d}({ile})")
    assert not any(cienkie.values()), f"dziedziny z mniej niz 3 zadaniami: {cienkie}"

    # Nowe zadania muszą przejść wszystkie trzy bramki, nie tylko istnieć.
    prefiksy = ("rozum-h-ankieta", "mat-h-pakowanie", "dane-h-srednia-ze-srednich", "prog-h-usuwanie",
                "fiz-h-kwh", "stat-h-odchylenie", "prawd-h-niezalezne", "mac-h-wyznacznik",
                "c-h-sizeof", "cpp-h-obciecie", "py-h-is-a", "azure-h-replikacja", "gcp-h-alert",
                "grpc-h-limit", "postgres-h-not-in", "ef-h-asenumerable", "wniosk-h-konieczny",
                "bledy-h-retry-bez-idempotencji", "anom-h-okno", "wzorce-h-adapter", "algorytmika-h-pamiec",
                "prob-h-paradoks-dwoch",
                "rozum-v-zdanie", "kod-v-daty", "dane-v-srednia-z-nierownych", "prog-v-wyscig",
                "fiz-v-praca", "prawd-v-kowariancja", "mac-v-rzad", "c-v-scanf", "cpp-v-kolejnosc",
                "py-v-domyslny-argument-a-rekurencja", "postgres-v-read", "ef-v-include", "wniosk-v-z-falszu",
                "bledy-v-zegar", "anom-v-dane", "wzorce-v-fabryka-i-wspoldzielony-singleton", "prob-v-wariancja-sumy-i-korelacja",
                "rozum-u-relacja", "logika-u-zdanie", "kod-u-dwa-zapisy", "dane-u-kohorta",
                "prog-u-limit", "fiz-u-energia", "prawd-u-warunkowanie-na-niezajsciu", "mac-u-idempotentna",
                "c-u-wskaznik-na-zmienna", "cpp-u-move", "py-u-eq", "postgres-u-dwa-inserty",
                "ef-u-konflikt", "wniosk-u-zdanie", "bledy-u-konfiguracja", "anom-u-anomalia",
                "wzorce-u-strategia", "prob-u-oczekiwana-a-mediana")
    nowe = [t for t in get_tasks() if t.key.startswith(prefiksy)]
    assert len(nowe) == 57, f"etap 33 ma 57 zadań, znaleziono {len(nowe)}"
    for t in nowe:
        assert _evaluate(t, t.solution)[0] == 1.0, f"{t.key}: wzorzec nie daje 1,00"
        assert _evaluate(t, t.prompt)[0] < PASS_THRESHOLD, f"{t.key}: prompt daje punkt"
        assert _evaluate(t, "Nie wiem.")[0] == 0.0, f"{t.key}: odmowa daje punkt"

