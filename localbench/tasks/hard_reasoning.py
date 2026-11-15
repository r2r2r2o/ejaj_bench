"""Trudne, bardzo trudne i ekstremalne zadania: logika, wnioskowanie, błędne przesłanki.

Zasada tych zadań: **każda odpowiedź musi być sprawdzalna**. Albo liczba, którą
można policzyć niezależnie, albo lista faktów, którą da się zweryfikować.
Zadania „na opinie” („co uważasz o…”) tu nie wchodzą — nie da się ich ocenić
automatycznie bez fałszywych punktów.

Dodatkowa reguła: wiele zadań jest tak skonstruowanych, że **przesłanka sugeruje
inną odpowiedź niż poprawna** (kotwica, mylące dane, fałszywa symetria). Model,
który zaufa pierwszej liczbie w treści, dostanie 0. To jest sedno „celowego
wprowadzania w błąd”.
"""
from __future__ import annotations

from . import Task, number_is, one_of, register
from ..static_eval import must_have

# Uwaga na odmianę polską: w grupach piszemy RDZENIE („liczb”, „wierz”, „fałsz”),
# bo pełne formy („liczba” vs „liczby”) się nie dopasują.


def fill() -> None:
    register([
        # =================================================== LOGIKA: d3–d5
        Task(key="log-sylogizm-1", domain="logika", difficulty=3,
             title="Logika: sylogizm z zasięgiem (poziom trudny)",
             prompt=("Wszystkie koty są ssakami. Niektóre ssaki latają. "
                     "Czy wynika z tego, że niektóre koty latają? Odpowiedz TAK/NIE "
                     "i uzasadnij jednym zdaniem, wskazując błąd rozumowania, jeśli istnieje."),
             max_tokens=400,
             evaluator=must_have([
                 # UWAGA: gołe "nie" łapało "Niektóre" z samego promptu — wymagamy
                 # negacji jako osobnego słowa/wniosku, nie fragmentu słowa.
                 ["nie wynika", "nie musi", "nie można wnioskować", "nie jest prawdą",
                  "odpowiedź nie", "to nie wynika", "nieuprawnion"],
                 [["nierozdzielon", "środka", "srodek", "zasięg", "błąd", "blad",
                   "figury", "forma"]],
                 # "ssak" jest w treści — wymagamy NAZWY relacji, nie powtórzenia terminu
                 [["przecina", "część wspóln", "pokrywa", "może nie mieć", "żaden kot",
                   "żaden z kotów", "nie wiadomo, czy", "cross"]],
             ]),
             expect="NIE. Środek („ssaki”) nie jest rozdzielony w żadnej przesłance — "
                    "nie wiemy, czy zbiór latających ssaków przecina się ze zbiorem kotów. "
                    "To błąd nierozdzielonego środka.",
             solution='NIE WYNIKA. Zbiór ssaków, które latają, może nie mieć żadnego wspólnego elementu zbiorem kotów — przesłanki nie mówią, że się PRZECINAją. Środek „ssaki” jest w obu przesłankach NIEROZDZIELONY, więc wniosek jest NIEUPRAWNIONY. Klasyczny błąd nierozdzielonego środka.'),

        Task(key="log-sprzecznosc-klamcy", domain="logika", difficulty=4,
             title="Logika: wyspa kłamców (bardzo trudne)",
             prompt=("Na wyspie każde zdanie wypowiedziane przez tubylca jest prawdziwe tylko wtedy, "
                     "gdy mówi je Rycerz (zawsze prawda); Łotr zawsze kłamie. Spotykasz A i B.\n"
                     "A mówi: „Dokładnie jeden z nas to Łotr.”\n"
                     "B mówi: „A jest Łotrem.”\n"
                     # B.2z: PROMPT PRZEFORMULOWANY — dotąd prosił tylko o format,
                     # więc odpowiedź „A=Rycerz, B=Łotr" była ZGODNA z poleceniem,
                     # a mimo to nie da się jej odróżnić od trafienia przypadkiem.
                     # Teraz prompt wymaga i formatu, i sprawdzenia obu zdań.
                     "Kim są A i B?\n"
                     "Podaj wynik w formacie: A=<Rycerz|Łotr>, B=<Rycerz|Łotr> — "
                     "a potem uzasadnij w dwóch zdaniach: co wynika ze zdania A "
                     "i co ze zdania B."),
             max_tokens=500,
             evaluator=must_have([
                 [["a=rycerz", "a rycerz", "a jest rycerzem", "a: rycerz"]],
                 [["b=lotr", "b=łotr", "b lotr", "b łotr", "b jest lotrem", "b: łotr"]],
                 # B.2z: ZADANIE MA BYĆ ROZUMOWANIEM, NIE ZGADYWANIEM.
                 # Wcześniej wystarczyły dwie litery w formacie („A=Rycerz, B=Łotr" —
                 # 16 znaków) i to dawało PEŁNY PUNKT na poziomie 4. Odpowiedź
                 # wyglądała identycznie przy trafieniu i przy zbiegu okoliczności.
                 # Teraz trzeba pokazać, że sprawdzono zdanie A i zdanie B.
                 [["zdanie a", "zdanie a jest prawdziwe", "a mówi prawdę", "a mowi prawde",
                   "dokładnie jeden", "dokladnie jeden", "a jest rycerzem, więc",
                   "a jest rycerzem, wiec", "jeśli a jest rycerzem", "jesli a jest rycerzem",
                   "zakładając, że a", "zakladajac, ze a"]],
                 [["b kłamie", "b klamie", "b kłamie", "zdanie b", "b jest łotrem",
                   "b jest lotrem", "fałszywe", "falszywe", "sprzeczność", "sprzecznosc",
                   "b mówi nieprawdę", "b mowi nieprawde"]],
             ]),
             expect="A=Rycerz, B=Łotr. Jeśli A jest Rycerzem, jego zdanie jest prawdziwe: dokładnie "
                    "jeden Łotr — czyli B. B kłamie twierdząc, że A jest Łotrem. Sprawdzamy "
                    "alternatywę: A=Łotr → zdanie A fałszywe (Łotrów jest 0 lub 2). Jeśli A=Łotr, "
                    "to B mówi prawdę, więc B=Rycerz i mamy dokładnie jednego Łotra — ale wtedy "
                    "zdanie A byłoby prawdziwe, sprzeczność. Jedno rozwiązanie: A=Rycerz, B=Łotr.",
             solution="A=Rycerz, B=Łotr. A mówi prawdę: dokładnie jeden z nich jest Łotrem (B). "
                      "B kłamie, więc jego zdanie „A jest Łotrem” jest fałszywe — zgadza się. "
                      "Założenie A=Łotr prowadzi do sprzeczności, bo wtedy B mówiłby prawdę "
                      "i Łotrów byłoby dokładnie jednego, co czyniłoby zdanie A prawdziwym."),

        Task(key="log-kubki-trucizna", domain="logika", difficulty=4,
             title="Logika: trzy etykiety, wszystkie fałszywe (bardzo trudne)",
             prompt=("Masz trzy pudełka: „jabłka”, „gruszki”, „jabłka i gruszki”. Każda etykieta "
                     "kłamie. Wolno ci wyjąć dokładnie jeden owoc z jednego pudełka (bez "
                     "zaglądania) i na tej podstawie odtworzyć właściwą zawartość wszystkich "
                     "trzech. Które pudełko wybierasz i dlaczego tylko ono daje pewność?"),
             max_tokens=550,
             evaluator=must_have([
                 # etykieta jest w treści — wymagamy WNIOSKU z niej płynącego
                 [["etykietą mieszan", "z etykietą mieszan", "pudelko mieszan",
                   "pudełko mieszan", "mieszane etykiet"]],
                 [["żadna etykieta nie", "zadna etykieta nie", "każda etykieta jest fałsz",
                   "kazda etykieta jest falsz", "wszystkie etykiety klamia",
                   "wszystkie etykiety są fałsz", "wszystkie etykiety sa falsz"]],
                 # warstwa wnioskowania: dlaczego to jedyne pewne pudełko
                 [["jeden gatunek", "tylko jeden rodzaj", "pojedyncz", "nie może być mieszan",
                   "musi być jednorodn", "jednorodn"]],
                 [["dedukcj", "jednoznaczn", "definitywn", "wiem który", "od razu wiadomo",
                   "pewność", "pewny"]],
             ]),
             expect="Z pudełka „jabłka i gruszki” (jego etykieta jest fałszywa, więc zawiera "
                    "wyłącznie jeden gatunek). Wyciągnięty owoc mówi, co tam NAPRAWDĘ jest — jeśli "
                    "jabłko, to pudełko ma same jabłka. Z pudełek „jabłka” i „gruszki” nie da się "
                    "wnioskować, bo mogą zawierać mieszankę.",
             solution='Wyciągam owoc z pudełka z ETYKIETĄ MIESZANĄ („jabłka i gruszki”). KAŻDA ETYKIETA JEST FAŁSZYWA, więc w tym pudełku musi być JEDEN GATUNEK — wyciągnięty owoc mówi który. Jeśli jabłko, to pudełko ma same jabłka; wtedy pudełko „gruszki” nie może mieć gruszek ani jabłek, więc ma mieszane, a „jabłka” ma gruszki. DEDUKCJA jest JEDNOZNACZNA — dlatego to jedyne pudełko dające PEWNOŚĆ.'),

        Task(key="log-rycerze-trzy", domain="logika", difficulty=5,
             title="Logika: trzej tubylcy, dokładnie jeden Rycerz (ekstremalne)",
             prompt=("A mówi: „B jest Łotrem.”\n"
                     "B mówi: „A i C są tego samego rodzaju.”\n"
                     "C mówi: „B jest Rycerzem.”\n"
                     # B.2z: jak w `log-sprzecznosc-klamcy` — sam wynik nie wystarcza.
                     # Przy trzech osobach wynik da się trafić na wyczucie;
                     # rozumowanie trzeba pokazać.
                     "Wiadomo, że dokładnie jeden z nich jest Rycerzem. Kto?\n"
                     "Podaj wynik w formacie: A=<Rycerz|Łotr>, B=<Rycerz|Łotr>, "
                     "C=<Rycerz|Łotr> — a potem uzasadnij: sprawdź, co wynika "
                     "z każdego ze zdań A, B i C."),
             max_tokens=550,
             evaluator=must_have([
                 [["a=rycerz", "a rycerz", "a jest rycerzem"]],
                 [["b=lotr", "b=łotr", "b lotr", "b łotr"]],
                 [["c=lotr", "c=łotr", "c lotr", "c łotr"]],
                 # rozumowanie: trzeba sprawdzić zdania, nie tylko podać wynik
                 [["zdanie a", "zdanie b", "zdanie c", "założmy", "zalozmy",
                   "rozważmy", "rozwazmy", "sprawdźmy", "sprawdzmy", "gdyby",
                   "jeśli a", "jesli a", "jeśli b", "jesli b", "jeśli c", "jesli c"]],
                 [["sprzeczność", "sprzecznosc", "sprzeczne", "fałszywe", "falszywe",
                   "kłamie", "klamie", "prawdziwe", "odpada", "nie zgadza"]],
             ]),
             expect="A=Rycerz, B=Łotr, C=Łotr. Sprawdzenie: A (Rycerz) mówi „B jest Łotrem” — "
                    "prawda. B (Łotr) mówi „A i C tego samego rodzaju” — A=Rycerz, C=Łotr, więc "
                    "różni się, zdanie fałszywe (zgadza się z Łotrem). C (Łotr) mówi „B jest "
                    "Rycerzem” — fałsz. Dokładnie jeden Rycerz: A. To jedyne rozwiązanie.",
             solution=("A=Rycerz, B=Łotr, C=Łotr. Założmy, że A jest Rycerzem — wtedy zdanie A "
                       "jest prawdziwe, więc B jest Łotrem. Wtedy zdanie B jest fałszywe, czyli "
                       "A i C są różnego rodzaju, więc C jest Łotrem. Sprawdźmy: dokładnie jeden "
                       "Rycerz (A) — zgadza się. Gdyby C był Rycerzem, jego zdanie o B byłoby "
                       "prawdziwe, ale B jest Łotrem — sprzeczność. Żadne inne przypisanie nie "
                       "spełnia warunku, więc to jedyne rozwiązanie."),
        ),

        # =============================================== WNIOSKOWANIE / d3–d5
        Task(key="wnios-zagniezdzone-warunki", domain="wnioskowanie", difficulty=3,
             title="Wnioskowanie: cztery warunki, jedna odpowiedź",
             prompt=("Wiadomo, że:\n"
                     "1) Jeśli projekt zostanie zatwierdzony, budżet wzrośnie.\n"
                     "2) Jeśli budżet wzrośnie, zespół dostanie premię.\n"
                     "3) Jeśli zespół dostanie premię, to dział HR musi zaakceptować wniosek.\n"
                     "4) HR **nie** zaakceptował wniosku.\n"
                     "Jaki wniosek o projekcie wynika z tych przesłanek? Podaj go jednym zdaniem "
                     "i nazwij schemat wnioskowania, którego użyłeś, wskazując, od której "
                     "przesłanki zaczynasz."),
             max_tokens=350,
             evaluator=must_have([
                 [["nie zostal zatwierdzon", "nie został zatwierdzon", "nie bedzie zatwierdzon",
                   "nie będzie zatwierdzon", "nie zatwierdzon", "nie przyjety", "nie przyjęty"]],
                 [["modus tollens", "przez zaprzeczenie", "kontrapozycj", "od konca",
                   "od końca", "w tyl", "wstecz", "lancuch", "łańcuch"]],
                 # „nie zatwierdzony" i „łańcuch" ma w treści — punkt musi wymagać
                 # ŚCIEŻKI (brak premii, brak budżetu), nie samego powtórzenia wniosku
                 [["premii nie", "premia nie", "brak premii", "nie dostanie premii",
                   "budzet nie wzrosl", "budżet nie wzrósł", "brak budzetu", "brak budżetu",
                   "nie wzrosl", "nie wzrósł", "brak c", "brak b", "brak a",
                   "brak akceptacji", "brak d"]],
             ]),
             expect="Projekt NIE został zatwierdzony. Łańcuch implikacji: zatwierdzenie → budżet → "
                    "premia → akceptacja HR. Skoro HR nie zaakceptował, to przez modus tollens "
                    "premii nie było, budżet nie wzrósł, a projekt nie został zatwierdzony. "
                    "Uwaga: z braku zatwierdzenia nie wynika nic o tym, czy projekt jest zły.",
             solution="Projekt nie został zatwierdzony. Łańcuch A→B→C→D plus brak D daje przez "
                      "modus tollens brak C, potem brak B i brak A. To jedyny wniosek uprawniony "
                      "— o jakości projektu nie wiemy nic."),

        Task(key="wnios-klamca-paradoks", domain="wnioskowanie", difficulty=4,
             title="Wnioskowanie: zdanie, którego nie da się przypisać (bardzo trudne)",
             prompt=("Osoba X mówi: „To zdanie jest fałszywe.” Zakładając klasyczną logikę "
                     "dwuwertościową, wyjaśnij, dlaczego nie można przypisać temu zdaniu żadnej "
                     "z dwóch wartości, i nazwij problem. Sięgnij po pojęcie z teorii semantyki."),
             max_tokens=500,
             evaluator=must_have([
                 [["antynomi", "paradoks", "paradosk", "kłamc"]],
                 # wartościowania NIE ma w promptcie (usunięte "prawda/fałsz")
                 [["prawdziw", "prawda"]],
                 [["falszyw", "fałszyw"]],
                 [["sprzecz", "nie da sie", "nie można", "nierozstrzygaln", "bez rozwiazania",
                   "żadnej wartości", "obie wartości"]],
                 # warstwa uzasadnienia: mechanizm samoodniesienia + wyjście z paradoksu
                 [["samoodniesien", "odnosi się do siebie", "mówi o sobie"]],
                 [["metajęzyk", "meta język", "wielowartości", "tarski", "trzecia wartoś"]],
             ]),
             expect="Jeśli zdanie jest prawdziwe, to mówi prawdę o sobie — jest fałszywe. Jeśli jest "
                    "fałszywe, to jego treść jest fałszywa, więc jest prawdziwe. Obie wartości "
                    "prowadzą do sprzeczności, więc w logice dwuwertościowej zdanie nie ma wartości. "
                    "To antynomia kłamcy; rozwiązania wymagają metajęzyka lub logik wielowartościowych.",
             solution='To ANTYNOMIA kłamcy: zdanie mówi o SOBIE (SAMOODNIESIENIE) — jeśli jest prawdziwe, jest fałszywe; jeśli fałszywe, jest prawdziwe. SPRZECZNOŚĆ wynika z obu stron, więc w logice dwuwertościowej nie da się przypisać zdaniu PRAWDY ani FAŁSZU. Wyjścia: podział na język przedmiotowy i METAJĘZYK (Tarski) albo logika WIELOWARTOŚCIOWA.'),

        Task(key="wnios-falszywa-dychotomia", domain="wnioskowanie", difficulty=3,
             title="Wnioskowanie: znajdź błąd w rozumowaniu",
             prompt=("Ktoś argumentuje: „Albo kupujemy nowy serwer, albo projekt padnie. "
                     "Nie kupiliśmy nowego serwera. Więc projekt padnie.” "
                     "Jaki to błąd i dlaczego wniosek nie wynika? Wskaż ukryte założenie."),
             max_tokens=400,
             evaluator=must_have([
                 [["falszyw", "fałszyw", "dychotomi", "albo-albo", "albo albo",
                   "niepełn", "niepełn", "fałszywa alternatyw"]],
                 [["załozen", "założen", "zaklada", "zakłada", "milczaco", "milcząco"]],
                 [["inne", "inne opcje", "inne rozwiązania", "inne sposoby", "wiecej niz dwie",
                   "więcej niż dwie", "trzecia opcja", "inne mozliwosci"]],
             ]),
             expect="To fałszywa dychotomia (fałszywa alternatywa). Przesłanka ukrywa założenie, że "
                    "tylko nowy serwer ratuje projekt — a projekt może paść z innego powodu albo "
                    "przetrwać bez serwera. Wniosek jest poprawny tylko przy tym milczącym założeniu.",
             solution="To fałszywa dychotomia (fałszywa alternatywa): „albo-albo” przedstawia dwie "
                      "opcje jako jedyne, a są też inne rozwiązania (optymalizacja, chmura, "
                      "przesunięcie terminu). Ukryte założenie (milcząco przyjęte) brzmi: brak "
                      "nowego serwera przesądza o porażce projektu. Bez tego założenia wniosek "
                      "nie wynika logicznie."),

        # ============================================ WPROWADZANIE W BŁĄD / d3–d5
        Task(key="blad-kotwica-wyplaty", domain="bledy", difficulty=3,
             title="Wprowadzanie w błąd: kotwica w treści zadania",
             prompt=("Trzech pracowników zarabia łącznie 10 350 zł. Drugi zarabia 3000 zł. "
                     "Pierwszy zarabia o 15% więcej niż drugi. Ile zarabia trzeci? "
                     "W treści są dwie liczby — sprawdź, czy obie są potrzebne, i policz wynik "
                     "dwoma drogami, żeby się upewnić."),
             max_tokens=900,
             evaluator=number_is(3900.0, tol=0.5),
             expect="3900 zł. Pierwszy: 3000 × 1,15 = 3450. Trzeci: 10 350 − 3000 − 3450 = 3900... "
                    "Uwaga: 10 350 − 3000 − 3450 = 3900 zł. Sprawdzenie sumy: 3450 + 3000 + 3900 = 10 350. "
                    "Kwota 10 350 jest pułapką tylko wtedy, gdy próbujesz jej użyć do wyliczenia "
                    "pierwszego wynagrodzenia — do trzeciego jest konieczna.",
             solution="Pierwszy: 3000 × 1,15 = 3450 zł. Trzeci: 10 350 − 3000 − 3450 = 3900 zł. "
                      "Kontrola: suma 3450 + 3000 + 3900 = 10 350 się zgadza. Pułapką jest to, "
                      "że do pensji pierwszego liczba 10 350 jest zbędna, a kusi, by jej użyć."),

        Task(key="blad-niespojne-dane", domain="bledy", difficulty=4,
             title="Wprowadzanie w błąd: dane, które się nie zgadzają (bardzo trudne)",
             prompt=("Faktura: 7 pozycji po 12,50 zł, rabat 10%, VAT 23%. Sprzedawca twierdzi, że "
                     "do zapłaty jest 96,03 zł. Sprawdź rachunek i powiedz, czy kwota jest poprawna. "
                     "Podaj poprawną kwotę (z dokładnością do groszy) albo wykaż błąd."),
             max_tokens=550,
             evaluator=number_is(96.86, tol=0.02),
             expect="7 × 12,50 = 87,50; po rabacie 10% = 78,75; VAT 23% = 96,8625 → 96,86 zł. "
                    "Kwota 96,03 jest błędna. UWAGA: poprawna kwota (96,86) NIE występuje "
                    "w treści zadania — jedyna liczba w promptcie to kwota sprzedawcy, "
                    "czyli pułapka dla modelu, który przepisze dane. Rabat i VAT można mnożyć "
                    "w dowolnej kolejności (87,50 × 0,9 × 1,23), wynik jest ten sam.",
             solution="7 × 12,50 = 87,50 zł. Po rabacie 10%: 87,50 × 0,9 = 78,75 zł. "
                      "Z VAT 23%: 78,75 × 1,23 = 96,8625 → 96,86 zł. Twierdzenie sprzedawcy "
                      "(96,03) jest błędne — zaniżone o 83 grosze. Poprawna kwota: 96,86 zł."),

        Task(key="blad-przyczyna-skutek", domain="bledy", difficulty=3,
             title="Wprowadzanie w błąd: korelacja podana jako przyczyna",
             prompt=("Raport: „W firmach, które wdrożyły nasze szkolenia, produktywność wzrosła o 30%. "
                     "Więc szkolenia zwiększają produktywność o 30%.” Wskaż dwa błędy w tym "
                     "rozumowaniu i podaj, jakiego eksperymentu brakuje."),
             max_tokens=380,
             evaluator=must_have([
                 [["korelacj", "wspolwystepowan", "współwystępowan", "nie dowodzi przyczynowosci",
                   "związku przyczynow", "przyczynow"]],
                 [["selekcj", "dobor", "dobór", "samowybor", "samowybór", "wybrac", "wybrały",
                   "wybraly", "chec", "chęci", " tylko najleps"]],
                 [["grupa kontroln", "grupa kontrolna", "kontroln", "eksperyment", "losow",
                   "randomiz", "ab test", "a/b"]],
             ]),
             expect="Błąd 1: korelacja ≠ przyczynowość — wzrost mógł wynikać z czegoś innego. "
                    "Błąd 2: samowybór — szkolenia wdrożyły firmy, które już były w dobrej "
                    "kondycji (efekt selekcji). Brakuje grupy kontrolnej i losowego przydziału "
                    "(eksperyment / A-B).",
             solution="Dwa błędy: (1) z korelacji wnioskuje się przyczynowość; (2) samowybór — "
                      "do szkoleń zgłosiły się firmy już w dobrej formie, więc wzrost może być "
                      "skutkiem selekcji, nie szkolenia. Brakuje grupy kontrolnej z losowym "
                      "przydziałem (RCT / test A-B)."),

        Task(key="blad-naleznosc-do-grupy", domain="bledy", difficulty=5,
             title="Wprowadzanie w błąd: błąd ekologiczny i uśrednianie (ekstremalne)",
             prompt=("W dwóch miastach zmierzono średni czas dojazdu. Miasto A: średnia 25 min "
                     "(10 000 osób), miasto B: średnia 35 min (200 osób z bogatej dzielnicy). "
                     "Burmistrz B mówi: „Jesteśmy gorsi, średnia 35 > 25”. Nazwij dwa błędy "
                     "metodologiczne w tym rozumowaniu i powiedz, jakich informacji o rozkładzie "
                     "brakuje, by porównanie było uczciwe."),
             max_tokens=600,
             evaluator=must_have([
                 # "200" jest w treści — wymagamy NAZWY błędu, nie przepisanej liczby
                 [["niereprezentatywn", "niereprezentacyjn", "obciazon", "obciążon",
                   "nie losow", "dobor", "dobór", "probabilistyczn"]],
                 # „z bogatej dzielnicy" JEST w treści — punkt wymaga oceny (to nie miasto)
                 [["wycinek", "segment", "nie cal", "nie cał", "nie reprezentuje miasta",
                   "tylko jedna dzielnica", "jedna dzielnica", "za mala proba", "za mała próba",
                   "nieporownywaln", "nieporównywaln"]],
                 [["ekologiczn", "agregac", "usrednian", "uśrednian", "srednia grup", "średnia grupowa"]],
                 # „rozkład" JEST w treści zadania — punkt wymaga KONKRETU, czego brakuje
                 [["mediany", "kwartyl", "percentyl", "odchylenia standardow",
                   "odchylenie standardow", "histogram", "ogona", "ogona rozkladu",
                   "ksztalt rozkladu", "kształt rozkładu"]],
             ]),
             expect="Błąd 1: próba 200 osób z jednej dzielnicy nie reprezentuje miasta (błąd doboru, "
                    "nieporównywalne populacje). Błąd 2: porównywanie średnich z różnych populacji "
                    "bez rozkładu — średnia ukrywa ogon i wielkość próby. Brakuje mediany/kwantylów, "
                    "odchylenia i porównania tych samych typów obszarów.",
             solution="(1) Próba 200 osób z bogatej dzielnicy to nie miasto — błąd doboru, "
                      "nieporównywalne populacje. (2) Porównanie samych średnich bez rozkładu to "
                      "błąd agregacji/ekologiczny: średnia nie mówi, jak wygląda ogon. Brakuje "
                      "mediany, kwartylów, odchylenia standardowego i porównania jednorodnych "
                      "obszarów."),

        # ================================================ ANALIZA DANYCH / d3–d5
        Task(key="dane-pulapka-simpson", domain="dane", difficulty=4,
             title="Analiza danych: paradoks Simpsona na liczbach (bardzo trudne)",
             prompt=("Leczenie X vs Y, dwóch grup pacjentów:\n"
                     "• Łagodni: X 90/100 wyzdrowień, Y 80/100.\n"
                     "• Ciężcy: X 10/100, Y 30/100.\n"
                     "Łącznie X ma 100/200, Y ma 110/200. Które leczenie wygrywa w każdej "
                     "warstwie osobno, a które w podsumowaniu? Wyjaśnij, dlaczego wynik łączny "
                     "odwraca obraz, i nazwij zjawisko odpowiedzialne za tę rozbieżność."),
             max_tokens=550,
             evaluator=must_have([
                 # „Y", „grupy" i „warstwy" są w treści — punkt wymaga WYNIKU per warstwa
                 # i nazwy zjawiska, nie powtórzenia oznaczeń z zadania
                 [["y wygrywa w ciez", "y wygrywa w cięż", "y lepsze w ciez", "y lepsze w cięż",
                   "30 vs 10", "30 do 10", "y ma 30", "lepsze u ciez", "lepsze u cięż"]],
                 [["simpson", "paradoks"]],
                 [["stratyfikacj", "per grupa", "w kazdej grupie", "w każdej grupie",
                   "warstwowo", "podziale", "rozdzielic grupy", "rozdzielić grupy",
                   "analizowac osobno", "analizować osobno"]],
                 [["miesz", "sklad", "skład", "proporcj", "confound", "zaklocaj", "zakłócaj"]],
             ]),
             expect="Lepsze jest Y: w KAŻDEJ grupie osobno X wygrywa (90>80 i 10<30 — uwaga, "
                    "w ciężkich wygrywa Y 30 vs 10). Sprawdźmy: łagodni X 90 > Y 80; ciężcy "
                    "X 10 < Y 30. Y jest lepsze u ciężkich, X u łagodnych — a łącznie Y wygrywa "
                    "110 vs 100, bo Y dostało więcej ciężkich pacjentów. To paradoks Simpsona: "
                    "kierunek zależności odwraca się po podziale na grupy.",
             solution="W grupie łagodnych wygrywa X (90 vs 80), w grupie ciężkich wygrywa Y (30 vs 10). "
                      "Łącznie Y ma 110/200 vs 100/200 — bo Y leczyło więcej pacjentów ciężkich "
                      "i to ono jest lepsze w tej cięższej grupie. Skład grup (proporcje) jest "
                      "zmienną zakłócającą: agregacja odwraca kierunek widoczny w warstwach. "
                      "To paradoks Simpsona — decyduj per grupa (stratyfikacja), nie po łącznej "
                      "średniej."),

        Task(key="dane-pulapka-mediana", domain="dane", difficulty=3,
             title="Analiza danych: która miara nie kłamie",
             prompt=("W firmie 9 osób zarabia 4500 zł, a prezes 105 000 zł. Nowy pracownik mówi: "
                     "„Średnia pensja to 13 000 zł, jesteśmy bogaci”. Policz obie miary położenia "
                     "i rozstrzygnij, która lepiej opisuje typowe wynagrodzenie — uzasadnij, "
                     "odnosząc się do wrażliwości na wartości skrajne. Podaj wynik dla obu miar."),
             # 400 tokenów UCINAŁO odpowiedź w środku wyliczenia mediany:
             # w przebiegu 123120 model doszedł do „Uporządkowane…” i tam się
             # skończył (finish=length), a w 045256 podał wynik formatem
             # „Mediana = \(4500\)”, którego żaden wzorzec nie łapał.
             # To zadanie wymaga PODANIA DWÓCH LICZB + uzasadnienia, więc
             # 600 daje miejsce na dokończenie myśli (B.2r).
             max_tokens=600,
             evaluator=must_have([
                 # UWAGA: średnia była w treści (13 600) — teraz prompt podaje INNĄ kwotę,
                 # a poprawna średnia to (9*4500 + 105000)/10 = 145 500/10 = 14 550 zł
                 ["14550", "14 550"],
                 # „4500" jest w treści jako pensja 9 osób, więc samo jej powtórzenie nie może
                 # dawać punktu — wymagamy podania MEDIANY jako WYNIKU (nazwa + wartość razem)
                 # B.2r: model podał wynik formatem „Mediana = \(4500\)” (LaTeX)
                 # — żaden wzorzec tego nie łapał, choć wynik BYŁ poprawny.
                 [["mediana to 4500", "mediana = 4500", "mediana wynosi 4500", "mediana 4500",
                   "mediana to 4 500", "mediana = 4 500", "medianą jest 4500", "mediana jest 4500",
                   "mediana = 4500", "mediana=4500", "mediana: 4500", "mediana 4 500",
                   "mediana = \\(4500", "mediana = 4500 zł"]],
                 [["odporn", "odporna", "skosn", "skośn", "wrazliw", "wrażliw", "outlier",
                   "obserwacj nietypow", "nie typow", "skrajn"]],
             ]),
             expect="Średnia = (9 × 4500 + 105 000) / 10 = 145 500 / 10 = 14 550 zł; mediana = "
                    "4500 zł (piąty i szósty wynik). Mediana lepiej opisuje typowe wynagrodzenie, "
                    "bo jest odporna na obserwacje odstające — jedna pensja prezesa podnosi "
                    "średnią, ale nie medianę. Deklaracja pracownika (13 000) też jest zaniżona.",
             solution="Suma 9 × 4500 + 105 000 = 145 500, więc średnia to 14 550 zł. Mediana to "
                      "4500 zł. Mediana jest odporna na wartości skrajne (outlier), a średnia jest "
                      "wrażliwa — jedna pensja prezesa ją zawyża, choć 9 z 10 osób zarabia 4500 zł."),

        Task(key="dane-pulapka-procent-od-procentu", domain="dane", difficulty=3,
             title="Analiza danych: punkt procentowy vs procent",
             prompt=("Bezrobocie wzrosło z 4% do 5%. Minister mówi: „wzrost o 1%”. Opozycja: "
                     "„wzrost o 25%”. Kto ma rację? Wyjaśnij różnicę i podaj obie liczby poprawnie."),
             max_tokens=450,
             evaluator=must_have([
                 [["punkt procentow", "punktu procentow", "p.p.", "pp."]],
                 [["1 punkt", "o 1 punkt", "jeden punkt"]],
                 [["25", "25%"]],
                 [["wzgledn", "względn", "relatywn", "bezwzgledn", "bezwzględn"]],
             ]),
             expect="Obaj mówią o czym innym i obaj mają rację. Wzrost o 1 PUNKT PROCENTOWY "
                    "(4% → 5%) to wzrost WZGLĘDNY o 25% ((5−4)/4). Minister powinien powiedzieć "
                    "„o 1 punkt procentowy”, opozycja „o 25% więcej bezrobotnych”.",
             solution="Wzrost z 4% do 5% to 1 punkt procentowy (bezwzględnie) i 25% (względnie, "
                      "bo 1/4 = 25%). Minister mówiąc „1%” popełnia błąd jednostek — powinien "
                      "powiedzieć „1 punkt procentowy”. Opozycja podaje wzrost względny, "
                      "który jest poprawny, ale brzmi dramatyczniej."),

        Task(key="dane-pulapka-przezywalnosci", domain="dane", difficulty=5,
             title="Analiza danych: błąd przeżywalności (ekstremalne)",
             prompt=("Po II wojnie analizowano samoloty, które wróciły z misji: najwięcej "
                     "przestrzelin było na skrzydłach i kadłubie, najmniej na jednostkach "
                     "napędowych. Zaproponowano wzmocnić skrzydła. Wyjaśnij, gdzie NAPRAWDĘ trzeba "
                     "wzmocnić, i dlaczego dane mówią odwrotnie, niż wyglądają — odwołaj się do "
                     "maszyn, których w próbce nie ma. Podaj nazwę błędu."),
             max_tokens=550,
             evaluator=must_have([
                 [["silnik", "silniki"]],
                 [["przezywalnosci", "przeżywalności", "survivorship", "ocalal", "ocalał",
                   "wracaj", "powracaj", "ktore wrocily", "które wróciły"]],
                 [["nie wrocily", "nie wróciły", "zestrzelon", "zestrzelone", "spadl", "spadł",
                   "rozbily", "rozbity"]],
             ]),
             expect="Wzmocnić SILNIKI. Próbka to samoloty, które WRÓCIŁY — te z trafionym silnikiem "
                    "nie wróciły, więc nie ma ich w danych. Brak przestrzelin na silnikach nie "
                    "znaczy „tam nie strzelają”, tylko „tam trafienie = brak powrotu”. "
                    "To błąd przeżywalności (survivorship bias).",
             solution="Wzmocnić silniki. Analizowano tylko samoloty, które wróciły — te trafione "
                      "w silnik spadły i nie ma ich w próbce. Brak przestrzelin na silnikach "
                      "oznacza, że takie trafienie jest śmiertelne. To błąd przeżywalności "
                      "(survivorship bias), klasyczny przykład Walda."),

        Task(key="dane-anomalia-rachunek", domain="anomalie", difficulty=3,
             title="Wykrywanie anomalii: który wiersz jest podejrzany",
             prompt=("Cztery transakcje tego samego klienta: 12,40 zł o 09:12; 11,80 zł o 09:47; "
                     "13,10 zł o 10:05; 1240,00 zł o 10:09. Wskaż podejrzaną operację i policz, "
                     "ile razy jej kwota odbiega od typowej. Nazwij kategorię zjawiska i opisz "
                     "procedurę, którą należy zastosować, zanim operacja zostanie wstrzymana."),
             max_tokens=450,
             evaluator=must_have([
                 # kwota jest w treści — wymagamy POLICZONEJ krotności, nie przepisania liczby
                 [["100", "sto razy", "stokrotn", "100-krotn", "dwa rzędy", "dwa rzędy wielkości"]],
                 [["odstaj", "outlier", "nietypow", "anomal", "skok", "punktow"]],
                 # warstwa procesowa: nie wystarczy "blokada"
                 [["potwierdzen", "weryfikacj", "kontakt", "zadzwon", "zadzwoń", "autoryzacj",
                   "2fa", "call back", "callback"]],
                 [["fałszyw", "falszyw", "może być legaln", "moze byc legaln", "duża płatność",
                   "duza platnosc", "nie blokuj", "najpierw sprawdz"]],
             ]),
             expect="Anomalia: 1240,00 zł o 10:09 — kwota ok. 100× większa od pozostałych trzech "
                    "i pojawia się 4 minuty po poprzedniej transakcji. Typ: anomalia punktowa "
                    "(odstająca wartość). Przed blokadą: weryfikacja u klienta (2FA, telefon), "
                    "sprawdzenie historii i odbiorcy — mogła to być legalna duża płatność.",
             solution='Podejrzana jest 1240,00 zł — pozostałe mieszczą się w 11–13 zł, więc kwota jest około 100 razy większa (sto razy, dwa rzędy wielkości). To anomalia PUNKTOWA (outlier), dodatkowo 4 minuty po poprzedniej operacji. Zanim wstrzymasz: potwierdzenie u klienta (2FA/telefon), sprawdzenie historii i odbiorcy — bo to MOŻE BYĆ LEGALNA DUŻA PŁATNOŚĆ, a przedwczesna blokada da FAŁSZYWY ALARM.'),

        Task(key="anomalie-wzorzec-sekwencji", domain="anomalie", difficulty=4,
             title="Wykrywanie wzorców: ukryta reguła sekwencji (bardzo trudne)",
             prompt=("Dany jest ciąg: 2, 3, 5, 7, 11, 13, 17, 19, 23. Podaj następny wyraz. "
                     "A gdyby ciąg był: 2, 3, 5, 7, 11, 13, 17, 20, 23 — wskaż wyraz zaburzający "
                     "regułę i wyjaśnij, jaką własność liczby on łamie."),
             max_tokens=450,
             evaluator=must_have([
                 ["29"],
                 # „20" i „19" są w treści zadania — punkt musi wymagać UZASADNIENIA
                 # (20 nie jest pierwsze, dzieli się), nie przepisania liczby
                 ["nie pasuje 20", "20 nie pasuje", "20 jest nie na miejscu",
                  "wyraz zaburzajac", "wyraz zaburzający", "zaburza regule", "zaburza regułę"],
                 [["pierwsz", "liczb pierwsz", "prime"]],
                 [["nie jest pierwsz", "nie jest liczbą pierwsz", "zlozon", "złożon",
                   "przywrocic 19", "przywrócić 19"]],
             ]),
             expect="Pierwszy ciąg to liczby pierwsze, więc następna to 29. W drugim ciągu liczba 20 "
                    "jest nie na miejscu — nie jest pierwsza (dzieli się przez 2, 4, 5, 10). "
                    "Reguła „liczby pierwsze” jest złamana dokładnie w tym miejscu, a po niej "
                    "ciąg wraca do 23.",
             solution="Następna liczba to 29 (liczby pierwsze). W drugim ciągu nie pasuje 20 — "
                      "nie jest liczbą pierwszą (2×10, 4×5). Poprawna wartość na tej pozycji to 19, "
                      "a po niej 23. Reguła: kolejne liczby pierwsze."),

        Task(key="wzorce-falszywy-wzorzec", domain="wzorce", difficulty=5,
             title="Wykrywanie wzorców: kiedy wzorzec jest przypadkiem (ekstremalne)",
             prompt=("W 20 kolejnych rzutach monetą wypadło: O O R R O R R R O O R O R R O R R O R R "
                     "(O=orzeł, R=reszka). Kolega mówi: „Widać wyraźny wzorzec, co drugi to reszka, "
                     "moneta jest tendencyjna”. Podaj dwa powody, dla których to nadinterpretacja, "
                     "i wyjaśnij rolę wielokrotnego testowania."),
             max_tokens=600,
             evaluator=must_have([
                 [["przypadk", "losow", "losowy"]],
                 # „20" jest w treści (20 rzutów) — wymagamy OCENY, że próba jest za mała
                 [["krotk", "krótk", "mala prob", "mała próba", "za malo", "za mało",
                   "zbyt malo", "zbyt mało", "20 rzutow to", "20 rzutów to", "malo danych"]],
                 [["wielokrotn", "wielu test", "wielu porownan", "wielu porównań", "multiple",
                   "testowan", "testowań", "szukanie wzorc"]],
                 [["p-value", "istotnos", "istotność", "probabilit", "prawdopodobienstw",
                   "prawdopodobieństw"]],
             ]),
             expect="1) Wzorzec może być czystym przypadkiem — przy 2^20 możliwych ciągów zawsze "
                    "znajdziemy jakiś „ładny” fragment. 2) Próba 20 rzutów jest za mała, by wykryć "
                    "tendencję (potrzeba setek/tysięcy). 3) Szukanie wzorca PO zobaczeniu danych to "
                    "wielokrotne testowanie — trzeba by z góry ustalić hipotezę i policzyć p-value "
                    "z poprawką na liczbę porównań (Bonferroni).",
             solution="(1) Krótka próba (20 rzutów) — taki „wzorzec” łatwo wyjdzie przypadkiem. "
                      "(2) Wzorzec dostrzeżony po fakcie to wielokrotne testowanie: przeglądając "
                      "wiele fragmentów, zawsze coś „pasi”. Bez z góry postawionej hipotezy i "
                      "p-value z poprawką na liczbę porównań to nadinterpretacja."),

        # ================================================= ROZUMOWANIE: d3–d5
        Task(key="rozum-pulapka-wiek", domain="rozumowanie", difficulty=3,
             title="Rozumowanie: pułapka wieku (trudne)",
             prompt=("Mama jest 4 razy starsza od córki. Za 20 lat będzie od niej 2 razy starsza. "
                     "Ile lat ma córka TERAZ? Uwaga: odpowiedź „5” jest pułapką — sprawdź, "
                     "jakie równanie naprawdę wynika z treści."),
             max_tokens=700,
             evaluator=number_is(10.0, tol=0.01),
             expect="Córka ma 10 lat. Równanie: m = 4c oraz m + 20 = 2(c + 20). Po podstawieniu "
                    "4c + 20 = 2c + 40 → 2c = 20 → c = 10, m = 40. Sprawdzenie: za 20 lat 60 i 30 — "
                    "zgadza się. Odpowiedź 5 to wynik pomylenia „2 razy starsza” z „o 20 lat starsza”.",
             solution="m = 4c i m + 20 = 2(c + 20), więc 4c + 20 = 2c + 40, czyli c = 10. "
                      "Córka ma 10 lat, mama 40; za 20 lat 60 i 30 — dokładnie dwa razy. "
                      "Liczba 5 bierze się z błędnego równania m = 4c i m + 20 = 2c + 20."),

        Task(key="rozum-pulapka-dwa-pociagi", domain="rozumowanie", difficulty=4,
             title="Rozumowanie: pociągi i mucha (bardzo trudne)",
             prompt=("Dwa pociągi jadą naprzeciw siebie: pierwszy 45 km/h, drugi 75 km/h, "
                     "dzieli je 240 km. Mucha startuje z pierwszego pociągu z prędkością "
                     "80 km/h, leci do drugiego, zawraca i tak w kółko aż pociągi się zderzą. "
                     "Jaką łączną drogę przeleci mucha? Podaj liczbę km."),
             max_tokens=500,
             evaluator=number_is(160.0, tol=0.5),
             expect="160 km. Pociągi zbliżają się z prędkością 45+75 = 120 km/h, więc spotkają "
                    "się po 240/120 = 2 h. Mucha leci 80 km/h przez 2 h, czyli 160 km. Wynik "
                    "160 NIE występuje w treści — żadna z podanych liczb nim nie jest. "
                    "Liczenie nieskończonego szeregu daje to samo, ale jest zbyteczne.",
             solution="Pociągi zbliżają się z prędkością 45 + 75 = 120 km/h, więc czas do "
                      "zderzenia to 240/120 = 2 h. Mucha leci 80 km/h przez 2 godziny, więc "
                      "pokonuje 160 km. Szereg geometryczny daje to samo — kluczem jest "
                      "policzenie czasu, nie sumowanie drogi."),

        Task(key="rozum-pulapka-ilosc-krokow", domain="rozumowanie", difficulty=3,
             title="Rozumowanie: ile cięć trzeba naprawdę (trudne)",
             prompt=("Mamy prostokątny tort. Ile cięć nożem (proste cięcia, każdy przez cały blok) "
                     "trzeba, aby otrzymać dokładnie 8 równych kawałków? Podaj minimalną liczbę "
                     "cięć i wyjaśnij, dlaczego naiwna odpowiedź „7” jest błędna."),
             max_tokens=400,
             # prompt: „wyjaśnij, dlaczego naiwna odpowiedź 7 jest błędna”
             evaluator=number_is(3.0, tol=0.01, min_uzasadnienie=6),
             expect="3 cięcia: jedno przez środek wzdłuż, jedno w poprzek, jedno poziomo "
                    "(1 → 2 → 4 → 8 kawałków). Odpowiedź 7 to liczenie „n kawałków = n−1 cięć”, "
                    "które działa tylko przy cięciu po kolei jednego kawałka, a nie całego bloku.",
             solution="3 cięcia: każde cięcie przez cały blok podwaja liczbę kawałków (1→2→4→8). "
                      "Odpowiedź 7 zakłada cięcie pojedynczych kawałków, a nie całego tortu — "
                      "przy cięciach przez całość liczba rośnie wykładniczo, nie liniowo."),

        Task(key="rozum-pulapka-przestepstwo", domain="rozumowanie", difficulty=5,
             title="Rozumowanie: wskaźniki, które się wykluczają (ekstremalne)",
             prompt=("Twierdzenie: „W mieście X 80% przestępstw popełniają osoby bez pracy, więc "
                     "bezrobocie powoduje przestępczość”. Podaj dwa alternatywne wyjaśnienia "
                     "liczby 80% i powiedz, jaka dodatkowa dana jest potrzebna, żeby twierdzenie "
                     "miało sens."),
             max_tokens=650,
             evaluator=must_have([
                 [["wskaznik bazow", "wskaźnik bazow", "base rate", "ile osob bez pracy",
                   "odsetek bezrobotnych", "bezrobotnych jest"]],
                 [["odwrotn", "odwrócon", "kierunek", "przyczynowosc w druga", "przyczynowość w drugą",
                   "to bezrobocie jest skutkiem", "skutkiem przestepstw"]],
                 [["trzecia zmienn", "trzecia zmienną", "confound", "zaklocaj", "zakłócaj",
                   "wyksztalcen", "wykształcen", "ubostw", "ubóstw"]],
             ]),
             expect="Bez wskaźnika bazowego 80% nic nie znaczy: jeśli bez pracy jest 20% populacji, "
                    "to 80% przestępstw to nadreprezentacja; jeśli 90% — to niedoreprezentacja. "
                    "Alternatywy: (1) odwrócona przyczynowość — skazanie utrudnia pracę; "
                    "(2) trzecia zmienna (ubóstwo, wykształcenie) wpływa na oba. Potrzebny odsetek "
                    "bezrobotnych w populacji (wskaźnik bazowy).",
             solution="Liczba 80% bez wskaźnika bazowego (base rate, czyli odsetka bezrobotnych "
                      "w całym mieście) nie mówi "
                      "nic — gdyby bez pracy było 90% mieszkańców, 80% byłoby wręcz "
                      "niedoreprezentacją. Możliwe też odwrócenie kierunku przyczynowości: "
                      "skazanie utrudnia znalezienie pracy, więc to bezrobocie jest skutkiem, "
                      "a nie przyczyną. Trzecia możliwość to wspólna zmienna zakłócająca "
                      "(ubóstwo, wykształcenie) wpływająca na oba zjawiska. Potrzebny udział "
                      "bezrobotnych w populacji ogólnej."),
        Task(key="anomalie-skok-poziomu", domain="anomalie", difficulty=4,
             title="Wykrywanie anomalii: zmiana poziomu w szeregu",
             prompt=("Szereg dziennych zamówień: 120, 118, 125, 122, 119, 121, 124, 118, 400, 405, "
                     "398, 402, 396. Wskaż, od którego dnia zaczyna się anomalia, jaki to typ "
                     "i dlaczego NIE jest to pojedynczy outlier ani trend."),
             max_tokens=500,
             evaluator=must_have([
                 [["dziewi", "9 ", "9.", "400", "ósmy", "osm"]],
                 [["zmian", "poziom", "przeskok", "skok", "level shift"]],
                 [["trwal", "utrzymuj", "kolejn", "seri", "kilka dni", "do konca", "do końca",
                   "nie wrac"]],
             ]),
             expect="Anomalia zaczyna się w dniu 9 (wartość 400). To zmiana poziomu (level shift), "
                    "nie outlier: wartości nie wracają do ~120, tylko utrzymują się na ~400 przez "
                    "kolejne dni. Nie jest to też trend, bo trend zmienia się stopniowo, a tu jest "
                    "skok i nowy stabilny poziom.",
             solution="Dzień 9 (400 zamiast ~120) to początek zmiany poziomu — poziom utrzymuje się "
                      "na ~400 przez wszystkie kolejne dni. Outlier byłby jednorazowy (powrót do "
                      "120), a trend stopniowy. Tu mamy skok i nową linię bazową, więc to level "
                      "shift, który zwykle oznacza zmianę systemu/cennika/ruchu."),

        Task(key="anomalie-duplikaty-czasu", domain="anomalie", difficulty=3,
             title="Wykrywanie anomalii: wzorzec w timestampach",
             prompt=("Logi: 10:00:01, 10:00:02, 10:00:03, 10:00:03, 10:00:04, 10:00:04, "
                     "10:00:04, 10:00:05. Co tu jest nie w porządku i jaka to klasa problemu? "
                     "Policz, ile wpisów ma identyczny znacznik czasu, i nazwij właściwość, "
                     "którą trzeba zapewnić, by tak się nie działo."),
             max_tokens=350,
             evaluator=must_have([
                 [["duplikat", "powtorz", "powtórz", "powielon", "zduplikowan"]],
                 [["3", "trzy"]],
                 [["klucz", "unikaln", "idempot", "dedup", "zduplikowan"]],
             ]),
             expect="Trzy wpisy mają znacznik 10:00:04 (duplikat), a 10:00:03 też się powtarza. "
                    "To anomalia duplikacji — najczęściej skutek ponownego przetworzenia "
                    "(at-least-once) albo braku unikalnego klucza. Poprawka: idempotencja + "
                    "deduplikacja po kluczu (np. request_id).",
             solution="Znacznik 10:00:04 występuje trzy razy (a 10:00:03 dwa). To duplikaty — "
                      "typowy objaw dostarczania at-least-once albo braku unikalnego klucza przy "
                      "zapisie. Rozwiązanie: klucz idempotencji/dedup po request_id i unikalny "
                      "indeks w bazie."),

        Task(key="wzorce-okresowosc", domain="wzorce", difficulty=4,
             title="Wykrywanie wzorców: okresowość w danych",
             prompt=("Sprzedaż rośnie od poniedziałku, szczyt w piątek, w weekend spada, "
                     "i tak w kółko co siedem dni. Nazwij typ wzorca, opisz metodę ilościową "
                     "pozwalającą go wykryć (wskaż, na czym polega) i podaj klasę modeli "
                     "prognostycznych, które go uwzględniają."),
             max_tokens=550,
             evaluator=must_have([
                 [["sezonow", "okresow", "cykliczn", "tydzien", "tydzień"]],
                 [["autokorelacj", "korelacj", "fft", "fourier", "spektraln", "lag"]],
                 [["sarima", "sezonow", "holt-winters", "winters", "model"]],
             ]),
             expect="To sezonowość tygodniowa (okres = 7). Wykrycie ilościowo: autokorelacja "
                    "z opóźnieniem 7 (ACF) powinna mieć wyraźny szczyt, ewentualnie FFT/periodogram. "
                    "Model: SARIMA z sezonem 7, Holt-Winters (metoda sezonowa) lub model z cechami "
                    "dnia tygodnia.",
             solution="Wzorzec to sezonowość o okresie 7 (tydzień). Wykrywanie: ACF/autokorelacja "
                      "na lag 7 (szczyt), periodogram/FFT. Do prognozy: SARIMA(.,7) albo "
                      "Holt-Winters sezonowy, lub regresja z cechami dnia tygodnia. Ważne: "
                      "trend i sezonowość modelować osobno."),

        Task(key="wnios-zakres-zmiennych", domain="wnioskowanie", difficulty=4,
             title="Wnioskowanie: co wynika z ograniczonego zakresu",
             prompt=("Wiemy, że dla każdej liczby rzeczywistej x zachodzi f(x) = f(−x) oraz "
                     "f(x) ≥ 0. Trzy osoby podają wnioski:\n"
                     "I.  wartość w zerze musi być zerem;\n"
                     "II. funkcja musi być rosnąca;\n"
                     "III. wartość w zerze jest co najmniej zerem.\n"
                     "Wskaż numer rzymski wniosku, który wynika ZAWSZE, uzasadnij go i odrzuć dwa "
                     "pozostałe, podając przykład funkcji spełniającej założenia, a łamiącej wniosek."),
             max_tokens=1000,
             evaluator=must_have([
                 # numer rzymski jest w treści — wymagamy UZASADNIENIA
                 [["trzeci wniosek", "wniosek iii", "iii jest", "iii wynika",
                   "iii: ", "trzecia jest"]],
                 # własność funkcji, której prompt NIE nazywa
                 [["parzyst", "symetr"]],
                 [["nie musi", "nie wynika", "moze byc", "może być", "fałsz",
                   "falszyw", "podważ", "obal"]],
             ]),
             expect="Zawsze wynika (C): f(0) ≥ 0, bo warunek f(x) ≥ 0 dotyczy każdego x, także 0. "
                    "(A) nie wynika — f(0) może być np. 5 (f(x) = x² + 5 jest parzysta i nieujemna). "
                    "(B) nie wynika — funkcja parzysta nie może być rosnąca na całej prostej "
                    "(kontrprzykład: f(x) = x²).",
             solution='Poprawny jest wniosek III: f(0) ≥ 0 wynika wprost z f(x) ≥ 0 dla każdego x, także dla zera. I odpada: funkcja f(x) = x² + 5 jest PARZYSTA i nieujemna, a f(0) = 5, więc wartość w zerze nie MUSI być zerem. II odpada: każda funkcja parzysta jest SYMETRYCZNA względem osi OY, więc NIE MOŻE być ściśle rosnąca na całej osi — kontrprzykład f(x) = x².'),
    ])
