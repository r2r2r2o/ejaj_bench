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
                  "cezary** - inzynier", "cezary musi byc inzynierem", "cezary to inzynier"],
                 ["adam - lekarz", "adam jest lekarzem", "adam lekarz", "adam: lekarz",
                  "adam** - lekarz", "adam musi byc lekarzem", "adam to lekarz"],
                 ["borys - prawnik", "borys jest prawnikiem", "borys prawnik", "borys: prawnik",
                  "borys** - prawnik", "borys musi byc prawnikiem", "borys to prawnik"],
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
                 "Program liczy sumy w pętli w czterech wątkach i działa tak samo szybko jak "
                 "w jednym. Wyjaśnij, dlaczego, jaka blokada za to odpowiada, i kiedy wątki "
                 "w Pythonie naprawdę pomagają."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["gil", "global interpreter lock", "globalnej blokad"],
                 ["wątk", "watk", "współbieżn", "wspolbiezn"],
                 ["i/o", "io", "wejścia", "wejscia", "sieci", "dysku", "czekan", "blokując", "blokujac"],
                 ["proces", "multiprocessing", "wieloprocesow"],
             ]),
             solution=(
                 "W CPythonie działa GIL (GLOBAL INTERPRETER LOCK): w danej chwili tylko jeden "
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
                 "Dwie instancje aplikacji czytają ten sam rekord, modyfikują różne pola i zapisują. "
                 "EF Core zapisuje cały wiersz, więc zmiana jednej instancji ginie. Wyjaśnij, "
                 "dlaczego tak się dzieje, jak wykryć konflikt i jak go rozwiązać."
             ),
             max_tokens=900,
             evaluator=must_have([
                 # „śledzenie" i „konflikt" są w treści — wymagamy nazwy mechanizmu
                 # i wyjątku, czyli tego, czego w prompcie NIE MA
                 ["update całego wiersza", "update calego wiersza", "całego wiersza", "calego wiersza",
                  "wszystkie kolumny", "wszystkich kolumn"],
                 ["ostatni wygrywa", "last write", "nadpisuje zmiany", "nadpisuje cudz"],
                 ["rowversion", "token wersji", "tokenu wersji", "kolumn", "wersj"],
                 ["dbupdateconcurrencyexception", "dbupdateconcurrency"],
             ]),
             solution=(
                 "EF Core ŚLEDZI encje w KONTEKŚCIE i przy `SaveChanges` generuje UPDATE całego "
                 "wiersza ze wszystkimi zmienionymi polami — nie wie, że ktoś inny zmienił inne "
                 "pole, więc zmiana drugiej instancji GINIE (wzorzec „ostatni wygrywa”). "
                 "Rozwiązanie: kontrola WSPÓŁBIEŻNOŚCI optymistycznej — kolumna `RowVersion` "
                 "(token wersji): przy zapisie EF dokłada warunek „wersja się nie zmieniła”. Gdy "
                 "ktoś zapisał wcześniej, wersja się różni i EF rzuca WYJĄTEK "
                 "`DbUpdateConcurrencyException` — to jest wykrycie KONFLIKTU. Obsługa: odświeżyć "
                 "encję, scalić zmiany pól albo pokazać użytkownikowi komunikat. Samo "
                 "`AsNoTracking` nic nie daje — ono tylko wyłącza ŚLEDZENIE przy odczycie."
             ),
             expect="Śledzenie + UPDATE całego wiersza → ostatni wygrywa; RowVersion/token wersji "
                    "daje wyjątek DbUpdateConcurrencyException przy konflikcie."),
    ]
    register(zadania)
