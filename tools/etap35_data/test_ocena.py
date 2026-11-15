# -*- coding: utf-8 -*-
"""Testy regresyjne z analizy odpowiedzi (przebieg 20261111-214702)."""
import ast

P = "/home/user/llm-bench/tests/test_localbench.py"
s = open(P, encoding="utf-8").read()

NOWE = '''def test_ulamek_nie_jest_czescia_liczby_calkowitej():
    """„R = 2,5 Ω” nie może dostać punktu za oczekiwane 2 Ω.

    Wykryte w przebiegu 20261111-214702: `has_num` miał granicę `(?![\\d])`,
    więc po cyfrze mógł stać przecinek i „2,5” trafiało jako „2”.
    Ten sam błąd naprawiono wcześniej w `static_eval.trafienie()` — tutaj został.
    """
    from localbench.tasks import get_tasks

    zadanie = next(t for t in get_tasks() if t.key == "fiz-oporniki")
    assert zadanie.evaluator("R = 2,5 Ω")[0] == 0.0, "ułamek nie może udawać liczby całkowitej"
    assert zadanie.evaluator("R = 2 Ω")[0] == 1.0
    assert zadanie.evaluator("R = 2.0 Ω")[0] == 1.0, "zera po separatorze to ta sama liczba"
    assert zadanie.evaluator("R = 20 Ω")[0] == 0.0


def test_kropka_konca_zdania_nie_blokuje_liczby():
    """„Średnia: 5.” musi dostać punkt — kropka to koniec zdania, nie ułamek.

    Pułapka przy naprawie granicy liczby: zbyt szeroki lookahead `(?!…)` blokował
    też kropkę kończącą zdanie i psuł 7 zadań w rejestrze.
    """
    from localbench.tasks import get_tasks

    for klucz, odp in (("basic-srednia", "Średnia: 5."),
                       ("basic-mediana-3", "Mediana: 7."),
                       ("mat-wyznacznik-3x3", "det = −3.")):
        zadanie = next(t for t in get_tasks() if t.key == klucz)
        ocena, powod = zadanie.evaluator(odp)
        assert ocena == 1.0, f"{klucz}: {powod}"


def test_duze_liczby_calkowite_sa_dokladne():
    """float() zlewa 2^64−1, 2^64 i 2^64−1000 w jedną wartość.

    Wykryte na `u-top-hanoi-64`: prompt żąda „DOKŁADNEJ liczby całkowitej
    (bez notacji naukowej i bez zaokrąglania)”, a ocena przyjmowała każdą
    liczbę blisko 2^64, bo `numbers()` rzutował wszystko na float.
    """
    from localbench.tasks import get_tasks
    from localbench.util import numbers

    dokladna = 18446744073709551615
    assert numbers(str(dokladna)) == [dokladna]
    assert numbers("18446744073709551616") != numbers(str(dokladna))

    zadanie = next(t for t in get_tasks() if t.key == "u-top-hanoi-64")
    assert zadanie.evaluator(str(dokladna))[0] == 1.0
    assert zadanie.evaluator("18446744073709551616")[0] == 0.0
    assert zadanie.evaluator("18446744073709551000")[0] == 0.0
    # zapis ułamkowy przy tak długiej liczbie nie jest „dokładną liczbą całkowitą”
    assert zadanie.evaluator("18446744073709551615,5")[0] == 0.0


def test_tolerancja_zaokraglenia_dziala_ale_nie_za_szeroko():
    """`tol` w zadaniu ma działać, ale nie może przepuszczać dowolnej liczby.

    `mat-procent-skladany-lata` ma tol=2 (10 000·1,05³ = 11576,25), więc
    „11 576 zł” i „11576,25 zł” są poprawne, ale „12 000 zł” już nie.
    `fiz-moc` ma tol=0.5, więc „750,5 W” jest poprawne.
    """
    from localbench.tasks import get_tasks

    procent = next(t for t in get_tasks() if t.key == "mat-procent-skladany-lata")
    assert procent.evaluator("Kwota: 11 576 zł")[0] == 1.0
    assert procent.evaluator("Kwota: 11576 zł")[0] == 1.0
    assert procent.evaluator("Kwota: 11576,25 zł")[0] == 1.0
    assert procent.evaluator("Kwota: 12 000 zł")[0] == 0.0

    moc = next(t for t in get_tasks() if t.key == "fiz-moc")
    assert moc.evaluator("P = 750 W")[0] == 1.0
    assert moc.evaluator("P = 750,5 W")[0] == 1.0     # mieści się w tol=0.5
    assert moc.evaluator("P = 800 W")[0] == 0.0


def test_zadanie_wymagajace_uzasadnienia_nie_przyjmuje_golej_liczby():
    """Zadanie „podaj liczbę I wyjaśnij” nie może brać punktu za samo „42”.

    Przebieg negatywny (wariant „42”) pokazał, że `rozum-ciag` dawał pełny punkt
    odpowiedzi bez zasady ciągu, choć prompt wymaga uzasadnienia w drugiej linii.
    """
    from localbench.tasks import get_tasks

    ciag = next(t for t in get_tasks() if t.key == "rozum-ciag")
    assert ciag.evaluator("42")[0] == 0.0
    assert ciag.evaluator("Następna: 42")[0] == 0.0
    ocena, _ = ciag.evaluator("Następna: 42\\nZasada: każdy wyraz to n*(n+1), różnice rosną o dwa")
    assert ocena == 1.0
    # wzorzec zadania nadal musi przechodzić
    assert ciag.evaluator(ciag.solution)[0] == 1.0


def test_edge_schody_ma_bezspraczny_wzorzec():
    """Wzorzec zadania nie może przeczyć sam sobie.

    `edge-schody` zaczynał się od „3 kondygnacje”, w środku mówił „więc
    wchodzisz 4”, a ewaluator wymaga JEDNEJ liczby przy etykiecie — własne
    `solution` zadania dostawało 0.7 zamiast 1.0.
    """
    from localbench.tasks import get_tasks

    zadanie = next(t for t in get_tasks() if t.key == "edge-schody")
    assert zadanie.evaluator(zadanie.solution)[0] == 1.0
    assert zadanie.evaluator(zadanie.expect)[0] == 1.0
'''

s = s.rstrip("\n") + "\n\n\n" + NOWE
ast.parse(s)
open(P, "w", encoding="utf-8").write(s)
print("dodano 6 testow regresyjnych oceny")
