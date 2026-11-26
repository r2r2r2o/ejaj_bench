"""test_0684_etap34_kazda_dziedzina_ma_cztery_h_v_u — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap34_kazda_dziedzina_ma_cztery_h_v_u():
    """Etap 34: każda dziedzina ma co najmniej CZTERY zadania H, V i U.

    Etap 33 ustawił minimum na trzy; przy czterech jeden trafiony przypadek
    przesuwa wynik dziedziny o 25 punktów procentowych (przy trzech — o 33).
    Etap 34 dodał 61 zadań (22×H, 18×V, 21×U).

    Test sprawdza próg ORAZ to, że nowe zadania przechodzą wszystkie bramki
    oceny. Dodatkowo wymaga, by żadna grupa oceny nie była pusta w rozwiązaniu —
    to najczęstszy błąd przy pisaniu zadań (grupa „d” trafiała w dowolny tekst).
    """
    from collections import Counter

    from localbench.quality import PASS_THRESHOLD, _evaluate
    from localbench.static_eval import _norm
    from localbench.tasks import DOMAINS, get_tasks

    cienkie = {"H": [], "V": [], "U": []}
    for d in DOMAINS:
        poziomy = Counter(t.level for t in get_tasks(domains=[d]))
        for poziom, litera in ((4, "H"), (5, "V"), (6, "U")):
            ile = poziomy.get(poziom, 0)
            if ile < 4:
                cienkie[litera].append(f"{d}({ile})")
    assert not any(cienkie.values()), f"dziedziny z mniej niz 4 zadaniami: {cienkie}"

    prefiksy = ("rozum-h-trzy-pudelka", "mat-h-spread", "dane-h-zaokraglanie-na-sumie",
                "prog-h-porownanie-float", "fiz-h-masa-a-ciezar", "stat-h-korelacja-nie",
                "prawd-h-co-najmniej-jedno", "mac-h-odwrotnosc", "c-h-brak-zakonczenia-nul",
                "cpp-h-referencja-do-obiektu", "py-h-krotka-z-lista", "azure-h-private-endpoint",
                "gcp-h-rola-podstawowa", "grpc-h-streaming-bez", "postgres-h-jsonb",
                "ef-h-kolumna-not-null", "wniosk-h-blad-podzialu", "bledy-h-cache-bez",
                "anom-h-staly-prog", "wzorce-h-dziedziczenie", "algorytmika-h-zla-funkcja",
                "prob-h-oczekiwana-liczba-prob",
                "rozum-v-kto-zawsze", "kod-v-kolejka-i-ponowienia", "dane-v-deduplikacja",
                "prog-v-timeout-nie-przerywa", "fiz-v-opor-zastepczy", "prawd-v-bez-zwracania",
                "mac-v-wektory-wlasne", "c-v-modulo", "cpp-v-const-i-wskaznik",
                "py-v-kopiowanie-obiektu", "ml-v-wyciek-z-przyszlosci",
                "postgres-v-transakcja-bez", "ef-v-executeupdate", "wniosk-v-kontrapozycja",
                "bledy-v-komenda-na-zlym", "anom-v-odchylenie-jednej", "wzorce-v-singleton-w-testach",
                "prob-v-korelacja-trzech",
                "rozum-u-trzej-swiadkowie", "logika-u-wiedza-o-wiedzy", "kod-u-zegary",
                "dane-u-wskaznik-na-osobach", "prog-u-wspoldzielony-licznik", "fiz-u-dzwignia",
                "stat-u-wielokrotne-testowanie", "prawd-u-warunkowanie-na-sumie",
                "mac-u-wartosci-wlasne", "c-u-wskaznik-na-wskaznik", "cpp-u-wyjatek-w-destruktorze",
                "py-u-rekurencja-i-limit", "ml-u-niezbalansowane", "postgres-u-kolejnosc-kolumn",
                "ef-u-projekcja-z-podzapytaniem", "wniosk-u-regula-prawdziwa",
                "bledy-u-usuniecie-cache", "anom-u-dane-ktorych", "wzorce-u-dekorator",
                "algorytmika-u-koszt", "prob-u-oczekiwana-liczba-inwersji")
    nowe = [t for t in get_tasks() if t.key.startswith(prefiksy)]
    assert len(nowe) == 61, f"etap 34 ma 61 zadań, znaleziono {len(nowe)}"
    for t in nowe:
        assert _evaluate(t, t.solution)[0] == 1.0, f"{t.key}: wzorzec nie daje 1,00"
        assert _evaluate(t, t.prompt)[0] < PASS_THRESHOLD, f"{t.key}: prompt daje punkt"
        assert _evaluate(t, "Nie wiem.")[0] == 0.0, f"{t.key}: odmowa daje punkt"
        for grupa in getattr(t.evaluator, "requires", []):
            assert any(_norm(a) in _norm(t.solution) for a in grupa), \
                f"{t.key}: grupa {grupa[:2]} nie występuje w rozwiązaniu"

