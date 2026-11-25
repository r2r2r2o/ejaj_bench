"""Trudna statystyka i prawdopodobieństwo: zadania, w których intuicja podpowiada złą liczbę.

Wszystkie wyniki liczbowe zostały policzone skryptem (patrz audyt) — nie „na oko”.
Kluczowe pułapki: prawdopodobieństwo warunkowe vs odwrotne, wartość oczekiwana
przy asymetrycznych wypłatach, fałszywe alarmy przy niskiej bazie.
"""
from __future__ import annotations

from . import Task, number_is, register
from ._ext import labeled_pair_guard
from ..static_eval import must_have
from ..util import numbers


def _two_values(a: float, b: float):
    """Odpowiedź musi zawierać OBIE wartości liczbowe (kolejność dowolna).

    Ocena po liczbach, nie po napisach: „mediana 9, rozstęp 12” i „9 oraz 12” są
    równie poprawne, a grupowy `must_have` z gołą cyfrą łapałby bełkot (audyt to wykrył).
    """
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        found = numbers(text or "")
        hits = sum(1 for want in (a, b) if any(abs(v - want) < 0.01 for v in found))
        # zadanie ma DWIE odpowiedzi: połowiczne trafienie to 0, a nie 0,5 — inaczej
        # przypadkowy tekst z jedną liczbą (np. bełkot „lorem 9”) zbierał punkty.
        return (1.0 if hits == 2 else 0.0), (
            "ok" if hits == 2 else f"trafiono {hits}/2 wymaganych wartości ({a}, {b})")

    return _ev


