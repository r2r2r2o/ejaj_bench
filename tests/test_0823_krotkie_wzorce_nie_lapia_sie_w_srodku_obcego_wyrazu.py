"""test_0823_krotkie_wzorce_nie_lapia_sie_w_srodku_obcego_wyrazu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_krotkie_wzorce_nie_lapia_sie_w_srodku_obcego_wyrazu():
    """Token z grupy nie może zaliczyć grupy, gdy stoi W ŚRODKU obcego wyrazu.

    Sprawdzamy REALNE zadania i REALNE grupy: bierzemy tekst, w którym
    podejrzane słowo występuje tylko jako fragment innego wyrazu, i pytamy
    wprost o ten token — czy `trafienie()` uznaje go za obecny.

    Wersja przechodząca przez `_evaluate()` była ZA SZEROKA: liczyła
    wszystkie trafione grupy, także te zaliczone przez inne, poprawne słowa
    w tym samym tekście, więc nie odróżniała wady od poprawnego działania.

    UWAGA na pułapkę: `_norm()` robi `.strip()`, więc wzorzec ze spacją
    (`"pu "`, `"is "`) normalizuje się do samego tokenu i zachowuje się
    jak `"pu"`. Poprawka musi być FRAZĄ (`"pu bk"`, `"operator is"`).
    """
    from localbench.static_eval import _norm, trafienie
    from localbench.tasks import get_tasks

    zadania = {t.key: t for t in get_tasks()}
    # (zadanie, podejrzany token z grupy, tekst gdzie token siedzi w ŚRODKU wyrazu)
    przypadki = [
        ("yaml-u-kotwica-nie-kopiuje", "is", "`data['a']['lista']` pokaze [1, 2]"),
        ("debug-v-stan-wspoldzielony", "is", "funkcja modyfikuje liste przez list.append()"),
        ("pbi-v-kontekst-filtru", "oś", "zmienia sie znaczenie poszczegolnych wartosci"),
        ("logo-u-drzewo-binarne", "pu", "procedura powrotu do punktu rozgalezienia"),
        ("aws-u-multiaccount-strategia", "ou", "security groups na poziomie sieci"),
        ("js-u-dziedziczenie-skryptu", "dom", "skrypt z zewnetrznej domeny"),
        ("aws-u-koszty-nat-gateway", "az", "rozwiazania problemu"),
        ("grpc-v-deadline-propagacja", "min", "klient ustawia termin wywolania"),
        ("c-h-przeciek-o-jeden-bajt", "ub", "mozna odczytac lub zapisac dane"),
        ("wniosk-u-zdanie-i-jego-negacja", "ani", "odpowiedz: zdanie p jest prawdziwe"),
        ("llm-h-temperatura", "nie", "a) tak, obnizenie temperatury z 0,9 do 0,1 zadziala"),
        ("aws-u-lambda-cold-start", "eni", "funkcja nawiazuje polaczenie z baza rds"),
    ]
    zle = []
    for key, token, tekst in przypadki:
        zad = zadania[key]
        # token musi być w którejś grupie (inaczej przypadek jest nieaktualny)
        obecny = any(_norm(token) in [_norm(a) for a in alts]
                     for alts in getattr(zad.evaluator, "requires", []))
        if not obecny:
            continue
        if trafienie(token, _norm(tekst)):
            zle.append((key, token, tekst))
    assert not zle, f"token trafia w środek obcego wyrazu: {zle}"

