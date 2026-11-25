"""Etap 28 — partia 10f: nuget, orm, powerbi (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have, reject_specific_claim


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════════════════ NUGET H ══
        Task(key="nuget-h-pakiet-nie-widzi", domain="nuget", difficulty=3,
             tags=["edge", "statyczna"],
             title="NuGet: pakiet istnieje, a projekt go nie widzi",
             prompt=(
                 "Pakiet jest opublikowany i widoczny w przeglądarce, ale projekt nie potrafi go "
                 "pobrać — dostaje informację, że nie ma takiej wersji. Wyjaśnij możliwe "
                 "przyczyny i jak je rozdzielić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["źródł", "zrodl", "feed", "repozytori", "rejestr", "kanał", "kanal", "nuget.org"],
                 ["wersj", "przedpublikacj", "wstępn", "wstepn", "podglądow", "podgladow", "preview", "beta"],
                 ["bufor", "cache", "pamięc podręczn", "pamiec podreczn", "odśwież", "odswiez", "przywróc", "przywroc"],
                 ["uprawnie", "poświadczen", "poswiadczen", "klucz", "token", "prywatn"],
             ]),
             solution=(
                 "Najczęściej pakiet leży w innym ŹRÓDLE niż to skonfigurowane w projekcie "
                 "(prywatny kanał, inny rejestr) albo ma WERSJĘ wstępną, którą trzeba jawnie "
                 "dopuścić — narzędzia domyślnie pomijają wersje przedpublikacyjne. Trzecia "
                 "przyczyna to BUFOR: pobrane metadane trzymają się długo, więc nowo "
                 "opublikowana wersja „nie istnieje”, dopóki nie odświeży się pamięci podręcznej. "
                 "Czwarta: brak UPRAWNIEŃ do prywatnego kanału (wygasły TOKEN albo brak "
                 "POŚWIADCZEŃ). Rozdzielenie: sprawdzić listę skonfigurowanych źródeł, potem "
                 "wersję i flagę wersji wstępnej, na końcu wyczyścić bufor i przywrócić pakiety."
             ),
             expect="Złe źródło, wersja przedpublikacyjna, bufor metadanych, brak uprawnień do kanału."),

        Task(key="nuget-h-konflikt-wersji", domain="nuget", difficulty=3,
             tags=["edge", "statyczna"],
             title="NuGet: dwie biblioteki żądają niezgodnych wersji",
             prompt=(
                 "Po dodaniu pakietu przywracanie kończy się konfliktem wersji: dwie zależności "
                 "wymagają różnych, niezgodnych zakresów tej samej biblioteki. Wyjaśnij, jak "
                 "rozwiązywane są wersje, i jak rozwiązać konflikt."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["przedział", "przedzial", "minimum", "doln", "górn", "gorn", "wide", "widełk"],
                 ["najwyższ", "najwyzsz", "najbliższ", "najblizsz", "najniższ", "najnizsz", "wybór", "wybor"],
                 ["drzew", "graf", "pośredn", "posredn", "przechodn", "tranzytywn"],
                 ["podnieś", "podnies", "podniesien", "aktualizacj", "nadpisan", "wymuś", "wymus", "bezpośredn"],
             ]),
             solution=(
                 "Zależności deklaruje się ZAKRESAMI, a nie jedną wersją; narzędzie buduje GRAF "
                 "zależności bezpośrednich i PRZECHODNICH i szuka wersji spełniającej wszystkie "
                 "ZAKRESY naraz — zwykle bierze NAJNIŻSZĄ dopuszczalną, a przy konflikcie "
                 "podnosi. Konflikt oznacza, że PRZEDZIAŁY się nie przecinają: jedna biblioteka "
                 "wymaga starszej wersji niż dolna granica drugiej. Rozwiązania: (1) PODNIEŚĆ "
                 "bezpośrednią zależność do wersji zgodnej z oboma (najczęstsze i najlepsze); (2) "
                 "zaktualizować pakiet, który ciągnie starą wersję; (3) WYMUSIĆ wersję jawnym "
                 "nadpisaniem — ale to ryzykowne, bo może złamać bibliotekę wymagającą starszej; "
                 "(4) jeśli to możliwe, usunąć jedną z kolidujących zależności. Warto czytać "
                 "drzewo zależności, bo winowajca bywa głęboko, nie w pliku projektu."
             ),
             expect="Zakresy i graf zależności przechodnich; podnieść bezpośrednią zależność, nadpisanie jako ostateczność."),

        Task(key="nuget-h-pakiet-wielocelowy", domain="nuget", difficulty=3,
             tags=["edge", "statyczna"],
             title="NuGet: biblioteka działa w jednym projekcie, nie działa w innym",
             prompt=(
                 "Ta sama biblioteka kompiluje się w projekcie nowszym, a w starszym brakuje "
                 "typów. Wyjaśnij, co decyduje o tym, jaka zawartość pakietu jest używana, i jak "
                 "przygotować pakiet dla wielu środowisk."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["grupa", "target", "framework", "docelow", "docelowych", "cel", "moniker"],
                 ["wybór", "wybor", "najbliższ", "najblizsz", "dopasowan", "kompatybiln", "zgodn"],
                 ["katalog", "folder", "lib", "struktura", "podkatalog", "assets"],
                 ["wspóln", "wspoln", "częśc", "czesc", "wielu", "kilku", "wariant"],
             ]),
             solution=(
                 "Pakiet zawiera zawartość w GRUPACH według docelowego środowiska; narzędzie "
                 "wybiera grupę NAJLEPIEJ DOPASOWANĄ do celu projektu. Projekt starszy dostaje "
                 "inną grupę niż nowszy — i jeśli ta grupa nie ma danego typu, kompilacja pada, "
                 "choć „pakiet jest przecież ten sam”. Struktura: osobne KATALOGI dla każdego "
                 "celu, ze wspólną CZĘŚCIĄ kodu dla kompilacji warunkowej; w metadanych pakietu "
                 "zadeklarowane docelowe środowiska. Zasady: nie publikować grup, których się nie "
                 "testuje; dla starszych celów świadomie ograniczać funkcje (albo w ogóle ich nie "
                 "wspierać); sprawdzać, czy wspólna część nie używa API dostępnego tylko w "
                 "nowszych wersjach — kompilacja warunkowa musi to rozdzielać."
             ),
             expect="Grupy według docelowego środowiska i najbliższe dopasowanie; osobne katalogi, wspólna część, testować każdą grupę."),

        # ═════════════════════════════════════════════════════════════════════ NUGET V ══
        Task(key="nuget-v-wersjonowanie-semantyczne", domain="nuget", difficulty=4,
             tags=["statyczna"],
             title="NuGet: aktualizacja poprawkowa zepsuła aplikację",
             prompt=(
                 "Biblioteka podniosła numer wersji łatki, a po aktualizacji aplikacja przestała "
                 "działać. Wyjaśnij, jakie znaczenie mają numery wersji i jak deklarować "
                 "zależności, żeby taki przypadek ograniczyć."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["numer", "trzy", "częśc", "czesc", "major", "minor", "patch", "główn", "glown"],
                 ["kompatybiln", "zgodn", "wstecz", "złaman", "zlaman", "breaking", "zmian"],
                 ["zakres", "przedział", "przedzial", "doln", "górn", "gorn", "wide", "od-do"],
                 ["blokad", "lock", "przypięt", "przypiet", "dokładn", "dokladn", "pin"],
             ]),
             solution=(
                 "Numer wersji ma trzy CZĘŚCI: GŁÓWNĄ (zmiany niekompatybilne), pośrednią "
                 "(nowe funkcje zgodne wstecz) i łatkę (poprawki). Zgodnie z tą umową zmiana "
                 "łatki nie powinna niczego psuć — ale umowa jest tylko konwencją, a autorzy "
                 "bibliotek łamią ją, publikując złamaną zmianę pod numerem łatki. Dlatego: (1) "
                 "deklarować ZAKRESY dopuszczające aktualizacje, ale nie wszystko: od wersji do "
                 "kolejnej głównej; (2) w aplikacjach produkcyjnych stosować BLOKADĘ (plik "
                 "przypiętych wersji), żeby wdrożenie nie zmieniło zależności po cichu; (3) "
                 "aktualizować świadomie, z testami, a nie automatycznie w tle; (4) czytać "
                 "informacje o zmianach, bo numer nie zastąpi wiedzy. Wniosek: wersjonowanie "
                 "semantyczne pomaga, ale nie zwalnia z testów."
             ),
             expect="Trzy części numeru i umowa zgodności; zakresy plus blokada wersji i świadome aktualizacje z testami."),

        Task(key="nuget-v-pakiet-zlozony", domain="nuget", difficulty=4,
             tags=["statyczna"],
             title="NuGet: pakiet z wieloma bibliotekami w jednym pliku",
             prompt=(
                 "Zespół chce wydać jedną paczkę zawierającą kilka powiązanych bibliotek. "
                 "Wyjaśnij zalety i wady takiego podejścia oraz kiedy dzielić wydania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["jedn", "zbiorcz", "wszystko", "cał", "cala", "kilku", "wielu"],
                 ["wersj", "jednol", "spójn", "spojn", "zgodn", "kompatybiln"],
                 ["przyrost", "rozmiar", "waga", "zbędn", "zbedn", "niepotrzebn", "nadmiar"],
                 ["niezależn", "niezalezn", "osobn", "podział", "podzial", "rozdziel", "wydziel"],
                 ["publikacj", "wydan", "wersjonowan", "cykl", "rytm", "sprzęż", "sprzeż"],
             ]),
             solution=(
                 "Jedna paczka ma realne zalety: WSZYSTKIE biblioteki są w JEDNEJ WERSJI, więc "
                 "nie ma ryzyka niezgodności między nimi, prostsze jest też pobranie i "
                 "dokumentacja. Wady: konsument musi brać CAŁOŚĆ, także to, czego nie używa "
                 "(PRZYROST rozmiaru), a każda poprawka w jednej bibliotece wymusza nowe "
                 "wydanie całości — cykle wydawnicze się SPRZĘGAJĄ. Rozstrzygnięcie: dzielić, gdy "
                 "biblioteki mają NIEZALEŻNE zastosowania, różne tempo zmian albo różne "
                 "zależności; trzymać razem, gdy są używane zawsze razem i muszą być zgodne "
                 "(typowe dla zestawu narzędzi i modelu domenowego). Wariant pośredni: pakiet "
                 "zbiorczy, który tylko zależy od pakietów pojedynczych — daje wygodę jednego "
                 "wpisu, zachowując możliwość wyboru i niezależne wydania."
             ),
             expect="Zaleta jednej wersji i spójności, wady to nadmiar i sprzężone wydania; dzielić przy niezależnych zastosowaniach."),

        Task(key="nuget-v-pakiet-prywatny", domain="nuget", difficulty=4,
             tags=["statyczna"],
             title="NuGet: wewnętrzna biblioteka w publicznym kanale",
             prompt=(
                 "Firma ma prywatne biblioteki i obawia się, że trafią do publicznego kanału. "
                 "Opisz zasady bezpiecznego publikowania i kontroli, jakie trzeba mieć."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wewnętrzn", "wewnetrzn", "feed", "rejestr", "kanał firmow", "kanal firmow"],
                 ["klucz", "token", "poświadczen", "poswiadczen", "uprawnie", "wąski zakres", "waski zakres"],
                 ["zewnętrzn", "zewnetrzn", "nuget.org", "przypadkow", "omyłk", "omylk", "publiczny kanał", "publiczny kanal"],
                 ["przegląd", "przeglad", "recenzj", "zatwierdz", "potok", "pipeline", "kontrola na wyjściu"],
                 ["prefiks", "nazw", "zarezerwowan", "identyfikator", "konwencj", "oznaczen"],
             ]),
             solution=(
                 "Trzy warstwy. (1) PUBLIKACJA tylko do PRYWATNEGO KANAŁU (WEWNĘTRZNEGO feedu), z KLUCZAMI o wąskim "
                 "ZAKRESIE (tylko zapis do tego kanału) i UPRAWNIENIAMI przypisanymi do "
                 "automatyzacji, nie do osób. (2) KONTROLA na wyjściu: publikacja wyłącznie z "
                 "POTOKU, który sprawdza, do jakiego kanału idzie, oraz PRZEGLĄD przed "
                 "wydaniem. (3) NAZWY: używać PREFIKSU firmowego i zarezerwować go w kanale "
                 "publicznym, żeby nikt nie opublikował pakietu podszywającego się pod wasz; "
                 "dodatkowo konwencja identyfikatorów i OZNACZEŃ ułatwia wykrycie pomyłki. "
                 "Częsty scenariusz awarii to przypadkowa publikacja z maszyny dewelopera — "
                 "dlatego klucz publiczny nie powinien w ogóle istnieć w środowisku, w którym "
                 "pracują ludzie. Warto też monitorować obcy kanał pod kątem nazw podobnych."
             ),
             expect="Prywatny kanał i wąskie klucze, kontrola w potoku i przegląd, prefiks nazw zarezerwowany publicznie."),

        # ═════════════════════════════════════════════════════════════════════ NUGET U ══
        Task(key="nuget-u-lancuch-dostaw", domain="nuget", difficulty=5,
             tags=["statyczna"],
             title="NuGet: nie wiadomo, co dokładnie trafiło do wydania",
             prompt=(
                 "Wydanie zawiera zależności, których nikt nie potrafi wskazać w repozytorium. "
                 "Opisz, jak odtworzyć pełny zestaw zależności i jak zapobiegać takim sytuacjom."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["przechodn", "pośredn", "posredn", "tranzytywn", "drzew", "graf"],
                 ["blokad", "lock", "przypięt", "przypiet", "dokładn", "dokladn", "pin", "manifest"],
                 ["odtworzen", "odtwarzaln", "powtarzaln", "ten sam zestaw", "identyczn", "build"],
                 ["skan", "audyt", "podatnośc", "podatnos", "luk", "cve", "bezpieczeństw", "bezpieczenstw"],
                 ["rejestr", "kanał", "kanal", "zaufan", "wewnętrzn", "wewnetrzn", "proxy", "lustr"],
             ]),
             solution=(
                 "Pełny zestaw to GRAF ZALEŻNOŚCI bezpośrednich i PRZECHODNICH — w pliku projektu "
                 "widać tylko pierwsze, a reszta przychodzi z pakietami. Odtworzenie: wygenerować "
                 "pełne drzewo (albo listę z BLOKADĄ wersji) i porównać z tym, co faktycznie "
                 "trafiło do wydania. Zapobieganie: (1) BLOKADA/ MANIFEST przypiętych wersji w "
                 "repozytorium, wersjonowany razem z kodem, żeby budowanie było ODTWARZALNE; (2) "
                 "publikacja z jednego POTOKU, bez ręcznych instalacji; (3) SKAN podatności i "
                 "AUDYT w każdym wydaniu; (4) ZAUFANE ŹRÓDŁA — własny kanał z lustrem i "
                 "polityką dopuszczania nowych pakietów, żeby nie ciągnąć z dowolnego miejsca; "
                 "(5) przegląd nowych zależności przez człowieka. Zasada: jeśli nie umiesz "
                 "wskazać, skąd pochodzi każdy pakiet w wydaniu, nie masz kontroli nad "
                 "łańcuchem dostaw."
             ),
             expect="Graf zależności przechodnich; blokada wersji w repozytorium, potok, skan podatności, zaufane źródła."),

        # ═══════════════════════════════════════════════════════════════════════ ORM H ══
        Task(key="orm-h-zapytanie-w-petli", domain="orm", difficulty=3,
             tags=["edge", "statyczna"],
             title="ORM: lista z powiązaniami generuje setki zapytań",
             prompt=(
                 "Widok listy wykonuje tyle zapytań, ile jest wierszy plus jedno. Wyjaśnij "
                 "mechanizm i podaj dwa sposoby ograniczenia liczby zapytań."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["odroczon", "leniw", "lazy", "przy dostępie", "przy dostepie", "na żądanie", "na zadanie"],
                 ["n+1", "po jednym", "osobn", "każdego wiersza", "kazdego wiersza", "petla", "pętla"],
                 ["zaciąg", "zaciag", "jednym zapytaniem", "łączen", "laczen", "join", "include", "wczytaj razem"],
                 ["parti", "porcj", "wsad", "kilka naraz", "kilku zapytań", "pakiet"],
             ]),
             solution=(
                 "Powiązania są domyślnie ODROCZONE: ładują się PRZY DOSTĘPIE do każdego "
                 "elementu osobno, stąd wzorzec N+1 — jedno zapytanie na listę i po JEDNYM na "
                 "KAŻDY wiersz. Sposoby: (1) ZACIĄGNĄĆ powiązania razem z listą JEDNYM "
                 "zapytaniem (łączenie/wczesne wczytanie); (2) wczytywać PARTIAMI, żeby "
                 "ograniczyć liczbę rund do kilku. Dodatkowo: przy stronicowaniu łączenie "
                 "kolekcji może mnożyć wiersze i ucinać wynik — wtedy lepiej dwa kroki: "
                 "identyfikatory strony, potem dane. Miara: licznik zapytań, bo na małym zbiorze "
                 "problem jest niewidoczny."
             ),
             expect="Odroczone ładowanie daje N+1; wczesne wczytanie jednym zapytaniem albo partie."),

        Task(key="orm-h-stan-encji", domain="orm", difficulty=3,
             tags=["edge", "statyczna"],
             title="ORM: zmiana pola raz trafia do bazy, raz nie",
             prompt=(
                 "Zmiana właściwości encji pobranej z kontekstu zapisuje się sama, a w innym "
                 "miejscu ta sama zmiana ginie. Wyjaśnij, od czego zależy zapis."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["śledzi", "sledzi", "obserwuje", "śledzen", "sledzen", "zmienion", "brud"],
                 ["sesj", "scope", "jednost", "unit of work", "obszar", "trwałości"],
                 ["wysyła", "wysyla", "automatyczn", "na końcu", "przy zatwierdzeniu", "flush"],
                 ["odłączon", "odlaczon", "poza kontekst", "kopia", "nowa instancja", "stan"],
             ]),
             solution=(
                 "Encje w KONTEKŚCIE (JEDNOSTCE PRACY) są ŚLEDZONE: warstwa zapamiętuje stan pól i przy ZAPISIE "
                 "(automatycznym, przed zatwierdzeniem transakcji) wysyła aktualizacje dla "
                 "obiektów ZMIENIONYCH. Jeśli obiekt jest ZARZĄDZANY, zmiana trafia sama. W "
                 "drugim przypadku obiekt był POZA kontekstem: powstał z innego zapytania, jest "
                 "KOPIĄ albo nową INSTANCJĄ tego samego wiersza — nikt go nie ŚLEDZI, więc "
                 "zmiana GINIE. Rozwiązanie: wiedzieć, w jakim STANIE jest obiekt i pracować w "
                 "granicach kontekstu, a obiekty odłączone jawnie dołączać. Markowanie „całej "
                 "encjij jako zmienionej” działa, ale nadpisuje wszystkie kolumny — ryzykowne "
                 "przy równoczesnej edycji."
             ),
             expect="Śledzenie w kontekście i zapis przy zatwierdzeniu; obiekt odłączony nie jest śledzony i zmiana ginie."),

        Task(key="orm-h-tozsamosci-encji", domain="orm", difficulty=3,
             tags=["edge", "statyczna"],
             title="ORM: dwa obiekty ten sam wiersz, porównanie fałszywe",
             prompt=(
                 "Dwa konteksty zwracają obiekty reprezentujące ten sam wiersz, a porównanie "
                 "daje fałsz; w jednym kontekście porównanie działa. Wyjaśnij, dlaczego i jak "
                 "porównywać encje."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kontekst", "sesj", "scope", "zakres", "jednostka pracy", "mapa tożsamośc", "mapa tozsamosci"],
                 ["ta sama instancja", "jeden obiekt", "keš", "kesz", "cache", "bufor", "pamięc"],
                 ["klucz", "identyfikator", "id", "klucz główn", "klucz glown"],
                 ["równośc", "rownosc", "equals", "hashcode", "wartościow", "wartosciow", "referencj"],
             ]),
             solution=(
                 "W jednym KONTEKŚCIE ten sam wiersz jest TĄ SAMĄ INSTANCJĄ, bo warstwa trzyma "
                 "MAPĘ TOŻSAMOŚCI (bufor). Dwa konteksty to dwa niezależne bufory, więc powstają "
                 "DWA OBIEKTY jednego wiersza i porównanie REFERENCJI daje fałsz. Zasada: encje "
                 "porównywać po KLUCZU GŁÓWNYM — definiować RÓWNOŚĆ i SKRÓT na podstawie "
                 "identyfikatora, z ostrożnością wobec obiektów jeszcze niezapisanych (klucz "
                 "jeszcze nie nadany). Nie porównywać po wszystkich polach, bo jedno pole "
                 "zmienione w jednym kontekście daje fałsz mimo tej samej encji; i nie używać "
                 "referencji poza granicami kontekstu."
             ),
             expect="Mapa tożsamości działa w obrębie kontekstu; dwa konteksty dają dwa obiekty, porównywać po kluczu."),

        # ═══════════════════════════════════════════════════════════════════════ ORM V ══
        Task(key="orm-v-lazy-poza-kontekstem", domain="orm", difficulty=4,
             tags=["statyczna"],
             title="ORM: po wyjściu z kontekstu dane powiązane są niedostępne",
             prompt=(
                 "Obiekt pobrany w jednym miejscu jest przekazywany dalej; po zamknięciu "
                 "kontekstu odczyt powiązanej kolekcji kończy się wyjątkiem. Wyjaśnij przyczynę "
                 "i wskaż dwa poprawne rozwiązania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pełnomocnik", "pelnomocnik", "proxy", "zaślepk", "zaslepk", "opakowan", "odrocz"],
                 ["kontekst", "sesj", "zamkni", "rozłącz", "rozlacz", "poza", "zakres"],
                 ["wczytaj", "zaciąg", "zaciag", "przed zamknięciem", "przed zamknieciem", "razem"],
                 ["projekcj", "dto", "model odczytu", "tylko potrzebn", "tylko potrzebne", "osobny typ"],
             ]),
             solution=(
                 "Kolekcja to PEŁNOMOCNIK (proxy), który czeka na KONTEKST, żeby dociągnąć dane. "
                 "Po ZAMKNIĘCIU kontekstu nie ma go już, więc odczyt rzuca wyjątek — obiekt "
                 "istnieje, ale nie potrafi się dopełnić. Rozwiązania: (1) WCZYTAĆ powiązania "
                 "PRZED zamknięciem kontekstu (wczesne wczytanie RAZEM z zapytaniem); (2) "
                 "PROJEKCJA na DTO/model odczytu z tylko POTRZEBNYMI polami — najlepsze, bo "
                 "wynik nie zależy od kontekstu i nie ciągnie całego grafu. Trzecie, gorsze: "
                 "wydłużenie kontekstu do całego żądania — działa, ale grozi odroczonym "
                 "ładowaniem w warstwie widoku i trudnymi do przewidzenia zapytaniami. Nie "
                 "wyłączać odroczonego ładowania globalnie: to zamienia błąd w problem "
                 "wydajnościowy."
             ),
             expect="Pełnomocnik wymaga kontekstu; wczesne wczytanie przed zamknięciem albo projekcja na DTO."),

        Task(key="orm-v-transakcja-i-zapis", domain="orm", difficulty=4,
             tags=["statyczna"],
             title="ORM: zmiany częściowo zapisane po błędzie",
             prompt=(
                 "Operacja modyfikuje kilka encji; po błędzie w połowie część zmian została w "
                 "bazie. Wyjaśnij, jak wyznaczyć granicę transakcji i kiedy zapis następuje "
                 "wcześniej, niż się wydaje."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zatwierdzen", "commit", "rollback", "wycofan", "granica transakcji", "granice transakcji"],
                 ["flush", "wysyłk", "wysylk", "bufor", "automatyczn"],
                 ["jednostka pracy", "unit of work", "kontekst", "zakres", "jeden", "całośc", "calosc"],
                 ["błąd", "blad", "wyjątek", "wyjatek", "przerw", "obsłuż", "obsluz", "atomow"],
             ]),
             solution=(
                 "Granicą transakcji jest ZAKRES, w którym zmiany są gromadzone i zatwierdzane "
                 "RAZEM (jednostka pracy). Jeśli logika modyfikuje encje i w środku wykonuje "
                 "operację, która wymusza ZAPIS (flush) — albo sama kończy transakcję — to część "
                 "zmian idzie do bazy WCZEŚNIEJ, a błąd później nie cofa tego, co już wysłane. "
                 "Dlatego: (1) jedna granica transakcji na operację biznesową, ATGMOWO; (2) nie "
                 "mieszać operacji zapisujących z odczytami, które wymuszają opróżnienie bufora, "
                 "jeśli to nie jest konieczne; (3) BŁĄD obsłużony w środku nie może być "
                 "połknięty — jeśli transakcja ma się wycofać, wyjątek musi dojść do granicy; "
                 "(4) przy operacjach wieloetapowych rozważyć rozbicie na kilka transakcji z "
                 "kompensacją i świadomą zgodą na stan pośredni. Wniosek: „zapisuję na końcu” "
                 "jest prawdą tylko wtedy, gdy nikt w środku nie wymusi opróżnienia bufora."
             ),
             expect="Granica jednostki pracy i atomowość; flush w środku wysyła część zmian, więc jedna transakcja na operację."),

        Task(key="orm-v-migracje-schematu", domain="orm", difficulty=4,
             tags=["statyczna"],
             title="ORM: zmiana modelu wywróciła bazę produkcyjną",
             prompt=(
                 "Po zmianie w klasach encji narzędzie wygenerowało migrację, która na produkcji "
                 "usunęła kolumnę z danymi. Wyjaśnij, na jakiej podstawie powstaje taka migracja "
                 "i jak ją kontrolować."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["porównan", "porownan", "różnic", "roznic", "stanu", "model", "schemat"],
                 ["usuwan", "usun", "drop", "utrat", "danych", "nieodwracaln", "nieodwracaln"],
                 ["przegląd", "przeglad", "ręczn", "reczn", "popraw", "edytuj", "zatwierdz", "recenzj"],
                 ["kopia", "backup", "prób", "prob", "środowisk", "srodowisk", "przed wdrożeniem", "przed wdrozeniem"],
                 ["zmian", "etap", "dwuetap", "dodaj now", "dodaj nowe", "przenieś dane", "przenies dane", "potem usuń", "potem usun"],
             ]),
             solution=(
                 "Narzędzie generuje migrację, PORÓWNUJĄC aktualny MODEL z zapisanym stanem "
                 "schematu — nie wie, co jest w danych. Brak kolumny w klasie odczytuje jako "
                 "„kolumna zbędna” i generuje USUNIĘCIE, czyli UTRATĘ DANYCH, często "
                 "NIEODWRACALNĄ. Kontrola: (1) każdą migrację PRZEGLĄDAĆ i w razie potrzeby "
                 "POPRAWIĆ ręcznie, zanim zostanie ZATWIERDZONA w repozytorium; (2) testować na "
                 "kopii danych produkcyjnych, nie na pustej bazie; (3) zmiany wprowadzać "
                 "ETAPAMI: najpierw dodać nowe, przenieść dane, dopiero w kolejnym wdrożeniu "
                 "usunąć stare — dzięki temu każde wdrożenie jest odwracalne; (4) mieć KOPIĘ i "
                 "plan wycofania przed wdrożeniem. Reguła: automatyczna migracja jest "
                 "propozycją, nie wyrocznią, a decyzja o usunięciu danych należy do człowieka."
             ),
             expect="Porównanie modelu ze stanem schematu daje drop; przegląd i edycja migracji, zmiany etapami, kopia."),

        # ═══════════════════════════════════════════════════════════════════════ ORM U ══
        Task(key="orm-u-warstwy-a-model", domain="orm", difficulty=5,
             tags=["statyczna"],
             title="ORM: encje przeciekają do całej aplikacji",
             prompt=(
                 "Klasy encji są używane w interfejsie, w logice i w testach, a każda zmiana "
                 "schematu wymusza zmiany wszędzie. Opisz podział odpowiedzialności i koszty "
                 "wprowadzenia go."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["oddziel", "rozdziel", "granic", "warstw", "mapowan", "przekształc", "przeksztalc"],
                 ["model dziedzin", "domenow", "model domenow", "obiekt dziedzin", "biznesow", "reguły", "reguly"],
                 ["dto", "model odczytu", "model widoku", "projekcj", "osobny typ", "kontrakt"],
                 ["koszt", "narzut", "duplikacj", "mapowan", "więcej kodu", "wiecej kodu", "złożonośc", "zlozonosc"],
                 ["zależnośc", "zaleznos", "kierunek", "odwrócen", "odwrocen", "nie zna", "izolacj"],
             ]),
             solution=(
                 "Postulat: ENCJA obsługuje trwałość, MODEL DZIEDZINY reguły, DTO/model odczytu "
                 "komunikację z warstwą prezentacji — i każdy z nich ma inny cykl życia. "
                 "Rozdzielenie daje: niezależność od narzędzia trwałości, brak „magicznych” "
                 "zapisów w warstwie widoku, prostsze testy i możliwość zmiany schematu bez "
                 "ruszania interfejsu. Koszty są realne: NARZUT MAPOWANIA (więcej kodu i "
                 "miejsce na błąd), DUPLIKACJA pól, ryzyko, że model dziedzinowy stanie się "
                 "kopią encji bez wartości. Rozstrzygnięcie zależy od złożoności: w małej "
                 "aplikacji encje wystarczą, w dużej granica się opłaca. Ważny jest KIERUNEK "
                 "ZALEŻNOŚCI: model dziedzinowy nie może znać narzędzia trwałości, a to wymaga "
                 "ODWRÓCENIA zależności i kontraktów. Wniosek: nie „zawsze warstwy”, ale "
                 "świadoma decyzja z policzonym kosztem."
             ),
             expect="Rozdzielenie encji, modelu i DTO; brak zależności modelu od trwałości, koszt to mapowanie i duplikacja."),

        # ═════════════════════════════════════════════════════════════════════ POWERBI H ══
        Task(key="pbi-h-metryka-nie-liczy", domain="powerbi", difficulty=3,
             tags=["edge", "statyczna"],
             title="Power BI: miara pokazuje sumę zamiast wartości dla wiersza",
             prompt=(
                 "W tabeli miara pokazuje tę samą liczbę w każdym wierszu, choć oczekiwano "
                 "wartości zależnej od wiersza. Wyjaśnij, na czym polega różnica między dwoma "
                 "sposobami liczenia i jak uzyskać wartość dla wiersza."
             ),
             max_tokens=600,
             # F0519: ta sama suma w wierszach to zwykle brak ŚCIEŻKI FILTRA
             # (rozłączna tabela) — SUMX po tej samej tabeli jej nie tworzy.
             evaluator=reject_specific_claim(must_have([
                 ["kolumn", "obliczan", "kontekst wiersza", "poziomie wiersza", "zmaterializowan"],
                 ["kontekst filtru", "kontekst filtrow", "kontekstem filtru", "kontekście filtr",
                  "kontekstu filtr", "agregacj", "odpowiedź", "odpowiedz", "chwili zapytania"],
                 ["relacj", "rozłączn", "rozlaczn", "grupowani", "podział wierszy", "podzial wierszy",
                  "ścieżk", "sciezk", "nie dociera", "brak powiązania", "brak powiazania"],
             ]), ["sumx tworzy", "sumx utworzy", "sumx naprawi", "sumx naprawia",
                   "sumx zastąpi", "sumx zastepuje", "iterator tworzy relacj",
                   "iterator naprawia", "sumx wystarczy", "wystarczy przepisać",
                   "wystarczy przepisac", "naprawi wynik", "rozwiąże problem",
                   "rozwiaze problem"]),
             solution=(
                 "KOLUMNA OBLICZANA liczy się raz, na POZIOMIE WIERSZA, podczas odświeżania — "
                 "widzi tylko bieżący wiersz. MIARA liczy się w chwili zapytania w KONTEKŚCIE "
                 "FILTRÓW, czyli dla całej grupy wierszy wskazanej przez wizualizację; w tabeli "
                 "bez podziału kontekst obejmuje całą tabelę, więc w każdym wierszu pojawia się "
                 "ta sama suma. Gdy wiersze wizualizacji pochodzą z tabeli ROZŁĄCZNEJ (brak "
                 "RELACJI), filtr nie dociera i nie ma ŚCIEŻKI FILTRA — przepisanie SUM na SUMX "
                 "po tej samej tabeli NIC nie daje, bo iterator liczy tylko wiersze, które "
                 "dostał. Diagnoza: sprawdzić grupowanie, RELACJE i nadpisania filtra w mierze; "
                 "SUMX ma sens dopiero, gdy wyrażenie jest naprawdę wierszowe."
             ),
             expect="Kolumna liczy na poziomie wiersza, miara w kontekście filtrów; iterator albo kolumna dla wartości wierszowej."),

        Task(key="pbi-h-relacja-nieaktywna", domain="powerbi", difficulty=3,
             tags=["edge", "statyczna"],
             title="Power BI: filtr nie dociera do drugiej tabeli",
             prompt=(
                 "Dwie tabele są powiązane dwiema drogami; filtr działa tylko jedną z nich, a "
                 "druga pozostaje bez zmian. Wyjaśnij, jak działa kierunek filtrowania i jak "
                 "obsłużyć drugą drogę."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kierunek", "jednokierunk", "dwukierunk", "strzałk", "strzalk", "propagacj", "przepływ"],
                 ["aktywn", "nieaktywn", "nieaktywna", "podstawow", "drugorzędn", "drugorzedn", "relacj"],
                 ["userelationship", "use relationship", "włącz", "wlacz", "aktywuj", "wskazanie relacji"],
                 ["miar", "formuł", "formul", "obliczen", "zależn", "zalezn"],
             ]),
             solution=(
                 "Filtry płyną po RELACJACH zgodnie z KIERUNKIEM: jednokierunkowy idzie od "
                 "strony „jeden” do „wiele”, dwukierunkowy w obie strony. Gdy między tabelami są "
                 "DWIE drogi, jedna jest AKTYWNA (domyślna), a druga NIEAKTYWNA — filtry nią nie "
                 "płyną, dopóki nie zostanie użyta jawnie w formule, wskazaniem relacji w "
                 "obliczeniu MIARY. Rozwiązania: (1) miara, która przy konkretnym pytaniu "
                 "AKTYWUJE drugą relację; (2) przebudowa modelu, żeby została jedna droga (np. "
                 "wspólna tabela dat albo tabela pośrednicząca) — zwykle lepsze, bo model z "
                 "wieloma drogami bywa niejednoznaczny; (3) dwukierunkowy kierunek tylko tam, "
                 "gdzie naprawdę potrzebny, bo wprowadza niejednoznaczności i spadek wydajności."
             ),
             expect="Kierunek filtrowania i relacja nieaktywna; aktywować w mierze albo uprościć model do jednej drogi."),

        Task(key="pbi-h-odswiezanie-danych", domain="powerbi", difficulty=3,
             tags=["edge", "statyczna"],
             title="Power BI: raport pokazuje dane sprzed tygodnia",
             prompt=(
                 "Raport w usłudze pokazuje dane starsze niż w źródle. Wyjaśnij, gdzie szukać "
                 "przyczyny i jakie warunki muszą być spełnione, by odświeżenie się udało."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["odświeżan", "odswiezan", "harmonogram", "zaplanowan", "wyzwalacz", "wyzwalacz", "trigger"],
                 ["bram", "gateway", "brama", "połączen", "polaczen", "sieć", "siec", "dostęp"],
                 ["poświadczen", "poswiadczen", "uwierzytelnien", "login", "hasło", "haslo", "wygas"],
                 ["historia", "dziennik", "log", "błąd", "blad", "status", "ostrzeżen", "ostrzezen"],
             ]),
             solution=(
                 "Najpierw HISTORIA odświeżeń: pokazuje, czy próba była, kiedy i z jakim BŁĘDEM "
                 "(albo OSTRZEŻENIEM o częściowym powodzeniu). Typowe przyczyny: (1) HARMONOGRAM "
                 "nie jest włączony albo wygasł; (2) źródło jest lokalne i wymaga BRAMY, która "
                 "jest offline albo nie ma aktualnych POŚWIADCZEŃ; (3) POŚWIADCZENIA do źródła "
                 "wygasły (zmiana hasła, wygaśnięcie tokenu), więc uwierzytelnienie pada; (4) "
                 "odświeżenie się udało, ale raport pokazuje zbuforowane dane, bo nie odświeżono "
                 "widoku albo zapytanie jest oparte na starym wyciągu; (5) dane w źródle są "
                 "zasilane wolniej, niż zakładano — problem jest po stronie potoku, nie raportu. "
                 "Kolejność diagnozy: historia → poświadczenia → brama → harmonogram → źródło."
             ),
             expect="Historia odświeżeń pokazuje błąd; harmonogram, brama, wygasłe poświadczenia, opóźnienie źródła."),

        # ═════════════════════════════════════════════════════════════════════ POWERBI V ══
        Task(key="pbi-v-kontekst-filtru", domain="powerbi", difficulty=4,
             tags=["statyczna"],
             title="Power BI: miara z filtrem zwraca błędne wartości po zmianie wizualizacji",
             prompt=(
                 "Miara z jawnie nałożonym filtrem działa w jednej wizualizacji, a w innej daje "
                 "błędne liczby. Wyjaśnij, jak kontekst wpływa na wynik i jak pisać miary "
                 "odporne na zmianę układu."
             ),
             max_tokens=650,
             # F0520: CALCULATE NADPISUJE filtr zewnętrzny na tej samej kolumnie
             # (nie dokłada); KEEPFILTERS daje przecięcie. Inne kolumny zostają.
             evaluator=reject_specific_claim(must_have([
                 ["kontekst filtru", "kontekst", "filtrowan", "filtr", "nakład", "naklad", "zawęż"],
                 ["nadpis", "zastępuj", "zastepuj", "overwrite", "zamiast zewnętrznego", "zamiast zewnetrznego"],
                 ["keepfilters", "keep filters", "przecięc", "przeciec", "intersection", "część wspóln", "czesc wspoln"],
                 ["wiersz", "kategoria", "podział", "podzial", "grupowan", "poziom", "innej kolumn", "drugiej kolumn"],
             ]), ["zawsze nakłada", "zawsze naklada", "zawsze dokłada", "zawsze doklada",
                   "zawsze się nakłada", "zawsze sie naklada", "nigdy nie nadpisuje",
                   "nigdy nie zastępuje", "nigdy nie zastepuje"]),
             solution=(
                 "Miara liczy się w KONTEKŚCIE FILTRÓW danej wizualizacji: filtru zewnętrznego, "
                 "podziału na osi i poziomu grupowania. Filtr jawny w CALCULATE na TEJ SAMEJ "
                 "KOLUMNIE co filtr zewnętrzny NADPISUJE go (overwrite) — nie dokłada się; "
                 "dopiero KEEPFILTERS daje PRZECIĘCIE (intersection) obu. Filtry z INNYCH "
                 "KOLUMN zostają, więc wynik zależy od tego, jak podzielona jest wizualizacja: "
                 "ta sama miara daje inną liczbę w tabeli, na wykresie i w karcie. Odporność: "
                 "jawnie usuwać albo zachowywać wybrane części kontekstu zależnie od tego, "
                 "czy miara ma być globalna, czy reagować na oś — niezmienność globalna nie "
                 "jest wymogiem każdej miary."
             ),
             expect="Kontekst filtru nakłada się na filtr w formule; czyścić kontekst jawnie, żeby wynik był niezależny od osi."),

        Task(key="pbi-v-wydajnosc-mode", domain="powerbi", difficulty=4,
             tags=["statyczna"],
             title="Power BI: raport ładuje się minutami",
             prompt=(
                 "Raport odświeża się bardzo długo i zajmuje dużo pamięci. Wyjaśnij, od czego to "
                 "zależy, i wskaż trzy kierunki optymalizacji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["model", "rozmiar", "pamięc", "pamiec", "kolumn", "kardynaln", "licznośc", "licznosc"],
                 ["usun", "zbędn", "zbedn", "kolumn", "tabel", "nie używaj", "nie uzywaj", "szczupł"],
                 ["agregacj", "podsumowan", "wyciąg", "gotow", "preagreg", "sumaryczn"],
                 ["przyrost", "inkrementaln", "partycj", "dodawaj", "nowe dan", "histori", "starsz"],
                 ["typ", "danych", "dziesiętn", "dziesietn", "liczb", "całkowit", "calkowit", "kompresj"],
             ]),
             solution=(
                 "Rozmiar modelu zależy przede wszystkim od LICZBY KOLUMN i ICH LICZNOŚCI "
                 "(kardynalności) oraz od typów danych — kolumny tekstowe o wysokiej kardynalności "
                 "są najdroższe. Kierunki: (1) SZCZUPŁY MODEL — usunąć nieużywane KOLUMNY i "
                 "tabele, dzielić tabele szerokie, zmienić TYPY na oszczędne (liczby całkowite "
                 "zamiast dziesiętnych, klucze numeryczne); (2) AGREGACJE i wyciągi — trzymać "
                 "gotowe PODSUMOWANIA dla najczęstszych pytań, zamiast szczegółów; (3) "
                 "PRZYROSTOWE odświeżanie i PARTYCJE — dociągać tylko NOWE DANE, a HISTORIĘ "
                 "zostawić; (4) na końcu zapytania w źródle — jeśli źródło liczy wolno, żadna "
                 "optymalizacja modelu nie pomoże. Mierzyć trzeba osobno czas ODŚWIEŻENIA i czas "
                 "ZAPYTANIA, bo mają różne przyczyny i różne lekarstwa."
             ),
             expect="Rozmiar zależy od kolumn i kardynalności; szczupły model, agregacje, przyrostowe odświeżanie, typy danych."),

        Task(key="pbi-v-bezpieczenstwo-wierszy", domain="powerbi", difficulty=4,
             tags=["statyczna"],
             title="Power BI: użytkownik widzi dane, których nie powinien",
             prompt=(
                 "Ten sam model obsługuje wielu klientów, a filtry mają ograniczać dane do "
                 "własnych. Opisz, jak zorganizować taki dostęp i gdzie takie zabezpieczenie "
                 "zawodzi."
             ),
             max_tokens=650,
             # F0521: RLS o najmniejszych uprawnieniach dla konsumentów-Viewer;
             # reguły tam, gdzie potrzebne (propagacja przez relacje); role
             # statyczne i dynamiczne to osobne wybory.
             evaluator=reject_specific_claim(must_have([
                 ["rol", "rls", "reguł", "regul", "ograniczen", "poziom wiersz", "poziomu wiersz"],
                 ["viewer", "konsument", "najmniejszych uprawnień", "najmniejsze uprawnienia",
                  "least privilege", "tożsamośc", "tozsamosc", "użytkownik", "uzytkownik"],
                 ["propagacj", "ścieżk", "sciezk", "relacj", "mapowan", "słownik", "slownik",
                  "statyczn", "dynamiczn"],
                 ["weryfikacj", "testować z konta", "testowac z konta", "konto docelowe",
                  "konto użytkownika", "konto uzytkownika", "obejśc", "obejsc", "przypadek graniczn"],
             ]), ["każda tabela musi mieć", "kazda tabela musi miec", "wszystkie tabele muszą",
                   "wszystkie tabele musza", "reguły muszą pokrywać wszystkie",
                   "reguly musza pokrywac wszystkie", "mapowanie jest obowiązkowe",
                   "mapowanie jest obowiazkowe"]),
             solution=(
                 "Dostęp ogranicza się przez ROLE (RLS) z REGUŁAMI na poziomie WIERSZY dla "
                 "konsumentów z rolą VIEWER — zasada najmniejszych uprawnień. Reguły definiuje "
                 "się tam, gdzie są potrzebne, a dostęp płynie przez PROPAGACJĘ w modelu "
                 "(relacje i ustawienia zabezpieczeń) — nie każda tabela potrzebuje własnej "
                 "reguły. Role STATYCZNE (stały zestaw) i DYNAMICZNE (filtr z tożsamości "
                 "użytkownika, z TABELĄ MAPOWANIA/SŁOWNIKIEM) to osobne wybory. Zawodzą: "
                 "testy z konta administratora (widzi wszystko), OBEJŚCIA przez kierunek "
                 "relacji, eksporty i buforowanie — każde z własnymi regułami dziedziczenia "
                 "uprawnień. Dlatego każdą rolę trzeba WERYFIKOWAĆ z konta docelowego "
                 "użytkownika, sprawdzać ŚCIEŻKI filtra i przypadek GRANICZNY."
             ),
             expect="Role na poziomie wierszy z tożsamości; wszystkie tabele pokryte, mapowanie w słowniku, testować kontem użytkownika."),

        # ═════════════════════════════════════════════════════════════════════ POWERBI U ══
        Task(key="pbi-u-model-dla-wielu-odbiorcow", domain="powerbi", difficulty=5,
             tags=["statyczna"],
             title="Power BI: dziesięć raportów z osobnymi modelami tych samych danych",
             prompt=(
                 "Każdy zespół zbudował własny model z tego samego źródła i liczby się nie "
                 "zgadzają. Zaproponuj architekturę i wskaż, co jest trudne w utrzymaniu "
                 "wspólnego modelu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wspóln", "wspoln", "jeden model", "jedno źródło", "jedno zrodlo", "centraln", "warstw"],
                 ["definicj", "metryk", "miar", "miara", "słownik", "slownik", "katalog", "spis"],
                 ["właściciel", "wlasciciel", "odpowiedzialn", "zarzadzan", "zarządzan", "zespół", "zespol", "proces"],
                 ["zmian", "wersjonowan", "wydan", "publikacj", "kontrol", "zatwierdz", "test"],
                 ["elastyczn", "swobod", "potrzeb", "wyjątk", "wyjatk", "obejśc", "obejsc", "obejście", "obejscie"],
             ]),
             solution=(
                 "Architektura: WARSTWA DANYCH wspólna (jeden model albo zestawy danych), na niej "
                 "warstwa MIAR z jednym SŁOWNIKIEM DEFINICJI, a raporty tylko konsumują — nie "
                 "powielają definicji. Kluczowe elementy: (1) SPIS METRYK z definicją, "
                 "właścicielem i wzorem obliczenia; (2) WŁAŚCICIEL modelu i proces zmian "
                 "(zatwierdzanie, WERSJONOWANIE, TESTY regresji definicji); (3) kontrola dostępu "
                 "i publikacji. Trudne: (1) ELASTYCZNOŚĆ — zespoły chcą własnych wyliczeń i "
                 "będą obchodzić wspólny model, jeśli nie ma ścieżki na nową metrykę; (2) tempo "
                 "zmian — jeden model dla wszystkich oznacza, że zmiana dotyka wielu odbiorców i "
                 "wymaga uzgodnień; (3) spójność definicji jest pracą ciągłą, bo „przychód” w "
                 "dwóch działach znaczy co innego i trzeba to rozstrzygnąć; (4) wydajność — "
                 "model obsługujący wszystkich musi być projektowany pod różne pytania, nie pod "
                 "jedno. Wniosek: technika jest łatwiejsza niż uzgodnienie definicji; sukces "
                 "zależy od procesu i właściciela, nie od narzędzia."
             ),
             expect="Wspólna warstwa danych i miar ze słownikiem definicji; trudne: elastyczność, tempo zmian, uzgodnienie definicji."),

        Task(key="nuget-v-pakiet-zlokalizowany", domain="nuget", difficulty=4,
             tags=["statyczna"],
             title="NuGet: biblioteka z zasobami językowymi gubi tłumaczenia",
             prompt=(
                 "Biblioteka ma tłumaczenia komunikatów, a w aplikacji pojawiają się teksty w "
                 "języku bazowym. Wyjaśnij, co decyduje o tym, czy wersja językowa jest "
                 "osiągalna, i jak przygotować wydanie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["satelit", "satelick", "podpakiet", "kultur", "język", "jezyk", "locale"],
                 ["katalog", "folder", "podkatalog", "kopiowan", "wyjści", "wyjsci", "dołączan", "dolaczan"],
                 ["nazw", "konwencj", "identyfikator", "kod języka", "kod jezyka", "składni", "skladni"],
                 ["zasob", "resx", "osadzon", "wbudowan", "wbudowanie", "manifest"],
             ]),
             solution=(
                 "Zasoby językowe są wydzielane do SATELICKICH podpakietów, po jednym na KULTURĘ; "
                 "aplikacja musi je DOSTAĆ w katalogu WYJŚCIOWYM obok biblioteki. Jeśli "
                 "tłumaczenia nie są oznaczone do KOPIOWANIA, nie trafiają do wydania i zostaje "
                 "język bazowy. Drugi problem: NAZWA kultury musi być zgodna z KONWENCJĄ "
                 "(identyfikator wg standardu), inaczej system nie dopasuje zasobów. Trzeci: "
                 "zasoby OSADZONE w bibliotece wymagają poprawnego zadeklarowania w manifeście "
                 "pakietu — inaczej nie są publikowane. Praktyka: sprawdzać zawartość pakietu "
                 "przed publikacją, testować na kulturze innej niż domyślna i pilnować, żeby "
                 "aparat tłumaczeń był taki sam dla wszystkich bibliotek, bo mieszanie "
                 "mechanizmów daje teksty „czasem po polsku, czasem po angielsku”."
             ),
             expect="Satelickie podpakiety per kultura i kopiowanie do wyjścia; konwencja nazwy kultury i manifest pakietu."),

        Task(key="nuget-u-prywatny-rejestr", domain="nuget", difficulty=5,
             tags=["statyczna"],
             title="NuGet: własny rejestr pakietów dla wielu zespołów",
             prompt=(
                 "Firma chce własny rejestr pakietów dla kilkunastu zespołów. Opisz wymagania, "
                 "które musi spełniać, i ryzyka eksploatacyjne takiego rozwiązania."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["uwierzytelnien", "uwierzytelnien", "tożsamośc", "tozsamosc", "sso", "integracj", "logowan"],
                 ["uprawnie", "rol", "zapis", "odczyt", "zakres", "zespół", "zespol", "separacj"],
                 ["dostępnośc", "dostepnosc", "kopi", "backup", "replik", "awari", "zapas", "szczegól"],
                 ["retencj", "przechowywan", "czyszczen", "wersj", "stare", "archiwum", "rozmiar"],
                 ["lustr", "proxy", "cache", "bufor", "zewnętrzn", "zewnetrzn", "publiczn"],
             ]),
             solution=(
                 "Wymagania: (1) UWIERZYTELNIANIE zintegrowane z firmową TOŻSAMOŚCIĄ (jedno "
                 "logowanie), (2) UPRAWNIENIA w podziale na zespół i operację — zapis tylko dla "
                 "potoku danego zespołu, nie dla wszystkich; (3) DOSTĘPNOŚĆ i KOPIE: rejestr staje "
                 "się zależnością krytyczną, bez niego nikt nie zbuduje wydania, więc potrzebne "
                 "KOPIE, ewentualnie REPLIKA i plan na AWARIĘ; (4) RETENCJA: pakiety i wersje "
                 "narastają, trzeba je ARCHIWIZOWAĆ i czyścić, bo ROZMIAR rośnie szybciej, niż "
                 "się wydaje; (5) LUSTRO pakietów zewnętrznych — przez PROXY/ BUFOR, żeby "
                 "budowanie nie zależało od dostępności publicznego kanału i dało się zablokować "
                 "niechciane wersje. Ryzyka: rejestr jako pojedynczy punkt awarii, wyciek "
                 "prywatnych pakietów przez zbyt szerokie uprawnienia odczytu, brak kontroli nad "
                 "tym, kto publikuje, i „wewnętrzna pustka” po odejściu osoby, która go "
                 "utrzymywała. Wniosek: to usługa produkcyjna, nie dodatek — wymaga właściciela i "
                 "monitoringu."
             ),
             expect="Uwierzytelnianie i uprawnienia per zespół, kopie i dostępność, retencja, lustro kanału publicznego."),

        Task(key="nuget-u-analiza-zuzycia", domain="nuget", difficulty=5,
             tags=["statyczna"],
             title="NuGet: nie wiadomo, które biblioteki są naprawdę używane",
             prompt=(
                 "Repozytorium ma setki zależności i nikt nie wie, które są zbędne, a które "
                 "ryzykowne. Opisz, jak uzyskać wiarygodny obraz i jak nim zarządzać w czasie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["drzew", "graf", "pełn", "peln", "lista", "inwentarz", "spis"],
                 ["bezpośredn", "pośredn", "posredn", "przechodn", "nieużywan", "nieuzywan", "zbędn", "zbedn"],
                 ["podatnośc", "podatnos", "cve", "luk", "bezpieczeństw", "bezpieczenstw", "skan"],
                 ["licencj", "prawn", "warunk", "dozwolon", "zgodnośc", "zgodnosc"],
                 ["cykliczn", "okres", "harmonogram", "przegląd", "przeglad", "regularn", "właściciel", "wlasciciel"],
             ]),
             solution=(
                 "Najpierw pełny INWENTARZ: BEZPOŚREDNIE i PRZECHODNIE zależności z wersjami, "
                 "uzyskany z GRAFU/pliku blokady, a nie z plików projektu (te pokazują tylko "
                 "pierwszy poziom). Dalej trzy równoległe osie: (1) ZBĘDNE — porównać z "
                 "faktycznym użyciem w kodzie i usunąć NIEUŻYWANE, pamiętając, że zależność może "
                 "być potrzebna tylko w czasie działania lub testów; (2) RYZYKO — SKAN "
                 "PODATNOŚCI wg CVE i wiek wersji; (3) PRAWNE — LICENCJE i WARUNKI, bo "
                 "niektóre zobowiązują do ujawnienia kodu. Zarządzanie w czasie: CYKLICZNY "
                 "PRZEGLĄD z HARMONOGRAMEM, WŁAŚCICIEL dla każdej zależności, zasada dodawania "
                 "nowej tylko z uzasadnieniem i przeglądem, automatyczny skan w potoku i "
                 "aktualizacje partiami z testami. Zasada: zależność to dług — ma koszt "
                 "utrzymania i ryzyko, więc każda powinna mieć powód i właściciela."
             ),
             expect="Inwentarz bezpośrednich i przechodnich; zbędne, skan podatności, licencje; cykliczny przegląd z właścicielem."),

        Task(key="orm-v-identyfikator-zlozony", domain="orm", difficulty=4,
             tags=["statyczna"],
             title="ORM: encja z kluczem złożonym nie zapisuje się poprawnie",
             prompt=(
                 "Encja ma identyfikator składający się z dwóch kolumn; zapis i sprawdzanie "
                 "tożsamości zachowują się nieoczekiwanie. Wyjaśnij, co trzeba zdefiniować w "
                 "takim przypadku."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["klucz złożon", "klucz zlozon", "złożon", "zlozon", "composite", "kilku kolumn"],
                 ["równośc", "rownosc", "hashcode", "equals", "porównan", "porownan"],
                 ["generowan", "nadawan", "ręczn", "reczn", "auto", "identity", "sekwencj"],
                 ["kolekcj", "mapowan", "relacj", "identyfik", "wartości", "wartosci"],
             ]),
             solution=(
                 "Klucz ZŁOŻONY wymaga jawnego zdefiniowania, co go tworzy, oraz RÓWNOŚCI i "
                 "SKRÓTU obejmujących wszystkie jego kolumny — inaczej porównanie w kolekcjach i "
                 "sprawdzanie tożsamości działa niepoprawnie. Druga sprawa: klucz złożony "
                 "zwykle jest NADANY, a nie GENEROWANY przez magazyn, więc encja musi go mieć już "
                 "przy tworzeniu. Trzecia: jeśli klucz złożony zawiera powiązanie z inną encją, "
                 "trzeba je jawnie zmapować, a przy kolekcjach używać identyfikatora złożonego w "
                 "definicji relacji. Uwaga praktyczna: klucze złożONE z danych biznesowych są "
                 "kłopotliwe — gdy wartość się zmienia, zmienia się tożsamość; lepiej używać "
                 "sztucznego klucza i unikalnego ograniczenia na danych, chyba że model wymaga "
                 "inaczej."
             ),
             expect="Zdefiniować składniki klucza, równość i skrót; klucz nadawany, mapowanie relacji; sztuczny klucz zwykle lepszy."),

        Task(key="orm-u-model-a-wydajnosc", domain="orm", difficulty=5,
             tags=["statyczna"],
             title="ORM: model wygodny w kodzie jest wolny w zapytaniach",
             prompt=(
                 "Model obiektowy jest czytelny, ale raporty działają wolno, a zapytania generowane "
                 "przez warstwę są nieefektywne. Opisz, gdzie postawić granicę i jakie "
                 "rozwiązania stosować."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["oddziel", "rozdziel", "granic", "warstw", "osobn", "nie zgina", "nie zginaj"],
                 ["zapytań", "zapytan", "sql", "native", "ręczn", "reczn", "widok", "procedur"],
                 ["projekcj", "dto", "model odczytu", "tylko potrzebn", "tylko potrzebne", "kolumn"],
                 ["mapowan", "mapowac", "wynik", "rezultat", "przypisan", "konwersj"],
                 ["pomiar", "plan", "profil", "czas", "wąskie gardło", "waskie gardlo", "mierzenie"],
             ]),
             solution=(
                 "Granica: model obiektowy ma służyć ZAPISOWI i regułom, a nie RAPORTOM. Tam, "
                 "gdzie warstwa generuje nieefektywne ZAPYTANIA, trzeba zejść niżej: WIDOK, "
                 "zapytanie NATIVE/ RĘCZNE, PROCEDURA — i zmapować WYNIK na DTO. To nie jest "
                 "zdrada wzorca, tylko świadome oddzielenie ścieżki odczytu od ścieżki zapisu. "
                 "Zasady: (1) nie zginać MODELU pod raporty — to psuje reguły i czytelność; (2) "
                 "stosować PROJEKCJE z tylko POTRZEBNYMI KOLUMNami; (3) mierzyć: PLAN zapytania i "
                 "CZAS, bo „wolno” bywa skutkiem N+1, braku indeksu albo pobrania całego grafu; "
                 "(4) wyniki zapytań mapować jawnie, bo automatyczne przypisanie przy złożonych "
                 "kształtach bywa błędne. Kompromis: więcej kodu i dwóch modeli zamiast jednego, "
                 "ale w zamian przewidywalna wydajność i model, który nadal wyraża reguły. "
                 "Kolejność działań: najpierw POMIAR i indeksy, potem zapytania ręczne, a "
                 "przebudowa modelu na końcu."
             ),
             expect="Oddzielić ścieżkę odczytu od modelu; widoki i zapytania ręczne z mapowaniem na DTO, miarą jest plan i czas."),

        Task(key="pbi-h-kolumna-obliczana", domain="powerbi", difficulty=3,
             tags=["edge", "statyczna"],
             title="Power BI: kolumna obliczana nie widzi danych z drugiej tabeli",
             prompt=(
                 "Kolumna obliczana odwołuje się do wartości z powiązanej tabeli i zwraca wszędzie "
                 "to samo albo błąd. Wyjaśnij, dlaczego i jak uzyskać potrzebną wartość."
             ),
             max_tokens=600,
             # F0522: RELATED to odszukanie wiele-do-jednego z bieżącego wiersza
             # (kontekst wiersza), a zwykły filtr płynie jeden-do-wielu — osobne
             # mechanizmy. Stabilna agregacja bywa też kolumną.
             evaluator=reject_specific_claim(must_have([
                 ["wiele-do-jednego", "wiele do jednego", "many-to-one", "many to one",
                  "z faktu do wymiaru", "z wiersza faktu"],
                 ["kontekst wiersza", "poziomie wiersza", "bieżąc", "biezac", "ten sam wiersz"],
                 ["related", "lookup", "odszuk", "pobierz", "wyszukaj", "dopasuj", "klucz"],
                 ["jeden-do-wielu", "jeden do wielu", "one-to-many", "kierunek filt",
                  "filtr płynie", "filtr plynie", "propagacj"],
             ]), ["related wymaga", "related potrzebuje kierunku", "related tylko przy",
                   "related działa tylko w kierunku", "related dziala tylko w kierunku",
                   "tylko w kierunku zgodnym z relacją", "tylko w kierunku zgodnym z relacja"]),
             solution=(
                 "Kolumna obliczana liczy się w KONTEKŚCIE WIERSZA, czyli widzi tylko BIEŻĄCY "
                 "wiersz swojej tabeli. RELATED to ODSZUKANIE (lookup) WIELE-DO-JEDNEGO: z "
                 "bieżącego wiersza faktu pobiera wartość wymiaru po kluczu RELACJI — i jest "
                 "to mechanizm osobny od kierunku filtrowania: zwykły filtr płynie "
                 "JEDEN-DO-WIELU (od wymiaru do faktu), a RELATED patrzy pod prąd, z faktu "
                 "do wymiaru. Agregacja po wierszach potomnych bywa KOLUMNĄ (wynik stały, "
                 "przy odświeżeniu) albo MIARĄ (dynamiczna, w kontekście filtrów) — zależy, "
                 "czy wynik ma być zamrożony w czasie odświeżenia, czy reagować na filtry."
             ),
             expect="Kolumna liczy w kontekście wiersza; odszukanie po relacji, a agregacje wymagają miary."),

        Task(key="pbi-h-tabela-kalendarza", domain="powerbi", difficulty=3,
             tags=["edge", "statyczna"],
             title="Power BI: funkcje czasu zwracają dziwne wyniki",
             prompt=(
                 "Funkcje okresów działają niekonsekwentnie: raz liczą poprawnie, raz zwracają "
                 "puste albo zawyżone wartości. Wyjaśnij, jakiego elementu brakuje w modelu."
             ),
             max_tokens=600,
             # F0523: oznaczenie wymagane w KLASYCZNYM time intelligence
             # (tryby kalendarzowe rządzą się inaczej); powtórzone daty
             # unieważniają klucz tabeli dat.
             evaluator=reject_specific_claim(must_have([
                 ["kalendarz", "tabela dat", "wymiar czas", "ciągł", "ciagl", "bez luk"],
                 ["klasyczn", "classic", "tryb", "mode", "oznaczon", "mark"],
                 ["rok", "miesiąc", "miesiac", "kwartał", "kwartal", "dzień", "dzien", "kolumn"],
                 ["duplikat", "powtórzon", "powtorzon", "unikaln", "luka", "brak dat", "zakres",
                  "unieważnia", "uniewaznia", "klucz"],
                 ["relacj", "związan", "zwiazan", "powiązan", "powiazan", "fakt"],
             ]), ["zawsze wymaga oznaczenia", "zawsze trzeba oznaczyc",
                   "wiersze mnozone", "mnozenie wierszy", "wynik bywa zawyzony"]),
             solution=(
                 "Funkcje okresów wymagają TABELI DAT (wymiaru czasu), CIĄGŁEJ i bez LUK, z "
                 "kolumnami ROK, MIESIĄC, KWARTAŁ, DZIEŃ, i powiązanej RELACJĄ z tabelami "
                 "faktów po dacie. W KLASYCZNYM time intelligence tabelę trzeba OZNACZYĆ jako "
                 "tabelę dat — bez oznaczenia silnik nie wie, po czym nawigować; tryby "
                 "kalendarzowe mają własne zasady. Przy LUKACH okresy liczą się niepoprawnie; "
                 "POWTÓRZONE wartości UNIEWAŻNIAJĄ klucz tabeli dat (to błąd klucza, nie "
                 "reguła duplikacji). Tabelę dat buduje się raz i podłącza do "
                 "wszystkich faktów, także tych bez transakcji w danym dniu — stąd wymóg "
                 "CIĄGŁOŚCI."
             ),
             expect="Potrzebna ciągła tabela dat oznaczona jako data, bez luk i duplikatów, powiązana z faktami."),

        Task(key="pbi-u-model-pod-rozwoj", domain="powerbi", difficulty=5,
             tags=["statyczna"],
             title="Power BI: model rozrasta się i przestaje być przewidywalny",
             prompt=(
                 "Zespół utrzymuje model od dwóch lat; liczba tabel i miar rośnie, nikt nie "
                 "wie, która miara jest aktualna, a zmiany psują raporty. Opisz zasady "
                 "utrzymania modelu w czasie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["nazewnictw", "konwencj", "nazw", "spis", "katalog", "słownik", "slownik"],
                 ["wersjonowan", "histori", "zmian", "kontrol", "repozytori", "git", "wydan"],
                 ["test", "sprawdzen", "regresj", "porównan", "porownan", "wynik", "walidacj"],
                 ["właściciel", "wlasciciel", "odpowiedzialn", "zatwierdz", "przegląd", "przeglad", "proces"],
                 ["usuwan", "nieużywan", "nieuzywan", "zbędn", "zbedn", "archiwiz", "porz", "sprząt", "sprzat"],
             ]),
             solution=(
                 "Cztery filary. (1) NAZEWNICTWO i KATALOG: jedna KONWENCJA nazw tabel i miar, "
                 "SPIS/SŁOWNIK z opisem znaczenia, właścicielem i statusem — bez tego model staje "
                 "się nieczytelny niezależnie od jakości technicznej. (2) WERSJONOWANIE i HISTORIA "
                 "ZMIAN w repozytorium, publikacja przez proces, a nie „zapisz i wyślij”. (3) "
                 "TESTY: zestaw sprawdzeń REGRESJI na ustalonych danych — po każdej zmianie "
                 "PORÓWNANIE kluczowych WYNIKÓW z wzorcem; to jedyny sposób, by zauważyć, że "
                 "poprawka zepsuła inny raport. (4) PROCES: WŁAŚCICIEL modelu, PRZEGLĄD zmian i "
                 "ZATWIERDZANIE, regularne SPRZĄTANIE — USUWANIE miar NIEUŻYWANYCH (mierzone "
                 "faktycznym użyciem) i ARCHIWIZACJA starego. Zasada: model to produkt, nie "
                 "skrypt — im dłużej żyje, tym bardziej liczy się porządek, a nie spryt."
             ),
             expect="Konwencja nazw i słownik metryk, wersjonowanie, testy regresji, właściciel i sprzątanie nieużywanych."),

        Task(key="pbi-u-dane-w-czasie-rzeczywistym", domain="powerbi", difficulty=5,
             tags=["statyczna"],
             title="Power BI: pulpit ma pokazywać dane na bieżąco",
             prompt=(
                 "Biznes chce pulpit z danymi sprzed paru chwil. Opisz możliwe sposoby "
                 "dostarczania danych i cenę, którą trzeba przedstawić, zanim ktoś obieca "
                 "aktualność co do chwili."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["tryb", "import", "directquery", "zapytanie bezpośrednie", "strumieniow", "hybryd"],
                 ["opóźnien", "opoznien", "sekund", "czas", "częstotliwośc", "czestotliwosc", "interwał", "interwal"],
                 ["obciążen", "obciazen", "wydajnośc", "wydajnosc", "limit platformy", "koszt"],
                 ["podsumowan", "wyciąg", "wyciag", "bufor", "próbkowan", "probkowan", "hybryd"],
                 ["kompromis", "wybór", "wybor", "kosztem", "ogranicz", "nie da się", "nie da sie", "świadom", "swiadom"],
             ]),
             solution=(
                 "Trzy tryby i każdy ma inną cenę. IMPORT: dane są kopiowane, zapytania szybkie, "
                 "ale OPÓŹNIENIE wynosi od minut do godzin i rośnie z rozmiarem. ZAPYTANIE "
                 "BEZPOŚREDNIE: brak opóźnienia kopii, ale każde pytanie OBCIĄŻA ŹRÓDŁO, a "
                 "wydajność zależy od źródła i sieci — przy wielu użytkownikach i złożonych "
                 "miarach staje się to wąskim gardłem. STRUMIENIOWANIE: dane płyną na bieżąco, "
                 "ale tylko dla prostych agregatów i małych objętości, bez historii i z "
                 "ograniczeniami. Hybryda: szczegóły w IMPORT, świeże podsumowania w "
                 "ZAPYTANIU BEZPOŚREDNIM, połączone relacją — dobry kompromis. Co trzeba "
                 "uczciwie powiedzieć biznesowi: „na żywo” oznacza realne KOSZTY (obciążenie "
                 "źródła, limity platformy, wyższy rachunek) i OGRANICZENIA (historia, złożone "
                 "miary, liczba odbiorców). Zwykle rozwiązaniem jest skrócenie INTERWAŁU i "
                 "AGREGACJE, nie strumień. Kluczowa decyzja: jaka FRESZOWOŚĆ naprawdę zmienia "
                 "decyzję biznesową."
             ),
             expect="Import, DirectQuery i strumień z różnym opóźnieniem i obciążeniem; hybryda i agregacje, świadomy koszt świeżości."),

        Task(key="pbi-v-dax-ignorowanie-filtru", domain="powerbi", difficulty=4,
             tags=["statyczna"],
             title="Power BI: udział procentowy liczony w złym mianowniku",
             prompt=(
                 "Miara udziału dzieli wartość przez sumę, ale po dodaniu podziału na kategorię "
                 "wynik wynosi zawsze sto procent. Wyjaśnij, dlaczego granica ulega zawężeniu i "
                 "jak uzyskać niezmienną podstawę odniesienia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zawęż", "zawez", "zwęż", "zwez", "nakład", "naklad", "zwęża", "zweza"],
                 ["usuń", "usun", "wyczysc", "wyczyść", "ignoruj", "all", "removefilters", "reset"],
                 ["mianownik", "całośc", "calosc", "całej tabeli", "calej tabeli", "globaln", "wszystkie kategori"],
                 ["licznik", "iloraz", "stosunek", "ta sama licz", "tę samą licz", "te sama licz"],
             ]),
             solution=(
                 "Licznik i mianownik reagują na ten sam KONTEKST: po podziale na kategorię "
                 "kontekst ZAWĘŻA się do jednej kategorii, więc mianownik jest równy licznikowi "
                 "i wynik to sto procent. Rozwiązanie: w mianowniku USUNĄĆ z kontekstu tę część, "
                 "która ma nie obowiązywać — wyczyścić filtry (całkowicie albo tylko z kolumny "
                 "kategorii) i dopiero policzyć sumę; wtedy mianownik jest stałą CAŁOŚCIĄ, a "
                 "licznik dalej reaguje na kategorię. Ważne szczegóły: usunięcie filtru z jednej "
                 "kolumny, a nie z całej tabeli, oraz policzenie mianownika w tej samej epoce "
                 "danych, inaczej wynik bywa lekko przekrzywiony. To samo dotyczy „udziału w "
                 "grupie produktów”: czyści się kategorię, ale zostawia filtr grupy."
             ),
             expect="Licznik i mianownik reagują na ten sam filtr; wyczyścić kontekst w mianowniku dla stałej całości."),

        Task(key="pbi-v-relacja-wiele-do-wielu", domain="powerbi", difficulty=4,
             tags=["statyczna"],
             title="Power BI: relacja wiele-do-wielu zawyża sumy",
             prompt=(
                 "Dwie tabele mają relację wiele-do-wielu i po jej dodaniu sumy się podwajają. "
                 "Wyjaśnij, dlaczego tak się dzieje, i jak zaprojektować model poprawnie."
             ),
             max_tokens=650,
             # F0524: relacja propaguje FILTRY, nie mnoży wierszy — zawyżenia
             # biorą się z nakładania (overlapping) członkostwa w grupach.
             evaluator=reject_specific_claim(must_have([
                 ["propag", "filtr", "przepływ", "przeplyw", "przenos"],
                 ["nakład", "naklad", "overlapping", "overlap", "nieaddytywn", "wspóln",
                  "wspoln", "grup"],
                 ["unikaln", "jeden wiersz", "klucz", "brak powtórzeń", "brak powtorzen"],
                 ["tabela pośrednicząc", "tabela posredniczac", "most", "mostk", "bridge",
                  "alokacj", "reguła podziału", "regula podzialu", "normalizacj"],
                 ["agregacj", "najpierw podsumuj", "grupowan", "ziarn"],
             ]), ["wiersze są mnożone", "wiersze sa mnozone", "mnożenie wierszy",
                   "mnozenie wierszy", "join mnoży", "join mnozy", "złączenie mnoży",
                   "zlaczenie mnozy", "fizyczne wiersze się mnożą", "fizyczne wiersze sie mnoza"]),
             solution=(
                 "Relacja w Power BI PROPAGUJE FILTRY, a nie mnoży fizycznych wierszy: kwoty "
                 "NAKŁADAJĄ się przez wspólne członkostwo w grupach (overlapping), więc sumy "
                 "są NIEADDYTYWNE bez duplikowania wierszy w ich własnej komórce. To co innego "
                 "niż duplikacja w JOIN-ie przed modelem. Właściwy model to UNIKALNY klucz w "
                 "tabeli wymiaru i relacja jeden-do-wielu do faktów. Gdy dane naprawdę mają "
                 "wiele-do-wiele, rozwiązania: (1) TABELA POŚREDNICZĄCA (most) z jedną kategorią "
                 "na wiersz, (2) REGUŁA ALOKACJI (podziału kwoty między grupy), (3) NAJPIERW "
                 "PODSUMOWAĆ (AGREGACJA po właściwym ZIARNIE z GRUPOWANIEM) i dopiero potem "
                 "wiązać. Zasada: sumować fakty po ich własnym ziarnie, a wymiary trzymać bez "
                 "duplikatów."
             ),
             expect="Wiele-do-wiele mnoży wiersze przy sumowaniu; unikalny wymiar i relacja jeden-do-wielu, tabela pośrednicząca."),

        Task(key="pbi-v-filtry-strony", domain="powerbi", difficulty=4,
             tags=["statyczna"],
             title="Power BI: filtr strony działa inaczej niż filtr wizualizacji",
             prompt=(
                 "Ten sam filtr ustawiony w innym miejscu daje różne wyniki w kartach "
                 "zbiorczych. Wyjaśnij, jak warstwy ograniczeń się przenikają i jak "
                 "zaprojektować raport, by liczby się zgadzały."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wizualizacj", "stron", "zasięg", "zasieg", "poziom raportu"],
                 ["nakład", "naklad", "przecin", "częśc wspóln", "czesc wspoln", "wspóln", "wspolna"],
                 ["kart", "agregacj", "liczona na"],
                 ["dokumentacj", "spójnośc testem", "spojnosc testem", "porównan liczb", "porownan liczb"],
             ]),
             solution=(
                 "Filtry nakładają się WARSTWOWO: raport, potem STRONA, potem WIZUALIZACJA — "
                 "każdy zawęża to, co robił poprzedni. Karta podsumowania zwykle NIE ma filtra "
                 "wizualizacji, więc pokazuje wynik szerszy niż tabela obok, gdzie filtr jest "
                 "nałożony — stąd rozbieżność. Projektowanie: (1) trzymać filtry na POZIOMIE "
                 "STRONY (albo wyżej), gdy mają dotyczyć całości, a filtry wizualizacji tylko dla "
                 "wyjątków; (2) dokumentować, co gdzie filtruje; (3) sprawdzać spójność TESTEM: "
                 "te same liczby w różnych miejscach powinny pochodzić z tej samej definicji "
                 "MIARY i tego samego kontekstu; (4) pamiętać, że interakcja między wizualizacjami "
                 "(kliknięcie) też dokłada filtr. Zasada: im mniej poziomów filtrowania, tym "
                 "mniej niespodzianek."
             ),
             expect="Filtry nakładają się warstwowo raport–strona–wizualizacja; trzymać je na stronie i dokumentować."),

        Task(key="nuget-u-pakiet-wewnetrzny-standard", domain="nuget", difficulty=5,
             tags=["statyczna"],
             title="NuGet: każdy zespół inaczej buduje swoje biblioteki",
             prompt=(
                 "Piętnaście zespołów publikuje biblioteki i każda ma inny układ, inną wersję "
                 "i inne metadane. Opisz standard, który to porządkuje, i koszty jego "
                 "wprowadzenia."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["szablon", "standard", "konwencj", "jednol", "baza wspólna", "baza wspolna"],
                 ["metadan", "opis", "autor", "licencj", "znacznik", "tag", "repozytori", "adres"],
                 ["schemat", "semantyczn", "numeracj", "numeracja", "kiedy podnosi"],
                 ["weryfikacj", "walidacj", "sprawdzen", "potok", "pipeline", "automat", "blokuj"],
                 ["narzut", "opór", "opor", "migracj", "szkolen", "edukacj"],
             ]),
             solution=(
                 "Standard: JEDEN SZABLON projektu biblioteki (albo wspólna BAZA importowana), "
                 "KONWENCJA nazw pakietów i wersji, wymagane METADANE (OPIS, AUTOR, LICENCJA, "
                 "ZNACZNIKI, adres REPOZYTORIUM) oraz WERYFIKACJA w POTOKU, która BLOKUJE "
                 "publikację niezgodną ze standardem — bez tego standard jest życzeniem. Wersje "
                 "według SCHEMATU semantycznego z jasną regułą, kiedy podnosić którą część. "
                 "Koszty: NARZUT wdrożenia, OPÓR zespołów („u nas działa inaczej”), MIGRACJA "
                 "istniejących pakietów, CZAS i SZKOLENIA, a także utrzymanie samego szablonu. "
                 "Dlatego warto zacząć od tego, co daje natychmiastową korzyść (metadane, "
                 "wersjonowanie), a nie od rzeczy kosmetycznych; i mierzyć zgodność, żeby "
                 "wiedzieć, czy standard żyje. Standard ma sens tylko wtedy, gdy obniża koszt "
                 "konsumenta — inaczej jest biurokracją."
             ),
             expect="Wspólny szablon i konwencje, wymagane metadane, weryfikacja blokująca publikację; koszty wdrożenia i opór."),

        Task(key="orm-u-wspolbieznosc-optymistyczna", domain="orm", difficulty=5,
             tags=["statyczna"],
             title="ORM: dwie sesje nadpisują sobie zmiany",
             prompt=(
                 "Dwóch użytkowników edytuje ten sam rekord; zapis drugiego po cichu usuwa "
                 "zmiany pierwszego. Opisz mechanizm wykrywania takich kolizji i sposób "
                 "postępowania w aplikacji."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wersj", "licznik", "znacznik", "stempel", "timestamp", "rowversion"],
                 ["konflikt", "kolizj", "równoczesn", "rownoczesn", "rozjech"],
                 ["wyjątek", "wyjatek", "błąd", "blad", "zgłoś", "zglos", "odrzuć", "odrzuc"],
                 ["nadpis", "ostatni", "wygra", "utrac", "zgub", "cich"],
                 ["scal", "połącz", "polacz", "porównaj", "porownaj", "pokaż różnice", "pokaz roznice", "odśwież", "odswiez"],
             ]),
             solution=(
                 "Potrzebny LICZNIK WERSJI (albo ZNACZNIK czasu) na encji, podnoszony przy "
                 "każdym zapisie. Warstwa dołącza go do warunku aktualizacji: jeśli wiersz zmienił "
                 "się od odczytu, aktualizacja dotknie zera rekordów i zostanie zgłoszony "
                 "WYJĄTEK KONFLIKTU. Bez tego obowiązuje „OSTATNI NADPISUJE” i zmiany pierwszego "
                 "użytkownika GINĄ po cichu. W aplikacji trzeba to obsłużyć: pokazać KOMUNIKAT, "
                 "ODŚWIEŻYĆ dane, pokazać RÓŻNICE i pozwolić SCALIĆ ręcznie — albo świadomie "
                 "wybrać politykę „ostatni wygrywa”, ale jako decyzję, nie przypadek. Warianty: "
                 "blokada pesymistyczna (rezerwacja rekordu) — prostsza w rozumieniu, gorsza przy "
                 "długich edycjach i braku cierpliwości użytkowników; przy operacjach bezstanowych "
                 "wystarczy warunek na oczekiwaną wartość pola."
             ),
             expect="Licznik wersji w warunku aktualizacji wykrywa konflikt; obsłużyć komunikatem, różnicami i scalaniem."),

        Task(key="orm-u-warstwa-dostepu", domain="orm", difficulty=5,
             tags=["statyczna"],
             title="ORM: zapytania rozsiane po całej aplikacji",
             prompt=(
                 "Zapytania do bazy są budowane w kontrolerach, widokach i usługach, a reguły "
                 "dostępu powtarzają się nierówno. Opisz strukturę warstwy dostępu do danych i "
                 "sposób egzekwowania reguł."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["repozytori", "warstwa dostępu", "bram", "brama", "kontrakt", "usług", "uslug"],
                 ["jedno miejsce", "jednym miejscu", "centraln", "wspóln", "wspoln", "skupion", "zebra"],
                 ["ograniczen", "uprawnie", "warunek dostępu", "filtr uprawnien", "zakres dzierzawcy"],
                 ["atrap", "mock", "bez bazy", "izolacj"],
                 ["zapytań", "zapytan", "sql", "generowan", "optymalizacj", "plan", "wydajnośc", "wydajnosc"],
             ]),
             solution=(
                 "Struktura: KONTRAKT dostępu (REPOZYTORIUM/ BRAMA/ USŁUGA) w jednym miejscu dla "
                 "każdego obszaru danych, a warstwy wyżej nie budują zapytań same. Zysk: REGUŁY "
                 "(filtr uprawnień, zakres dzierżawcy, warunki biznesowe) są w JEDNYM miejscu i "
                 "trudno je ominąć, zapytania można OPTYMALIZOWAĆ i mierzyć PLAN, a TESTY "
                 "podstawiają ATRAPĘ i nie potrzebują bazy. Zagrożenia: warstwa staje się "
                 "„boskim obiektem” z setką metod — dzielić według obszarów zastosowania, nie "
                 "według tabel; wyciekanie typów trwałości do warstw wyższych — zwracać modele "
                 "odczytu; oraz pokusa omijania jej „bo tu wygodniej”, na którą lekarstwem jest "
                 "konwencja i przegląd. Reguły bezpieczeństwa najlepiej egzekwować DWA razy: w "
                 "warstwie (czytelnie) i w bazie (twardo), bo aplikacja nie jest jedynym klientem."
             ),
             expect="Kontrakt dostępu w jednym miejscu, reguły scentralizowane, testy na atrapach; dzielić po zastosowaniu, nie tabeli."),

        Task(key="pbi-u-dostep-i-udostepnianie", domain="powerbi", difficulty=5,
             tags=["statyczna"],
             title="Power BI: raporty krążą poza kontrolą",
             prompt=(
                 "Raporty są udostępniane różnymi kanałami i część zawiera dane, których odbiorcy "
                 "nie powinni widzieć. Opisz model upowszechniania raportów i jego zabezpieczenia."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["grupy", "obszar", "przestrzeń", "przestrzen", "workspace", "katalog", "publikacj"],
                 ["rol", "uprawnie", "dostęp", "dostep", "przypisan", "odbiorc", "najmniejsz", "least"],
                 ["udostępnien", "udostepnien", "link", "eksport", "pobran", "pobierz", "wyciąg", "wyciag"],
                 ["wygas", "termin", "odśwież", "odswiez", "przegląd", "przeglad", "okresow", "cykliczn"],
                 ["dane wrażliw", "dane wrazliw", "maskowan", "ogranicz", "polityk", "etykiet", "klasyfikacj"],
             ]),
             solution=(
                 "Podstawa: raporty publikowane w OBSZARACH ROBOCZYCH o jasnym przeznaczeniu, a "
                 "dostęp nadawany przez GRUPY i ROLE, nie przez pojedyncze osoby i nie przez "
                 "swobodne UDOSTĘPNIANIE linków — linki i EKSPORTY omijają kontrolę i wychodzą "
                 "poza system. Ograniczenia: wyłączyć lub zawęzić EKSPORT i POBieranie tam, gdzie "
                 "dane są WRAŻLIWE; stosować POLITYKI ochrony informacji i ETYKIETY klasyfikacji; "
                 "ograniczenia na poziomie WIERSZY dla tych samych raportów dla różnych odbiorców. "
                 "Proces: każdy dostęp ma ODBIORCĘ i podstawę, przegląd uprawnień jest OKRESOWY "
                 "(wygasające dostępy działają lepiej niż „na zawsze”), a raporty nieaktualne są "
                 "WYCOFYWANE. Na końcu: świadomość użytkowników, bo największym wyciekiem jest "
                 "zrzut ekranu — dlatego dane w raporcie powinny być minimalne, a nie „bo może "
                 "się przyda”."
             ),
             expect="Obszary robocze i role przez grupy, ograniczenie linków i eksportu, polityki wrażliwości, cykliczny przegląd."),
    ]
    register(zadania)