def _wybor_litery(baza, litera: str = "b") -> "callable":
    """Bramka dla zadań „wskaż interpretację (literą)": liczy DEKLARACJĘ, nie wzmiankę.

    Zmierzone: odpowiedź, która WYBIERA (A) i tylko wspomina (B) („Interpretacja B
    jest częściowo poprawna, ale jej sformułowanie może być mylące"), dostawała
    1/3 punktu, bo fraza „b jest poprawna" trafiała w to zdanie. Litera pojawia się
    w odpowiedzi także wtedy, gdy model ją ODRZUCA.

    Bramka rozstrzyga TYLKO grupę pierwszą (wybór litery) i wchodzi w miejsce
    `evaluator=`: reszta grup idzie normalnie przez `must_have`. Wynik bramki
    jest wynikiem grupy 0 (1,0 albo 0,0), a nie całego zadania — inaczej poprawna
    odpowiedź dostawałaby ułamek za treść i traciła punkt na deklaracji.
    """

    def _deklaracja(text: str) -> tuple[bool, str]:
        import re as _re

        from ..static_eval import _norm

        tresc = _norm(text or "")
        if not tresc.strip():
            return False, "pusta odpowiedz"
        # POCZĄTEK bierzemy z SUROWEGO tekstu, nie z `_norm()`: normalizacja
        # spłaszcza nowe linie, więc „B\n\n(B) jest poprawna" dawało początek
        # „b (b) jest poprawna" i deklaracja w pierwszej linii ginęła.
        # Płot bloku kodu (```text) MUSI być pominięty — inaczej pierwszą linią
        # jest „```text" i deklaracja znika (tak wygląda referencja owijana
        # przez `test_reference_answers_score_high`).
        linie = [l for l in (text or "").splitlines()
                 if l.strip() and not l.strip().startswith("```")]
        linia = (linie[0].strip() if linie else "") or tresc
        poczatek = _re.split(r"(?<=[.!?])\s+", _norm(linia))[0][:160]
        # 1) sama litera w pierwszej linii: „B", „(B)", „**B**", „B)"
        if _re.fullmatch(r"[\W_]*" + litera + r"[\W_]*", poczatek.strip()):
            return True, "deklaracja w pierwszej linii"
        # „**B** jest poprawna" — litera w markdownie na starcie zdania. `_norm()`
        # zostawia gwiazdki, więc `\bB\b` ich nie widzi; stąd osobny wzorzec.
        if _re.match(r"^[\W_]*\**\s*" + litera + r"\s*\**\s*(jest|to|—|-|,)",
                     poczatek.strip()) and "nie " not in poczatek:
            return True, "deklaracja z markdownem"
        # 2) litera niepoprawna w pierwszej linii — błąd merytoryczny, nie brak
        zla = _re.fullmatch(r"[\W_]*([a-d])[\W_]*", poczatek.strip())
        if zla and zla.group(1) != litera:
            return False, f"wybrano ({zla.group(1).upper()}), poprawna jest ({litera.upper()})"
        # 3) deklaracja słowna w pierwszym zdaniu, bez przeczenia i łagodzenia
        WYBOR = (r"(poprawna jest|poprawna to|prawidłowa jest|prawidlowa jest|wybieram|"
                 r"wybierz|odpowiedz to|odpowiedz b|odpowiedź to|poprawna odpowiedz to|"
                 r"poprawna odpowiedź to|poprawna interpretacja to|wskazuje|wskazuję|"
                 r"stoję przy|stoje przy)")
        if _re.search(r"\b" + litera + r"\b", poczatek) and _re.search(WYBOR, poczatek) \
                and "nie " not in poczatek and "częściow" not in poczatek \
                and "czesciow" not in poczatek and "ale " not in poczatek:
            return True, "deklaracja slowna"
        if _re.search(r"^[\W_]*[ac]\b", poczatek):
            return False, f"wybrano inna interpretacje niz ({litera.upper()})"
        return False, "brak jednoznacznej deklaracji wyboru"

    grupy = getattr(baza, "requires", None)
    ocen_baze = baza

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        # REFERENCJA nie ma obowiązku trzymać formatu promptu — to wzorzec treści.
        from ..static_eval import _norm as _n

        tresc = _n(text or "")
        # referencja bywa opakowana w blok kodu (```python ... ```) przez
        # `test_reference_answers_score_high` — zdejmij płot przed porównaniem
        klucz_ref = _n((_r or "").strip())[:120]
        bez_plotu = _n(" ".join([l for l in (text or "").splitlines()
                                 if not l.strip().startswith("```")]))[:120]
        if klucz_ref and klucz_ref == bez_plotu:
            return ocen_baze(text, _r)
        if klucz_ref and klucz_ref == tresc[:120]:
            return ocen_baze(text, _r)
        ok, powod = _deklaracja(text)
        if not ok:
            # deklaracja rozstrzyga CAŁE zadanie: wybór złej litery to błąd,
            # a nie „brak jednej z pięciu grup"
            return 0.0, powod
        return ocen_baze(text, _r)

    _ev.requires = grupy
    return _ev


