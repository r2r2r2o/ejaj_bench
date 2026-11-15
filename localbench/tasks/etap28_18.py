"""Etap 28 — partia 10c/2: javascript (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════= JAVASCRIPT H ══
        Task(key="js-h-petla-zamkniecie", domain="javascript", difficulty=3,
             tags=["edge", "statyczna"],
             title="JavaScript: wszystkie funkcje z pętli widzą tę samą liczbę",
             prompt=(
                 "Pętla tworzy kilka funkcji, które mają wypisać kolejny numer; po wywołaniu "
                 "wszystkie wypisują tę samą, ostatnią wartość. Wyjaśnij, dlaczego tak się "
                 "dzieje, i podaj dwa różne sposoby uzyskania oczekiwanego wyniku."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zakres", "zasięg", "zasieg", "scope", "domknięc", "domkniec", "closure"],
                 ["wspóln", "wspoln", "jedna zmienn", "ta sama zmienna", "jedno wiązanie", "jedno wiazanie"],
                 ["let", "blokow", "osobne wiązanie", "osobne wiazanie", "każda iteracja", "kazda iteracja"],
                 ["kopi", "argument", "fabryk", "funkcja tworz", "opakow", "iife", "natychmiast"],
             ]),
             solution=(
                 "Funkcje ZAMYKAJĄ ZAKRES, w którym powstały, a nie wartości w chwili tworzenia. "
                 "Przy deklaracji var w pętli istnieje JEDNO WIĄZANIE zmiennej dla całej pętli, "
                 "więc wszystkie domknięcia wskazują ten sam wspólny licznik, a po zakończeniu "
                 "pętli ma on wartość ostatnią. Rozwiązania: (1) użyć LET, który tworzy OSOBNE "
                 "WIĄZANIE w KAŻDEJ iteracji; (2) przechwycić wartość przez KOPIĘ — przekazać "
                 "numer jako ARGUMENT funkcji FABRYKUJĄCEJ (albo wywołać natychmiast funkcję "
                 "anonimową). Oba sposoby dają każdemu domknięciu własną wartość."
             ),
             expect="Jedno wiązanie var dla całej pętli; let daje osobne wiązanie albo kopia przez argument."),

        Task(key="js-h-operator-plus", domain="javascript", difficulty=3,
             tags=["edge", "statyczna"],
             title="JavaScript: suma liczb wyszła jako tekst",
             prompt=(
                 "Funkcja ma dodać dwie liczby z pól formularza, a zamiast sumy zwraca ich "
                 "sklejenie. Wyjaśnij, skąd bierze się taki wynik, i jak doprowadzić do "
                 "dodawania liczbowego, nie psując obsługi wartości pustej."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["konwersj", "konwersja", "rzutowan", "koercj", "przekształc", "przeksztalc"],
                 ["tekst", "napis", "string", "łańcuch", "lancuch", "znak"],
                 ["pierwszeństw", "pierwszenstw", "kolejnoś", "kolejnos", "łączen", "laczen", "konkatenacj"],
                 ["number", "parseint", "parsefloat", "wartość liczbow", "wartosc liczbow", "rzutuj"],
             ]),
             solution=(
                 "Operator dodawania ma DWA znaczenia: liczbowe i SKLEJANIE, a rozstrzyga o "
                 "nim KOERCJA typów — jeśli którykolwiek operand jest TEKSTEM, wynik jest "
                 "tekstem. Wartość z pola formularza zawsze przychodzi jako TEKST, więc "
                 "operator łączy NAPISY zamiast dodawać (i ma PIERWSZEŃSTWO łączenia przy "
                 "łańcuchu). Poprawnie: jawnie konwertować przez NUMBER (albo PARSEINT/ "
                 "PARSEFLOAT z podstawą) i osobno obsłużyć wartość pustą oraz niepoprawną — "
                 "inaczej z pustego pola powstaje zero albo nie-liczba, która zatruwa dalsze "
                 "obliczenia. Uwaga na operator dodawania z pustym tekstem: daje sklejenie, nie "
                 "zero."
             ),
             expect="Koercja: tekst wygrywa i daje konkatenację; jawna konwersja z obsługą pustej wartości."),

        Task(key="js-h-klucze-obiektu", domain="javascript", difficulty=3,
             tags=["edge", "statyczna"],
             title="JavaScript: kolejność kluczy w obiekcie nie jest taka, jak zapisano",
             prompt=(
                 "Zbudowałeś obiekt, wpisując identyfikatory po kolei, a przy odczycie dostałeś "
                 "je w innym porządku — nazwy pól zachowują się inaczej. Wyjaśnij regułę "
                 "porządkowania i wskaż strukturę, która dla każdego wpisu zachowa kolejność "
                 "dodawania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["indeks", "całkowit", "calkowit", "numeryczn", "liczb", "rosnąc", "rosnac"],
                 ["wstawien", "wstawiania", "kolejność dodania", "kolejnosc dodania", "wpisania"],
                 ["map", "mapa", "kolekcj", "struktur", "tablic"],
                 ["tekst", "napis", "string", "symbol", "nieindeks", "nie-indeks"],
             ]),
             solution=(
                 "W zwykłym obiekcie klucze będące CAŁKOWITYMI INDEKSAMI są zawsze zwracane w "
                 "kolejności ROSNĄCEJ numerycznie, niezależnie od kolejności WPISANIA. Dopiero "
                 "pozostałe klucze TEKSTOWE (i symbole) idą w kolejności WSTAWIENIA. Dlatego "
                 "obiekt nie nadaje się na uporządkowaną kolekcję liczbowych identyfikatorów. "
                 "Struktura, która zachowuje kolejność wstawiania dla wszystkich kluczy, to "
                 "MAPA (albo tablica par, jeśli klucze się powtarzają) — obiekt traktujemy jako "
                 "zbiór nazwanych pól, nie jako kolekcję."
             ),
             expect="Klucze-indeksy rosnąco, tekstowe w kolejności wstawienia; Map zachowuje kolejność."),

        # ═════════════════════════════════════════════════════════= JAVASCRIPT V ══
        Task(key="js-v-blad-w-obietnicy", domain="javascript", difficulty=4,
             tags=["statyczna"],
             title="JavaScript: błąd w łańcuchu obietnic ginie bez śladu",
             prompt=(
                 "Fragment zgłasza wyjątek, ale nic nie trafia do konsoli ani do logów; inne "
                 "błędy widać normalnie. Wyjaśnij, gdzie ten wyjątek się zatrzymuje, i jak "
                 "zbudować obsługę, która nie gubi żadnego przypadku."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["obietnic", "promise", "łańcuch", "lancuch", "then", "await"],
                 ["odrzucen", "odrzucon", "reject", "nieobsłużon", "nieobsluzon", "unhandled"],
                 ["catch", "przechwyc", "przechwycen", "dopisz obsług", "dopisz obslug", "try"],
                 ["synchroniczn", "asynchroniczn", "poza łańcuchem", "poza lancuchem", "połknięty", "polkniety", "przepada"],
             ]),
             solution=(
                 "Odrzucenie OBietnicy, którego nikt nie obsłużył, nie jest zwykłym wyjątkiem — "
                 "zostaje zapisane na obiekcie i zgłoszone dopiero jako NIEobsłużone "
                 "odrzucenie, często poza stosem, czasem bez logu. Drugi przypadek: wyjątek "
                 "SYNCHRONICZNY rzucony w funkcji przekazanej do then trafia do ODRZUCENIA "
                 "łańcucha, więc bez CATCH znika. Trzeci: funkcja asynchroniczna bez await "
                 "tworzy ODRZUCENIE, którego nikt nie podpiął. Praktyka: zawsze kończyć łańcuch "
                 "obsługą, w kodzie asynchronicznym używać TRY z await, a na poziomie procesu "
                 "podpiąć globalny handler nieobsłużonych odrzuceń, żeby awaria była widoczna. "
                 "Zwracać uwagę, żeby w CATCH nie rzucać ponownie bez logowania."
             ),
             expect="Nieobsłużone odrzucenie poza łańcuchem; zamykać łańcuch catch, try z await, handler globalny."),

        Task(key="js-v-rownolegle-limity", domain="javascript", difficulty=4,
             tags=["statyczna"],
             title="JavaScript: sto równoległych żądań przewraca usługę",
             prompt=(
                 "Kod wystrzeliwuje sto zapytań w tej samej chwili i dostaje masę odpowiedzi o "
                 "przekroczeniu dopuszczalnego tempa. Wyjaśnij, dlaczego zbieranie wyników w "
                 "tablicę tego nie naprawia, i jak zbudować przetwarzanie o stałej liczbie "
                 "równoczesnych zadań."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wszystkie naraz", "równolegle", "rownolegle", "nie czeka", "startuje jednocześnie", "startuje jednoczesnie"],
                 ["limit", "współbieżn", "wspolbiezn", "pula", "pool", "okno", "jednocześn"],
                 ["kolejk", "queue", "zadań oczekuj", "zadan oczekuj", "scheduler", "kontroler"],
                 ["wsadow", "porcj", "batch", "chunk", "partiami", "dawk"],
             ]),
             solution=(
                 "Zbieranie obietnic w tablicę i oczekiwanie na WSZYSTKIE NARAZ nie ogranicza "
                 "równoległości — wszystkie startują natychmiast, a oczekiwanie jest tylko na "
                 "wynik, nie na rozpoczęcie. Potrzebny jest LIMIT WSPÓŁBIEŻNOŚCI: pula "
                 "pracowników albo SCHEDULER z KOLEJKĄ zadań oczekujących, który trzyma w locie "
                 "co najwyżej N zadań i po zakończeniu każdego dobiera następne. Warianty: "
                 "przetwarzanie PARTIAMI (chunk/batch) z przerwą między nimi, limit na poziomie "
                 "klienta HTTP oraz obsługa błędu limitu przez ponowienie z backoffem i "
                 "respektowanie nagłówka z czasem oczekiwania. Ważne, by limit dotyczył "
                 "rzeczywistej pracy, a nie tylko liczby wywołań w jednej pętli."
             ),
             expect="Wszystkie startują od razu; potrzebna pula z kolejką albo partie, plus backoff na limit."),

        Task(key="js-v-pamiec-timery", domain="javascript", difficulty=4,
             tags=["statyczna"],
             title="JavaScript: proces rośnie w pamięci po każdym żądaniu",
             prompt=(
                 "Serwer po kilkuset żądaniach zużywa coraz więcej pamięci. Wyjaśnij, jaki "
                 "mechanizm utrzymuje obiekty przy życiu w tym środowisku, i wskaż typowe "
                 "miejsce wycieku."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["osiągaln", "osiagaln", "referencj", "odwołan", "odwolan", "korzen", "root"],
                 ["timer", "interwał", "interwal", "settimeout", "setinterval", "cykliczn"],
                 ["nasłuchiwacz", "nasluchiwacz", "listener", "event", "zdarzen", "subskrypcj"],
                 ["zdejmij", "usuń", "usun", "clearinterval", "off", "wyrejestruj", "odepnij"],
                 ["domknięc", "domkniec", "closure", "zakres", "zasięg", "zasieg"],
             ]),
             solution=(
                 "Zbieracz zwalnia to, co jest NIEOSIĄGALNE — więc obiekt ginie tylko wtedy, "
                 "gdy zniknie ostatnie ODNIESIENIE do niego. Życie utrzymują: TIMER, który nie "
                 "został zatrzymany (clearInterval), NASŁUCHIWACZ zdarzeń nie zdjęty po "
                 "zakończeniu obsługi, oraz DOMKNIĘCIE trzymające cały ZAKRES z dużymi danymi. "
                 "Dlatego typowy wyciek to cykliczny INTERWAŁ na żądanie albo subskrypcja bez "
                 "wyrejestrowania — proces, który żyje długo, gromadzi kolejne obiekty. "
                 "Rozwiązanie: każdą rejestrację łączyć z czyszczeniem w miejscu zakończenia "
                 "pracy, trzymać referencje do timerów i zdejmować je jawnie, a w cyklicznych "
                 "zadaniach używać słabych struktur tam, gdzie to wspierane."
             ),
             expect="Osiągalność przez referencje; niezdejmowane timery i nasłuchiwacze trzymają domknięcia."),

        Task(key="js-v-wspoldzielony-stan-serwera", domain="javascript", difficulty=4,
             tags=["statyczna"],
             title="JavaScript: dane użytkownika wyciekają między żądaniami",
             prompt=(
                 "Po uruchomieniu drugiego procesu użytkownicy zaczęli widzieć cudze dane, a "
                 "przy pojedynczym procesie problem nie występował. Wyjaśnij dwie różne "
                 "przyczyny i jak je usunąć."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["stan", "zmienn", "globaln", "moduł", "modul", "współdzielon", "wspoldzielon"],
                 ["współbieżn", "wspolbiezn", "równoległ", "rownolegl", "przeplot", "asynchroniczn", "await"],
                 ["instancj", "proces", "klast", "wiele maszyn", "kilka serwerów", "kilka serwerow"],
                 ["sesj", "pamięc", "pamiec", "magazyn", "zewnętrzn", "zewnetrzn", "klucz"],
             ]),
             solution=(
                 "Dwie przyczyny, obie o WSPÓŁDZIELONYM STANIE. (1) Na jednej instancji problem "
                 "ukryty: moduł trzyma stan w zmiennej na poziomie modułu i między "
                 "PRZEPLOTAMI asynchronicznych operacji ten sam obiekt obsługuje inne żądanie — "
                 "stan użytkownika A trafia do odpowiedzi dla B. Rozwiązanie: stan żądania "
                 "przekazywać jawnie parametrami, a nie przez zmienną modułu. (2) Po dodaniu "
                 "INSTANCJI dochodzi drugi objaw: stan w pamięci jednego procesu nie jest "
                 "widoczny w drugim, a równoważenie ruchu sprawia, że żądanie trafia to tu, to "
                 "tam. Sesję i stan współdzielony trzeba przenieść do ZEWNĘTRZNEGO magazynu "
                 "(baza, magazyn klucz-wartość) albo zapewnić przyklejanie do instancji, jeśli "
                 "jest akceptowalne. Brak tego drugiego to klasyczny błąd skalowania w górę."
             ),
             expect="Stan w module i przeploty async oraz stan w pamięci procesu przy wielu instancjach; magazyn zewnętrzny."),

        # ═════════════════════════════════════════════════════════= JAVASCRIPT U ══
        Task(key="js-u-petla-zdarzen", domain="javascript", difficulty=5,
             title="JavaScript: operacja dławi aplikację mimo asynchroniczności",
             prompt=(
                 "Aplikacja przeglądarkowa zacina się na kilka sekund przy dużej operacji, "
                 "choć cała komunikacja jest asynchroniczna. Opisz, jak działa kolejka i jak "
                 "podzielić pracę, aby zachować płynność."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["pętla zdarzen", "petla zdarzen", "event loop", "kolejk", "zadan", "mikrozadan", "mikrozadania"],
                 ["jeden wątek", "jednowątkow", "jednowatkow", "main thread", "wątek główn", "watek glown"],
                 ["renderowan", "klatk", "odświeżan", "odswiezan", "przerysowan", "rame"],
                 ["podziel", "porcj", "chunk", "kawałk", "kawalk", "oddech", "wolna chwila", "yield"],
                 ["pracownik", "worker", "wątek robocz", "watek robocz", "osobny kontekst", "przenieś poza"],
             ]),
             solution=(
                 "Asynchroniczność nie znaczy WSPÓŁBIEŻNOŚĆ: jest JEDEN WĄTEK, a PĘTLA ZDARZEŃ "
                 "wykonuje zadania po kolei. Długa operacja SYNCHRONICZNA zajmuje wątek GŁÓWNY, "
                 "więc RENDEROWANIE KLATEK czeka, a po niej jeszcze wykonują się MIKROZADANIA z "
                 "kolejki, które potrafią odwlec powrót sterowania. Rozwiązania: (1) PODZIELIĆ "
                 "pracę na PORCJE i oddawać sterowanie między nimi (yield, setTimeout 0, "
                 "scheduler), żeby między porcjami powstała klatka; (2) przenieść obliczenia do "
                 "PRACOWNIKA (worker) i odbierać wynik komunikatem — wtedy wątek główny tylko "
                 "rysuje; (3) przy dużych danych unikać kopiowania i serializacji, bo transfer "
                 "też kosztuje. Wniosek: asynchroniczność pomaga czekać na wejście–wyjście, ale "
                 "nie skraca obliczeń na wątku głównym."
             ),
             expect="Jeden wątek i pętla zdarzeń; dzielić na porcje z oddawaniem sterowania lub przenieść do workera."),

        Task(key="js-u-wersje-modulow", domain="javascript", difficulty=5,
             title="JavaScript: dwie wersje tej samej biblioteki w jednym pakiecie",
             prompt=(
                 "Po aktualizacji jednej zależności aplikacja działa, ale wielkość pakietu "
                 "rosła dwukrotnie, a porównanie instancji klasy z biblioteki zwraca fałsz. "
                 "Opisz mechanizm i strategię naprawy w projekcie z wieloma pakietami."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["duplikat", "dwie wersje", "dwie kopie", "zduplikowan", "wielokrotn", "kilka wersji"],
                 ["drzewo zależnoś", "drzewo zaleznos", "graf", "hoist", "podnoszen", "podnoszenie", "zagnieżdżon", "zagniezdzon"],
                 ["zakres", "semver", "zgodn", "kompatybiln", "wersj", "przedział", "przedzial"],
                 ["jeden egzemplarz", "jedna instancja", "dedup", "wymuś wersj", "wymus wersj", "rezolucj", "resolution"],
                 ["pakiet", "monorepo", "wspóln", "wspoln", "bibliotek", "zewnętrzn", "zewnetrzn", "peer"],
             ]),
             solution=(
                 "Menedżer pakietów buduje DRZEWO ZALEŻNOŚCI i może ZAGNIEŻDŻAĆ różne wersje "
                 "tego samego pakietu, jeśli PRZEDZIAŁY wersji się nie przecinają — powstaje "
                 "DUPLIKAT: dwa egzemplarze kodu, dwa razy większy PAKIET i dwie różne "
                 "TOŻSAMOŚCI klas, więc porównanie instancji i sprawdzanie typu zawodzą "
                 "(instanceof fałsz). Naprawa: (1) ujednolicić PRZEDZIAŁY wersji i wymusić JEDNĄ "
                 "wersję mechanizmem rezolucji/nadpisania w menedżerze; (2) w monorepo trzymać "
                 "WSPÓLNĄ bibliotekę w jednym miejscu i deklarować ją jako zależność "
                 "zewnętrzną (peer), żeby konsumenci nie wnosili własnych kopii; (3) sprawdzać w "
                 "CI rozmiar pakietu i listę duplikatów, bo problem lubi wracać przy każdej "
                 "aktualizacji. Uwaga: podnoszenie (hoisting) maskuje problem lokalnie i "
                 "ujawnia go dopiero po publikacji."
             ),
             expect="Zagnieżdżone duplikaty w drzewie; wymusić jedną wersję, wspólna biblioteka w monorepo, kontrola w CI."),

        Task(key="js-u-bezpieczenstwo-przegladarki", domain="javascript", difficulty=5,
             title="JavaScript: dane wprowadzone przez użytkownika wykonują się w przeglądarce",
             prompt=(
                 "Aplikacja wyświetla treści od użytkowników i potrafi wykonać wpisany kod. "
                 "Opisz warstwy obrony i wskaż miejsca, w których pozornie bezpieczne "
                 "rozwiązanie nadal przepuszcza wykonanie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["kodowan", "escapowan", "encj", "sanitiz", "oczyszczan", "oczyszczenie", "html"],
                 ["wstawian", "innerhtml", "wstrzykiwan", "wstrzyknien", "tekst", "textcontent", "treść"],
                 ["nagłów", "naglow", "polityk", "csp", "content security", "źródł", "zrodl", "nonce"],
                 ["ciasteczk", "cookie", "httponly", "flag", "sesj", "token"],
                 ["adres", "url", "przekierowan", "javascript:", "schemat", "walidacj"],
             ]),
             solution=(
                 "Obrona wielowarstwowa. (1) Kodowanie WYJŚCIA: dane użytkownika wstawiać jako "
                 "TEKST, nie jako HTML — element tekstowy zamiast wstawiania HTML; tam, gdzie "
                 "HTML jest konieczny, przechodzi przez SANITYZACJĘ z listą dozwolonych znaczników. "
                 "(2) Polityka bezpieczeństwa treści (CSP) w NAGŁÓWKACH: blokuje wykonywanie "
                 "kodu z nieznanych ŹRÓDEŁ i wstawionego inline, a NONCE pozwala na własne "
                 "skrypty. (3) Ciasteczka sesyjne z flagami HttpOnly (niedostępne dla skryptu), "
                 "Secure i ograniczeniem do ścieżki — inaczej kradzież sesji obchodzi całą "
                 "ochronę. (4) Walidacja ADRESÓW: schemat javascript: w linku albo w "
                 "PRZEKIEROWANIU wykonuje kod, więc dozwalać tylko znanych schematów i hostów. "
                 "Miejsca pozornie bezpieczne: sanityzacja liczona raz przy zapisie (a wyświetlana "
                 "wielokrotnie i w innym kontekście), szablony po stronie serwera, które "
                 "„escapują” tylko część znaków, oraz wstawianie do atrybutów, gdzie zwykłe "
                 "kodowanie tekstu nie wystarcza."
             ),
             expect="Kodowanie wyjścia i sanityzacja, CSP z nonce, HttpOnly, walidacja schematu URL; pułapki kontekstu."),

        Task(key="js-u-dziedziczenie-skryptu", domain="javascript", difficulty=5,
             title="JavaScript: skrypt ładowany z zewnątrz przejmuje stronę",
             prompt=(
                 "Strona ładuje skrypt analityczny z zewnętrznej domeny. Opisz, jak ograniczyć "
                 "szkodę, gdy dostawca zostanie przejęty, i gdzie rozwiązania pozornie "
                 "bezpieczne zawodzą."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["integralnoś", "integralnos", "hash", "skrot", "suma kontroln", "podpis", "sri"],
                 ["sandbox", "izolacj", "ramk", "iframe", "osobny kontekst", "worker"],
                 ["zakres", "uprawnie", "dostęp do danych", "dostep do danych", "ciasteczek", "cookie",
                 "do dom", "dom i ciastecz", "document object model"],
                 ["csp", "polityk", "nagłów", "naglow", "źródł", "zrodl", "allowlist", "lista dozwolon" ],
                 ["własn", "wlasn", "proxy", "serwer", "samodzieln", "zaufan", "dostawc"],
             ]),
             solution=(
                 "Skrypt z obcej domeny działa z pełnymi prawami strony, więc przejęcie dostawcy "
                 "to przejęcie aplikacji. Ograniczenia: (1) INTEGRALNOŚĆ — przypiąć skrót "
                 "(SRI) i wymagać PODPISU, ale to chroni tylko przed zmianą pliku, nie przed "
                 "złośliwą wersją od początku, więc trzeba też PRZEGLĄDAĆ wersje; (2) IZOLACJA — "
                 "uruchomić kod w SANDBOX (osobna ramka bez dostępu do DOM i ciasteczek, "
                 "komunikacja przez komunikaty) albo w WORKERZE; (3) ZASADA NAJMNIEJSZEGO "
                 "DOSTĘPU: nie dawać skryptowi ciasteczek sesyjnych (HttpOnly), nie "
                 "przekazywać danych wrażliwych; (4) CSP z LISTĄ DOZWOLONYCH ŹRÓDEŁ i NONCE "
                 "ogranicza, skąd wolno ładować kod; (5) najlepiej WŁASNE PROXY po stronie "
                 "serwera — przeglądarka gada z twoim serwerem, a nie z dostawcą. Zawodzą: "
                 "sprawdzanie domeny po nazwie (łatwa do podszycia przy błędzie walidacji), "
                 "SRI bez pilnowania aktualizacji (stara wersja z dziurą) oraz CSP w trybie "
                 "tylko raportującym."
             ),
             expect="SRI/podpis, sandbox lub worker, HttpOnly i najmniejszy dostęp, CSP, proxy po stronie serwera."),
    ]
    register(zadania)
