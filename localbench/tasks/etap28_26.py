"""Etap 28 — partia 10h: struktury_danych (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ══════════════════════════════════════════════════════ STRUKTURY H (edge) ══
        Task(key="ds-h-kopiec-indeksy", domain="struktury_danych", difficulty=3,
             tags=["edge", "statyczna"],
             title="Struktury: drzewo binarne w tablicy liczy złe dzieci",
             prompt=(
                 "Implementacja drzewa trzymanego w płaskiej tablicy działa poprawnie tylko dla "
                 "pierwszego elementu, a dla reszty wybiera złe potomstwo i gubi wartości przy "
                 "przesiewaniu. Wyjaśnij, gdzie powstaje błąd i jak zapisać regułę, żeby nie "
                 "wracał."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["indeks", "numeracj", "pozycj"],
                 ["jeden", "zero", "0", "1", "dwa"],
                 ["dziec", "potomstw", "synowie", "lewy", "prawy"],
                 ["rodzic", "ojciec", "gór", "gor", "wstecz"],
             ]),
             solution=(
                 "Błąd jest w samej NUMERACJI: reguła na INDEKSY dzieci zależy od tego, czy "
                 "korzeń ma numer 1 czy 0. Przy numeracji od JEDEN dzieci to 2i i 2i+1, a "
                 "RODZIC to i/2; przy numeracji od ZERA dzieci to 2i+1 i 2i+2, a RODZIC to "
                 "⌊(i-1)/2⌋, z pominięciem korzenia. Dla indeksu 0 wzory dzieci 2i,2i+1 dają 0,1, "
                 "a 2i+1,2i+2 dają 1,2: nie są równe. Pozorny sukces dla pierwszego "
                 "elementu wymaga diagnozy. Poprawka: wybrać jedną "
                 "konwencję, zapisać ją jako funkcje pomocnicze (lewy, prawy, rodzic) i używać "
                 "tylko ich — wtedy pomyłka nie rozprzestrzenia się po kodzie. Weryfikacja: "
                 "test na drzewie o kilku poziomach i sprawdzenie, że każdy element poza "
                 "korzeniem jest dzieckiem dokładnie jednego rodzica."
             ),
             expect="Mieszanie numeracji od 0 i od 1; dzieci 2i/2i+1 przy korzeniu 1, 2i+1/2i+2 przy 0; wybrać jedną i używać funkcji pomocniczych."),

        Task(key="ds-h-hash-przebudowa", domain="struktury_danych", difficulty=3,
             tags=["edge", "statyczna"],
             title="Struktury: tablica mieszająca gubi wpisy po zapełnieniu",
             prompt=(
                 "Wyszukiwanie działa, dopóki elementów jest mało; po pewnym czasie część z nich "
                 "przestaje być znajdowana, choć nigdy nie zostały usunięte. Wyjaśnij przyczynę i "
                 "podaj poprawkę."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["współczynnik", "wspolczynnik", "obciążen", "obciazen", "zapełnien", "zapelnien", "load"],
                 ["przebudow", "rehash", "powiększ", "powieksz", "rozmiar", "dwukrotn"],
                 ["pozycj", "indeks", "miejsc", "kubełk", "kubelk", "numer"],
                 ["klucz", "funkcj", "mieszaj", "wyliczan", "wyliczenie", "przelicz"],
             ]),
             solution=(
                 "Po przekroczeniu założonego WSPÓŁCZYNNIKA OBCIĄŻENIA (zapełnienia) kolizje "
                 "przestają być rzadkie i wyszukiwanie zaczyna trafiać w cudze miejsca. Jeśli "
                 "implementacja powiększa rozmiar, ale nie PRZELICZA od nowa pozycji każdego "
                 "klucza, wpisy zostają w starych POZYCJACH, a nowe trafiają według nowej reguły "
                 "— część KLUCZY jest wtedy nieosiągalna. Poprawka: przy PRZEBUDOWIE utworzyć "
                 "nową tablicę i wstawić do niej wszystkie elementy od zera, licząc dla każdego "
                 "pozycję według nowego ROZMIARU. Weryfikacja: test, który po wielokrotnym "
                 "dodaniu sprawdza, że każdy dodany element jest znajdowany, oraz porównanie "
                 "liczby elementów przed i po przebudowie."
             ),
             expect="Zmiana rozmiaru bez ponownego przeliczenia pozycji; przebudowa musi wstawić wszystkie elementy według nowego rozmiaru."),

        Task(key="ds-h-bst-degeneracja", domain="struktury_danych", difficulty=3,
             tags=["edge", "statyczna"],
             title="Struktury: drzewo wyszukiwania zwalnia po danych z licznika",
             prompt=(
                 "Na danych przypadkowych operacje są szybkie, a na numerach nadawanych po "
                 "kolei coraz wolniejsze — aż do poziomu ciągłego przeglądania. Wyjaśnij, "
                 "dlaczego struktura traci zalety przy takim porządku danych, i jak temu "
                 "zapobiec."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["niezrównoważon", "niezrownowazon", "zrównoważon", "zrownowazon", "balans", "wysokośc", "wysokosc", "głębokośc", "glebokosc"],
                 ["rosnąc", "rosnac", "uporządkowan", "posortowan", "kolejnośc", "kolejnosc", "z lewej"],
                 ["lista", "lista wiązan", "liniow", "łańcuch", "lancuch", "ogon", "przeglądan", "przegladan"],
                 ["rotacj", "wyważ", "wywaz", "samobalansuj", "losow", "przestaw", "kolejność wstawiania", "kolejnosc wstawiania"],
             ]),
             solution=(
                 "Drzewo wyszukiwania bez reguły BALANSU przy WSTAWIANIU danych już "
                 "UPORZĄDKOWANYCH (rosnących) tworzy NIEWYRÓWNOWAŻONą strukturę o WYSOKOŚCI "
                 "równej liczbie elementów — w praktyce LISTĘ (ŁAŃUCH) z dziećmi po jednej "
                 "stronie, więc koszt staje się LINIOWY. Dla danych losowych GŁĘBOKOŚĆ rośnie "
                 "logarytmicznie, stąd różnica. Zaradzić można przez ROTACJE i samobalansowanie "
                 "(drzewo AVL, czerwono-czarne), LOSOWANIE KOLEJNOŚCI WSTAWIANIA albo zamianę na "
                 "drzewo zbalansowane wbudowane w bibliotekę. Kopiec pomaga w dostępie do ekstremum, "
                 "ale zwykły kopiec nie zapewnia logarytmicznego wyszukiwania dowolnego klucza. "
                 "Praktyka: jeśli dane pochodzą z licznika identyfikatorów, uporządkowanie jest "
                 "regułą, nie wyjątkiem — struktura musi mieć WYWAŻANIE albo losową kolejność."
             ),
             expect="Uporządkowane wstawianie degeneruje drzewo do listy; rotacje/balansowanie albo losowa kolejność."),

        # ══════════════════════════════════════════════════════════════════════ STRUKTURY V ══
        Task(key="ds-v-amortyzowany-koszt", domain="struktury_danych", difficulty=4,
             tags=["statyczna"],
             title="Struktury: pojedyncze dodanie trwa długo, średnio jest szybko",
             prompt=(
                 "Dokładanie elementów na koniec raz trwa błyskawicznie, a raz wyraźnie dłużej — "
                 "coraz rzadziej, ale odczuwalnie. Wyjaśnij, jak liczyć koszt takiej operacji i "
                 "dlaczego uśrednienie jest tu uzasadnione."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["amortyzowan", "uśrednion", "usrednion", "średni koszt", "sredni koszt"],
                 ["podwojen", "dwukrotn", "zwielokrotn", "dwukrotnie", "rozmiar", "pojemnośc", "pojemnosc"],
                 ["przepisan", "kopiowan", "przeniesien", "przepisujemy", "kopiujemy"],
                 ["stał", "staly", "o(1)", "suma", "szereg", "ciąg geometryczn", "ciag geometryczn"],
             ]),
             solution=(
                 "Operacja ma koszt chwilowy duży (gdy trzeba PRZEPISAĆ wszystkie elementy do "
                 "nowego, większego obszaru) i mały (gdy jest miejsce). Przy strategii "
                 "PODWOJENIA pojemności przepisania zdarzają się coraz rzadziej: n dodawań to "
                 "przepisania o łącznym rozmiarze 1+2+4+…+n, czyli SZEREG GEOMETRYCZNY, którego "
                 "SUMA jest mniejsza od 2n. Dzieląc przez n otrzymujemy koszt AMORTYZOWANY, czyli "
                 "UŚREDNIONY na operację, STAŁY — dlatego uzasadnione jest mówienie o czasie "
                 "stałym. Warunek: zwielokrotnianie, a nie dodawanie stałej porcji (wtedy koszt "
                 "amortyzowany jest LINIOWY). Praktyka: planując pojemność, warto rezerwować z "
                 "góry, gdy znamy rozmiar; skoków nie da się uniknąć bez rezerwy."
             ),
             expect="Rzadkie przepisania o sumie geometrycznej; koszt amortyzowany stały przy podwajaniu, liniowy przy stałym kroku."),

        Task(key="ds-v-hash-atak-kolizjami", domain="struktury_danych", difficulty=4,
             tags=["statyczna"],
             title="Struktury: tablica mieszająca nagle zwalnia przy jednym żądaniu",
             prompt=(
                 "Serwer obsługuje ruch normalnie, ale po przyjęciu danych od jednego klienta "
                 "czas odpowiedzi rośnie skokowo, a procesor pracuje bez przerwy. Wyjaśnij "
                 "mechanizm i sposoby obrony."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kolizj", "kolizyj", "zderzen", "tej samej pozycj", "jedn pozycj", "jedną pozycj", "jedna pozycj"],
                 ["przewidywaln", "przewidyw", "odgadn", "dobran", "wiedząc", "wiedzac", "znając funkcj", "znajac funkcj"],
                 ["mieszaj", "funkcj", "hash", "ziarno", "sól", "sol", "losow"],
                 ["drzewo", "drzewa", "zrównoważon", "zrownowazon", "lista", "liniow"],
                 ["limit", "ogranicz", "rozmiar", "wejści", "wejsci", "walidacj", "guard"],
             ]),
             solution=(
                 "To atak KOLIZJAMI: jeśli funkcja MIESZAJĄCA jest PRZEWIDYWALNA, napastnik może "
                 "DOBRAĆ klucze tak, że wszystkie trafią do jednej POZYCJI. Wtedy wyszukiwanie "
                 "przestaje być stałe i staje się LINIOWE (przeglądanie LISTY), a koszt rośnie "
                 "kwadratowo przy wielu kluczach — procesor pracuje, choć ruch wygląda zwykle. "
                 "Obrona: LOSOWE ZIARNO/SÓL w funkcji (nie da się odgadnąć rozkładu), DRZEWO "
                 "zamiast listy w kubełku (koszt logarytmiczny przy kolizjach), OGRANICZENIE "
                 "ROZMIARU wejścia i liczby kluczy z jednego źródła, WALIDACJA i LIMIT na "
                 "poziomie API. Wniosek: bezpieczeństwo struktury zależy od jakości funkcji "
                 "mieszającej i od tego, czy napastnik może przewidzieć jej wynik."
             ),
             expect="Atak kolizjami przy przewidywalnej funkcji; losowe ziarno, drzewo w kubełku, limity wejścia."),

        Task(key="ds-v-drzewo-przedzialowe", domain="struktury_danych", difficulty=4,
             tags=["statyczna"],
             title="Struktury: suma zakresu liczona od nowa przy każdej zmianie",
             prompt=(
                 "Raport pokazuje zbiorcze wyniki za kolejne okresy; dane zmieniają się "
                 "często, a każde przeliczenie od nowa trwa dłużej niż wyświetlenie. Opisz, jak "
                 "zorganizować przechowywanie danych, żeby i zmiana, i odczyt były szybkie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["drzewo przedzialow", "drzewo segmentow", "drzewo fenwicka", "drzewo", "struktur"],
                 ["węzeł", "wezel", "liśc", "lisc", "korzen", "korzeń"],
                 ["sum", "agregacj", "przedzia", "zakres"],
                 ["aktualizacj", "zmian", "odśwież", "odswiez", "punktow", "logarytmiczn"],
             ]),
             solution=(
                 "Zamiast liczyć SUMĘ od nowa, trzyma się częściowe wyniki w DRZEWIE "
                 "PRZEDZIAŁOWYM (drzewo segmentów) albo w drzewie FENWICKA: każdy WĘZEŁ przechowuje "
                 "agregację swojego ZAKRESU, LIŚCIE pojedyncze wartości, a KORZEŃ całość. "
                 "AKTUALIZACJA punktu zmienia wartości tylko na ścieżce od liścia do korzenia, a "
                 "zapytanie o PRZEDZIAŁ składa wynik z kilku węzłów — jedno i drugie kosztuje "
                 "LOGARYTMICZNIE, zamiast liniowo. Alternatywy: sumy prefiksowe (szybki odczyt, "
                 "droga aktualizacja) przy danych rzadko zmienianych albo okresowe przeliczanie "
                 "wsadowe, gdy świeżość nie jest krytyczna. Wybór zależy od proporcji odczytów i "
                 "zmian, ale nigdy nie warto przeliczać całości przy każdym żądaniu."
             ),
             expect="Częściowe agregacje w drzewie przedziałowym/Fenwicka; aktualizacja i zapytanie logarytmiczne."),

        Task(key="ds-v-lokalnosc-pamieci", domain="struktury_danych", difficulty=4,
             tags=["statyczna"],
             title="Struktury: lista wskaźnikowa przegrywa z prostą tablicą",
             prompt=(
                 "Dwie implementacje robią to samo, a jedna jest kilka razy szybsza przy tych "
                 "samych operacjach i tym samym rozmiarze danych. Wyjaśnij, co decyduje o różnicy, "
                 "i kiedy wybór mniej oczywisty staje się lepszy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pamięc podręczn", "pamiec podreczn", "cache", "lokalnośc", "lokalnosc", "ciągłośc", "ciaglosc"],
                 ["tablic", "ciągł", "ciagl", "obok siebie", "zwart"],
                 ["wskaźnik", "wskaznik", "wskazują", "wskazuja", "skok", "rozproszon", "rozproszon"],
                 ["przejści", "przejsc", "iteracj", "sekwencyjn", "dodawan", "na koniec", "wstawian", "usuwanie"],
             ]),
             solution=(
                 "Różnicę robi PAMIĘĆ PODRĘCZNA: TABLICA trzyma elementy CIĄGŁE (obok siebie), "
                 "więc PRZEJŚCIE czyta je SEKWENCYJNIE i procesor wczytuje duże bloki z góry — "
                 "działa LOKALNOŚĆ. Lista WSKAŹNIKOWA rozrzuca elementy po stercie: każde "
                 "przejście to SKOK w nieznane miejsce i oczekiwanie na pamięć, co przy dużych "
                 "zbiorach dominuje nad czasem samego porównania. Wybór mniej oczywisty staje "
                 "się lepszy, gdy operacje to WSTAWIANIE i USUWANIE w środku albo na początku "
                 "oraz łączenie fragmentów — wtedy lista unika DODAWANIA na koniec i przenoszenia "
                 "całych bloków. Wniosek: asymptotyczne koszty bywają równe, a o wyniku decyduje "
                 "wzorzec dostępu do pamięci."
             ),
             expect="Lokalność pamięci podręcznej: ciągła tablica czytana sekwencyjnie; lista wygrywa przy wstawianiu w środku."),

        # ══════════════════════════════════════════════════════════════════════ STRUKTURY U ══
        Task(key="ds-u-ranking-na-zywo", domain="struktury_danych", difficulty=5,
             title="Struktury: ranking aktualizowany tysiące razy na sekundę",
             prompt=(
                 "System gier ma pokazywać sto najlepszych wyników; wyniki napływają nieustannie, "
                 "a tabela musi być zawsze aktualna i tania w utrzymaniu. Opisz dobór struktur i "
                 "ich współpracę."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["kopiec", "stog", "kolejk", "priorytet", "drzew", "uporządkowan", "uporzadkowan"],
                 ["mieszaj", "hash", "słownik", "slownik", "mapa"],
                 ["zbiór", "zbior", "limit", "tysiąc", "najlepsz", "prog"],
                 ["aktualizacj", "zmian", "wstaw", "logarytmicz", "koszt"],
                 ["spójn", "spojn", "stron", "bufor", "odczyt", "widok", "okresow"],
             ]),
             solution=(
                 "MAPA przechowuje aktualny wynik każdego gracza; użyj też uporządkowanej "
                 "strukturze, np. zrównoważonym DRZEWIE według pary (wynik, identyfikator); "
                 "ustal jednoznaczną kolejność remisów. Przy zmianie wyniku usuń stary klucz "
                 "z drzewa, wstaw nowy i zmień mapę jako jedną operację, np. pod blokadą "
                 "lub w pojedynczym wątku. Dotyczy to również zmniejszenia wyniku: struktura "
                 "wszystkich graczy pozwala wtedy znaleźć nową osobę na setnym miejscu. "
                 "Pierwsze 100 najlepszych pozycji można odczytać z drzewa albo publikować WIDOK atomowo "
                 "wraz z każdą zatwierdzoną zmianą, tak by odczyt nie widział starej wersji. "
                 "Okresowe odświeżanie bufora bez synchronizacji daje nieaktualny ranking; "
                 "jest dopuszczalne tylko po uzgodnieniu opóźnienia. Aktualizacja drzewa "
                 "kosztuje O(log n), odczyt setki jest ograniczony rozmiarem wyniku; wymaga "
                 "to pamięci dla wszystkich graczy i synchronizacji aktualizacji i odczytów."
             ),
             expect="Uporządkowana struktura wyników i mapa graczy, atomowa aktualizacja i publikacja dokładnego widoku; ewentualne opóźnienie wyłącznie za zgodą."),

        Task(key="ds-u-indeks-a-zapytania", domain="struktury_danych", difficulty=5,
             title="Struktury: indeks bazy nie pomaga przy jednym z zapytań",
             prompt=(
                 "Część zapytań przyspieszyła po dodaniu indeksu, a jedno zrobiło się nawet "
                 "wolniejsze. Opisz, jak rodzaj struktury indeksu współpracuje z typem warunku i "
                 "sortowania."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["drzewo b", "b-drzew", "b drzew", "zrównoważon", "zrownowazon", "b+"],
                 ["zakres", "przedzia", "większ", "wieksz", "mniejsz", "między", "miedzy", "sortowan"],
                 ["równośc", "rownosc", "równ", "rown", "punktow", "dokładn", "dokladn"],
                 ["kolejnośc", "kolejnosc", "kolumn", "złożon", "zlozon", "prefiks", "pierwsz"],
                 ["koszt", "zapis", "aktualizacj", "miejsca", "utrzyman", "nadmiar"],
             ]),
             solution=(
                 "Indeks to DRZEWO B (B-DRZEWO/B+), które trzyma klucze w porządku, więc obsługuje "
                 "warunki RÓWNOŚCI i ZAKRESU oraz dostarcza danych w KOLEJNOŚCI sortowania. "
                 "Struktura oparta na mieszaniu (hash) obsłuży tylko RÓWNOŚĆ — nie odpowie na "
                 "przedział i nie pomoże w sortowaniu. Dlatego zapytanie z warunkiem zakresowym "
                 "na kolumnie bez porządku (albo z indeksem mieszającym) nie korzysta z "
                 "przyspieszenia, a niekiedy jest wolniejsze, bo optymalizator wybiera gorszą "
                 "drogę. Drugi wymiar: indeks ZŁOŻONY jest zwykle najskuteczniejszy przy warunkach "
                 "na jego wiodących kolumnach, lecz brak warunku na pierwszej kolumnie nie "
                 "wyklucza użycia indeksu. Zależy to od silnika, wersji i planu; PostgreSQL 18 "
                 "może w odpowiednich przypadkach użyć skip scan. Cena: każdy "
                 "indeks zwiększa KOSZT ZAPISU i zużycie MIEJSCA, więc nadmiar indeksów spowalnia "
                 "aktualizacje — dobiera się je pod rzeczywiste wzorce zapytań, a nie „na wszelki "
                 "wypadek”."
             ),
             expect="Drzewo B dla równości i zakresu oraz kolejności; hash tylko równość; prefiks w indeksie złożonym; koszt zapisu."),

        Task(key="ds-u-persystencja-struktur", domain="struktury_danych", difficulty=5,
             title="Struktury: zapis stanu struktury i odtwarzanie po restarcie",
             prompt=(
                 "Aplikacja trzyma w pamięci dużą strukturę i musi ją odtworzyć po restarcie bez "
                 "długiego przestoju. Opisz, jak zapisywać i odtwarzać stan oraz na co uważać przy "
                 "zmianach formatu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["serializacj", "zapis", "format", "kodowan", "kodowanie"],
                 ["wersj", "numer", "zgodnośc", "zgodnosc", "migracj"],
                 ["migawk", "snapshot", "punkt", "okresow", "przyrost", "przyrostow", "delta"],
                 ["odtworzen", "odtworzy", "wczytan", "ładowan", "ladowan", "start"],
                 ["integralnośc", "integralnos", "suma kontroln", "sprawdzen", "weryfikacj"],
             ]),
             solution=(
                 "ZAPIS stanu: SERIALIZACJA do stabilnego FORMATU (binarnego lub tekstowego) z "
                 "numerem WERSJI na początku; przy dużych strukturach nie zapisuje się całości za "
                 "każdym razem, lecz MIGAWKĘ (SNAPSHOT) co jakiś czas plus PRZYROST/DELTĘ zmian "
                 "między nimi. ODTWORZENIE: wczytanie migawki i dogranie delty, z WERYFIKACJĄ "
                 "INTEGRALNOŚCI (SUMA KONTROLNA) po każdym etapie. ZMIANY FORMATU: nowe pola "
                 "tylko z wartością domyślną, MIGRACJA ze starej WERSJI przy wczytaniu, testy "
                 "zgodności na plikach z poprzednich wydań. Uwagi praktyczne: zapisywać do pliku "
                 "tymczasowego i podmieniać atomowo (żeby restart w trakcie nie zostawił "
                 "połowy), rozważyć zapis z okresowym wymuszaniem na nośnik oraz LIMIT czasu "
                 "STARTU — jeśli odtwarzanie trwa zbyt długo, migawki są za rzadkie."
             ),
             expect="Serializacja z wersją, migawka plus delta, weryfikacja sumy kontrolnej, migracje przy wczytaniu, zapis atomowy."),

        Task(key="ds-u-wspolbieznosc-struktur", domain="struktury_danych", difficulty=5,
             title="Struktury: struktura współdzielona przez wiele wątków",
             prompt=(
                 "Ta sama struktura jest używana przez wiele wątków i pojawiają się błędy widoczne "
                 "tylko pod obciążeniem: zgubione elementy i sporadyczne zawieszenia. Opisz "
                 "sposoby rozwiązania i ich koszt."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["blokad", "mutex", "semafor", "krytyczn"],
                 ["właściciel", "wlasciciel", "kolejk", "przekazywan", "komunikat", "niemutowaln", "kopiow", "atomow", "cas"],
                 ["koszt", "rywalizacj", "kontencj", "opóźnien", "opoznien", "pamięc", "pamiec", "wydajnośc", "wydajnosc"],
             ]),
             solution=(
                 "Zgubione elementy i zawieszenia to objawy wyścigu: dwie zmiany naraz albo "
                 "odczyt w trakcie przebudowy. Warianty: (1) BLOKADA (MUTEX/ZAMKNIĘCIE) — prosta, "
                 "ale WĄSKI odcinek krytyczny ogranicza WSPÓŁBIEŻNOŚĆ i przy dużym RYWALIZACJI "
                 "powoduje SPADEK WYDAJNOŚCI; (2) struktura NIEMUTOWALNA — każda zmiana tworzy "
                 "KOPIĘ z poprawką, czytelnicy widzą spójny obraz bez blokad (koszt pamięci i "
                 "kopiowania); (3) JEDEN WŁAŚCICIEL — zmiany idą KOLEJKĄ do wątku, który jako "
                 "POJEDYNCZY modyfikuje strukturę i PRZEKAZUJE wynik (prosto i bez wyścigów); (4) "
                 "operacje ATOMOWE (CAS na wskaźniku z WERSJONOWANIEM) — najszybsze w wybranych "
                 "przypadkach, najtrudniejsze w utrzymaniu. Reguła: najpierw zmierzyć, potem "
                 "wybierać; w większości aplikacji wystarczy blokada z krótkim odcinkiem albo "
                 "właściciel, a skomplikowane rozwiązania bez pomiaru przynoszą błędy, nie "
                 "przyspieszenie."
             ),
             expect="Blokada z wąskim odcinkiem, niemutowalne kopie, pojedynczy właściciel z kolejką, operacje atomowe; koszt rywalizacji."),

        Task(key="ds-u-wybor-struktury-do-zadania", domain="struktury_danych", difficulty=5,
             title="Struktury: dobór rozwiązań do trzech różnych potrzeb",
             prompt=(
                 "W jednym systemie trzeba szybko odpowiadać, czy element został już widziany, "
                 "obsługiwać kolejkę zadań według wagi zadania i utrzymywać listę ostatnio "
                 "otwieranych elementów. Opisz, jakie rozwiązania wybrać i czym się kierować przy "
                 "tak różnych potrzebach."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["mieszaj", "hash", "słownik", "slownik", "zbiór", "zbior", "bitset", "filt"],
                 ["kopiec", "priorytet", "stog"],
                 ["lista dwukierunkow", "dwukierunkow", "kolejnośc uzyc", "kolejność użycia", "ostatnio używ", "ostatnio uzyw", "lru"],
                 ["złożonośc", "zlozonosc", "koszt", "logarytmiczn", "stał", "staly", "szybkośc", "szybkosc"],
                 ["pamięc", "pamiec", "narzut", "prostot", "utrzyman", "kryteri"],
             ]),
             solution=(
                 "Trzy potrzeby, trzy rozwiązania: przynależność do zbioru — ZBIÓR oparty na "
                 "MIESZANIU (albo bitowy zbiór przy wąskim zakresie wartości, lub FILTR dla bardzo "
                 "dużych zbiorów z tolerancją fałszywych trafień), koszt STAŁY; kolejka według "
                 "priorytetu — KOPIEC z LOGARYTMICZNYM wstawianiem i zdejmowaniem szczytu; "
                 "ostatnio używane elementy — SŁOWNIK plus LISTA DWUKIERUNKOWA wiążąca elementy w "
                 "KOLEJNOŚĆ UŻYCIA, co daje stały koszt przeniesienia na początek. Kryteria "
                 "wyboru: ZŁOŻONOŚĆ operacji, które faktycznie dominują; NARZUT PAMIĘCI; "
                 "PROSTOTA i koszt UTRZYMANIA; zachowanie przy skrajnych rozmiarach. Warto też "
                 "pamiętać, że biblioteki standardowe mają te struktury gotowe — własna "
                 "implementacja ma sens tylko przy nietypowych wymaganiach (np. równoległość), a "
                 "KOSZT utrzymania własnego kodu zwykle przewyższa zysk."
             ),
             expect="Zbiór mieszający/bitset/filtr, kopiec prioritetów, słownik z listą dwukierunkową; kryteria: złożoność, pamięć, prostota."),
    ]
    register(zadania)