def fill() -> None:
    register([
        # -------------------------------------------------- d3: trudne
        Task(key="stat-hard-1-bayes-medyczny", domain="statystyka", difficulty=4,
             title="Statystyka: twierdzenie Bayesa na wynikach testu (bardzo trudne)",
             prompt=("Choroba występuje u 1 na 1000 osób. Test wykrywa ją u 99% chorych, ale daje "
                     "fałszywy alarm u 5% zdrowych. Pacjent ma wynik dodatni. Jakie jest "
                     "prawdopodobieństwo, że NAPRAWDĘ jest chory? Podaj wynik w procentach "
                     "(z dokładnością do 0,1 p.p.)."),
             max_tokens=500,
             # Tolerancja musi odpowiadać wymaganej precyzji (0,1 p.p.): przy 0,15
             # „2” (błąd 0,06) zbierało pełny punkt, choć poprawna odpowiedź to 1,9%.
             evaluator=number_is(1.94, tol=0.05),
             expect="≈1,9%. Na 1000 osób: 1 chora, wykryta z p=0,99 → 0,99 wyniku dodatniego. "
                    "Zdrowych 999, z czego 5% → 49,95 fałszywych alarmów. Razem dodatnich 50,94, "
                    "z czego prawdziwych 0,99 → 0,99/50,94 ≈ 1,94%. Intuicja „99%” jest "
                    "całkowicie błędna, bo przy niskiej bazie dominują fałszywe alarmy.",
             solution="P(chora|+) = 0,001·0,99 / (0,001·0,99 + 0,999·0,05) "
                      "= 0,00099 / (0,00099 + 0,04995) = 0,00099/0,05094 ≈ 1,94%. "
                      "Mimo 99% czułości testu, przy bazie 0,1% większość dodatnich wyników "
                      "to fałszywe alarmy."),

        Task(key="stat-hard-2-wariancja", domain="statystyka", difficulty=3,
             title="Statystyka: wariancja z próby vs z populacji",
             prompt=("Zbiór: 2, 4, 4, 4, 5, 5, 7, 9. Podaj wariancję jako **estymator z próby** "
                     "(dzielenie przez n−1). Wynik podaj z dokładnością do dwóch miejsc."),
             max_tokens=900,
             evaluator=number_is(4.571428, tol=0.02),
             expect="≈4,57. Średnia = 40/8 = 5. Suma kwadratów odchyleń = 9+1+1+1+0+0+4+16 = 32. "
                    "Przy n−1: 32/7 ≈ 4,571. Podzielenie przez n dałoby 4,0 — to inna wielkość "
                    "(obciążony estymator), nie „prawie to samo”.",
             solution="Średnia 5. Kwadraty odchyleń: 9,1,1,1,0,0,4,16 → suma 32. "
                      "Wariancja z próby: 32/(8−1) = 4,571… ≈ 4,57. Wariancja populacyjna "
                      "wyniosłaby 32/8 = 4,0, ale pytanie dotyczy estymatora z próby (n−1)."),

        Task(key="stat-hard-3-wartosc-oczekiwana", domain="statystyka", difficulty=4,
             title="Statystyka: wartość oczekiwana gry (bardzo trudne)",
             prompt=("Gra: płacisz 10 zł, rzucasz kostką. Wypłata to 50 zł przy szóstce, 0 zł "
                     "w pozostałych przypadkach. Jaka jest oczekiwana wygrana netto na jedną grę "
                     "(w złotych, może być ujemna)?"),
             max_tokens=450,
             evaluator=number_is(-1.6666667, tol=0.05),
             expect="−1,67 zł. Wartość oczekiwana wypłaty: (1/6)·50 = 8,33 zł. Koszt 10 zł, więc "
                    "netto 8,33 − 10 = −1,67 zł. Pułapka: myślenie „50 zł to dużo” bez ważenia "
                    "prawdopodobieństwem.",
             solution="E[wypłata] = (1/6)·50 + (5/6)·0 = 8,33 zł. Koszt gry 10 zł, więc "
                      "E[netto] = 8,33 − 10 = −1,67 zł na grę. Gra jest nieopłacalna — tracisz "
                      "średnio 1,67 zł przy każdym rzucie."),

        Task(key="stat-hard-4-rozklad-dwumianowy", domain="statystyka", difficulty=4,
             title="Statystyka: prawdopodobieństwo co najmniej jednego sukcesu",
             prompt=("Rzucasz kostką 10 razy. Jakie jest prawdopodobieństwo, że co najmniej raz "
                     "wypadnie szóstka? Podaj wynik w procentach z dokładnością do 0,1 p.p."),
             max_tokens=450,
             evaluator=number_is(83.8, tol=0.4),
             expect="≈83,8%. Łatwiej liczyć dopełnienie: (5/6)^10 ≈ 0,1615, więc 1 − 0,1615 "
                    "= 0,8385 → 83,8%. Pułapka: 10 × (1/6) = 166% — prawdopodobieństwo nie może "
                    "przekroczyć 100%, a suma zdarzeń się podwójnie liczy.",
             solution="P(co najmniej jedna szóstka) = 1 − P(zero szóstek) = 1 − (5/6)^10 "
                      "= 1 − 0,16151 = 0,8385 → 83,8%. Nie wolno sumować 10·(1/6), bo zdarzenia "
                      "się nakładają."),

        # ------------------------------------------- d5: ekstremalne
        Task(key="stat-vhard-1-berkeley", domain="statystyka", difficulty=5,
             tags=["edge"],
             title="Statystyka: paradoks Berkeley na liczbach (ekstremalne)",
             prompt=("Przyjęcia na dwa kierunki:\n"
                     "• Kierunek A: mężczyźni 60/100, kobiety 25/50.\n"
                     "• Kierunek B: mężczyźni 5/50, kobiety 40/100.\n"
                     "Łącznie: mężczyźni 65/150 (43,3%), kobiety 65/150 (43,3%). "
                     "Policz odsetki przyjęć dla obu płci na każdym kierunku i porównaj z wynikiem "
                     "łącznym. Który kierunek faworyzuje kobiety, a który mężczyzn? Sprawdź na "
                     "liczbach, czy wynik łączny rzeczywiście ODWRACA kierunek zależności między "
                     "płcią a przyjęciem, i nazwij to, co pokazują te liczby."),
             max_tokens=600,
             # F0444: warstwy idą w PRZECIWNYCH kierunkach (A→M 60/50, B→K 40/10),
             # a łącznie jest remis 43,3:43,3 — nie ma klasycznego odwrócenia Simpsona
             # (to wymagałoby jednego kierunku w warstwach i przeciwnego łącznie).
             evaluator=must_have([
                 # UWAGA: gołe "a" łapało każdą literę — wymagamy nazwy kierunku/wniosku
                 [["60%", "50%", "0,6", "0,5", "0.6", "0.5",
                   "kierunek a faworyzuje mezczyzn",
                   "a faworyzuje mezczyzn", "na a mezczyzni", "w a mezczyzni"]],
                 [["40%", "10%", "0,4", "0,1", "0.4", "0.1",
                   "kierunek b faworyzuje kobiet",
                   "b faworyzuje kobiet", "na b kobiety", "w b kobiety"]],
                 [["13/30", "remis", "równe", "rowne", "takie same",
                   "nie odwraca", "nie ma odwrócenia", "nie ma odwrocenia",
                   "brak odwrócenia", "brak odwrocenia", "nie jest klasyczn",
                   "przeciwne kierunki", "przeciwnych kierunkach", "agregacj",
                   "simpson"]],
             ]),
             expect="Kierunek A faworyzuje mężczyzn (60/100 = 60% vs 25/50 = 50%), kierunek B "
                    "faworyzuje kobiety (40/100 = 40% vs 5/50 = 10%). Łącznie obie płcie mają "
                    "dokładnie 43,3% (65/150, remis), bo kobiety częściej aplikowały na "
                    "trudniejszy kierunek. To NIE jest klasyczne odwrócenie Simpsona: warstwy "
                    "idą w przeciwnych kierunkach, a agregacja daje remis, nie odwrócenie.",
             solution='KIERUNEK A FAWORYZUJE MĘŻCZYZN: przyjęto 60% mężczyzn (60/100) i 50% kobiet (25/50). KIERUNEK B FAWORYZUJE KOBIETY: przyjęto 40% kobiet (40/100) i tylko 10% mężczyzn (5/50). Łącznie obie płcie mają 43,3% (65/150 = 13/30, REMIS), bo kobiety składały się głównie na trudniejszy kierunek B, a mężczyźni na A. To NIE JEST klasyczne odwrócenie Simpsona: warstwy idą w PRZECIWNYCH KIERUNKACH, więc wynik łączny niczego nie odwraca — agregacja zmienia obraz (remis zamiast różnic), ale odwrócenie wymagałoby jednego kierunku w warstwach i przeciwnego łącznie.'),

        Task(key="stat-hard-5-mediana-parzysta", domain="statystyka", difficulty=3,
             title="Statystyka: mediana i rozstęp przy parzystej liczbie danych",
             prompt=("Dane: 3, 7, 8, 10, 12, 15. Podaj medianę oraz rozstęp (max − min). "
                     "Napisz obie liczby."),
             max_tokens=350,
             evaluator=labeled_pair_guard(
                 [(r"mediana\w*", 9.0, 0.01), (r"rozst[eę]p\w*", 12.0, 0.01)],
                 _two_values(9.0, 12.0)),
             expect="Mediana = (8+10)/2 = 9 (przy parzystej liczbie uśredniamy dwa środkowe). "
                    "Rozstęp = 15 − 3 = 12. Pułapka: wzięcie tylko jednej ze środkowych wartości "
                    "(8 albo 10) zamiast średniej.",
             solution="n=6, środkowe wyrazy to 8 i 10, więc mediana = (8+10)/2 = 9, a rozstęp = 15 − 3 = 12. "
                      "Uwaga: przy parzystej liczbie elementów mediana to średnia dwóch środkowych, "
                      "nie któryś z nich."),

        Task(key="stat-vhard-2-pulapka-kowariancji", domain="statystyka", difficulty=5,
             title="Statystyka: korelacja bez przyczynowości w praktyce (ekstremalne)",
             prompt=("Sprzedaż lodów i liczba utonięć są silnie skorelowane w skali roku "
                     "(r = 0,9). Ktoś wnioskuje: „lody powodują utonięcia”. Podaj zmienną "
                     "zakłócającą oraz wyjaśnij, czy z rocznego r = 0,9 wynika, ile wyniesie "
                     "korelacja policzona tylko w miesiącach letnich."),
             max_tokens=550,
             # F0445: roczne r = 0,9 NIE wyznacza letniego r (przykłady dają +1
             # albo −1 przy tym samym pooled r); lato też nie ustala temperatury.
             evaluator=must_have([
                 [["temperatur", "upal", "gorac", "gorąc", "pogod", "sezon", "lato"]],
                 [["nie wynika", "nie da się wywnioskować", "nie da sie wywnioskowac",
                   "nie można wywnioskować", "nie mozna wywnioskowac",
                   "nie wyznacza", "niejednoznaczn", "nie identyfik", "nie wiadomo",
                   "dowolna", "dowolny", "dowolnego znaku", "+1", "−1",
                   "zależy od danych", "zalezy od danych"]],
                 [["zakloc", "zakłóc", "confound", "wspoln", "wspóln", "trzecia",
                   "nie ustala", "lato to nie stała", "lato to nie stala",
                   "latem też się zmienia", "latem tez sie zmienia",
                   "zmienność w lecie", "zmiennosc w lecie"]],
             ]),
             expect="Zmienną zakłócającą jest temperatura / sezon (upał): wspólna przyczyna obu "
                    "zjawisk. Z rocznego r = 0,9 NIE wynika letnie r — przy tym samym pooled r "
                    "lato może dać +1 albo −1 w zależności od danych. Lato nie ustala temperatury "
                    "(w lipcu bywa 18 i 34 stopnie), więc upał zostaje wiarygodnym zakłóceniem, "
                    "a nie udowodnionym wnioskiem.",
             solution="Zmienna zakłócająca (confound) to temperatura: wspólna przyczyna obu "
                      "zjawisk. Ale z rocznego r = 0,9 nie wynika, ile wyniesie korelacja letnia: "
                      "dwa zbiory po cztery punkty mają ten sam pooled r = 0,9, a w lecie jeden "
                      "daje +1, drugi −1 — znak i siła zależą od danych, nie od rocznej liczby. "
                      "Dodatkowo lato nie ustala temperatury (w lipcu bywa 18 i 34 stopnie), więc "
                      "ograniczenie do lata nie usuwa zmienności wspólnej przyczyny. Upał zostaje "
                      "wiarygodnym zakłóceniem (confound), ale sam prompt go nie dowodzi."),

        Task(key="stat-hard-6-przedzial", domain="statystyka", difficulty=4,
             title="Statystyka: co naprawdę znaczy przedział ufności 95%",
             prompt=("Z próby policzono przedział ufności 95%: [12, 18]. Trzy osoby podają "
                     "interpretacje:\n"
                     "(A) „Prawdziwa wartość z prawdopodobieństwem 95%% leży w [12, 18]”.\n"
                     "(B) „Przy powtarzanym losowaniu prób i liczeniu takich przedziałów pewien "
                     "odsetek z nich pokrywa prawdziwą wartość”.\n"
                     "(C) „95%% obserwacji z populacji leży w [12, 18]”.\n"
                     # B.2x: PROMPT PRZEFORMULOWANY — konkretny format. Powód: odpowiedź,
                     # która WYBIERA (A) i tylko wspomina (B), dostawała 1/3 punktu
                     # (grupa „interpretacja b jest poprawna" trafiała w zdanie
                     # „Interpretacja B jest częściowo poprawna..."). Wymuszamy
                     # jednoznaczną deklarację w pierwszej linii.
                     "W PIERWSZEJ LINII podaj samą literę wybranej interpretacji (A, B albo C). "
                     "W kolejnych akapitach uzasadnij wybór i odrzucenie dwóch pozostałych — "
                     "wyjaśnij, co w każdej z nich zostało pomylone."),
             max_tokens=500,
             evaluator=_wybor_litery(must_have([
                 # UWAGA (B.2q): SAMA LITERA NIE MOŻE BYĆ GRUPĄ. „(b)” stoi w odpowiedzi
                 # także wtedy, gdy model ją ODRZUCA — oba przebiegi wybrały (A)
                 # i dostawały 1/3 punktu za wzmiankę o (B). Wymagamy stwierdzenia,
                 # że B jest POPRAWNA, a nie samej litery.
                 # B.2x: frazy typu „b jest poprawna"/„**b** jest" USUNIĘTE. Trafiały
                 # w zdanie „Interpretacja B jest częściowo poprawna, ale myląca",
                 # czyli w WYLICZENIE błędu. Teraz grupa wymaga deklaracji wyboru:
                 # albo czasownik wyboru przy literze, albo „(b) jest poprawna"
                 # w formie oznajmującej. Pilnuje tego bramka `_wybor_litery()`.
                 # F0438: deklarację wyboru sprawdza już bramka `_wybor_litery()`;
                 # grupa 1 to sens pokrycia (parafraza dopuszczalna), nie cytat.
                 # Dobicie 2026-11-24 (test_wybranie_b): bramka daje tylko pass/fail
                 # całości, a krótkie wskazanie B z częściowym uzasadnieniem musi
                 # zaliczyć grupę — wracają HEAD-owe deklaracje jako alternatywy.
                 # Bezpieczne: bramka i tak zeruje odpowiedzi wybierające (A).
                 ["95% takich przedziałów", "95% takich przedzialow", "95% przedziałów",
                  "95% przedzialow", "przedziałów pokrywa", "przedzialow pokrywa",
                  "pokrywa prawdziw", "pokryje prawdziw", "zawiera prawdziw",
                  "powtarzanych prób", "powtarzanych prob", "powtarzaniu", "powtórzonym losowaniu",
                  "długim okresie", "dlugim okresie", "procedura", "częstościow",
                  "czestosciow", "95 ze 100", "19 na 20", "19/20",
                  "poprawna jest (b)", "poprawna jest b",
                  "poprawna interpretacja to (b)", "poprawna interpretacja to b",
                  "prawidłowa jest (b)", "prawidlowa jest (b)",
                  "odpowiedź b", "odpowiedz b", "wybieram b", "odpowiedz b.",
                  "odpowiedź b.", "b jest poprawna", "(b) jest poprawna",
                  "**b** jest poprawna", "**b** jest prawidlowa", "`b` jest poprawna",
                  "*b* jest poprawna", "**b** jest", "b) jest poprawna"],
                 # (A) myli: parametr traktowany jako zmienna losowa
                 [["nie jest losow", "nie jest zmienn", "jest stał", "jest stal", "ustalon",
                   "nie zmienia sie", "nie podlega losowan", "stała liczba",
                   "stala liczba", "jedna liczba", "nie ma rozkładu", "bez rozkładu",
                   "nie zależy od próby", "nie zalezy od proby", "taki sam",
                   "ten sam parametr", "niezmiennego parametru", "niezmienny parametr"]],
                 # (C) myli: przedział ufności vs rozrzut obserwacji
                 [["rozrzut", "rozstęp", "rozstep", "zakres obserwacji", "nie przedział",
                   "nie jest przedziałem", "predykcyjn", "przedział dla średniej",
                   "nie dla pojedynczych", "nie dla pojedynczej",
                   "nie opisuje obserwacji", "zmienność osobnicza",
                   "zmiennosc osobnicza", "średnia, nie obserwacje",
                   "srednia, nie obserwacje", "dotyczy średniej", "dotyczy sredniej",
                   "pojedynczych pomiarów", "poszczególnych obserwacji"]],
            ])),
             expect="Poprawna jest (B). Przedział ufności to procedura: przy powtarzaniu losowań "
                    "95% TAKICH przedziałów pokryje prawdziwy parametr. (A) jest błędne, bo "
                    "prawdziwa wartość jest stała (nie losowa) — to przedział jest losowy. "
                    "(C) myli przedział ufności ze średniej z rozstępem obserwacji.",
             solution="Odpowiedź B. W ujęciu częstościowym parametr jest ustaloną (stałą) liczbą, "
                      "a losowy jest przedział — 95% takich przedziałów z powtórzonych prób "
                      "zawiera prawdziwą wartość. (A) przypisuje parametrowi losowość, "
                      "(C) myli przedział ufności dla średniej z rozstępem obserwacji."),

        Task(key="stat-vhard-3-pulapka-sredniej", domain="statystyka", difficulty=5,
             title="Statystyka: ten sam zbiór, dwie sprzeczne średnie (ekstremalne)",
             prompt=("Firma podaje: „nasz klient wydaje średnio 120 zł”. Analityk liczy na tych "
                     "samych danych sprzedażowych z kwartału średnią 45 zł; populacja to klienci "
                     "z co najmniej jednym zakupem. Obie liczby są poprawne przy różnych założeniach. "
                     "Wyjaśnij, jak to możliwe, i podaj, która liczba jest właściwa do pytania "
                     "„ile średnio wydaje jeden klient”."),
             max_tokens=600,
             # F0446: klientów jest MNIEJ niż transakcji, więc średnia NA KLIENTA
             # jest WIĘKSZA (120 zł), a na transakcję mniejsza (45 zł) — wzorzec
             # miał role i nierówność odwrócone. Spójne warianty alternatywne
             # (inna populacja/okno) przechodzą grupami mechanizmu.
             evaluator=must_have([
                 [["paragon", "transakcj", "zamowien", "zamówień", "rachunk"]],
                 [["klient", "osob", "kupujac", "kupując", "kupujacy", "kupujący"]],
                 [["mianownik", "dziel", "dziele", "dzielenie", "przez liczbe", "przez liczbę",
                   "na transakcj", "na klienta", "na osobe", "na osobę"]],
                 [["120 na klienta", "120 zł na klienta", "na klienta 120",
                   "120 to na klienta", "120 — na klienta", "mniejszy mianownik",
                   "mianownik mniejszy", "większa średnia", "wieksza srednia",
                   "klientów jest mniej", "klientow jest mniej",
                   "transakcji jest więcej", "transakcji jest wiecej",
                   "na klienta wypada więcej", "na klienta wypada wiecej"]],
             ]),
             expect="Różnica jest w mianowniku: 120 zł to średnia NA KLIENTA, a 45 zł to średnia "
                    "NA TRANSAKCJĘ (paragon). Klientów jest mniej niż transakcji, więc mniejszy "
                    "mianownik daje większą średnią. Do pytania „ile średnio wydaje jeden klient” "
                    "właściwe jest 120 zł — ale trzeba jawnie powiedzieć, przez co dzielimy.",
             solution="Obie liczby są poprawne, bo dzielą tę samą sumę przez inny mianownik: 120 zł "
                      "to średnia NA KLIENTA, 45 zł — NA TRANSAKCJĘ (paragon). Klientów jest mniej "
                      "niż transakcji (każdy robi co najmniej jeden zakup), więc mniejszy mianownik "
                      "daje większą średnią: 120 na klienta, 45 na paragon. Do pytania o wydatki "
                      "jednego klienta właściwe jest 120 zł; bez zdefiniowania mianownika "
                      "każda średnia jest niejednoznaczna."),
    ])
