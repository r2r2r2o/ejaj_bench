"""Etap 28 — partia 10c/3: kotlin (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ══════════════════════════════════════════════════════════════ KOTLIN H ══
        Task(key="kt-h-zakres-null", domain="kotlin", difficulty=3,
             tags=["edge"],
             title="Kotlin: zmienna nigdy nie jest pusta, a kod i tak się wywala",
             prompt=(
                 "Kod pobiera wartość z kolekcji par klucz-wartość i wywołuje na niej metodę, "
                 "choć typ jest niepusty. Uruchomienie kończy się błędem braku wartości. "
                 "Wyjaśnij, jak to możliwe, i jak pobierać elementy bez tej pułapki."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["java", "międzyoperacyjn", "miedzyoperacyjn", "platformow", "z zewnątrz", "innego języka"],
                 ["null", "pust", "brak wartości", "brak wartosci"],
                 ["get", "indeks", "operator", "nawias", "klucz nie istnieje", "brak klucza"],
                 ["getorelse", "getvalue", "contains", "sprawdzaj", "sprawdzenie obecnoś", "sprawdzenie obecnos", "wartość zastępcz", "wartosc zastepcz"],
             ]),
             solution=(
                 "Typ niepusty jest gwarancją kompilatora tylko w kodzie tego języka. Wartości z "
                 "JAVY przychodzą jako typ PLATFORMOWY — kompilator nie wie, czy mogą być puste, "
                 "i pozwala je traktować jak niepuste bez sprawdzenia. Drugi powód: operator "
                 "odczytu z mapy zwraca wartość pustą, gdy klucza NIE MA, a typ wyniku bywa "
                 "niepusty mimo to. Poprawnie: sprawdzać OBECNOŚĆ klucza, używać GETORELSE z "
                 "wartością zastępczą albo GETVALUE, który zgłasza wyjątek z nazwą klucza — a na "
                 "granicy z JAVĄ jawnie deklarować typy i nie ufać adnotacjom biblioteki."
             ),
             expect="Typ platformowy z Javy i brak klucza w mapie; getOrElse/getValue albo sprawdzanie obecności."),

        Task(key="kt-h-lista-niemodyfikowalna", domain="kotlin", difficulty=3,
             tags=["edge"],
             title="Kotlin: lista tylko do odczytu zmienia zawartość",
             prompt=(
                 "Funkcja zwraca kolekcję deklarowaną jako nieedytowalna, a wołający dodaje do "
                 "niej element i to działa. Wyjaśnij różnicę i jak zabezpieczyć zwracaną "
                 "kolekcję."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["widok", "tylko do odczytu", "read only", "interfejs", "brak metod", "zestaw metod"],
                 ["rzutowan", "rzutowanie", "rzutowac", "cast", "rzut"],
                 ["kopia", "kopi", "toList", "nowa kolekcja", "nowa lista", "niezmienn", "niemutowaln"],
                 ["referencj", "ta sama instancja", "wskazuje", "ten sam obiekt", "ta sama lista"],
             ]),
             solution=(
                 "Deklaracja tylko do ODCZYTU to WIDOK na kolekcję — ogranicza ZESTAW METOD "
                 "widocznych przez interfejs, ale nie zmienia obiektu pod spodem. Kto ma "
                 "REFERENCJĘ do oryginału (albo zrobi RZUTOWANIE na typ edytowalny), ten "
                 "dodaje elementy, a zwrócony WIDOK je pokaże — to wciąż TA SAMA INSTANCJA. "
                 "Zabezpieczenie: zwracać KOPIĘ (toList) albo kolekcję NIEZMIENNĄ, która nie ma "
                 "edytowalnego odpowiednika. Uwaga: kopiowanie chroni przed mutacją, ale nie "
                 "przed mutacją obiektów w środku — te też muszą być niezmienne."
             ),
             expect="Widok ogranicza metody, nie obiekt; rzutowanie albo referencja omija. Zwracać kopię."),

        Task(key="kt-h-funkcja-rozszerzajaca", domain="kotlin", difficulty=3,
             tags=["edge"],
             title="Kotlin: własna funkcja dla typu nie jest widoczna w innym pliku",
             prompt=(
                 "W jednym pliku działa wywołanie funkcji, która wygląda jak metoda obcego "
                 "typu, w innym ten sam kod się nie kompiluje. Wyjaśnij regułę widoczności i "
                 "jak to naprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["import", "importow", "wciągn", "wciagn", "wciągnięc", "wciagniec"],
                 ["rozszerzen", "extension", "dopis", "dodatkow", "obca funkcja"],
                 ["statyczn", "nie modyfikuje", "nie zmienia klasy", "nie dodaje do typu", "nie jest członkiem", "nie jest czlonkiem"],
                 ["pakiec", "moduł", "modul", "kompilacj", "deklaracj"],
             ]),
             solution=(
                 "Funkcja ROZSZERZAJĄCA to zwykła funkcja najwyższego poziomu z dodatkowym "
                 "parametrem odbiorcy — nie jest członkiem typu i nie trafia do jego "
                 "definicji. Widzi ją tylko ten plik, do którego została WCIĄGNIĘTA przez "
                 "IMPORT; w innych PLIKACH trzeba ją JAWNIE IMPORTować (albo trzymać w tym "
                 "samym PAKIECIE). Kolejna konsekwencja: rozszerzenie jest rozstrzygane STATYCZNIE i "
                 "NIE modyfikuje klasy — nie da się nim przesłonić istniejącej metody, a przez "
                 "referencję typu bazowego wywoła się wersja zadeklarowana dla tego typu."
             ),
             expect="Rozszerzenie to funkcja zewnętrzna wymagająca importu; rozstrzygana statycznie, nie zmienia klasy."),

        # ══════════════════════════════════════════════════════════════ KOTLIN V ══
        Task(key="kt-v-pulapka-leniwy", domain="kotlin", difficulty=4,
             title="Kotlin: wartość liczona raz, a zmienia się w czasie",
             prompt=(
                 "Pole z opóźnionym inicjowaniem zwraca pierwszą obliczoną wartość, także po "
                 "zmianie danych wejściowych. Wyjaśnij, dlaczego tak działa, i jak wybrać "
                 "między dwoma trybami inicjowania w czasie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["raz", "jednokrotn", "zapamięt", "zapamiet", "pierwsz", "cache", "buforuj"],
                 ["wątk", "watek", "thread", "współbieżn", "wspolbiezn", "synchroniczn"],
                 ["przy każdym", "za każdym razem", "od nowa", "ponown", "nie pamięta", "nie zapamiętuje", "nie zapamietuje"],
                 ["delegacj", "delegate", "lazy", "leniw", "getter", "właściwośc", "wlasciwosc"],
             ]),
             solution=(
                 "Inicjowanie LENIWE liczy wartość przy pierwszym użyciu i ZAPAMIĘTUJE ją na "
                 "stałe — to cecha, nie błąd. Dlatego po zmianie danych wejściowych nadal widać "
                 "PIERWSZĄ wartość. Drugi tryb to właściwość z GETTEREM, liczona OD NOWA przy "
                 "każdym odczycie. Wybór: LENIWE dla danych, które są niezmienne po "
                 "zainicjowaniu i drogie (konfiguracja, klient połączenia), getter dla wartości "
                 "zależnych od zmiennego stanu. Sprawa wątków: domyślne leniwe inicjowanie jest "
                 "SYNCHRONIZOWANE (bezpieczne, ale z blokadą); istnieją tryby bez synchronizacji "
                 "dla sytuacji, gdy dostęp jest jednoWĄTKOWY — wtedy trzeba to wiedzieć, bo "
                 "inaczej jest wyścig."
             ),
             expect="Leniwe liczy raz i zapamiętuje; getter liczy od nowa. Domyślnie synchronizowane."),

        Task(key="kt-v-dane-rownosc", domain="kotlin", difficulty=4,
             title="Kotlin: dwa identyczne obiekty nie są równe w zbiorze",
             prompt=(
                 "Dwa obiekty z tymi samymi wartościami pól nie są traktowane jako ten sam "
                 "element zbioru, choć wyglądają tak samo. Wyjaśnij, co decyduje o porównaniu w "
                 "tym języku, i jakie konsekwencje ma wybór jednej z dwóch konstrukcji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["tożsamośc", "tozsamosc", "referencj", "ten sam obiekt", "adres", "identyczn"],
                 ["equals", "hashcode", "równoś", "rownos", "skrót", "skrot", "wartości pol", "wartosci pol"],
                 ["dziedzicz", "otwart", "finaln", "nie można dziedzicz", "nie mozna dziedzicz", "open"],
                 ["kopiowan", "copy", "niemutowaln", "val", "destrukturyzacj", "rozłączn", "rozlaczn"],
             ]),
             solution=(
                 "Równość ma dwa poziomy: TOŻSAMOŚĆ (ten sam obiekt w pamięci, operator "
                 "porównania referencji) i równość WARTOŚCI. Zwykła klasa korzysta z "
                 "tożsamości, więc dwa obiekty o tych samych POLACH nie są równe. Konstrukcja "
                 "typu danych generuje EQUALS i HASHCODE z pól zadeklarowanych w głównym "
                 "konstruktorze — dlatego działa porównywanie i klucze w zbiorach. "
                 "Konsekwencje: typ danych jest domyślnie FINALNY (nie da się dziedziczyć), "
                 "dostaje KOPIOWANIE z podmianą pól i DESTRUKTURYZACJĘ; pola spoza głównego "
                 "konstruktora NIE wchodzą do równości ani do skrótu — to najczęstsze źródło "
                 "błędu. Do kluczy w kolekcjach używać niezmiennych pól w konstruktorze."
             ),
             expect="Tożsamość vs równość wartości; typ danych generuje equals/hashCode, jest finalny i kopiowalny."),

        Task(key="kt-v-korutyna-blokuje", domain="kotlin", difficulty=4,
             title="Kotlin: współprogram wstrzymuje cały wątek",
             prompt=(
                 "Po dodaniu oczekiwania wewnątrz lekkiego zadania asynchronicznego ekran "
                 "przestał reagować, choć całość miała być lekka. Wyjaśnij, gdzie leży błąd, i "
                 "jak odróżnić oddanie sterowania od zajęcia zasobu na czas oczekiwania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wstrzym", "zawiesz", "suspend", "nie blokuje", "oddaje wątek", "odda wątek"],
                 ["sen", "sleep", "blokuj", "zajmuje wątek", "czeka wątek", "zatrzymuje wątek"],
                 ["dyspozytor", "dispatcher", "pula", "wątk", "watek", "io", "main"],
                 ["przełącz", "kontekst", "zawoalowan", "bibliotek", "zewnętrzn", "zewnetrzn", "synchroniczn"],
             ]),
             solution=(
                 "WSTRZYMANIE oddaje WĄTEK dyspozytorowi, a BLOKOWANIE go zajmuje. Jeśli w "
                 "środku współprogramu użyto usypiania wątku albo synchronicznego wywołania "
                 "blokującego (z biblioteki bez wariantu zawieszalnego), wątek z PULI zostaje "
                 "zatrzymany i nie obsłuży innych współprogramów — przy dyspozytorze głównym "
                 "zamarza interfejs. Poprawnie: używać funkcji ZAWIASZALNYCH (odpowiedniki "
                 "opóźnienia), a pracę blokującą jawnie przenieść na dyspozytor przeznaczony do "
                 "wejścia–wyjścia (IO) albo na osobną pulę. Diagnostyka: ślad stosu pokazuje "
                 "wątek czekający w funkcji synchronicznej. Uwaga: przełączanie kontekstu też "
                 "kosztuje, więc nie wszystko ma być zawieszalne — chodzi o to, by blokowania "
                 "nie było na wątku, który musi być responsywny."
             ),
             expect="Wstrzymanie oddaje wątek, sleep/synchroniczne blokuje; dyspozytor IO i funkcje zawieszalne."),

        Task(key="kt-v-przeciążenie-funkcji", domain="kotlin", difficulty=4,
             title="Kotlin: wywołanie trafia w nieoczekiwaną wersję funkcji",
             prompt=(
                 "Masz dwie wersje funkcji przyjmującej różne typy, a wywołanie z wartością "
                 "liczbową trafia w wersję, której się nie spodziewano. Wyjaśnij regułę wyboru "
                 "i jak pisać kod odporny na takie niespodzianki."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["przeciążen", "przeciazen", "overload", "sygnatur", "liczba parametr"],
                 ["statyczn", "kompilacj", "typ zadeklarowan", "typ zmiennej", "nie wartość", "nie wartosc"],
                 ["najbardziej szczegółow", "najbardziej szczegolow", "najlepiej dopasowan", "bliższ", "blizs", "dokładniejsz", "dokladniejsz"],
                 ["jawn", "rzutowan", "nazwa parametru", "konwersj", "unikaj przeciążeń", "unikaj przeciazen", "jedna funkcj"],
             ]),
             solution=(
                 "Wybór przeciążenia jest STATYCZNY: decyduje TYP ZADEKLAROWANY zmiennej w "
                 "chwili KOMPILACJI, nie rzeczywista wartość. Gdy pasuje kilka wersji, "
                 "kompilator bierze NAJLEPIEJ DOPASOWANĄ (najbardziej szczegółową), a przy "
                 "typach liczbowych dochodzi jeszcze konwersja — i wynik bywa zaskakujący. "
                 "Dlatego kod odporny: używać JAWNYCH RZUTOWAŃ albo argumentów NAZWANYCH, "
                 "unikać przeciążeń różniących się tylko typem liczbowym, a zamiast tego "
                 "stosować JEDNĄ funkcję z parametrem albo typami domenowymi. Uwaga: przy "
                 "wywołaniu przez referencję do funkcji o typie ogólnym wybór też jest "
                 "statyczny, więc „sprytne” uogólnienie potrafi wybrać niewłaściwą gałąź."
             ),
             expect="Wybór statyczny po zadeklarowanym typie; najbardziej szczegółowa wersja. Jawne rzutowania, jedna funkcja."),

        # ══════════════════════════════════════════════════════════════ KOTLIN U ══
        Task(key="kt-u-anulowanie-pracy", domain="kotlin", difficulty=5,
             title="Kotlin: anulowane zadanie dalej pracuje i pisze do bazy",
             prompt=(
                 "Zadanie anulowane przez użytkownika nie kończy się: dalej wysyła żądania i "
                 "zapisuje dane. Opisz, jak działa anulowanie w tym modelu współbieżności i jak "
                 "zaprojektować pracę, która naprawdę się zatrzymuje."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["współprac", "wspolprac", "kooperacyjn", "punkt kontroln", "sprawdza", "sprawdzenie", "flaga"],
                 ["zawieszaln", "suspend", "wstrzym", "cancel", "anulow"],
                 ["wychwy", "przechwyc", "catch", "połknięt", "polkniet", "nie rzucaj ponownie", "wyjątek"],
                 ["blokuj", "synchroniczn", "nie da się przerwać", "nie da sie przerwac", "przerwanie", "transakcj"],
                 ["sprząt", "sprzat", "finally", "zwolnij", "zasob", "zasob", "zamknij", "posprzątaj", "posprzataj"],
             ]),
             solution=(
                 "Anulowanie jest WSPÓŁPRACUJĄCE (kooperacyjne): ustawia stan, ale kod musi "
                 "SAM sprawdzić anulowanie. Sprawdzają je funkcje ZAWIASZALNE w punktach "
                 "wstrzymania, więc pętla obliczeniowa bez wstrzymań NIE ZAUWAŻY anulowania — "
                 "trzeba w niej jawnie sprawdzać stan (punkt KONTROLNY). Drugi problem: praca "
                 "BLOKUJĄCA (synchroniczne operacje wejścia–wyjścia, długie wywołanie "
                 "biblioteki) też nie da się przerwać, bo nie ma punktu wstrzymania. Trzeci, "
                 "najgorszy: WYCHWYCENIE wyjątku anulowania i POŁKNIĘCIE go — wtedy zadanie "
                 "uważa, że wszystko w porządku, i leci dalej. Zasady: nie łapać wyjątku "
                 "anulowania (albo rzucić ponownie po SPRZĄTANIU), sprzątać w bloku "
                 "wykonywanym zawsze (finally/odpowiednik), a zapisy robić idempotentnie, żeby "
                 "przerwanie w połowie nie zostawiło niespójności."
             ),
             expect="Anulowanie kooperacyjne, punkty kontrolne w pętli, nie połykać wyjątku, sprzątanie w finally."),

        Task(key="kt-u-mnozenie-przeciazen-wydajnosci", domain="kotlin", difficulty=5,
             title="Kotlin: lambda w pętli tworzy milion obiektów",
             prompt=(
                 "Po zamianie pętli na łańcuch operacji na kolekcji profil pokazuje masę "
                 "alokacji i spadek wydajności na gorącej ścieżce. Opisz, skąd biorą się te "
                 "obiekty, i jak pisać kod równie czytelny, ale bez narzutu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["obiekt", "alokacj", "instancj", "opakowan", "pochodn", "klasa anonimow"],
                 ["inline", "wstawien", "wstawian", "bez alokacji", "unikaj lambd", "wbudowan"],
                 ["sekwencj", "sequence", "leniw", "laz", "strumien", "potok"],
                 ["pudełk", "pudelk", "boxing", "typ prosty", "prymityw", "opakowanie liczb"],
             ]),
             solution=(
                 "Każda LAMBDA przekazana do funkcji wyższego rzędu jest zwykle OBIEKTEM "
                 "(klasą anonimową albo uchwytem), więc łańcuch operacji tworzy ich wiele na "
                 "jedno przejście — stąd masa ALOKACJI i praca odśmiecacza. Środki: (1) "
                 "funkcje przetwarzające kolekcje są oznaczane jako WSTAWIANE (inline), co "
                 "usuwa obiekt lambdy — dlatego łańcuch na kolekcji jest tańszy niż na "
                 "strumieniu obiektowym; (2) tam, gdzie potrzebna LENIWOŚĆ, użyć SEKWENCJI, "
                 "która nie tworzy kolekcji pośrednich, ale ma własny narzut — mierzyć; (3) "
                 "przy liczbach uważać na OPAKOWANIE (pudełkowanie) typów prostych i używać "
                 "wariantów wyspecjalizowanych lub tablic; (4) na najgorętszej ścieżce po "
                 "prostu napisać pętlę, jeśli pomiar pokaże, że warto."
             ),
             expect="Lambdy to obiekty; inline usuwa alokację, sekwencje dają leniwość, unikać boxingu."),

        Task(key="kt-u-singleton-stan-globalny", domain="kotlin", difficulty=5,
             title="Kotlin: obiekt globalny miesza dane między testami i wątkami",
             prompt=(
                 "Aplikacja ma jeden globalny obiekt trzymający konfigurację i kolejkę zadań. "
                 "Testy przechodzą pojedynczo, a w zestawie zawodzą; w produkcji dane migoczą. "
                 "Opisz problem i strategię zastąpienia tego wzorca."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["stan globaln", "globaln", "współdzielon", "wspoldzielon", "jedna instancja", "wspólny obiekt"],
                 ["test", "kolejnoś", "kolejnosc", "zależnoś", "zaleznos", "przeciek", "wyciek", "izolacj"],
                 ["wstrzykiwan", "iniekcj", "wstrzyknięc", "wstrzykniec", "zależnośc", "zaleznosc", "konstruktor", "parametr"],
                 ["wyścig", "wyscig", "wątk", "watek", "synchroniczn", "blokad", "atomow", "thread safe"],
                 ["cykl", "zakres", "zasięg", "zasieg", "na żądanie", "na zadanie", "kontekst"],
             ]),
             solution=(
                 "Globalny obiekt to STAN WSPÓŁDZIELONY: żyje przez cały czas procesu i jest "
                 "widoczny dla wszystkich. Konsekwencje: (1) TESTY przeciekają między sobą — "
                 "kolejność uruchamiania zmienia wynik, bo jeden test zostawia dane dla "
                 "następnego; (2) w WĄTKACH dochodzi WYŚCIG na polach, więc dane MIGOCZĄ bez "
                 "synchronizacji; (3) nie da się podmienić implementacji na czas testu. "
                 "Strategia: WSTRZYKIWANIE zależności przez KONSTRUKTOR/PARAMETR, a cykl życia "
                 "obiektu dopasowany do ZAKRESU (na żądanie, na sesję, na aplikację) — wtedy "
                 "izolacja jest naturalna. Tam, gdzie globalny dostęp jest wygodny, stosować "
                 "odczyt niezmiennej konfiguracji (bez mutacji) i zostawić jeden punkt "
                 "inicjalizacji; stan mutowalny przenieść do obiektu o krótkim cyklu życia. "
                 "Jeśli współdzielenie jest konieczne — pola ATOMOWE albo BLOKADA, ale to "
                 "lekarstwo, nie projekt."
             ),
             expect="Stan globalny przecieka między testami i daje wyścigi; wstrzykiwanie zależności i cykl życia."),

        Task(key="kt-u-przeplyw-reaktywny", domain="kotlin", difficulty=5,
             title="Kotlin: strumień danych wysyła wartości po zamknięciu ekranu",
             prompt=(
                 "Ekran subskrybuje strumień danych i po jego zamknięciu dalej dostaje "
                 "wartości; w skrajnym przypadku proces trzyma zamknięty ekran w pamięci. "
                 "Opisz model cyklu życia strumienia i zasady bezpiecznego zbierania."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zakres", "zasięg", "zasieg", "scope", "cykl życia", "cykl zycia", "anulowan"],
                 ["zbieranie", "collect", "subskrypcj", "obserwator", "nasłuchiwacz", "nasluchiwacz"],
                 ["pamięc", "pamiec", "wyciek", "trzyma referencj", "trzyma ekran", "przeciek"],
                 ["gorąc", "gorac", "hot", "zimn", "cold", "wielu odbiorc", "jednego odbiorc", "współdzielon"],
                 ["konfiguracj", "zmian", "odtworzen", "reaktywacj", "restart", "wznów", "wznow"],
             ]),
             solution=(
                 "Strumień ma cykl życia niezależny od ekranu, więc zbieranie musi być przywiązane "
                 "do ZAKRESU o właściwym CYKLU ŻYCIA (zakres widoku) i ANULOWANE przy jego "
                 "zamknięciu — inaczej SUBSKRYPCJA żyje dalej, dostarcza wartości do martwego "
                 "ekranu i TRZYMA jego referencję (WYCIEK). Drugie rozróżnienie: strumień ZIMNY "
                 "startuje od nowa dla każdego odbiorcy, a GORĄCY jest WSPÓŁDZIELONY i ma stan "
                 "niezależny od subskrybentów — przy gorącym trzeba świadomie zdecydować, czy "
                 "wznawiać obserwację i od którego miejsca. Trzecia rzecz: KONFIGURACJA zmienia "
                 "się przy ODTWORZENIU ekranu; zbieranie musi być odporne na wielokrotne "
                 "uruchomienie w tym samym zakresie albo używać trybu, który przeżywa taką "
                 "zmianę. Praktyka: zbierać w jednym miejscu cyklu życia, nie w konstruktorze i "
                 "nie w metodzie wywoływanej wielokrotnie; stan UI trzymać poza strumieniem."
             ),
             expect="Zbieranie w zakresie cyklu życia i anulowanie przy zamknięciu; gorący vs zimny, odtwarzanie konfiguracji."),
    ]
    register(zadania)
