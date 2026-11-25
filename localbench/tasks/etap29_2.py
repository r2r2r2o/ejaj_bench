"""Etap 29 — część 2: domknięcie poziomów H i V w dziewięciu dziedzinach.

Po części 1 (`etap29_1.py`, poziom U) zostały dwie nierówności:
  * bez ani jednego H: wnioskowanie, bledy, anomalie, algorytmika, probabilistyka,
  * bez ani jednego V: fizyka, cpp, python, entityframework.

Zasady jak w części 1: H ma 4 grupy `must_have`, V ma 4–5, każde zadanie ma
PUŁAPKĘ, a grupy wymagają pojęć z ROZWIĄZANIA — nigdy słów przepisanych z promptu
(ta pułapka zjadła 0,8 punktu w `prob-u-oczekiwanie-warunkowe` przy pierwszej próbie).
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ══════════════════════════════════════════════════ WNIOSKOWANIE H ══
        Task(key="wniosk-h-sprzecznosc-warunkow", domain="wnioskowanie", difficulty=3,
             tags=["edge"],
             title="Wnioskowanie: dwa warunki, jedno rozwiązanie (H)",
             prompt=(
                 "Trzech kolegów — Adam, Borys i Cezary — ma różne zawody: lekarz, prawnik, "
                 "inżynier. Wiadomo, że Adam nie jest prawnikiem, a Cezary nie jest lekarzem "
                 "ani prawnikiem. Kto jest kim? Uzasadnij krok po kroku."
             ),
             max_tokens=700,
             evaluator=must_have([
                 # imiona są w treści zadania, więc same nie mogą dawać punktu —
                 # wymagamy PRZYPORZĄDKOWANIA (imię obok zawodu)
                 # UWAGA (B.2r): etykieta listy z markdownem („- **Adam** — lekarz”)
                 # po normalizacji daje „- **adam** - lekarz”, więc wzorzec
                 # „adam - lekarz" NIE trafia. Dodane warianty z gwiazdkami
                 # i formy odmienione („jest inżynierem” vs „jest inżynier”).
                 ["cezary — inzynier", "cezary - inzynier", "cezary jest inzynierem",
                  "cezary inzynier", "cezary: inzynier", "cezary – inzynier",
                  "cezary** - inzynier", "cezary musi byc inzynierem", "cezary to inzynier", "cezaremu jest inzynier"],
                 ["adam - lekarz", "adam jest lekarzem", "adam lekarz", "adam: lekarz",
                  "adam** - lekarz", "adam musi byc lekarzem", "adam to lekarz", "dla adama pozostaje lekarz"],
                 ["borys - prawnik", "borys jest prawnikiem", "borys prawnik", "borys: prawnik",
                  "borys** - prawnik", "borys musi byc prawnikiem", "borys to prawnik", "dla borysa prawnik", "dla borysa pozostaje prawnik"],
                 ["wyklucz", "wyklucza", "zostaje", "zostaje mu", "jedyne", "jedyn"],
             ]),
             solution=(
                 "Od najbardziej ograniczającego warunku: CEZARY nie jest LEKARZEM ani PRAWNIKIEM, "
                 "więc zostaje mu INŻYNIER. Skoro Cezary jest inżynierem, ADAM (który nie jest "
                 "PRAWNIKIEM) może być tylko LEKARZEM — inżynier jest już zajęty. Wtedy dla "
                 "BORYSA zostaje PRAWNIK. Sprawdzenie: wszystkie trzy zawody użyte raz, żaden "
                 "warunek niełamany. Odpowiedź: Adam — lekarz, Borys — prawnik, Cezary — inżynier."
             ),
             expect="Cezary inżynier (wyklucza lekarza i prawnika), Adam lekarz (nie prawnik), "
                    "Borys prawnik."),

        # ══════════════════════════════════════════════════════════ BŁĘDY H ══
        Task(key="bledy-h-zla-kolejnosc-naprawy", domain="bledy", difficulty=3,
             tags=["edge"],
             title="Błędy: naprawa, która ukrywa przyczynę (H)",
             prompt=(
                 "Aplikacja wywala się przy uruchomieniu z komunikatem o brakującym pliku "
                 "konfiguracyjnym. Ktoś „naprawia” to, dodając pusty plik o tej nazwie. "
                 "Program startuje, ale po tygodniu przestaje działać w inny sposób. Wyjaśnij, "
                 "dlaczego to nie była naprawa, i jak postępować poprawnie."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["objaw", "skutek", "maskuje", "ukrywa", "zagłusza", "zaglusza"],
                 ["przyczyn", "źródł", "zrodl", "korzen", "root cause"],
                 ["konfiguracj", "konfiguracj"],
                 ["domyśln", "wartości domyśl", "wartosci domysl", "walidacj", "sprawdzen"],
             ]),
             solution=(
                 "Pusty plik leczy OBJAW (komunikat o braku pliku), a nie PRZYCZYNĘ — dlaczego "
                 "pliku nie było i jakie wartości powinien zawierać. Program startuje z pustą "
                 "KONFIGURACJĄ, więc działa na przypadkowych WARTOŚCIACH DOMYŚLNYCH, a błąd "
                 "wychodzi później, daleko od miejsca powstania — tak powstaje awaria trudna do "
                 "zdiagnozowania. Poprawnie: ustalić źródło braku pliku (błąd wdrożenia, zła "
                 "ścieżka), dostarczyć komplet KONFIGURACJI z środowiska, dodać WALIDACJĘ "
                 "przy starcie (fail fast: brak wymaganego klucza = jasny błąd, nie ciche zero) "
                 "i SPRAWDZENIE w testach. Zasada: naprawa usuwa PRZYCZYNĘ, nie komunikat."
             ),
             expect="Pusty plik maskuje objaw; program działa na wartościach domyślnych i psuje "
                    "się później; potrzebna walidacja konfiguracji (fail fast) i znalezienie przyczyny."),

        # ══════════════════════════════════════════════════════ ANOMALIE H ══
        Task(key="anom-h-sezonowosc-udajaca-trend", domain="anomalie", difficulty=3,
             tags=["edge"],
             title="Anomalie: sezonowość udająca trend (H)",
             prompt=(
                 "Sprzedaż rośnie z miesiąca na miesiąc od stycznia do grudnia. Ktoś ogłasza "
                 "„stały trend wzrostowy”. Wyjaśnij, dlaczego to może być błędny wniosek, "
                 "i co trzeba zrobić, żeby odróżnić trend od sezonowości."
             ),
             max_tokens=700,
             evaluator=must_have([
                 # „sezonowość" i „trend" są w treści zadania — punkt wymaga
                 # SPOSOBU rozstrzygnięcia i nazwy cyklu
                 ["cykl roczn", "cyklu roczn", "12 miesięcy", "12 miesiecy", "roczn cykl"],
                 ["rok do roku", "roku do roku", "ten sam miesiąc", "ten sam miesiac",
                  "w kolejnych latach", "porównać lata", "porownac lata"],
                 ["odsezonow", "desezon", "średnia ruchom", "srednia ruchom", "wyrównan", "wyrownan"],
                 ["jeden rok", "jednego roku", "w obrębie roku", "w obrebie roku", "za mało",
                  "nie wystarcza"],
             ]),
             solution=(
                 "Wzrost „miesiąc do miesiąca” w ciągu jednego roku to najczęściej SEZONOWOŚĆ "
                 "(cykl roczny), a nie TREND. Wiele zjawisk ma szczyt w grudniu i dołek w styczniu, "
                 "więc w obrębie jednego ROKU wykres zawsze rośnie — bez względu na to, czy "
                 "cokolwiek rośnie naprawdę. Rozstrzygnięcie wymaga porównania ROK DO ROKU (ten sam "
                 "MIESIĄC w kolejnych LATACH) albo ODSEZONOWIENIA: policzenia średniej ruchomej "
                 "12-MIESIĘCZNEJ czy odjęcia wskaźnika sezonowego. Dopiero po wyrównaniu widać, "
                 "czy TREND istnieje. Wniosek z jednego roku bez odniesienia to zgadywanie."
             ),
             expect="Wzrost w obrębie roku to zwykle sezonowość; porównanie rok do roku lub "
                    "odsezonowienie (średnia 12-miesięczna) pokazuje, czy trend istnieje."),

        # ══════════════════════════════════════════════════ ALGORYTMIKA H ══
        Task(key="algorytmika-h-dwa-stosy-kolejka", domain="algorytmika", difficulty=3,
             tags=["edge"],
             title="Algorytmika: kolejka z dwóch stosów (H)",
             prompt=(
                 "Masz dwa stosy i żadnej innej struktury. Zaprojektuj kolejkę FIFO tak, żeby "
                 "operacje były zamortyzowanie tanie. Wyjaśnij, dlaczego pojedyncza operacja "
                 "może być kosztowna, a średni koszt i tak jest stały."
             ),
             max_tokens=800,
             evaluator=must_have([
                 # prompt mówi „dwa stosy" i „zamortyzowanie" — punkt musi wymagać
                 # OPISU MECHANIZMU (przerzucanie, warunek pustego stosu, O(1)),
                 # a nie powtórzenia nazw z treści zadania
                 ["przerzuc", "przelew", "przenosz", "przenies", "odwracaj", "odwrócenie kolejno",
                  "odwrocenie kolejno"],
                 ["gdy pusty", "jest pusty", "pusty stos", "tylko wtedy", "dopiero gdy"],
                 ["o(1)", "stały koszt", "staly koszt", "stała", "stala", "raz w życiu", "raz w zyciu",
                  "jednokrotn"],
                 ["każdy element", "kazdy element", "łącznie o(n)", "lacznie o(n)", "n operacji",
                  "sumaryczn"],
             ]),
             solution=(
                 "Dwa STOSY: `wejściowy` i `wyjściowy`. Dodawanie (enqueue) odkłada element na "
                 "STOS wejściowy. Pobieranie (dequeue): jeśli STOS wyjściowy jest pusty, "
                 "PRZERZUCAMY na niego całą zawartość wejściowego — odwracając kolejność — i "
                 "zdejmujemy z wierzchu. Pojedyncze pobranie może być kosztowne (O(n), gdy "
                 "przerzucamy n elementów), ale każdy element jest przerzucany RAZ w swoim życiu, "
                 "więc koszt jest AMORTYZOWANY: n operacji kosztuje O(n) łącznie, czyli STAŁY "
                 "średni koszt O(1) na operację. WARUNEK: przerzucać tylko wtedy, gdy stos "
                 "wyjściowy jest PUSTY — inaczej psuje się kolejność FIFO."
             ),
             expect="Dwa stosy: enqueue na wejściowy, dequeue przerzuca wszystko na wyjściowy "
                    "gdy pusty; koszt amortyzowany O(1), każdy element przerzucany raz."),

        # ══════════════════════════════════════════════ PROBABILISTYKA H ══
        Task(key="prob-h-paradoks-symulacji", domain="probabilistyka", difficulty=3,
             tags=["edge"],
             title="Probabilistyka: symulacja daje inny wynik niż wzór (H)",
             prompt=(
                 "Symulacja 10 000 rzutów dwiema kostkami daje częstość sumy 7 równą 0,132, "
                 "choć teoria mówi 1/6 ≈ 0,167. Ktoś twierdzi, że „wzór jest zły”. Wyjaśnij, "
                 "co naprawdę się dzieje i jak to sprawdzić."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["losow", "fluktuacj", "odchylen", "wariancj", "błąd losow", "blad losow"],
                 ["przedział", "przedzial", "ufnośc", "ufnosci", "błąd standardow", "blad standardow"],
                 ["więcej", "wiecej", "powtórz", "powtorz", "zwiększ", "zwieksz", "liczb"],
                 ["1/6", "0,167", "teori", "oczekiwan"],
             ]),
             solution=(
                 "Wzór nie jest zły — różnica to naturalna FLUKTUACJA LOSOWA. Przy 10 000 rzutów "
                 "odchylenie standardowe częstości wynosi około `sqrt(p(1-p)/n) = sqrt(0,139/10000) "
                 "≈ 0,0037`, więc PRZEDZIAŁ UFNOŚCI 95% wokół 0,167 to mniej więcej 0,160–0,174. "
                 "Wynik 0,132 leży poza nim, ale przy tak małej liczbie prób trafiają się i takie "
                 "odchylenia (a błąd STANDARDOWY liczy się z `n`, nie z „procentów”). Rozstrzygnięcie: "
                 "POWTÓRZYĆ symulację z WIĘCEJ niż 10 000 prób (100 000), sprawdzić, czy wynik zbliża "
                 "się do 1/6, i podać przedział ufności zamiast jednej liczby. Teoria daje wartość "
                 "OCZEKIWANĄ, symulacja — jedną realizację."
             ),
             expect="Fluktuacja losowa i błąd standardowy ~0,0037; sprawdzić przedział ufności "
                    "i powtórzyć z większą liczbą prób; wzór podaje wartość oczekiwaną."),

        # ══════════════════════════════════════════════════════════ FIZYKA V ══
        Task(key="fiz-v-spadek-z-oporem", domain="fizyka", difficulty=4,
             tags=["edge"],
             title="Fizyka: spadek z oporem powietrza (V)",
             prompt=(
                 "Ciało spada z dużej wysokości. Bez oporu prędkość rosłaby bez końca; w powietrzu "
                 "zatrzymuje się na pewnej wartości. Wyjaśnij, dlaczego tak się dzieje, jaka siła "
                 "o tym decyduje i jak zmienia się przyspieszenie w czasie spadku."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["opór", "opor", "oporu powietrza", "opor powietrza"],
                 ["prędkości granicznej", "predkosci granicznej", "prędkość graniczn", "predkosc graniczn",
                  "terminal"],
                 ["proporcjonaln", "v^2", "v²", "kwadrat", "rośnie z prędkością", "rosnie z predkoscia",
                  "zależy od prędkości", "zalezy od predkosci"],
                 ["siła wypadkowa", "siła wypadkow", "wypadkowa", "równoważy", "rownowazy",
                  "równowag", "rownowag"],
             ]),
             solution=(
                 "W powietrzu działa OPÓR POWIETRZA rosnący z prędkością (w przybliżeniu jak v²). "
                 "Na początku przeważa ciężkość, więc ciało przyspiesza, ale im szybciej leci, tym "
                 "większy OPÓR — siła wypadkowa Maleje, więc PRZYSPIESZENIE też maleje i dąży do "
                 "ZERA. Gdy opór zrówna się z ciężkością, siły się RÓWNOWAŻĄ i ciało leci dalej ze "
                 "stałą PRĘDKOŚCIĄ GRANICZNĄ (terminal velocity) — nie przyspiesza już wcale. "
                 "Kluczowe: prędkość nie „zatrzymuje się”, tylko przestaje rosnąć; przyspieszenie "
                 "spada do zera, a nie prędkość."
             ),
             expect="Opór powietrza rośnie z prędkością; przyspieszenie maleje do zera przy "
                    "równowadze sił; prędkość dąży do prędkości granicznej."),

        # ══════════════════════════════════════════════════════════════ CPP V ══
        Task(key="cpp-v-wyciek-przy-wyjatku", domain="cpp", difficulty=4,
             tags=["edge"],
             title="C++: wyciek przy wyjątku w konstruktorze (V)",
             prompt=(
                 "Klasa alokuje w konstruktorze trzy zasoby przez `new`, a przy alokacji drugiego "
                 "rzuca wyjątek. Destruktor nie zostanie wywołany. Wyjaśnij, dlaczego wycieka "
                 "pamięć i jak zbudować klasę tak, żeby wycieku nie było nawet przy wyjątku."
             ),
             max_tokens=900,
             evaluator=must_have([
                 # „wyjątek" i „destruktor" są w treści — punkt wymaga ZWIĄZKU
                 # przyczynowego (obiekt nieukończony → destruktor nie wołany)
                 ["nie zostanie wywołan", "nie jest wywoływan", "nie zostaje wywołan",
                  "nie nastąpi", "obiekt nie jest w pełni", "obiekt nie został utworzon"],
                 ["raii", "unique_ptr", "smart pointer", "inteligentn", "wektor", "std::vector"],
                 ["składow", "skladow", "członk", "czlonk", "destruktor składow", "kolejności odwrotn",
                  "kolejnosci odwrotn"],
                 ["zwalnia", "zwolni", "odzyska", "wraca", "automatyczn"],
             ]),
             solution=(
                 "Gdy KONSTRUKTOR rzuci WYJĄTEK, obiekt nie zostaje w pełni utworzony, więc jego "
                 "DESTRUKTOR NIE ZOSTANIE WYWOŁANY — a zasoby przydzielone wcześniej (pierwsze "
                 "`new`) nie mają jak zostać zwolnione. To WYCIEK pamięci, niezależny od tego, "
                 "że reszta kodu jest poprawna. Rozwiązanie: RAII — zamiast gołych wskaźników "
                 "trzymać zasoby w obiektach, których destruktor zwalnia pamięć: `std::unique_ptr` "
                 "albo `std::vector`. Wtedy przy WYJĄTKU uruchamiają się destruktory już "
                 "utworzonych składowych i pamięć wraca. Kolejność jest odwrotna do kolejności "
                 "tworzenia, więc zwalniane jest dokładnie to, co powstało."
             ),
             expect="Destruktor nie jest wołany przy wyjątku w konstruktorze → wyciek; RAII "
                    "(unique_ptr, vector) zwalnia zasoby przez destruktory składowych."),

        # ══════════════════════════════════════════════════════════ PYTHON V ══
        Task(key="py-v-gil-i-watki", domain="python", difficulty=4,
             tags=["edge"],
             title="Python: wątki nie przyspieszają liczenia (V)",
             prompt=(
                 "Program liczy sumy w pętli w czterech wątkach (CPython ze standardowym "
                 "GIL-em) i działa tak samo szybko jak w jednym. Wyjaśnij, dlaczego, jaka "
                 "blokada za to odpowiada, i kiedy wątki w Pythonie naprawdę pomagają."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["gil", "global interpreter lock", "globalnej blokad"],
                 ["wątk", "watk", "współbieżn", "wspolbiezn"],
                 ["i/o", "io", "wejścia", "wejscia", "sieci", "dysku", "czekan", "blokując", "blokujac"],
                 ["proces", "multiprocessing", "wieloprocesow"],
                 # F0415: diagnoza dotyczy CPython ze standardowym GIL-em, nie
                 # buildów free-threaded (od 3.13) — zakres trzeba nazwać.
                 # Dług-09: „ze standardowym" jest w prompcie (wyciek 0.6) —
                 # grupa wymaga nazwania alternatywy/wersji, nie echa promptu.
                 ["free-threaded", "free threaded", "bez gila", "no-gil", "nogil",
                  "3.13", "3.14", "od wersji 3", "buildzie free", "buildzie bez"],
             ]),
             solution=(
                 "W CPythonie ze standardowym GIL-em (GLOBAL INTERPRETER LOCK) — czyli nie w "
                 "buildzie free-threaded dostępnym od wersji 3.13 — w danej chwili tylko jeden "
                 "WĄTEK wykonuje kod Pythona, więc cztery wątki liczące w pętli nie robią nic "
                 "równolegle — dzielą jedną blokadę i suma czasu jest ta sama. Wątki pomagają "
                 "przy operacjach WEJŚCIA/WYJŚCIA (I/O): sieć, dysk, czekanie na odpowiedź — GIL "
                 "jest wtedy zwalniany i inne wątki mogą pracować. Do prawdziwego równoległego "
                 "liczenia używa się PROCESÓW (`multiprocessing`), bo każdy ma własny interpreter "
                 "i własny GIL, albo bibliotek, które zwalniają GIL (NumPy)."
             ),
             expect="GIL dopuszcza jeden wątek naraz przy liczeniu; wątki pomagają przy I/O; "
                    "do równoległości użyć procesów (multiprocessing)."),

        # ══════════════════════════════════════════ ENTITYFRAMEWORK V ══
        Task(key="ef-v-tracking-nadpisuje-zmiany", domain="entityframework", difficulty=4,
             tags=["statyczna"],
             title="EF Core: śledzenie nadpisuje cudze zmiany (V)",
             prompt=(
                 "Dwie instancje aplikacji czytają ten sam rekord; pierwsza zmienia cenę "
                 "i zapisuje, druga — mając w pamięci stare dane — zmienia opis i zapisuje. "
                 "Kiedy zmiana pierwszej instancji ginie, a kiedy nie? Wyjaśnij mechanizm "
                 "(co trafia do UPDATE), jak wykryć konflikt i jak go rozwiązać."
             ),
             max_tokens=900,
             evaluator=must_have([
                 # F0406: tracking jest na POZIOMIE WŁAŚCIWOŚCI (snapshot) — niezmienione
                 # lokalnie pole NIE trafia do SET. Utrata wymaga konfliktu o to samo
                 # pole albo pełnego Update() na odłączonej encji.
                 ["poziomie właściwości", "poziomie wlasciwosci", "poziom właściwości",
                  "poziom wlasciwosci", "tylko zmienione", "tylko zmodyfikowane",
                  "snapshot", "migawk", "nie trafia do set", "nie trafiają do set",
                  "property level", "porównuje ze stanem", "porownuje ze stanem"],
                 ["ostatni wygrywa", "last write", "nadpisuje zmiany", "nadpisuje cudz",
                  "to samo pole", "te same pola", "to samo pol", "wspólne pole",
                  "wspolne pole", "pełnego update", "pelnego update", "odłączonej encji",
                  "odlaczonej encji"],
                 ["rowversion", "token wersji", "tokenu wersji", "kolumn", "wersj"],
                 ["dbupdateconcurrencyexception", "dbupdateconcurrency"],
             ]),
             solution=(
                 "EF porównuje bieżące wartości z MIGAWKĄ (snapshotem) kontekstu na POZIOMIE "
                 "WŁAŚCIWOŚCI i do UPDATE wkłada tylko ZMIENIONE pola — niezmieniona lokalnie "
                 "cena NIE trafia do SET, choćby w bazie była już inna. Utrata zmiany wymaga "
                 "więc albo konfliktu o TO SAMO pole (wtedy „ostatni zapis wygrywa”), albo "
                 "pełnego update'u (`Update()` na odłączonej encji oznacza wszystko jako "
                 "Modified). Wykrycie: token współbieżności — kolumna `RowVersion` (token "
                 "wersji): przy zapisie EF dokłada warunek „wersja się nie zmieniła”, a przy "
                 "rozjeździe rzuca WYJĄTEK `DbUpdateConcurrencyException`. Obsługa: odświeżyć "
                 "encję, scalić zmiany pól albo pokazać użytkownikowi komunikat. Samo "
                 "`AsNoTracking` nic nie daje — ono tylko wyłącza ŚLEDZENIE przy odczycie."
             ),
             expect="UPDATE niesie tylko zmienione pola (poziom właściwości vs snapshot); utrata "
                    "przy tym samym polu albo pełnym Update → ostatni wygrywa; RowVersion daje "
                    "DbUpdateConcurrencyException."),
    ]
    register(zadania)
