"""Etap 30 — część 4: drugie zadanie U w jedenastu dziedzinach.

Po częściach 1–3 H i V mają wszędzie co najmniej dwa zadania. Zostało jedenaście
dziedzin z DOKŁADNIE jednym U: rozumowanie, logika, kod, dane, fizyka,
prawdopodobienstwo, macierze, python, entityframework, wnioskowanie, anomalie.

Wnioski z etapów 29–30 wpisane w ten plik:
  * grupa `must_have` nie może trafiać w słowa PROMPTU — inaczej przepisanie
    treści zadania daje punkt (`wzorce-u-wzorzec-nie-w-tamtym-miejscu` dawało 1,00),
  * rozwiązanie MUSI zawierać słowo z każdej grupy — inaczej wzorzec nie daje 1,00
    (cztery zadania z etapu 30 cz. 1 miały 0,80 z tego powodu).
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════ ROZUMOWANIE ══
        Task(key="rozum-u-paradoks-ktory-nie-jest-paradoksem", domain="rozumowanie", difficulty=5,
             tags=["edge"],
             title="Rozumowanie: założenie, którego nikt nie sprawdził (U)",
             prompt=(
                 "Zespół dowodzi, że nowy system będzie szybszy, wychodząc z założenia, że "
                 "„użytkownicy średnio czekają 4 s”. Ktoś zauważa, że 4 s to średnia z pomiarów "
                 "wykonanych tylko w godzinach 9–15. Wskaż, gdzie w tym rozumowaniu leży błąd, "
                 "jaki typ błędu to jest i jak go naprawić — nie tylko w tym jednym wniosku."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["założen", "zalozen", "przesłank", "przesłan", "przeslan", "ukryt"],
                 ["prób", "prob", "próby", "proby", "dobór", "dobor", "selekcj", "reprezentatywn"],
                 ["uogólnien", "uogolnien", "generalizacj", "ekstrapolacj", "poza zakres", "poza przedział"],
                 ["obciążen", "obciazen", "błąd systematyczn", "blad systematyczn", "stronnicz"],
                 ["weryfik", "sprawdź założenia", "sprawdz zalozenia", "obal", "fałsyfikac", "falsyfikac"],
             ]),
             solution=(
                 "Błąd nie jest w rachunku, tylko w ZAŁOŻENIU, które przyjęto bez sprawdzenia: "
                 "średnia z PRÓBY wziętej tylko z godzin 9–15 nie opisuje całego dnia. To błąd "
                 "DOBORU PRÓBY (obciążenie próby), a wniosek cierpi na UOGÓLNIENIE poza ZAKRES "
                 "danych — ekstrapolację z wąskiego okna na całość. Ma też cechy BŁĘDU "
                 "SYSTEMATYCZNEGO, jeśli okno pomiaru różni się od całej populacji; sam jego wybór "
                 "nie dowodzi jednak, czy i w którą stronę średnia całodzienna się różni. "
                 "Skutek dla decyzji: porównanie „nowy system 3 s vs stary 4 s” może odwrócić się "
                 "w godzinach szczytu. Naprawa nie polega na poprawieniu tej jednej liczby, ale "
                 "na procedurze WERYFIKACJI ZAŁOŻEŃ: przy każdym wniosku wypisać przesłanki, "
                 "sprawdzić, z jakiej POPULACJI pochodzą dane, zebrać pomiary z różnych godzin i "
                 "ważyć je według rzeczywistego ruchu oraz szukać danych, które mogłyby "
                 "wniosek OBALIĆ (fałsyfikacja) — zamiast zbierać potwierdzenia. Reguła: wniosek "
                 "jest tak mocny jak najsłabsze założenie, na którym stoi."
             ),
             expect="Błąd w niezweryfikowanym założeniu; niereprezentatywna próba i uogólnienie poza "
                    "zakres; obciążenie systematyczne; naprawa przez weryfikację/fałsyfikację założeń."),

        # ══════════════════════════════════════════════════════════════ LOGIKA ══
        Task(key="logika-u-implikacja-ktora-jest-prawdziwa", domain="logika", difficulty=5,
             tags=["edge"],
             title="Logika: implikacja prawdziwa przy fałszywym poprzedniku (U)",
             prompt=(
                 "Student nie rozumie, dlaczego zdanie „Jeśli 2+2=5, to Warszawa jest stolicą "
                 "Polski” jest w logice PRAWDZIWE. Twierdzi, że to bezsens, bo przecież przesłanka "
                 "jest fałszywa. Wyjaśnij sens implikacji materialnej i wskaż, gdzie kończy się "
                 "logika, a zaczyna język potoczny."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 # treść zadania zawiera „implikacja", „prawdziwe" i „fałszywa" — punkt
                 # musi wymagać DEFINICJI (kiedy fałszywa) i nazwy reguły
                 ["implikacja materialn", "implikacji materialn", "materialn implikacj"],
                 ["tylko w jednym", "gdy poprzednik jest prawdziwy", "fałszywa tylko", "falszywa tylko",
                  "poprzednik prawdziw"],
                 ["tabelka", "tabelce", "tabel", "wartość logiczn", "wartosc logiczn"],
                 ["ex falso", "z fałszu", "z falszu", "kontrapozycj", "przeciwstawn", "przeciwstawian"],
                 ["związek treściow", "zwiazek tresciow", "przyczynow", "warunek realn", "język potoczn",
                  "jezyk potoczn", "potocznym"],
             ]),
             solution=(
                 "Implikacja MATERIALNA (`p → q`) jest fałszywa tylko w jednym przypadku: gdy "
                 "POPRZEDNIK jest prawdziwy, a następnik fałszywy. Gdy POPRZEDNIK jest FAŁSZYWY, "
                 "implikacja jest PRAWDZIWA niezależnie od następnika — i to nie jest sztuczka, "
                 "tylko definicja czytana jako obietnica: „jeżeli p, to q” nie zostaje złamana, "
                 "jeśli p nigdy nie zachodzi. Stąd TABELKA wartości logicznych i pojęcie "
                 "implikacji puste prawdziwej. Zdanie jest więc prawdziwe, bo poprzednik jest "
                 "fałszywy. Kontrast z językiem POTOCZNYM: „jeśli…, to…” sugeruje ZWIĄZEK "
                 "TREŚCIOWY albo PRZYCZYNOWY („bo”, „ponieważ”), a logika formalna tego nie "
                 "koduje — bierze tylko wartości logiczne. Rozróżnienie ma skutki praktyczne: "
                 "z fałszywej przesłanki wynika wszystko (ex falso), więc dowód oparty na błędnym "
                 "założeniu nie mówi nic o rzeczywistości; równoważnie prawdziwa jest "
                 "KONTRAPOZYCJA (¬q → ¬p), a nie odwrotność implikacji."
             ),
             expect="Implikacja materialna fałszywa tylko przy prawdziwym poprzedniku i fałszywym "
                    "następniku; fałszywy poprzednik daje prawdę; język potoczny niesie związek "
                    "treściowy, logika — nie."),

        # ════════════════════════════════════════════════════════════════ KOD ══
        Task(key="kod-u-restart-w-srodku-transakcji", domain="kod", difficulty=5, tags=["edge"],
             title="Kod: restart procesu w środku transakcji (U)",
             prompt=(
                 "Usługa płatnicza pobiera zadanie z kolejki, otwiera transakcję w bazie, woła "
                 "zewnętrzne API płatności i dopiero potem zatwierdza transakcję. Przy restarcie "
                 "procesu w najgorszym momencie zdarzają się podwójne obciążenia. Wyjaśnij "
                 "mechanizm i zaprojektuj poprawne rozwiązanie."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ["idempotencj", "idempotentn", "klucz idempotentno", "klucz idempotencji"],
                 ["dokładnie raz", "dokladnie raz", "co najmniej raz", "co najmniej raz", "at least once",
                  "exactly once", "powtórz", "powtorz"],
                 ["zewnętrzn", "zewnetrzn", "api", "dostawc", "nie uczestniczy", "nie bierze udziału",
                  "poza transakcj"],
                 ["commit", "zatwierdz", "potwierdzen", "stan pośredni", "stan posredni", "zapis stanu"],
                 ["rekoncyliacj", "uzgodnien", "sprawdź stan", "sprawdz stan", "odpyta", "polling",
                  "webhook", "saga", "kompensacj"],
             ]),
             solution=(
                 "Transakcja bazodanowa NIE OBEJMUJE zewnętrznego API — dostawca płatności nie "
                 "bierze udziału w commicie, więc nie da się mieć „dokładnie raz” jednym "
                 "mechanizmem. Restart po udanym obciążeniu, a przed COMMIT lokalnym, powoduje "
                 "powtórzenie kroku: komunikat wraca do kolejki (co najmniej raz, AT LEAST ONCE) "
                 "i płatność idzie drugi raz. Poprawne rozwiązanie: (1) KLUCZ IDEMPOTENTNOŚCI "
                 "wysyłany do dostawcy — ten sam klucz przy POWTÓRZENIU nie tworzy drugiej "
                 "płatności; (2) ZAPIS STANU POŚREDNIEGO w bazie (status „wysłano, czekam”) "
                 "w osobnym commicie PRZED lub ZARAZ PO wywołaniu, z identyfikatorem żądania; "
                 "(3) REKONCILIACJA: po restarcie sprawdź stan u dostawcy (odpytanie/po IDEMPOTENCJI) "
                 "i dopiero potem dokończ lub wycofaj; (4) wzorce SAGA albo KOMPENSACJA, gdy krok "
                 "jest wieloetapowy. Kluczowe: system jest projektowany na POWTÓRZENIA, a nie na "
                 "wiarę, że restart się nie zdarzy."
             ),
             expect="API poza transakcją → brak exactly-once; klucz idempotentności, zapis stanu "
                    "pośredniego, rekoncyliacja po restarcie, saga/kompensacja."),

        # ═══════════════════════════════════════════════════════════════ DANE ══
        Task(key="dane-u-laczenie-tabel-bez-klucza", domain="dane", difficulty=5, tags=["edge"],
             title="Dane: złączenie, które mnoży wiersze (U)",
             prompt=(
                 "Raport łączy zamówienia z pozycjami i płatnościami. Suma wartości zamówień jest "
                 "zawyżona, a liczba wierszy większa niż liczba zamówień. Zapytanie wygląda "
                 "poprawnie: dwa `JOIN` po kluczu obcym. Wyjaśnij mechanizm i podaj poprawne "
                 "rozwiązanie."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["wiele do wielu", "wiele-do-wielu", "kartezjańsk", "kartezjan", "mnoż", "mnoz",
                  "rozmnoż", "rozmnoz"],
                 ["jeden do wielu", "jeden-do-wielu", "kilka pozycji", "kilka płatności", "kilka platnosci",
                  "wielokrotn", "kombinacj"],
                 ["agregacj", "podzapytan", "podzapytanie", "grupowan", "grupowanie", "preagregow",
                  "najpierw policz"],
                 ["distinct", "rozłączn", "rozlaczn", "osobn", "osobne zapytani", "scal", "suma"],
                 ["duplikat", "zduplikowan", "podwójn", "podwojn", "liczb", "zawyż", "zawyzon", "zawyzen"],
             ]),
             solution=(
                 "Dwa złączenia „jeden do wielu” dają iloczyn: 3 pozycje i 2 płatności tworzą 6 "
                 "kombinacji, więc wartość zamówienia wchodzi do sumy 6 razy. To nie błąd kluczy, "
                 "tylko SKUTEK MNOŻENIA wierszy — efekt przypominający iloczyn KARTEZJAŃSKI w "
                 "obrębie jednego zamówienia (wielokrotność, a nie prawdziwa kartezjańskość). "
                 "Poprawki: (1) PREAGREGOWAĆ każdą tabelę z osobna (podzapytanie lub CTE z "
                 "GRUPOWANIEM po `order_id`), a potem złączyć gotowe sumy — jedna wartość na "
                 "zamówienie; (2) albo liczyć każdą metrykę osobnym zapytaniem i SCALIĆ wyniki; "
                 "(3) `DISTINCT` maskuje objaw, ale jest pułapką, jeśli pozycje naprawdę się "
                 "powtarzają. Rozpoznanie: porównaj liczbę WIERSZY wyniku z liczbą zamówień i "
                 "policz wartości bez złączeń — jeśli suma bez JOIN-ów jest mniejsza, to "
                 "DUPLIKATY, nie brak danych. Reguła: przy dwóch i więcej gałęziach „jeden do "
                 "wielu” zawsze agreguj przed złączeniem."
             ),
             expect="Dwa JOIN-y jeden-do-wielu mnożą wiersze (kombinacje); preagregacja każdej "
                    "gałęzi osobno, potem złączenie; DISTINCT to pułapka."),

        # ══════════════════════════════════════════════════════════════ FIZYKA ══
        Task(key="fiz-u-praca-w-ukladzie-nieinercyjnym", domain="fizyka", difficulty=5,
             tags=["edge"],
             title="Fizyka: praca w układzie, który nie jest inercjalny (U)",
             prompt=(
                 "W wagonie przyspieszającym poziomo wisi na nitce kulka. Pasażer twierdzi, że "
                 "na kulkę działa siła odśrodkowa w tył, więc nitka odchyla się do tyłu. Fizyk "
                 "stojący na peronie mówi, że żadnej takiej siły nie ma. Wyjaśnij oba opisy, "
                 "wskaż, który jest „prawdziwy”, i policz kąt odchylenia."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ["bezwładn", "bezwladn", "inercjaln", "nieinercjaln", "układzie odniesienia",
                  "ukladzie odniesienia"],
                 ["siła pozorn", "sila pozorn", "pozorn", "fikcyj", "bezwładnoś", "bezwladnos"],
                 ["nitk", "napin", "napięci", "napieci", "składow", "skladow"],
                 ["arctan", "tg", "tan", "a/g", "a / g", "g·tg", "kąt", "kat"],
                 ["równowag", "rownowag", "wypadkow", "wypadkow", "pozorny"],
             ]),
             solution=(
                 "Opis na PERONIE jest w układzie INERCJALNYM i jest „prawdziwy”: na kulkę "
                 "działają tylko ciężkość i NAPIĘCIE NITKI. Kulka przyspiesza razem z wagonem, "
                 "więc wypadkowa tych dwóch sił jest pozioma i równa `m·a` — dlatego nitka "
                 "odchyla się DO TYŁU względem wagonu (składowa pozioma NAPINĘCIA daje "
                 "przyspieszenie). W opisie PASAŻERA, w układzie NIEINERCJALNYM, trzeba dodać "
                 "SIŁĘ POZORNĄ (bezwładności) `−m·a`, i wtedy kulka jest w RÓWNOWADZE (wypadkowa "
                 "zerowa) — stąd wrażenie „siły do tyłu”. Obie relacje są poprawne, ale siła "
                 "POZORNA istnieje tylko w nieinercjalnym opisie; nie ma źródła w żadnym "
                 "oddziaływaniu. Kąt: `tg θ = a/g`, czyli `θ = ARCTAN(a/g)` — dla `a = g/2` to "
                 "około 26,6°, a dla `a = g` — 45°."
             ),
             expect="Peron: inercjalny, tylko ciężkość i naciąg; pasażer: siła pozorna/bezwładności "
                    "i równowaga; kąt arctan(a/g)."),

        # ══════════════════════════════════════════════ PRAWDOPODOBIEŃSTWO ══
        Task(key="prawd-u-zmienna-losowa-i-jej-funkcja", domain="prawdopodobienstwo", difficulty=5,
             tags=["edge"],
             title="Prawdopodobieństwo: rozkład funkcji zmiennej losowej (U)",
             prompt=(
                 "Zmienna X ma rozkład jednostajny na [0, 2]. Ktoś liczy Y = X² i twierdzi, że Y "
                 "też ma rozkład jednostajny, tylko na [0, 4], „bo to samo przedziały”. Wyjaśnij, "
                 "dlaczego to nieprawda, i podaj gęstość Y."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["gęstoś", "gestoś", "gestos", "gęstości", "gestosci"],
                 ["1/(4√y)", "1/(4√y)", "1/(4√", "1 / (4√y)", "pierwiastek", "√y", "4√y"],
                 ["nie liniow", "nieliniow", "nieliniow", "przekształcen", "przeksztalcen", "zagęszcz",
                  "zageszcz", "rozciąg", "rozciag"],
                 ["jakobian", "jakobian", "pochodn", "transformacj", "dy/dx", "dx/dy", "odwrotn"],
                 ["dystrybuant", "dystrybuant", "cdf", "p(y", "prawdopodobieństw", "prawdopodobienstw"],
             ]),
             solution=(
                 "Rozkład nie przechodzi przez przekształcenie zachowując jednostajność, bo "
                 "`Y = X²` jest NIELINIOWE: przedział `x ∈ [0, 2]` rozciąga się na `[0, 4]`, ale "
                 "nierówno — wartości blisko 0 dostają mało „miejsca”, a blisko 4 dużo. Formalnie "
                 "liczy się DYSTRYBUANTĘ: `P(Y ≤ y) = P(X ≤ √y) = √y/2`, a GĘSTOŚĆ to jej "
                 "POCHODNA: `f_Y(y) = 1/(4√y)` dla `y ∈ [0, 4]`. Ta gęstość rośnie przy zerze i "
                 "maleje ku czwórce, więc rozkład nie jest jednostajny. Ogólna metoda: dla "
                 "przekształcenia odwracalnego `f_Y(y) = f_X(g⁻¹(y)) · |d/dy g⁻¹(y)|` — mnożnik to "
                 "JAKOBIAN (wartość bezwzględna pochodnej przekształcenia ODWROTNEGO), który "
                 "kompensuje zmianę skali. Jednostajność zachowuje wyłącznie przekształcenie "
                 "LINIOWE. Sprawdzenie: całka z `1/(4√y)` po [0, 4] równa się 1, więc gęstość jest "
                 "poprawna."
             ),
             expect="Rozkład nie jest jednostajny — przekształcenie nieliniowe; gęstość 1/(4√y) z "
                    "pochodnej dystrybuanty; metoda jakobianu."),

        # ══════════════════════════════════════════════════════════════ MACIERZE ══
        Task(key="mac-u-mnozenie-macierzy-kolejnosc", domain="macierze", difficulty=5,
             tags=["edge"],
             title="Macierze: kolejność mnożenia zmienia koszt tysiąckrotnie (U)",
             prompt=(
                 "Trzeba pomnożyć łańcuch macierzy o wymiarach 10×1000, 1000×5, 5×500. Ktoś mnoży "
                 "od lewej, ktoś inny od prawej, a wyniki są identyczne co do wartości, ale czasy "
                 "różnią się dramatycznie. Wyjaśnij, skąd ta różnica, policz oba koszty i podaj "
                 "zasadę wyboru kolejności."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ["łączn", "laczn", "asocjac", "przemienn", "kolejność nie zmienia wyniku",
                  "kolejnosc nie zmienia wyniku", "wynik ten sam"],
                 ["50 000", "50000", "5·10^4", "50 tys"],
                 ["2 500 000", "2500000", "2,5 mln", "2.5 mln", "500 000", "500000", "5·10^5",
                  "5 000 000", "5000 000"],
                 ["koszt", "liczbę mnożeń", "liczbe mnozen", "operacj", "złożonoś", "zlozonos"],
                 ["najmniejsz", "najmniejszych", "najwęższ", "najweższ", "wymiar", "najpierw", "plan"],
             ]),
             solution=(
                 "Mnożenie macierzy jest ŁĄCZNE, ale NIE jest PRZEMIENNE — kolejność mnożenia nie "
                 "zmienia WYNIKU, natomiast zmienia liczbę operacji. Koszt iloczynu `p×q · q×r` to "
                 "`p·q·r` mnożeń. Od lewej: `(A·B)` to 10·1000·5 = 50 000, a iloczyn 10×5 razy "
                 "macierz 5×500 to 10·5·500 = 25 000 — razem 75 000. Od prawej: `(B·C)` to "
                 "1000·5·500 = 2 500 000, a potem 10·1000·500 = 5 000 000 — razem 7 500 000, czyli "
                 "sto razy więcej niż 75 000. Reguła: w każdym kroku wybierać iloczyn, który wymaga "
                 "NAJMNIEJSZEJ liczby operacji — zwykle ten, gdzie WYMIAR wewnętrzny jest "
                 "największy, a wynikowy najmniejszy; formalnie problem optymalnej parentetyzacji "
                 "rozwiązuje programowanie dynamiczne (macierzowy łańcuch). Uwaga na pułapkę: "
                 "„najpierw najmniejszy wynik” nie zawsze wygrywa — trzeba policzyć sumę, a nie "
                 "patrzeć na jeden krok."
             ),
             expect="Łączność bez przemienności — wynik ten sam, koszt inny; 75 000 vs 7 500 000 "
                    "mnożeń; zasada minimalnego kosztu (programowanie dynamiczne)."),

        # ══════════════════════════════════════════════════════════════ PYTHON ══
        Task(key="py-u-asycon-oczekuje-w-petli", domain="python", difficulty=5, tags=["edge"],
             title="Python: zadanie, które nigdy nie kończy się w pętli (U)",
             prompt=(
                 "Funkcja asynchroniczna pobiera strony w pętli i wykonuje `await`, ale program "
                 "przez cały czas zajmuje jeden rdzeń, a pozostałe zadania nie ruszają. Dodatkowo "
                 "w środku jest `time.sleep(1)` „na wszelki wypadek”. Wyjaśnij oba objawy, "
                 "rozdziel ich przyczyny (co blokuje pętlę, a co obciąża CPU) i nazwij "
                 "dokładnie, co blokuje pętlę zdarzeń."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 # treść zawiera „await", „pętli", „time.sleep" i „zadania" — punkt musi
                 # wymagać MECHANIZMU (jednowątkowość, blokowanie wątku) i POPRAWKI
                 ["jednowątkow", "jednowatkow", "jeden wątek", "jeden watek", "event loop", "pętla zdarzeń", "petla zdarzen"],
                 ["blokuje wątek", "blokuje watek", "zajmuje wątek", "zajmuje watek", "blokuje pętl",
                  "blokuje petl", "zatrzymuje pętl", "zatrzymuje petl"],
                 ["asyncio.sleep", "asyncio . sleep", "odddaje sterowanie", "oddać sterowanie", "oddac sterowanie"],
                 ["to_thread", "run_in_executor", "executor", "wątek roboczy", "watek roboczy",
                  "bibliotek", "synchronicznego"],
                 ["create_task", "gather", "współbieżnie", "wspolbieznie", "równolegle", "rownolegle"],
                 # F0416: sleep(0.2) daje wall 0.2 s przy cpu ~0 — spanie zatrzymuje
                 # pętlę, ale NIE spala CPU; zajęty rdzeń ma osobną przyczynę.
                 ["nie spala", "wątek śpi", "watek spi", "osobną przyczynę",
                  "osobna przyczyne", "osobne źródło", "osobne zrodlo", "nie zawiesza"],
             ]),
             solution=(
                 "PĘTLA ZDARZEŃ (EVENT LOOP) jest jednowątkowa: `AWAIT` ODDAJE STEROWANIE tylko "
                 "wtedy, gdy wywołana funkcja naprawdę czeka asynchronicznie. `TIME.SLEEP` "
                 "BLOKUJE WĄTEK, więc pętla stoi i żadne inne ZADANIE nie może się wykonać — "
                 "to pierwszy objaw: brak postępu. Samo spanie NIE SPALA CPU (wątek śpi) — "
                 "zajęty rdzeń ma OSOBNĄ PRZYCZYNĘ: synchroniczne LICZENIE albo await, który "
                 "NIE ZAWIESZA wykonywania i kręci się bez oddawania sterowania. Innymi słowy "
                 "kod SYNCHRONICZNY (biblioteka bez wersji async, ciężkie liczenie, I/O plikowe) "
                 "wywołany bezpośrednio w korutynie blokuje PĘTLĘ ZDARZEŃ na cały czas trwania. "
                 "Poprawnie: używać `asyncio.sleep`, a kod blokujący wypchnąć do wątku przez "
                 "`asyncio.to_thread` albo `run_in_executor`; zadania uruchamiać przez "
                 "`create_task`/`gather`, żeby biegły WSPÓŁBIEŻNIE. Diagnostyka: włącz tryb "
                 "debug pętli — zgłasza wywołania zwrotne trwające dłużej niż próg."
             ),
             expect="time.sleep blokuje jednowątkową pętlę zdarzeń; await nie pomoże przy kodzie "
                    "synchronicznym; asyncio.sleep, to_thread/executor, gather."),

        # ══════════════════════════════════════════════ ENTITYFRAMEWORK ══
        Task(key="ef-u-dlugo-zyjacy-kontekst", domain="entityframework", difficulty=5,
             tags=["statyczna"],
             title="EF Core: kontekst żyjący przez cały proces (U)",
             prompt=(
                 "W aplikacji webowej kontekst `DbContext` jest rejestrowany jako singleton i "
                 "współdzielony przez wszystkie żądania. Działa na małym ruchu, ale przy "
                 "obciążeniu pojawiają się błędy o współbieżnym użyciu, stare dane i wycieki "
                 "pamięci. Wyjaśnij wszystkie trzy objawy i podaj właściwy cykl życia."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 # treść zawiera „współbieżnym", „stare dane" i „wycieki" — punkt musi
                 # wymagać nazwy mechanizmu i cyklu życia, nie powtórzenia objawów
                 ["thread-safe", "thread safe", "nie jest bezpieczn", "wielowątkow", "wielowatkow",
                  "jeden kontekst na wąt", "jeden kontekst na wat"],
                 ["scoped", "na żądanie", "na zadanie", "per request", "per-request"],
                 ["identity map", "tracking", "śledzen", "sledzen", "change tracker", "changetracker"],
                 ["referencj", "trzyma encj", "trzyma obiekt", "rośnie w pamięci", "rosnie w pamieci",
                  "nie zwalnia", "nigdy nie jest zwalnian"],
                 ["asnotracking", "nowy kontekst", "śwież", "swiez", "odśwież", "odswiez", "refresh"],
             ]),
             solution=(
                 "`DbContext` NIE JEST THREAD-SAFE i nie jest przeznaczony do współdzielenia — trzy "
                 "objawy mają jedną przyczynę. (1) Współbieżne użycie: dwa żądania jednocześnie "
                 "wołają ten sam kontekst i dostają błąd o równoległej operacji. (2) Stare dane: "
                 "kontekst trzyma TRACKING (identity map) i zwraca ZAPAMIĘTANE instancje, więc "
                 "zmiany zrobione przez innych nie są widoczne, a obiekty rosną w pamięci. "
                 "(3) Wyciek: kontekst TRZYMA referencje do encji iChangeTrackera, więc pamięć "
                 "ROŚNIE przez cały proces i nigdy nie jest zwalniana. Właściwy cykl życia: "
                 "SCOPED — jeden kontekst NA ŻĄDANIE, tworzony i zwalniany w `using` (albo przez "
                 "DI), krótko, tylko wokół jednej jednostki pracy. Dla zadań w tle i operacji "
                 "długich: osobny kontekst na porcję pracy, nigdy singleton. Jeśli dane muszą być "
                 "świeże, użyć `AsNoTracking` przy odczycie albo utworzyć nowy kontekst."
             ),
             expect="DbContext nie jest thread-safe, trzyma tracking i referencje → błędy "
                    "współbieżności, stare dane, wyciek; cykl życia scoped na żądanie."),

        # ══════════════════════════════════════════════════════ WNIOSKOWANIE ══
        Task(key="wniosk-u-rozklad-nie-wynika-ze-zbioru", domain="wnioskowanie", difficulty=5,
             tags=["edge"],
             title="Wnioskowanie: suma własności nie daje własności sumy (U)",
             prompt=(
                 "Wiadomo, że relacja R jest przechodnia, a relacja S też jest przechodnia. "
                 "Student wnioskuje: „więc relacja R ∪ S jest przechodnia”. Podaj kontrprzykład "
                 "albo dowód — i wyjaśnij, dlaczego intuicja tu zawodzi."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ["nie jest przechodni", "nie jest przechodnia", "nie musi być przechodni",
                  "nie musi byc przechodni", "nie wynika", "kontrprzykład", "kontrprzyklad"],
                 ["(a, b)", "(b, c)", "(a, c)", "a → b", "a r b", "aRb", "para"],
                 ["sklejenie", "sklejenia", "sklej", "złożenie", "zlozenie", "różnych relacji",
                  "roznych relacji", "nowe ścieżki", "nowe sciezki"],
                 ["suma", "∪", "unia", "unia", "alternatyw"],
                 ["nie ma", "nie zawiera", "brakuje", "(a, c) nie występuje", "nie występuje",
                  "nie wystepuje", "nie ma pary"],
             ]),
             solution=(
                 "Twierdzenie NIE WYNIKA — suma dwóch relacji przechodnich nie MUSI BYĆ "
                 "PRZECHODNIA. KONTRPRZYKŁAD: `R = {(a, b)}`, `S = {(b, c)}` na zbiorze `{a, b, c}`. "
                 "Każda z relacji z osobna jest przechodnia (nie ma w niej pary, która wymuszałaby "
                 "trzecią — przechodniość jest spełniona pusto). W SUMIE `R ∪ S = {(a, b), (b, c)}` "
                 "mamy `(a, b)` i `(b, c)`, więc przechodniość wymaga pary `(a, c)` — a tej w "
                 "sumie NIE MA. Intuicja zawodzi, bo przechodniość to warunek o KAŻDEJ parze "
                 "kroków w JEDNEJ relacji; sklejenie dwóch relacji tworzy NOWE ŚCIEŻKI `a → b → c`, "
                 "których żadna relacja osobno nie zawierała. Formalnie: przechodniość nie jest "
                 "zachowana przez sumę (ani przez różnicę), ale jest zachowana przez PRZECIĘCIE. "
                 "Złożenie dwóch różnych relacji przechodnich nie musi być przechodnie. "
                 "To ten sam typ błędu co „suma funkcji "
                 "ciągłych jest ciągła, więc wszystko jest zachowane” — własność trzeba sprawdzić "
                 "dla operacji, nie założyć."
             ),
             expect="Nie wynika — kontrprzykład R={(a,b)}, S={(b,c)}, suma bez (a,c); sklejenie "
                    "tworzy nowe ścieżki; suma nie zachowuje przechodniości."),

        # ══════════════════════════════════════════════════════════════ ANOMALIE ══
        Task(key="anom-u-dwie-metryki-przeciwne", domain="anomalie", difficulty=5, tags=["edge"],
             title="Anomalie: awaria, której nie widać w żadnej metryce (U)",
             prompt=(
                 "System ma alerty na błędy i na czas odpowiedzi. Wszystkie metryki są zielone, "
                 "a użytkownicy zgłaszają, że połowa zamówień nie dochodzi. Wyjaśnij, jak to "
                 "możliwe, i jak wykrywać takie awarie."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["brak danych", "brak danych", "nie ma zdarzen", "nie ma zdarzeń", "cisza",
                  "milczenie", "zero", "nie raportuj", "brak wpisów", "brak wpisow"],
                 ["wolumen", "liczba", "liczbe", "liczbę", "wolumen", "przepływ", "przeplyw", "natężen", "natezen"],
                 ["oczekiwan", "odchylen", "odchylen", "anomal", "baseline", "wzorca", "wzorca", "progu", "prog"],
                 ["złot", "zlot", "syntetyczn", "canary", "sonda", "test transakcyj", "prób", "prob"],
                 ["business", "biznesow", "biznes", "konwersj", "zamówien", "zamowien", "sygnał z zewnątrz",
                  "zewnętrzn", "zewnetrzn"],
             ]),
             solution=(
                 "Metryki mierzą to, co zostało ZARAPORTOWANE — a połowa zamówień nie dochodzi "
                 "właśnie dlatego, że ginie PRZED raportowaniem. Klasyczny przypadek: komunikat "
                 "jest odrzucany, zanim trafi do aplikacji (zła konfiguracja kolejki, brak "
                 "uprawnień, filtr) i nie powstaje żadne zdarzenie: BRAK DANYCH wygląda jak "
                 "zdrowie, bo nie ma błędów do policzenia. Metryki błędów i czasu odpowiedzi "
                 "patrzą na ruch, który DOSZEDŁ — spadek WOLUMENU nie jest w nich awarią. "
                 "Wykrywanie: alerty na WOLUMEN i PRZEPŁYW względem OCZEKIWANEGO poziomu "
                 "(baseline, porównanie tydzień do tygodnia, próg dolny), a nie tylko na górne "
                 "granice. Dodatkowo: transakcje SYNTETYCZNE (złoty sygnał, canary, sonda "
                 "wysyłająca testowe zamówienie end-to-end) i sygnały BIZNESOWE z zewnątrz "
                 "(konwersja, liczba zamówień u partnera). Zasada: brak danych to stan do "
                 "wyjaśnienia, nie stan zdrowia — każda metryka potrzebuje też alertu „nie ma "
                 "danych”."
             ),
             expect="Zdarzenia giną przed raportowaniem — brak danych wygląda jak zdrowie; alerty "
                    "na wolumen/baseline, sondy syntetyczne, sygnały biznesowe."),
    ]
    register(zadania)
