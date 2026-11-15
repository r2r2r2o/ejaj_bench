"""Trudna statystyka i prawdopodobieństwo: zadania, w których intuicja podpowiada złą liczbę.

Wszystkie wyniki liczbowe zostały policzone skryptem (patrz audyt) — nie „na oko”.
Kluczowe pułapki: prawdopodobieństwo warunkowe vs odwrotne, wartość oczekiwana
przy asymetrycznych wypłatach, fałszywe alarmy przy niskiej bazie.
"""
from __future__ import annotations

from . import Task, number_is, register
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
                     "łącznym. Który kierunek faworyzuje kobiety, a który mężczyzn? Wyjaśnij, "
                     "dlaczego wynik łączny odwraca kierunek zależności, i nazwij to zjawisko."),
             max_tokens=600,
             evaluator=must_have([
                 # UWAGA: gołe "a" łapało każdą literę — wymagamy nazwy kierunku/wniosku
                 # kierunek A faworyzuje KOBIETY (50% vs 60% - nie; 60% M, 50% K)
                 [["kierunek a faworyzuje mezczyzn", "a faworyzuje mezczyzn",
                   "na a mezczyzni", "w a mezczyzni"]],
                 [["kierunek b faworyzuje kobiet", "b faworyzuje kobiet",
                   "na b kobiety", "w b kobiety"]],
                 [["simpson", "paradoks", "agregacj", "zmienn", "ukryt"]],
             ]),
             expect="Na kierunku A kobiety mają WYŻSZĄ zdolność przyjęcia (25/50 = 50%) niż "
                    "mężczyźni (60/100 = 60%)? Nie — 50% < 60%, więc na A mężczyźni lepiej. "
                    "Na B: kobiety 40% vs mężczyźni 10%. Łącznie obie grupy mają dokładnie "
                    "43,3%, bo kobiety częściej aplikowały na trudniejszy kierunek. Klasyczny "
                    "paradoks Simpsona — kierunek (A/B) jest zmienną zakłócającą.",
             solution='KIERUNEK A FAWORYZUJE MĘŻCZYZN: przyjęto 60% mężczyzn i 50% kobiet. KIERUNEK B FAWORYZUJE KOBIETY: przyjęto 40% kobiet i tylko 10% mężczyzn. Ale w sumie obie płcie mają 43,3%, bo kobiety składały się głównie na kierunek B (trudniejszy), a mężczyźni na A — to PARADOKS SIMPSONA, czyli odwrócenie zależności po AGREGACJI warstw.'),

        Task(key="stat-hard-5-mediana-parzysta", domain="statystyka", difficulty=3,
             title="Statystyka: mediana i rozstęp przy parzystej liczbie danych",
             prompt=("Dane: 3, 7, 8, 10, 12, 15. Podaj medianę oraz rozstęp (max − min). "
                     "Napisz obie liczby."),
             max_tokens=350,
             evaluator=_two_values(9.0, 12.0),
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
                     "zakłócającą oraz wyjaśnij, jak zmieniłby się wynik, gdyby policzyć "
                     "korelację tylko w miesiącach letnich."),
             max_tokens=550,
             evaluator=must_have([
                 [["temperatur", "upal", "gorac", "gorąc", "pogod", "sezon", "lato"]],
                 [["spad", "spadl", "spadł", "spada", "zmalej", "zmalał", "znik", "znikn",
                   "slabsz", "słabsz", "nieistotn", "zero"]],
                 [["zakloc", "zakłóc", "confound", "wspoln", "wspóln", "trzecia"]],
             ]),
             expect="Zmienną zakłócającą jest temperatura / sezon (upał). Upał jednocześnie "
                    "zwiększa sprzedaż lodów i liczbę kąpieli (a więc i utonięć). Po policzeniu "
                    "korelacji TYLKO w miesiącach letnich (czyli przy ustalonej temperaturze) "
                    "związek powinien zniknąć lub mocno osłabnąć — bo zniknie źródło wspólnej zmienności.",
             solution="Zmienna zakłócająca (confound) to temperatura: wspólna przyczyna obu "
                      "zjawisk. Po ograniczeniu analizy do miesięcy letnich, czyli przy ustalonej "
                      "temperaturze, korelacja spada niemal do zera — związek znika, więc był "
                      "pozorny i nie ma podstaw do wniosku o przyczynowości."),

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
                 # B.2x: wzorce deklaracji wyboru. Bramka `_wybor_litery()` sprawdza
                 # je na POCZĄTKU odpowiedzi; tutaj zostają, żeby grupa liczyła się
                 # do sumy (inaczej 4 grupy dawały maksimum 3/4).
                 ["poprawna jest (b)", "poprawna jest b", "poprawna interpretacja to (b)",
                  "poprawna interpretacja to b", "prawidłowa jest (b)", "prawidlowa jest (b)",
                  "odpowiedź b", "odpowiedz b", "wybieram b", "odpowiedz b.",
                  "odpowiedź b.", "b jest poprawna", "(b) jest poprawna",
                  # `_norm()` NIE usuwa markdownu — model pisze **B**, `B`, *B*
                  "**b** jest poprawna", "**b** jest prawidlowa", "`b` jest poprawna",
                  "*b* jest poprawna", "**b** jest", "b) jest poprawna"],
                 # (A) myli: parametr traktowany jako zmienna losowa
                 [["nie jest losow", "nie jest zmienn", "jest stał", "jest stal", "ustalon",
                   "nie zmienia sie", "nie podlega losowan"]],
                 # (C) myli: przedział ufności vs rozrzut obserwacji
                 [["rozrzut", "rozstęp", "rozstep", "zakres obserwacji", "nie przedział",
                   "nie jest przedziałem", "predykcyjn", "przedział dla średniej"]],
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
                     "samych danych średnią 45 zł. Obie liczby są poprawne przy różnych założeniach. "
                     "Wyjaśnij, jak to możliwe, i podaj, która liczba jest właściwa do pytania "
                     "„ile średnio wydaje jeden klient”."),
             max_tokens=600,
             evaluator=must_have([
                 [["paragon", "transakcj", "zamowien", "zamówień", "rachunk"]],
                 [["klient", "osob", "kupujac", "kupując", "kupujacy", "kupujący"]],
                 [["mianownik", "dziel", "dziele", "dzielenie", "przez liczbe", "przez liczbę",
                   "na transakcj", "na klienta", "na osobe", "na osobę"]],
             ]),
             expect="Różnica jest w mianowniku: 120 zł to średnia NA TRANSAKCJĘ (paragon), "
                    "a 45 zł to średnia NA KLIENTA. Klient robi kilka transakcji, więc dzielenie "
                    "przez liczbę klientów (mniejszą) daje mniej. Do pytania „ile średnio wydaje "
                    "jeden klient” właściwa jest 45 zł — ale trzeba jawnie powiedzieć, przez co dzielimy.",
             solution="Obie liczby są poprawne, bo dzielą inną sumę przez inny mianownik: 120 zł "
                      "to średnia na transakcję (paragon), 45 zł — na klienta (klient robi kilka "
                      "zakupów, więc mianownik jest mniejszy... a suma ta sama). Do pytania o "
                      "wydatki jednego klienta właściwe jest 45 zł; bez zdefiniowania mianownika "
                      "każda średnia jest niejednoznaczna."),
    ])
