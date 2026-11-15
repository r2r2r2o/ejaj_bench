"""Etap 28 — partia 10e/1: msbuild, mvvm, nhibernate (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═══════════════════════════════════════════════════════════════════ MSBUILD H ══
        Task(key="msbuild-h-kolejnosc-eval", domain="msbuild", difficulty=3,
             tags=["edge", "statyczna"],
             title="MSBuild: właściwość ma inną wartość, niż wynika z pliku",
             prompt=(
                 "W pliku projektu właściwość jest ustawiona na konkretną wartość, a podczas "
                 "budowania przyjmuje inną. Wyjaśnij, w jakiej kolejności czytane są definicje, "
                 "i jak sprawdzić, skąd pochodzi wartość."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["import", "importowan", "włączan", "wlaczan", "dołączan", "dolaczan", "kolejnośc", "kolejnosc"],
                 ["nadpisan", "nadpisuj", "późniejsz", "pozniejsz", "wygrywa", "ostatni"],
                 ["obraz", "diagnostyk", "dziennik", "log", "szczegółow", "szczegolow", "verbos"],
                 ["katalog", "wyżej", "wyzej", "nadrzędn", "nadrzedn", "dziedzicz", "wspóln", "wspoln"],
             ]),
             solution=(
                 "Plik jest czytany liniowo, a IMPORTY włączają kolejne pliki w miejscu "
                 "wystąpienia, więc definicja PÓŹNIEJSZA NADPISUJE wcześniejszą — także ta z "
                 "pliku wspólnego w katalogu WYŻEJ, jeśli jest importowany po tobie. Dlatego "
                 "wartość „z pliku” bywa przesłonięta. Jak sprawdzić: uruchomić budowanie z "
                 "pełnym DZIENNIKIEM diagnostycznym — pokazuje, gdzie i jaka wartość została "
                 "przypisana; dodatkowo wypisać wartość w celu diagnostycznym. Praktyka: "
                 "ustawienia globalne w plikach dziedziczonych z KATALOGU NADRZĘDNEGO, a lokalne "
                 "tylko nadpisania z komentarzem, dlaczego."
             ),
             expect="Importy włączane w miejscu, późniejsze nadpisują; dziennik diagnostyczny i pliki z katalogu wyżej."),

        Task(key="msbuild-h-target-nie-uruchamia-sie", domain="msbuild", difficulty=3,
             tags=["edge", "statyczna"],
             title="MSBuild: nowy cel nigdy nie zostaje wywołany",
             prompt=(
                 "Dodano cel z zadaniem kopiowania, ale podczas budowania nic się nie dzieje i "
                 "nie ma błędu. Wyjaśnij, jak system wie, co i kiedy uruchomić, i jak wpiąć "
                 "nowy krok."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["punkt", "hook", "beforetargets", "aftertargets", "zależnośc", "zaleznosc", "wpięt", "wpiet"],
                 ["cel główn", "cel glown", "domyśln", "domysln", "build", "default", "kolejnośc", "kolejnosc"],
                 ["warunek", "condition", "wykonuje się", "wykonuje sie", "pomij", "pomijan", "wejście", "wejscie", "wyjście"],
                 ["wywoł", "wywol", "lista", "zadanie", "depends", "uruchom"],
             ]),
             solution=(
                 "Cele nie uruchamiają się same — wykonuje się CEL GŁÓWNY (zwykle budowanie), a "
                 "on pociąga zależności. Nowy cel trzeba WPIĄĆ w istniejący łańcuch: przez "
                 "zależność (depends) albo przez PUNKTY zaczepienia przed/po wskazanym celu "
                 "(beforetargets/aftertargets). Drugi powód ciszy: WARUNEK celu albo "
                 "porównanie WEJŚĆ i WYJŚĆ mówi, że nic nie trzeba robić (przyrostowość), więc "
                 "zadanie jest POMIJANE bez błędu. Diagnostyka: wypisać kolejność wykonywanych "
                 "celów w dzienniku i sprawdzić, czy twój cel w ogóle jest WYWOŁANY. Trzecia "
                 "przyczyna: cel istnieje w pliku, który nie jest importowany."
             ),
             expect="Cele uruchamia cel główny; wpiąć przez depends/beforetargets, sprawdzić warunek i przyrostowość."),

        Task(key="msbuild-h-konfiguracja-warunkowa", domain="msbuild", difficulty=3,
             tags=["edge", "statyczna"],
             title="MSBuild: pliki wychodzą w złym katalogu po zmianie konfiguracji",
             prompt=(
                 "Projekt buduje się poprawnie w jednym trybie, a w innym wynik trafia do "
                 "niewłaściwego miejsca. Wyjaśnij, gdzie zwykle leży przyczyna, i jak to "
                 "uporządkować."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["warunk", "condition", "konfiguracj", "debug", "release", "if"],
                 ["ścieżk", "sciezk", "katalog", "wyjści", "wyjsci", "output", "artyfakt"],
                 ["właściwośc", "wlasciwosc", "property", "zmienn", "wynik", "pochodn", "złożon", "zlozon"],
                 ["jedno miejsce", "jednym miejscu", "wspóln", "wspoln", "powielon", "duplikacj", "rozjazd", "ryzyko"],
             ]),
             solution=(
                 "Przyczyna bywa dwojaka: (1) WARUNEK obejmuje tylko jedną KONFIGURACJĘ, więc w "
                 "drugiej ścieżka zostaje domyślna; (2) ŚCIEŻKA WYJŚCIOWA jest budowana z "
                 "WŁAŚCIWOŚCI, która w jednej konfiguracji jest ustawiona, a w drugiej pusta — "
                 "sklejenie daje katalog nieoczekiwany. Uporządkowanie: wyliczać ścieżki w "
                 "JEDNYM miejscu z jawnych składników, unikać WARUNKÓW rozsianych po plikach, a "
                 "wartości zależne od konfiguracji definiować razem, obok siebie. Dodatkowo "
                 "warto wypisać wynikową ścieżkę w dzienniku, bo POWIELONA definicja w dwóch "
                 "plikach to niemal gwarantowany ROZJAZD przy następnej zmianie."
             ),
             expect="Warunek pokrywa jedną konfigurację albo właściwość jest pusta; liczyć ścieżki w jednym miejscu."),

        # ═══════════════════════════════════════════════════════════════════ MSBUILD V ══
        Task(key="msbuild-v-import-warunkowy", domain="msbuild", difficulty=4,
             tags=["statyczna"],
             title="MSBuild: import działa lokalnie, a psuje budowanie na serwerze",
             prompt=(
                 "Projekt dołącza definicje z katalogu użytkownika; lokalnie wszystko działa, na "
                 "serwerze budowanie się wywala. Wyjaśnij, dlaczego to ryzykowne, i jak "
                 "zaprojektować konfigurację przenośną."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["ścieżk", "sciezk", "bezwzględn", "bezwzgledn", "absolutn", "profil", "domow", "dysk lokalny"],
                 ["brak pliku", "nie istnieje", "nie ma pliku", "błąd importu", "blad importu", "przerywa import"],
                 ["warunk", "condition", "istnieje", "exists", "opcjonaln", "sprawdź", "sprawdz"],
                 ["względn", "wzgledn", "repozytori", "korzeń", "korzen", "zmienn", "środowisk", "srodowisk"],
             ]),
             solution=(
                 "Import z BEZWZGLĘDNĄ ŚCIEŻKĄ (katalog PROFILU, dysk lokalny) zakłada maszynę "
                 "autora. Na serwerze plik NIE ISTNIEJE, a import bez WARUNKU przerywa "
                 "budowanie BŁĘDEM, zanim cokolwiek się zbuduje. Projekt przenośny: ścieżki "
                 "WZGLĘDNE od pliku projektu albo od KORZENIA repozytorium, a importy zewnętrzne "
                 "ZAWSZE warunkowe (sprawdzanie istnienia) — wtedy brak pliku nie zabija "
                 "budowania. Ustawienia osobiste wynosi się do pliku lokalnego, który nie jest "
                 "wersjonowany, a wartości zależne od maszyny podaje się przez ZMIENNE "
                 "ŚRODOWISKA. Dodatkowo warto uruchamiać budowanie w czystym środowisku w "
                 "procesie ciągłej integracji, bo to jedyny sposób, by takie zależności wykryć "
                 "przed wdrożeniem."
             ),
             expect="Bezwzględna ścieżka nie istnieje na serwerze i przerywa import; ścieżki względne i import warunkowy."),

        Task(key="msbuild-v-rownolegle-budowanie", domain="msbuild", difficulty=4,
             tags=["statyczna"],
             title="MSBuild: równoległe budowanie daje losowe błędy plików",
             prompt=(
                 "Po włączeniu budowania jednoczesnego projekty czasem nie widzą plików "
                 "utworzonych przez innych, a błędy pojawiają się losowo. Wyjaśnij przyczynę "
                 "i jak opisać powiązania między projektami."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["równoległ", "rownolegl", "parallel", "wielu naraz", "w tym samym czasie", "wąt"],
                 ["zależnośc", "zaleznos", "kolejnośc", "kolejnosc", "dependency", "kolejkowan"],
                 ["generowan", "wygener", "wyjści", "wyjsci", "artefakt", "wyjście", "wyjscie"],
                 ["deklaracj", "jawn", "projectreference", "referencj", "wskaz", "zbuduj najpierw", "przed"],
             ]),
             solution=(
                 "Budowanie RÓWNOLEGŁE uruchamia projekty jednocześnie, więc jeśli jeden "
                 "potrzebuje WYJŚCIA drugiego, a ZALEŻNOŚĆ nie jest zadeklarowana, wynik zależy "
                 "od tego, który zdąży — stąd LOSOWE błędy. Kolejność musi być JAWNA: "
                 "deklaracja referencji projektu powoduje, że zależność jest budowana NAJPIERW, "
                 "a jeśli plik jest GENEROWANY przez cel, trzeba dodatkowo opisać, że cel "
                 "zależy od tego wyjścia. Sprawdzenie: budowanie z jednym wątkiem ukrywa "
                 "problem, więc testować równolegle w CI — to wykrywa brakujące deklaracje. "
                 "Druga klasa problemów to współdzielone pliki pośrednie, które trzeba rozdzielić "
                 "per projekt."
             ),
             expect="Brak zadeklarowanej kolejności przy równoległości; jawne referencje projektu i zależność celu od wyjścia."),

        Task(key="msbuild-v-przyrostowosc-budowania", domain="msbuild", difficulty=4,
             tags=["statyczna"],
             title="MSBuild: budowanie przebudowuje wszystko przy każdej zmianie",
             prompt=(
                 "Nawet drobna zmiana powoduje pełną przebudowę wszystkich projektów. Wyjaśnij, "
                 "na jakiej podstawie system decyduje o pominięciu kroku, i co psuje tę "
                 "decyzję."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wejści", "wejsci", "wyjści", "wyjsci", "znacznik", "czas", "nowsz", "starsz"],
                 ["pomini", "pomin", "przyrost", "inkrementaln", "pominąć", "pominac", "pominąc"],
                 ["znacznik czasu", "znacznik", "czas modyfikacj", "data", "etykiet", "regenerowan"],
                 ["cel", "zadanie", "generuje", "nadpisuj", "zawsze nowy", "kopiuj", "nieaktualn"],
             ]),
             solution=(
                 "Decyzja opiera się na porównaniu WEJŚĆ i WYJŚĆ: jeśli każde wyjście jest "
                 "NOWSZE niż wszystkie wejścia, krok jest POMIJANY (przyrostowość). Pełna "
                 "przebudowa bierze się stąd, że któryś WYJŚCIE jest odświeżane za każdym "
                 "razem — np. GENEROWANY plik z nowym ZNACZNIKIEM CZASU, kopiowanie nadpisujące "
                 "wynik, albo cel bez zadeklarowanych wejść, więc uznawany za zawsze "
                 "NIEAKTUALNY. Do tego dochodzi: nadpisywanie tego samego pliku przez dwa cele, "
                 "zmiana czasu systemowego i katalogi pośrednie kasowane przez inne narzędzie. "
                 "Naprawa: dokładnie zadeklarować wejścia i wyjścia, nie ruszać plików bez "
                 "zmiany treści, unikać generowania „na wszelki wypadek” i rozdzielić katalogi "
                 "pośrednie per projekt."
             ),
             expect="Porównanie znaczników czasu wejść i wyjść; wyjście odświeżane co krok albo brak deklaracji wejść."),

        # ═══════════════════════════════════════════════════════════════════ MSBUILD U ══
        Task(key="msbuild-u-struktura-rozwiazania", domain="msbuild", difficulty=5,
             tags=["statyczna"],
             title="MSBuild: dwadzieścia projektów i każdy z własną kopią ustawień",
             prompt=(
                 "Rozwiązanie ma wiele projektów, a ustawienia kompilacji są w każdym z osobna i "
                 "rozjeżdżają się. Zaproponuj strukturę plików i wskaż, co jest trudne przy jej "
                 "utrzymaniu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wspóln", "wspoln", "centraln", "baz", "import", "dziedzicz", "directory.build"],
                 ["nadpisan", "nadpisuj", "różnic", "roznic", "lokaln", "wyjątk", "wyjatk"],
                 ["wersj", "pakiet", "zależnośc", "zaleznos", "spójn", "spojn", "jedno miejsce", "centraln"],
                 ["przejrzyst", "przejrzystosc", "czytelnośc", "czytelnosc", "ukryt", "magia", "trudn", "know"],
             ]),
             solution=(
                 "Struktura: JEDEN plik wspólny w katalogu nadrzędnym (albo centralne zarządzanie "
                 "pakietami), który ustawia kompilator, wersję języka, katalogi wyjściowe i "
                 "WERSJE PAKIETÓW; projekty dziedziczą to automatycznie i zawierają tylko "
                 "NADPISANIA uzasadnione specyfiką. Trudności: (1) UKRYTA MAGIA — nowy "
                 "członek zespołu nie widzi w pliku projektu, skąd bierze się ustawienie, więc "
                 "potrzebne dokumentacja i konwencja nazw; (2) POKUSA WYJĄTKÓW — każde "
                 "nadpisanie osłabia spójność i z czasem wraca chaos, więc trzeba reguły, kiedy "
                 "wolno; (3) sprzężenie wszystkich projektów z jednym plikiem oznacza, że jego "
                 "zmiana dotyka całości — wymaga przeglądu i testu całego rozwiązania; (4) "
                 "NARZĘDZIA zewnętrzne i generatory czasem nie rozumieją importów pośrednich. "
                 "Bilans: korzyść (jedno miejsce prawdy) jest duża, ale tylko przy dyscyplinie i "
                 "PRZEJRZYSTOŚCI, bo inaczej zamieniasz powielenie na nieodgadywalne zachowanie."
             ),
             expect="Wspólny plik bazowy i centralne wersje, nadpisania tylko uzasadnione; koszt to ukrycie i sprzężenie."),

        # ═══════════════════════════════════════════════════════════════════════ MVVM H ══
        Task(key="mvvm-h-powiadomienie-brak", domain="mvvm", difficulty=3,
             tags=["edge", "statyczna"],
             title="MVVM: pole zmienia wartość, a widok się nie odświeża",
             prompt=(
                 "Przycisk zmienia właściwość w modelu widoku, ale interfejs pokazuje starą "
                 "wartość. Wyjaśnij, jak działa powiadamianie o zmianie i czego brakuje."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["powiadomien", "notyfikacj", "zdarzen", "event", "propertychanged", "sygnał", "sygnal"],
                 ["nazw", "nazwa właściwoś", "nazwa wlasciwos", "identyfikator", "klucz", "string"],
                 ["setter", "ustawiani", "przypisan", "przypisanie", "wywołaj", "wywolaj", "podniesienie"],
                 ["wiązani", "wiazani", "binding", "dwukierunk", "tryb", "odbiorca", "nasłuchuje", "nasluchuje"],
             ]),
             solution=(
                 "Widok nie czyta wartości w kółko — nasłuchuje POWIADOMIENIA o zmianie "
                 "(zdarzenia właściwości), a w nim dostaje NAZWĘ właściwości, której dotyczy. Brak "
                 "odświeżenia oznacza, że powiadomienie nie zostało PODNIESIONE albo podano w nim "
                 "inną NAZWĘ niż ta, do której przywiązany jest widok. Typowe przyczyny: SETTER "
                 "przypisuje pole bez wywołania powiadomienia; powiadomienie jest w innym miejscu "
                 "niż zmiana; nazwa pochodzi z literału i rozjechała się przy zmianie nazwy "
                 "właściwości. Wiązanie dwukierunkowe działa tylko wtedy, gdy oba końce "
                 "uczestniczą — model widoku musi być OBSERWOWANY, a kolekcja dodatkowo "
                 "powiadamiać o zmianach zawartości."
             ),
             expect="Powiadomienie z nazwą właściwości; brak podniesienia albo niezgodna nazwa psuje odświeżenie."),

        Task(key="mvvm-h-kolekcja-nowa", domain="mvvm", difficulty=3,
             tags=["edge", "statyczna"],
             title="MVVM: lista w interfejsie nie reaguje na dodane elementy",
             prompt=(
                 "Po dodaniu elementów do kolekcji w modelu widoku lista na ekranie pozostaje "
                 "bez zmian, choć inne pola aktualizują się poprawnie. Wyjaśnij, jaki wymóg "
                 "musi spełniać kolekcja."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["obserwowaln", "observable", "powiadamia", "notyfikacj", "zawiadam", "zmian zawartości", "zmian zawartosci"],
                 ["podmian", "nowa kolekcj", "nowa lista", "przypisan", "cał", "cala", "wymien"],
                 ["zawartość", "zawartosc", "dodani", "usunięci", "usunieci", "element"],
                 ["powiadomien", "właściwośc kolekcj", "wlasciwosc kolekcj", "propertychanged", "zgłoś", "zglos"],
             ]),
             solution=(
                 "Widok przywiązuje się do kolekcji raz i nasłuchuje POWIADOMIEŃ O ZMIANIE "
                 "ZAWARTOŚCI — zwykła lista ich nie wysyła, więc DODANIE i USUNIĘCIE elementu "
                 "jest niewidoczne. Kolekcja musi być OBSERWOWALNA. Drugi, częstszy błąd: kod "
                 "tworzy NOWĄ listę i PRZYPISUJE ją do właściwości, licząc na odświeżenie — to "
                 "zadziała tylko wtedy, gdy właściwość też POWIADOMI o zmianie, a przy "
                 "jednokierunkowym wiązaniu widok zostaje przy starej instancji. Zasada: kolekcję "
                 "tworzy się raz i modyfikuje jej ZAWARTOŚĆ; podmiana całości wymaga "
                 "powiadomienia o zmianie właściwości i zdarza się rzadko."
             ),
             expect="Kolekcja musi powiadamiać o zmianie zawartości; podmiana na nową listę wymaga powiadomienia."),

        # ═══════════════════════════════════════════════════════════════════════ MVVM V ══
        Task(key="mvvm-v-polecenie-nieaktywne", domain="mvvm", difficulty=4,
             tags=["statyczna"],
             title="MVVM: przycisk pozostaje nieaktywny, choć warunek już spełniony",
             prompt=(
                 "Przycisk jest aktywny tylko przy spełnionym warunku; warunek zmienia się, a "
                 "przycisk zostaje zablokowany. Wyjaśnij, co trzeba powiadomić i dlaczego to "
                 "częsty błąd."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["można wykon", "mozna wykon", "canexecute", "warunek", "dostępnośc", "dostepnosc"],
                 ["odśwież", "odswiez", "ponown", "sprawdz", "reewaluacj", "przelicz", "zapytaj"],
                 ["powiadomien", "event", "zdarzen", "podnies", "zgłoś", "zglos", "sygnał", "sygnal"],
                 ["nie śledzi", "nie sledzi", "sam nie wie", "nie zna", "trzeba jawnie", "ręczn", "reczn", "brak automat"],
             ]),
             solution=(
                 "Polecenie nie śledzi właściwości samo — o dostępności decyduje metoda WARUNKU "
                 "(canExecute), ale system pyta ją wtedy, gdy coś go o tym POWIADOMI. Po zmianie "
                 "właściwości, od której zależy warunek, trzeba JAWNIE zażądać ODŚWIEŻENIA stanu "
                 "polecenia (podnieść jego zdarzenie zmiany). To częsty błąd, bo wizualnie "
                 "„przycisk sam się zepsół”, a działa tu zasada: brak powiadomienia = brak "
                 "reewaluacji. Rozwiązania: podnosić powiadomienie w setterze właściwości, od "
                 "której zależy warunek; używać polecenia, które przyjmuje dodatkowe warunki i "
                 "nasłuchuje zmian — albo wprost odświeżać wszystkie polecenia po operacji, która "
                 "zmienia wiele właściwości naraz (kosztem prostoty)."
             ),
             expect="canExecute pytane tylko po powiadomieniu; jawnie odświeżać stan polecenia w setterze."),

        Task(key="mvvm-v-walidacja-formularza", domain="mvvm", difficulty=4,
             tags=["statyczna"],
             title="MVVM: walidacja blokuje zapis, ale użytkownik nie wie dlaczego",
             prompt=(
                 "Ekran nie pozwala zapisać, a żadne pole nie jest wskazane jako wadliwe. "
                 "Wyjaśnij, jak zbudować sprawdzanie poprawności, żeby stan i komunikat były "
                 "spójne z tym, co widzi użytkownik."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["reguł", "regul", "walidator", "warunek poprawnoś", "warunek poprawnos", "ograniczen"],
                 ["błąd na polu", "blad na polu", "wskazanie pola", "opis błędu", "opis bledu", "informacj zwrotn"],
                 ["zbiorcz", "zbiorcz", "podsum", "agregacj", "wszystkie błędy", "wszystkie bledy", "lista"],
                 ["to samo źródło", "to samo zrodlo", "jedno źródło", "jedno zrodlo", "duplikacj", "rozjazd"],
             ]),
             solution=(
                 "Stan „nie można zapisać” musi wynikać z TYCH SAMYCH REGUŁ, które produkują "
                 "KOMUNIKATY — jedno źródło prawdy: Wskazanie Pola i OPIS BŁĘDU płyną z tej "
                 "samej reguły, co blokada. Gdy dostępność przycisku liczy się osobnym "
                 "warunkiem, a komunikaty z innego zestawu reguł, powstaje ROZJAZD: blokada bez "
                 "wskazania pola i użytkownik nie wie, co poprawić. Budowa: (1) reguły "
                 "przypisane do właściwości, z komunikatem i identyfikatorem pola; (2) stan "
                 "formularza jako AGREGACJA wyników tych reguł — zbiorcza lista BŁĘDÓW, z której "
                 "wynika zarówno blokada, jak i podsumowanie; (3) walidacja przy zmianie i przy "
                 "próbie zapisu, bez duplikowania warunków w różnych warstwach. Dodatkowo: "
                 "komunikat ma mówić, JAK poprawić, a nie tylko że jest źle, i nie może znikać "
                 "przy każdym odświeżeniu listy."
             ),
             expect="Jedno źródło reguł dla dostępności i komunikatów; agregacja błędów i wskazanie pola."),

        Task(key="mvvm-v-komunikacja-okien", domain="mvvm", difficulty=4,
             tags=["statyczna"],
             title="MVVM: model widoku otwiera okno i nie da się go przetestować",
             prompt=(
                 "Warstwa prezentacji tworzy okno bezpośrednio, przez co testy wymagają "
                 "uruchomionego ekranu. Wyjaśnij, na czym polega złamanie wzorca, i jak "
                 "zorganizować komunikację bez tej zależności."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["klasa widoku", "typ widoku", "warstwa widoku", "okno dialogow", "powiąż", "powiaz"],
                 ["jednostkow", "atrap", "mock", "podstaw", "bez interfejsu", "izolacj", "bez ekranu"],
                 ["usług", "serwis", "abstrakcj", "interfejs pośred", "interfejs posred", "kontrakt", "wstrzykiwan", "wstrzykniec"],
                 ["zdarzen", "powiadomien", "komunikat", "żądanie", "zadanie", "sygnał", "sygnal", "reakcja widoku"],
             ]),
             solution=(
                 "Model widoku, który tworzy WIDOK (albo odwołuje się do klasy okna), ma "
                 "BEZPOŚREDNIĄ ZALEŻNOŚĆ od interfejsu — nie da się go uruchomić w TEŚCIE "
                 "JEDNOSTKOWYM bez całego środowiska, a MOCK jest niemożliwy bez kompromisów. "
                 "Rozwiązanie: model widoku ogłasza ZDARZENIE albo woła ABSTRAKCYJNĄ USŁUGĘ "
                 "(interfejs/kontrakt), a warstwa widoku SUBKSKRYBUJE je i sama otwiera okno. "
                 "Model nie wie, że istnieje okno — wie tylko, że „ktoś powinien zareagować”. "
                 "Wtedy test podstawia ATRAPĘ usługi i sprawdza, CZY żądanie zostało zgłoszone. "
                 "Zasada ogólna: model widoku nie może znać typów z warstwy prezentacji; wszystko "
                 "co dotyczy okien, nawigacji i okien dialogowych wychodzi przez kontrakt "
                 "WSTRZYKIWANY z zewnątrz."
             ),
             expect="Model widoku nie może tworzyć widoku; zdarzenie lub abstrakcyjna usługa, widok reaguje i test podstawia atrapę."),

        # ═══════════════════════════════════════════════════════════════════════ MVVM U ══
        Task(key="mvvm-u-stan-wielu-ekranow", domain="mvvm", difficulty=5,
             tags=["statyczna"],
             title="MVVM: ten sam stan na trzech ekranach rozjeżdża się",
             prompt=(
                 "Trzy ekrany pokazują te same dane i po edycji na jednym pozostałe pokazują "
                 "stare wartości. Opisz model wspólnego stanu i wskaż, co jest trudne przy jego "
                 "utrzymaniu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wspóln", "wspoln", "jeden model", "jedno źródło", "jedno zrodlo", "centraln", "stan"],
                 ["powiadomien", "obserwowaln", "subskrypcj", "nasłuch", "nasluch", "zdarzen", "reaktywn"],
                 ["kopi", "duplikacj", "przepisan", "własn kopia", "wlasn kopia", "niezależn", "niezalezn"],
                 ["cykl", "zakres", "zasięg", "zasieg", "czas życia", "czas zycia", "zwolnien", "odpinan", "wyciek"],
                 ["zapis", "walidacj", "spójn", "spojn", "transakcj", "konflikt", "kolejnośc", "kolejnosc"],
             ]),
             solution=(
                 "Potrzebny JEDEN wspólny model stanu, do którego wszystkie ekrany się "
                 "PRZYWIĄZUJĄ i który POWIADAMIA o zmianach — zamiast trzech KOPII danych "
                 "przepisywanych między ekranami. Trudności: (1) CZAS ŻYCIA — stan musi żyć "
                 "dłużej niż ekran, ale nie wiecznie; bez kontroli powstają WYCIEKI, bo ekrany "
                 "zostają w pamięci przez nieodpięte SUBSKRYPCJE; (2) SPÓJNOŚĆ ZAPISU — edycja "
                 "na jednym ekranie musi przejść WALIDACJĘ i trafić do źródła w jednym kroku, "
                 "inaczej pozostałe pokażą wersję pośrednią; (3) KOLEJNOŚĆ — dwa ekrany mogą "
                 "zmienić to samo pole niemal równocześnie, więc potrzebna reguła rozstrzygania "
                 "(ostatni wygrywa, blokada pola, wersja); (4) wielokrotne ODPINANIE i "
                 "PODPINANIE przy nawigacji musi być idempotentne. Zasada: stan ma jedno miejsce "
                 "prawdy, ekrany tylko go pokazują i zgłaszają intencje, a każdy widok dba o "
                 "odpięcie w swoim cyklu życia."
             ),
             expect="Jeden wspólny model z powiadomieniami; problemy z czasem życia, spójnością zapisu i kolejnością zmian."),

        # ═══════════════════════════════════════════════════════════════ NHIBERNATE H ══
        Task(key="nh-h-n-plus-jeden", domain="nhibernate", difficulty=3,
             tags=["edge", "statyczna"],
             title="NHibernate: ekran listy wykonuje setki zapytań",
             prompt=(
                 "Widok pokazujący listę z powiązanymi danymi generuje bardzo wiele zapytań — "
                 "po jednym na każdy element listy. Wyjaśnij mechanizm i podaj dwa sposoby "
                 "ograniczenia liczby zapytań."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["laz", "leniw", "lazy", "odroczon", "przy pierwszym", "przy dostępie"],
                 ["n+1", "po jednym", "osobn", "każdego elementu", "kazdego elementu", "petla", "pętla"],
                 ["zaciąg", "zaciag", "eager", "fetch", "join", "łączen", "laczen", "jednym zapytaniem"],
                 ["parti", "batch", "porcj", "wsad", "pakiet", "wielu naraz", "kilku zapytań"],
             ]),
             solution=(
                 "Powiązane dane są domyślnie ŁADOWANE LENIWIE: przy pierwszym DOSTĘPIE do "
                 "każdego elementu osobno, stąd wzorzec N+1 — jedno zapytanie na listę plus po "
                 "JEDNYM na KAŻDY element. Sposoby: (1) ZACIĄGNĄĆ powiązania jednym zapytaniem "
                 "(fetch/join) — albo kilkoma jawnie zadeklarowanymi, jeśli łączenie wielu "
                 "kolekcji naraz jest niedozwolone; (2) zgłaszać zapytania PARTIAMI (batch), "
                 "żeby ograniczyć liczbę rund. Dodatkowo: mierzyć liczbę zapytań, bo problem "
                 "nie widać w testach na małych danych; a przy stronicowaniu łączenie kolekcji "
                 "może ucinać wyniki — wtedy lepiej użyć dwóch kroków."
             ),
             expect="Leniste ładowanie daje N+1; zaciąganie przez fetch/join albo partie."),

        Task(key="nh-h-tozsamosci-obiektu", domain="nhibernate", difficulty=3,
             tags=["edge", "statyczna"],
             title="NHibernate: dwie zmienne wskazują ten sam wiersz, a obiekty są różne",
             prompt=(
                 "Dwa konteksty pobierają ten sam wiersz i zwracają różne instancje; porównanie "
                 "ich daje fałsz. Wyjaśnij, czym jest tożsamość encji w tej warstwie i jak je "
                 "porównywać."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["sesj", "session", "zakres", "scope", "jednostka pracy", "unit of work"],
                 ["jeden obiekt", "ta sama instancja", "mapa tożsamośc", "mapa tozsamosci", "keš", "kesz", "cache"],
                 ["identyfikator", "klucz główn", "klucz glown", "id", "równośc", "rownosc"],
                 ["równośc", "rownosc", "equals", "hashcode", "wartościow", "wartosciow"],
             ]),
             solution=(
                 "Tożsamość obiektu gwarantuje KONTEKST (SESJA): w obrębie jednej sesji ten sam "
                 "wiersz jest TĄ SAMĄ INSTANCJĄ, bo warstwa trzyma MAPĘ TOŻSAMOŚCI. Dwie różne "
                 "sesje to dwa niezależne konteksty, więc powstaną DWA OBIEKTY reprezentujące "
                 "jeden wiersz — i domyślne porównanie referencji zwróci fałsz. Zasady: encje "
                 "porównywać po KLUCZU GŁÓWNYM, definiując RÓWNOŚĆ i SKRÓT na podstawie "
                 "identyfikatora (z ostrożnością dla obiektów jeszcze niezapisanych), a nie po "
                 "referencji ani po wszystkich polach. Kolejna konsekwencja: zakres sesji "
                 "wyznacza granice spójności — poza nim dane mogą się różnić."
             ),
             expect="Tożsamość ważna w obrębie sesji; dwie sesje dają dwa obiekty. Porównywać po kluczu głównym."),

        Task(key="nh-h-aktualizacja-cala", domain="nhibernate", difficulty=3,
             tags=["edge", "statyczna"],
             title="NHibernate: zapis nadpisuje cudze zmiany bez ostrzeżenia",
             prompt=(
                 "Dwie osoby edytują ten sam rekord; zapis drugiej po cichu niszczy zmiany "
                 "pierwszej. Wyjaśnij, czego brakuje, i jak wykryć taką kolizję."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wersj", "wersjonowan", "licznik", "znacznik", "timestamp", "stempel"],
                 ["konflikt", "kolizj", "równoczesn", "rownoczesn", "sprawdź", "sprawdz"],
                 ["wyjątek", "wyjatek", "błąd", "blad", "zgłoś", "zglos", "poinformuj", "odrzuć", "odrzuc"],
                 ["ostateczn", "ostatni", "nadpis", "wygra", "zgub", "utrac"],
             ]),
             solution=(
                 "Brakuje KONTROLI WERSJI wiersza: każda encja powinna mieć LICZNIK WERSJI (albo "
                 "ZNACZNIK czasu), który rośnie przy każdym zapisie. Warstwa dołącza go do "
                 "warunku aktualizacji, więc jeśli wiersz zmienił się od czasu odczytu, zapis "
                 "dotknie zera rekordów i zostanie zgłoszony KONFLIKT (WYJĄTEK). Bez tego "
                 "obowiązuje zasada „ostatni NADPISUJE” i zmiany pierwszej osoby po cichu "
                 "GINĄ. W aplikacji trzeba to obsłużyć świadomie: pokazać KOMUNIKAT o konflikcie, "
                 "odświeżyć dane i pozwolić użytkownikowi scalić — albo zdecydować, że ostatni "
                 "wygrywa (świadomie, nie przypadkiem). Dla operacji bezstanowych zamiast "
                 "wersji wystarczy warunek na oczekiwaną wartość pola."
             ),
             expect="Brak licznika wersji; konflikt wykrywa się porównaniem wersji i zgłasza zamiast nadpisywać."),

        # ═══════════════════════════════════════════════════════════════ NHIBERNATE V ══
        Task(key="nh-v-lazy-po-sesji", domain="nhibernate", difficulty=4,
             tags=["statyczna"],
             title="NHibernate: po zamknięciu sesji dane powiązane są niedostępne",
             prompt=(
                 "Po zamknięciu sesji próba odczytu powiązanej kolekcji kończy się wyjątkiem. "
                 "Wyjaśnij, dlaczego obiekt nadal istnieje, a dane nie, i jak to rozwiązać "
                 "poprawnie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["laz", "leniw", "lazy", "odrocz", "proxy", "pełnomocnik", "pelnomocnik", "zaślepk", "zaslepk"],
                 ["sesj", "kontekst", "zamkni", "zamkniet", "rozłącz", "rozlacz", "poza"],
                 ["zaciąg", "zaciag", "fetch", "eager", "przed zamknięciem", "przed zamknieciem", "wczytaj"],
                 ["projekcj", "dto", "model widoku", "model odczytu", "tylko potrzebn", "tylko potrzebne"],
             ]),
             solution=(
                 "Obiekt w pamięci to PEŁNOMOCNIK (proxy) zamiast prawdziwej kolekcji: zna "
                 "identyfikator i czeka na SESJĘ, żeby dociągnąć dane. Po ZAMKNIĘCIU sesji nie "
                 "ma już kontekstu, więc odczyt kończy się WYJĄTKIEM — obiekt istnieje, dane nie. "
                 "Rozwiązania, w kolejności jakości: (1) PROJEKCJA na model odczytu z tylko "
                 "potrzebnymi polami — najlepsze, bo nie zależy od leniwego ładowania i nie "
                 "ciągnie grafów; (2) ZACIĄGNIĘCIE powiązań PRZED zamknięciem sesji (fetch); "
                 "(3) wydłużenie zakresu sesji do całego żądania, ale to tylko odsuwa problem i "
                 "grozi leniwym ładowaniem w warstwie widoku. Nie należy „naprawiać” przez "
                 "wyłączanie leniwości globalnie, bo to zamienia problem w wydajnościowy."
             ),
             expect="Pełnomocnik czeka na sesję; projekcja na model odczytu albo zaciągnięcie przed zamknięciem."),

        Task(key="nh-v-stan-obiektu-sesja", domain="nhibernate", difficulty=4,
             tags=["statyczna"],
             title="NHibernate: zmiana pola nie trafia do bazy, choć nie było zapisu",
             prompt=(
                 "Zmiana właściwości na obiekcie pobranym z sesji trafia do bazy bez jawnego "
                 "zapisu, a w innym miejscu ta sama zmiana nie trafia wcale. Wyjaśnij, na jakiej "
                 "zasadzie warstwa decyduje o zapisie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["brudn", "dirty", "brud", "zmienion", "śledzi", "sledzi", "obserwuje"],
                 ["automatyczn", "flush", "wysyła", "wysyla", "na końcu", "przed zatwierdzeniem", "przed zatwierdzeniem"],
                 ["stan", "zarządzan", "zarzadzan", "trwały", "trwaly", "odłączon", "odlaczon", "poza sesj"],
                 ["obiekt", "kopia", "nie jest śledzon", "nie jest sledzon", "nowa instancja", "odetnij", "odcięty", "odciety"],
             ]),
             solution=(
                 "Obiekty w sesji są ZARZĄDZANE: warstwa ŚLEDZI stan pól i przy opróżnieniu "
                 "bufora (FLUSH) — automatycznie przed zatwierdzeniem transakcji — wysyła "
                 "AKTUALIZACJĘ dla obiektów uznanych za ZMIENIONE (brudne). Dlatego zmiana "
                 "trafia bez jawnego zapisu. W drugim przypadku obiekt nie był ŚLEDZONY: powstał "
                 "poza sesją (ODŁĄCZONY), był KOPIĄ albo nową instancją o tym samym "
                 "identyfikatorze, więc warstwa nie wie o zmianie i nic nie wysyła. Wniosek: "
                 "trzeba wiedzieć, w jakim STANIE jest obiekt — zarządzany, odłączony, usunięty "
                 "— i albo pracować w granicach sesji, albo jawnie dołączać/scalać obiekty. "
                 "Zależność od automatycznego zapisu bez zrozumienia tego mechanizmu to typowe "
                 "źródło „zmiana raz działa, raz nie”."
             ),
             expect="Śledzenie stanu i flush przed zatwierdzeniem; obiekt odłączony nie jest śledzony i zmiana przepada."),

        Task(key="nh-v-mapowanie-dziedziczenia", domain="nhibernate", difficulty=4,
             tags=["statyczna"],
             title="NHibernate: hierarchia klas w jednej tabeli robi się niespójna",
             prompt=(
                 "Hierarchia typów jest mapowana do jednej tabeli i pojawiają się problemy: "
                 "kolumny dopuszczają puste wartości, a część wierszy ma dane, których nie "
                 "powinna mieć. Wyjaśnij strategie mapowania dziedziczenia i ich konsekwencje."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["jedn tabel", "jedna tabela", "single table", "wspóln tabel", "wspolna tabela"],
                 ["osobn tabel", "osobna tabela", "table per", "tabela na klas", "tabela dla każdej"],
                 ["pust", "null", "dopuszczaln", "ograniczen", "integralnośc", "integralnos"],
                 ["zapytan", "złączen", "zlaczen", "join", "wydajnośc", "wydajnosc", "liczba tabel", "prost"],
             ]),
             solution=(
                 "Trzy strategie: (1) JEDNA TABELA na całą hierarchię — najprostsza i najszybsza "
                 "przy odczycie (brak ZŁĄCZEŃ), ale kolumny podtypów muszą być DOPUSZCZALNE, "
                 "więc baza nie wymusza INTEGRALNOŚCI, a wiersze mogą zawierać dane, których "
                 "dany podtyp nie powinien mieć; (2) OSOBNA TABELA dla części specyficznej "
                 "wspólna dla reszty — porządek kosztem ZŁĄCZEŃ; (3) TABELA NA "
                 "KAŻDĄ KLASĘ — najbardziej normalna, najwięcej połączeń. Wybór zależy od "
                 "proporcji zapytań: przy odczycie całej hierarchii jedna tabela wygrywa, przy "
                 "dużej liczbie kolumn specyficznych dla podtypów wygrywa podział. Problem z "
                 "pustymi wartościami nie jest błędem konfiguracji — jest ceną strategii i "
                 "trzeba ją przyjąć świadomie, ewentualnie przenosząc wymuszanie reguł do "
                 "warstwy aplikacji."
             ),
             expect="Jedna tabela dopuszcza puste kolumny podtypów; tabela na podtyp lub klasę daje integralność kosztem złączeń."),

        # ═══════════════════════════════════════════════════════════════ NHIBERNATE U ══
        Task(key="nh-u-bufor-i-transakcje", domain="nhibernate", difficulty=5,
             tags=["statyczna"],
             title="NHibernate: dane zapisane w połowie zadania, choć transakcja padła",
             prompt=(
                 "Zadanie wsadowe przerwało się w połowie, a część zmian została w bazie, mimo "
                 "że całość miała być atomowa. Opisz, jak działa bufor zmian i jak zorganizować "
                 "przetwarzanie wsadowe, żeby było bezpieczne i wydajne."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["bufor", "flush", "opróżnien", "oproznien", "wysyłk", "wysylk", "zrzut"],
                 ["transakcj", "zatwierdzen", "commit", "granic", "zakres", "jednostk"],
                 ["parti", "porcj", "batch", "paczk", "co ile", "okres", "porcjowan"],
                 ["pamięc", "pamiec", "sterta", "obiektów w sesji", "obiektow w sesji", "czyść", "czysc", "odłączaj", "odlaczaj"],
                 ["wycofan", "rollback", "atomow", "całośc", "calosc", "albo wszystko", "kompensacj"],
             ]),
             solution=(
                 "Kluczowe rozróżnienie: BUFOR zmian jest opróżniany (FLUSH) automatycznie — "
                 "często wcześniej, niż kończy się logika — a FLUSH nie jest tym samym co "
                 "ZATWIERDZENIE. Jeśli GRANICĄ transakcji jest całe zadanie, ale bufor wysyła "
                 "zmiany wcześniej, to przerwanie bez WYCOFANIA zostawia część danych w bazie. "
                 "Bezpieczne przetwarzanie wsadowe: (1) wyraźna granica TRANSAKCJI na PARTIĘ, "
                 "nie na całość — wtedy „atomowość” dotyczy porcji, a nie całości i trzeba to "
                 "zaakceptować (albo stosować KOMPENSACJĘ); (2) po każdej partii opróżnić i "
                 "WYCZYŚCIĆ kontekst, bo inaczej rośnie PAMIĘĆ i wydłuża się czas; (3) "
                 "przywracanie po błędzie: zapisywać znacznik postępu, żeby wznowić od miejsca "
                 "przerwania; (4) dla całościowej atomowości używać jednej transakcji tylko przy "
                 "małych zbiorach — przy dużych to nie działa operacyjnie. Ważne: nie mieszać "
                 "dwóch poziomów — jeśli logika zakłada „wszystko albo nic”, porcjowanie tego nie "
                 "zapewni."
             ),
             expect="Flush nie równa się zatwierdzeniu; partia jako granica transakcji, czyszczenie kontekstu, znacznik postępu."),

        # ═══════════════════════════════════════════ DOPEŁNIENIE 10e/1 (15 zadań) ══
        Task(key="msbuild-v-cel-nakladany", domain="msbuild", difficulty=4,
             tags=["statyczna"],
             title="MSBuild: dwa pliki definiują ten sam cel i jeden znika",
             prompt=(
                 "W dwóch dołączanych plikach zdefiniowano krok o tej samej nazwie, a po "
                 "przebudowie uruchamia się tylko jeden — bez ostrzeżenia. Wyjaśnij regułę i jak "
                 "poprawnie rozszerzyć istniejący krok."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["późniejsz", "pozniejsz", "ostatni", "nadpis", "wygrywa", "zastęp", "zastep"],
                 ["identyfik", "klucz tożsamośc", "klucz tozsamosc", "tożsamośc definicj"],
                 ["zaczep", "beforetargets", "aftertargets", "depends", "dołącz do istniej", "dolacz do istniej"],
                 ["zamiar", "świadom", "swiadom", "jaw", "ostrzeż", "ostrzez", "nazw własn", "nazw wlasn"],
             ]),
             solution=(
                 "Cele mają IDENTYFIKATOR równy NAZWIE: definicja PÓŹNIEJSZA ZASTĘPUJE wcześniejszą "
                 "bez ostrzeżenia, bo pliki są czytane w kolejności, a importy włączane w "
                 "miejscu. Aby ROZSZERZYĆ istniejący cel, nie definiuje się go ponownie, tylko "
                 "podpina się do NIEGO przez ZACZEPY (beforetargets/aftertargets) albo przez "
                 "zależność. Reguła praktyczna: nadawać celom NAZWY WŁASNE, unikalne w "
                 "rozwiązaniu, a jeśli nadpisanie jest ZAMIAREM, robić to ŚWIADOMIE i z "
                 "komentarzem. Warto też włączyć ostrzeżenia o nadpisywanych definicjach, bo "
                 "cisza jest tu najgroźniejsza — kod „nie działa” bez żadnego komunikatu."
             ),
             expect="Późniejsza definicja zastępuje wcześniejszą; rozszerzać przez zaczepy, nazwy własne i świadome nadpisania."),

        Task(key="mvvm-v-konwersja-wartosci", domain="mvvm", difficulty=4,
             tags=["statyczna"],
             title="MVVM: liczba i data nie przechodzą przez wiązanie",
             prompt=(
                 "Pole tekstowe ma być powiązane z liczbą i z datą; raz wartość się nie pokazuje, "
                 "raz zapisuje się błędnie, a komunikatu o błędzie nie ma. Wyjaśnij, czego "
                 "brakuje w tym wiązaniu."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["konwersj", "konwersja", "przekształc", "przeksztalc", "konwerter", "format"],
                 ["kultur", "region", "język", "jezyk", "separator", "format daty", "lokaln"],
                 ["błąd", "blad", "nieprawidłow", "nieprawidlow", "odrzuc", "wyjątek", "wyjatek"],
                 ["powiadom", "zgłoś", "zglos", "komunikat", "informacj", "walidacj", "sygnał", "sygnal"],
             ]),
             solution=(
                 "Wiązanie między tekstem a typem wymaga KONWERSJI w obie strony, a domyślna "
                 "konwersja bywa zaskakująca: zależy od KULTURY/REGIONU (SEPARATOR dziesiętny, "
                 "FORMAT DATY), więc ten sam tekst raz jest poprawny, raz nie. Drugi problem: "
                 "gdy konwersja się nie uda, wiązanie po cichu PRZERWUJE — wartość w interfejsie "
                 "zostaje, model się nie zmienia i nie ma żadnego KOMUNIKATU. Rozwiązanie: "
                 "jawny KONWERTER z kontrolą poprawności, który przy niepowodzeniu zgłasza BŁĄD "
                 "do mechanizmu walidacji (albo przynajmniej nie nadpisuje modelu), oraz "
                 "ujednolicona KULTURA dla pól liczbowych i dat. Zasada: każde wiązanie z typem "
                 "innym niż tekst musi mieć świadomą obsługę niepoprawnej wartości; milczenie "
                 "jest najgorszym zachowaniem."
             ),
             expect="Konwersja zależna od kultury, ciche przerwanie wiązania; jawny konwerter zgłaszający błąd walidacji."),

        Task(key="mvvm-v-stan-ladowania", domain="mvvm", difficulty=4,
             tags=["statyczna"],
             title="MVVM: interfejs pozwala klikać w trakcie ładowania",
             prompt=(
                 "W trakcie pobierania danych użytkownik może uruchamiać akcje i wysyłać "
                 "operacje, co kończy się podwójnym zapisem. Wyjaśnij, jak opisać to w warstwie "
                 "prezentacji, żeby ekran sam się zabezpieczał."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["stan", "status", "tryb", "faza", "etap"],
                 ["zajęty", "zajety", "busy", "ładowani", "ladowani", "toczy", "w trakcie", "w toku"],
                 ["warunek", "dostępnośc", "dostepnosc", "canexecut", "zablokuj", "wyłącz", "wylacz"],
                 ["jeden", "spójn", "spojn", "z jednego miejsca", "wynika", "pochodn", "wyliczan", "wyliczan"],
             ]),
             solution=(
                 "Stan pracy trzeba wyeksponować jako część modelu widoku — nie wystarczy "
                 "lokalna zmienna w metodzie obsługi. Najprościej: właściwość „ZAJĘTY” (albo "
                 "FAZA), która jest prawdą w TRAKCIE operacji. Dostępność wszystkich akcji, "
                 "które nie mogą działać równolegle, musi WYNIKAĆ z tego samego WARUNKU — wtedy "
                 "interfejs sam wyłącza przyciski i nie trzeba pamiętać o każdym z osobna. "
                 "Uwaga na wznowienie: stan trzeba wyłączyć także przy BŁĘDZIE, nie tylko przy "
                 "sukcesie, inaczej interfejs zostaje zablokowany na zawsze — najczęstszy błąd "
                 "polega na ustawianiu stanu w ścieżce szczęśliwej. Jeżeli operacje mogą być "
                 "współbieżne, potrzebny LICZNIK aktywnych zadań, a nie jedna flaga logiczna."
             ),
             expect="Właściwość zajętości jako źródło dostępności akcji; wyłączać także przy błędzie, licznik przy współbieżności."),

        Task(key="nh-v-kaskada-usuwania", domain="nhibernate", difficulty=4,
             tags=["statyczna"],
             title="NHibernate: usunięcie rodzica zostawia osierocone wiersze",
             prompt=(
                 "Po usunięciu obiektu nadrzędnego w magazynie zostają powiązane wiersze, które "
                 "nie mają już rodzica, a część zapytań zwraca błędy. Wyjaśnij, jak warstwa "
                 "powinna propagować operacje na powiązania i jak to ustawić świadomie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kaskad", "cascade", "przeniesienie", "propagacj", "operacj na powiązan"],
                 ["usunięci", "usuniec", "delet", "osieroc", "sieroc", " wiszą", "wisza", "wisi"],
                 ["klucz obcy", "ograniczen", "constraint", "integralnośc", "integralnos", "baza", "wymusz"],
                 ["właściciel", "wlasciciel", "silna zależnośc", "silna zaleznosc", "kompozycj", "strong"],
             ]),
             solution=(
                 "Kaskada to decyzja o PROPAGACJI operacji z obiektu nadrzędnego na POWIĄZANE. "
                 "Bez niej usunięcie rodzica zostawia wiersze OSIEROCONE (wiszące), a baza albo "
                 "je odrzuci przez KLUCZ OBCY, albo pozwoli im istnieć. Ustawienie musi wynikać z "
                 "modelu: jeśli obiekt jest CZĘŚCIĄ całości (silna ZALEŻNOŚĆ, kompozycja), "
                 "kaskadowe USUNIĘCIE jest właściwe; jeśli powiązanie jest luźne, lepiej "
                 "wyłączyć kaskadę i świadomie obsłużyć powiązania przed usunięciem. Ważne: "
                 "kaskada działa w pamięci kontekstu, a OGRANICZENIA w samej bazie działają "
                 "niezależnie — dla bezpieczeństwa dane powinny być spójne na poziomie bazy, bo "
                 "aplikacja nie jest jedynym klientem. Nigdy nie zostawiać domyślnego zachowania "
                 "bez decyzji."
             ),
             expect="Kaskada propaguje operacje; osierocone wiersze łamią klucz obcy. Silna zależność kaskaduje, luźna obsługiwana ręcznie."),

        Task(key="nh-v-kryteria-zapytania", domain="nhibernate", difficulty=4,
             tags=["statyczna"],
             title="NHibernate: zapytanie budowane łańcuchem zwraca za mało wyników",
             prompt=(
                 "Zapytanie składane warunkowo z kilku kryteriów zwraca mniej wierszy, niż "
                 "oczekiwano; gdy warunek pominięto, wynik się zmienia. Wyjaśnij, na co uważać "
                 "przy budowaniu warunków w takim API."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["koniunkcj", "iloczyn", "and", "wszystkie warunki", "wszystkie naraz", "łączen", "laczen"],
                 ["pominięty", "pominiet", "null", "brak warunku", "nie dodan", "warunkow"],
                 ["grupowan", "nawias", "priorytet", "kolejnośc", "kolejnosc", "albo", "or"],
                 ["buduj", "akumuluj", "łańcuch", "lancuch", "złóż", "zloz", "odczytaj", "wykonaj"],
             ]),
             solution=(
                 "Dwa klasyczne źródła błędów. (1) Warunki dodawane kolejno łączą się "
                 "KONIUNKCJĄ, więc każde DODANIE zawęża wynik; jeśli któryś warunek zostanie "
                 "POMINIĘTY, wynik się POWIĘKSZA i to jest oczekiwane — ale jeśli logika "
                 "zakładała ALBO, trzeba jawnie GRUPOWAĆ warunki w NAWIASACH, bo inaczej "
                 "PRIORYTET operatorów da inny wynik niż zamierzony. (2) Zapytanie jest budowane "
                 "leniwie: musi zostać ZŁOŻONE i WYKONANE, a lista wyników odczytana w granicach "
                 "transakcji. Praktyka: budować warunki w jednej funkcji, dodawać jawnie "
                 "GRUPOWANE bloki dla alternatyw, testować na danych granicznych (zero wyników, "
                 "jeden, wiele) i sprawdzać, czy warunek pusty nie zmienia sensu zapytania."
             ),
             expect="Warunki łączą się koniunkcją, a pominięty zmienia wynik; grupować alternatywy w nawiasach i wykonywać jawnie."),

        Task(key="msbuild-u-wersje-narzedzi", domain="msbuild", difficulty=5,
             tags=["statyczna"],
             title="MSBuild: budowanie zależy od tego, kto je uruchamia",
             prompt=(
                 "Ten sam projekt buduje się u jednych, a u innych nie; różnice wynikają z "
                 "zainstalowanych narzędzi i zmiennych środowiska. Opisz, jak uczynić budowanie "
                 "powtarzalnym, i gdzie są jego granice."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wersj", "przypięt", "przypiet", "zablokowan", "konkretn", "pin", "dokładnie"],
                 ["środowisk", "srodowisk", "zmiennych", "maszyn", "niezależn", "niezalezn", "izolacj", "kontener"],
                 ["przywracan", "restore", "pobierz", "pakiety", "zależnośc", "zaleznos", "cache", "bufor"],
                 ["wykrywan", "sprawdz", "walidacj", "wersji", "zgodnośc", "zgodnosc", "start", "wymagania"],
                 ["granic", "nie da się", "nie da sie", "zewnętrzn", "zewnetrzn", "system", "sprzęt", "sprzet"],
             ]),
             solution=(
                 "Powtarzalność budowania wymaga trzech rzeczy: (1) PRZYPIĘTYCH WERSJI "
                 "narzędzi i pakietów — kompilator, zestaw narzędzi, pakiety w dokładnie "
                 "określonych wersjach, z PRZYWRACANIEM zależności z blokadą (lock); (2) "
                 "IZOLACJI ŚRODOWISKA — budowanie w KONTENERZE albo maszynie z przygotowanym "
                 "obrazem, żeby nie zależało od tego, co kto ma zainstalowane i jakie ma "
                 "ZMIENNE; (3) WALIDACJI na starcie — sprawdzenie WERSJI i wymagań, żeby "
                 "niezgodność była głośnym błędem, a nie tajemniczym komunikatem w połowie. "
                 "Budowanie powinno przechodzić w CZYSTYM katalogu z CACHE zależności, a nie z "
                 "pozostałości po poprzednim. Granice: nie da się w pełni odizolować od SYSTEMU "
                 "i SPRZĘTU — inne ścieżki, inne zachowanie systemu plików, inne biblioteki "
                 "systemowe; dlatego mówi się o powtarzalności w obrębie tego samego środowiska "
                 "docelowego, a nie absolutnej."
             ),
             expect="Przypięte wersje i blokada pakietów, izolacja w kontenerze, walidacja na starcie; granice to system i sprzęt."),

        Task(key="msbuild-u-analiza-czasu-budowania", domain="msbuild", difficulty=5,
             tags=["statyczna"],
             title="MSBuild: budowanie trwa dwadzieścia minut i nie wiadomo dlaczego",
             prompt=(
                 "Budowanie całego rozwiązania trwa bardzo długo. Opisz, jak znaleźć przyczynę w "
                 "sposób oparty na pomiarze, i jakie decyzje architektoniczne zwykle dają zysk."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["pomiar", "zmierz", "profil", "czas", "raport", "sumaryczn", "dziennik", "log"],
                 ["krok", "cel", "zadanie", "etap", "najdłuższ", "najdluzsz", "najwięcej", "najwiecej"],
                 ["przyrost", "inkrementaln", "pełn", "peln", "przebudow", "narzędzi", "narzedzi"],
                 ["projekt", "zależnośc", "zaleznos", "graf", "równoległ", "rownolegl", "podział", "podzial"],
                 ["kopiowan", "generowan", "narzędzi zewnętrzn", "narzedzi zewnetrzn", "nadmiar", "duplikacj"],
             ]),
             solution=(
                 "Najpierw POMIAR, nie domysł: szczegółowy RAPORT z czasem każdego CELU i "
                 "ZADANIA pokazuje, gdzie idzie czas; osobno mierzy się PRZYROSTOWE i PEŁNE "
                 "budowanie, bo mają różne przyczyny. Typowe zyski: (1) usunięcie NARZĘDZI "
                 "zewnętrznych uruchamianych bez potrzeby (generatory, kopiowanie, skrypty) — "
                 "często to one dominują; (2) poprawa PRZYROSTOWOŚCI — mniej pełnych przebudów, "
                 "poprawne deklaracje wejść i wyjść; (3) GRAF ZALEŻNOŚCI i podział na "
                 "komponenty, żeby nie budować wszystkiego przy zmianie w jednym miejscu; (4) "
                 "RÓWNOLEGŁOŚĆ — ale tylko przy poprawnych zależnościach; (5) odciążenie przez "
                 "CACHE i zdalne wykonywanie tych samych wejść. Decyzje architektoniczne: "
                 "mniejsze projekty o wąskich kontraktach, brak NAdmiarowych KOPIOWAŃ i "
                 "GENEROWANIA, przeniesienie ciężkich kroków poza ścieżkę deweloperską (na "
                 "serwer, w tło)."
             ),
             expect="Pomiar z raportem per cel, przyrostowe vs pełne, graf zależności i równoległość, zbędne narzędzia i kopiowanie."),

        Task(key="mvvm-u-cykl-zycia-modelu", domain="mvvm", difficulty=5,
             tags=["statyczna"],
             title="MVVM: model widoku trzyma dane po zamknięciu ekranu",
             prompt=(
                 "W aplikacji z przechodzeniem między widokami pamięć rośnie przy każdym "
                 "otwarciu i zamknięciu. Opisz cykl życia obiektu prezentacji i wskaż miejsca, w "
                 "których zwykle powstaje wyciek."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["czas życia", "czas zycia", "utworzen", "zwolnien", "zasięg", "zasieg", "zakres"],
                 ["odpinan", "subskrypcj", "nasłuchiwacz", "nasluchiwacz", "zdarzen", "wyrejestruj", "off"],
                 ["zależnośc", "zaleznos", "usług", "uslug", "dłużej", "dluzej", "statyczn", "globaln", "singleton"],
                 ["widok", "ekran", "referencj", "trzyma", "odwołan", "odwolan", "cykl"],
                 ["zwolnien", "zwalnia", "zakończ", "zakoncz", "anuluj", "przerwij", "posprzątaj", "posprzataj"],
             ]),
             solution=(
                 "Model widoku ma CZAS ŻYCIA powiązany z ekranem: powstaje przy wejściu, "
                 "kończy przy wyjściu. Wyciek bierze się z tego, że coś żyje DŁUŻEJ i TRZYMA "
                 "REFERENCJĘ do niego. Cztery typowe miejsca: (1) SUBSKRYPCJE zdarzeń i "
                 "nasłuchiwacze nie ODPINANE przy zamknięciu; (2) USŁUGI o dłuższym czasie życia "
                 "albo obiekty GLOBALNE, które zapisują referencję do modelu (rejestracja w "
                 "menedżerze, cache); (3) WIDOK trzymany przez model albo przez zależność "
                 "zwrotną — cykl, którego nie widzi zwykłe zwalnianie; (4) zadania w tle, które "
                 "kończą się po zamknięciu i zapisują wynik do porzuconego modelu. Rozwiązanie "
                 "projektowe: jawny ZAKRES (scope) na ekran, wszystkie zależności w nim, "
                 "SPRZĄTANIE w jednym miejscu przy zamykaniu, ANULOWANIE zadań w tle i "
                 "rejestrowanie się tylko przez słabe referencje tam, gdzie to wspierane."
             ),
             expect="Cykl życia modelu równy ekranowi; wycieki z subskrypcji, usług globalnych, referencji zwrotnych i zadań w tle."),

        Task(key="mvvm-u-testowanie-modelu", domain="mvvm", difficulty=5,
             tags=["statyczna"],
             title="MVVM: model widoku da się przetestować tylko przez interfejs",
             prompt=(
                 "Zespół chce testować logikę prezentacji bez uruchamiania interfejsu, ale "
                 "model widoku odwołuje się do nawigacji, okien dialogowych i czasu. Opisz, co "
                 "wydzielić i jak zorganizować testy."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["abstrakcj", "interfejs", "kontrakt", "wydziel", "oddziel", "odizoluj"],
                 ["nawigacj", "okien", "dialog", "powiadomien", "czas", "zegar", "zależnośc", "zaleznos"],
                 ["wstrzykiwan", "wstrzykniec", "podstaw", "atrap", "mock", "podmian", "wstrzykn"],
                 ["stan", "wynik", "asercj", "sprawdź", "sprawdz", "zachowanie", "wyjści", "wyjsci"],
                 ["szybk", "bez interfejsu", "bez ekranu", "deterministyczn", "powtarzaln", "jednostkow"],
             ]),
             solution=(
                 "Wszystko, co dotyczy świata zewnętrznego, wychodzi za ABSTRAKCJĘ: NAWIGACJA, "
                 "okna DIALOGOWE, POWIADOMIENIA, dostęp do CZASU (ZEGAR) i usługi danych. Model "
                 "widoku dostaje te kontrakty WSTRZYKIWANE, więc test PODSTAWIA ATRAPY i steruje "
                 "nimi: czy nawigacja została wywołana, czy komunikat się pojawił, jaki jest "
                 "STAN po akcji. Testy stają się SZYBKIE, DETERMINISTYCZNE (bo czas jest "
                 "podstawiany) i nie wymagają EKRANU. Ważne, by nie testować szczegółów "
                 "implementacji (prywatnych kolekcji), a ZACHOWANIE obserwowalne z zewnątrz: stan "
                 "właściwości, dostępność akcji, WYJŚCIA do usług. Czasem trzeba też wydzielić "
                 "logikę do osobnego obiektu (usługa domenowa), bo model widoku zaczyna puchnąć —"
                 "granica: model widoku zajmuje się stanem ekranu, nie regułami biznesowymi."
             ),
             expect="Abstrakcje nawigacji, dialogów i zegara wstrzykiwane; testy na atrapach sprawdzają stan i wyjścia."),

        Task(key="nh-u-wydajnosc-zbioru", domain="nhibernate", difficulty=5,
             tags=["statyczna"],
             title="NHibernate: raport ładuje pół bazy, żeby policzyć sumę",
             prompt=(
                 "Raport pobiera ogromną liczbę encji do pamięci i liczy sumy w kodzie. Opisz, "
                 "jak przenieść pracę do bazy i jakie ograniczenia tej warstwy trzeba przy tym "
                 "uwzględnić."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["projekcj", "dto", "tylko potrzebn", "tylko potrzebne", "kolumn", "wybrane pola", "bez encji"],
                 ["agregacj", "sum", "grupowan", "group", "liczy baza", "w bazie"],
                 ["stronic", "stronicowan", "porcj", "tylko tyle", "limit", "offset", "parti"],
                 ["identyfikator", "klucz", "tylko id", "dwa kroki", "dwóch kroków", "dwuch krokow"],
                 ["bufor", "flush", "pamięc", "pamiec", "kontekst", "czyść", "czysc", "odczyt tylko"],
             ]),
             solution=(
                 "Podstawa: PROJEKCJA na to, co potrzebne (DTO), zamiast ładowania całych encji "
                 "— encja to cały wiersz plus śledzenie stanu. Dalej: przenieść do bazy to, co "
                 "baza robi lepiej — AGREGACJĘ i GRUPOWANIE, a nie sumowanie w kodzie; "
                 "STRONICOWANIE dużych wyników i przetwarzanie PARTIAMI; ograniczać liczbę "
                 "encji w kontekście (czyścić/czytać tylko do odczytu), bo śledzenie kosztuje "
                 "PAMIĘĆ. Ograniczenia tej warstwy: zapytania o agregaty muszą być zgodne z "
                 "dialektem dostawcy; łączenie kolekcji przy stronicowaniu daje błędne liczby "
                 "wierszy (trzeba dwóch kroków: najpierw IDENTYFIKATORY strony, potem dane); "
                 "nie każdą logikę da się wyrazić w zapytaniu. Zasada: im mniej encji w pamięci, "
                 "tym szybciej i stabilniej — a mierzyć trzeba planem zapytania i czasem, nie "
                 "wrażeniem."
             ),
             expect="Projekcja DTO i agregacja w bazie, stronicowanie partiami, mniej encji w kontekście; dwa kroki przy łączeniu kolekcji."),

        Task(key="nh-u-mapowanie-a-model", domain="nhibernate", difficulty=5,
             tags=["statyczna"],
             title="NHibernate: model obiektowy i schemat bazy ciągną w różne strony",
             prompt=(
                 "Model dziedziny jest czysty, a schemat bazy ma tabele dopasowane do raportów. "
                 "Opisz, jak pogodzić oba światy i jakie kompromisy trzeba wybrać."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["mapowan", "konfiguracj", "map", "odwzorowan", "tabela", "kolumn"],
                 ["widok", "zapytan", "raport", "projekcj", "dto", "warstwa odczytu", "osobny model"],
                 ["normalizacj", "denormalizacj", "duplikacj", "zdenormaliz", "wydajnośc", "wydajnosc"],
                 ["kompromis", "wybór", "wybor", "decyzja", "świadom", "swiadom", "koszt"],
                 ["migracj", "wersjonowan", "zmian", "rozwoju", "utrzyman", "ewolucj"],
             ]),
             solution=(
                 "Dwa światy mają różne cele: model dziedziny dba o reguły i nazwy, schemat bazy "
                 "o wydajność zapytań i RAPORTY. Pogodzenie: (1) MAPOWANIE między nimi, w tym "
                 "obiekty wartości i tabele pomocnicze, z jawną KONFIGURACJĄ zamiast domysłów; "
                 "(2) osobna WARSTWA ODCZYTU — WIDOKI albo PROJEKCJE/ DTO pod RAPORTY, żeby nie "
                 "zginać modelu pod zapytania; (3) świadoma NORMALIZACJA albo "
                 "DENORMALIZACJA z komentarzem, co jest CELOWE; (4) MIGRACJE i WERSJONOWANIE "
                 "schematu, bo oba światy będą się zmieniać. Kompromisy: pełna normalizacja "
                 "upraszcza model, ale mnoży złączenia i spowalnia raporty; denormalizacja "
                 "przyspiesza odczyt, ale przenosi koszt na zapis i spójność; mapowanie złożone "
                 "(dziedziczenie, kolekcje z wartościami) daje czysty model, ale trudniejsze "
                 "zapytania. Wybór jest DECYZJĄ, nie domyślną konfiguracją — i trzeba ją "
                 "zapisać, bo wraca przy każdej zmianie."
             ),
             expect="Mapowanie i osobna warstwa odczytu dla raportów; świadoma normalizacja, kompromis zapis vs odczyt, migracje."),

        Task(key="mvvm-h-wlasciwosc-wyliczana", domain="mvvm", difficulty=3,
             tags=["edge", "statyczna"],
             title="MVVM: pole podsumowania pokazuje nieaktualną sumę",
             prompt=(
                 "Pole z sumą dwóch innych pól nie zmienia się, gdy zmienia się którekolwiek z "
                 "nich. Wyjaśnij, jak powinna działać wartość zależna i czego brakuje."
             ),
             max_tokens=600,
             evaluator=must_have([
                 # B.2s: FAŁSZYWY POZYTYW pełnego punktu. Odpowiedź 20261112-123120
                 # NIEPOPRAWNA MERYTORYCZNIE („suma dwóch pól jest stała… brakuje
                 # przykładu liczbowego" — czyli mówi o x+y=const, a nie o wartości
                 # wyliczanej w MVVM) dostawała 4/4, bo grupy łapały słowa-śmieci:
                 # „zależn" („zmienna niezależna"), „zmian" („zmienia się"),
                 # „zmiennych", „reaguj" („reaguje na zmianę"). Słowo „zmian" było
                 # wręcz w DWÓCH grupach naraz. Teraz grupy wymagają MECHANIZMU MVVM.
                 ["wyliczan", "obliczan", "pochodn", "getter", "computed",
                  "wartość zależna", "wartosc zalezna"],
                 ["powiadomien", "notyfikacj", "sygnał", "sygnal", "event",
                  "propertychanged", "inotify", "raiseproperty"],
                 ["składnik", "skladnik", "źródł", "zrodl", "pola składowe",
                  "pola skladowe", "pole składowe", "pole skladowe", "pól składow",
                  "pol skladow", "wejści", "wejsci", "pole zależne"],
                 ["setter", "ustawiani", "podnies", "reaguj", "nasłuch", "nasluch",
                  "raise", "onproperty"],
             ]),
             solution=(
                 "Wartość zależna powinna być WYLICZANA z pozostałych, a nie przechowywana w "
                 "osobnym polu — wtedy nie może się rozjechać. Ale wyliczenie samo nie wystarcza: "
                 "widok odświeży się tylko wtedy, gdy dostanie POWIADOMIENIE o zmianie. Oznacza "
                 "to, że zmiana któregokolwiek SKŁADNIKA musi wywołać powiadomienie także dla "
                 "pola sumy. Typowe miejsce: w SETTERZE każdego składnika. Drugi wariant błędu: "
                 "pole sumy istnieje jako zwykłe pole i jest przeliczane tylko w jednym miejscu, "
                 "więc każda inna ścieżka zmiany je omija."
             ),
             expect="Wartość wyliczana zamiast przechowywanej; powiadomienie dla niej przy zmianie każdego składnika."),

        Task(key="msbuild-u-generowanie-kodu", domain="msbuild", difficulty=5,
             tags=["statyczna"],
             title="MSBuild: generowany kod nie odświeża się przy zmianie szablonu",
             prompt=(
                 "Część kodu powstaje z szablonów w trakcie budowania. Po zmianie szablonu "
                 "wynikowy kod zostaje stary, a w innym wypadku przebudowuje się bez potrzeby. "
                 "Opisz, jak opisać ten krok, żeby działał poprawnie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wejści", "wejsci", "wyjści", "wyjsci", "deklaracj", "zależnośc", "zaleznos"],
                 ["znacznik", "czas", "nowsz", "starsz", "porówn", "porown", "przyrost"],
                 ["szablon", "generator", "źródł", "zrodl", "wersjonowan", "zależn", "zalezn"],
                 ["katalog", "pośredn", "posredn", "czyszczen", "usun", "nie mieszaj", "osobn"],
                 ["cel", "zadanie", "urucham", "wywoł", "wywol", "narzędzi", "narzedzi", "kompilacj"],
             ]),
             solution=(
                 "Krok generujący musi mieć JAWNIE zadeklarowane WEJŚCIA (szablony, konfigurację, "
                 "wersję generatora) i WYJŚCIA (pliki wynikowe). Wtedy system porówna ZNACZNIKI "
                 "CZASU i uruchomi krok tylko wtedy, gdy wejście jest NOWSZE niż wyjście, albo "
                 "gdy wyjścia brakuje. Objawy z pytania mają dwie różne przyczyny: brak wpisu o "
                 "SZABLONIE w wejściach daje efekt „stary kod”, a zbyt szerokie wejścia (np. cały "
                 "katalog z nieistotnymi plikami) dają przebudowę bez potrzeby. Dodatkowo: "
                 "pliki wynikowe w OSOBNYM katalogu POŚREDNIM, kasowanym przy czyszczeniu, żeby "
                 "nie mieszały się ze źródłami i nie trafiały do repozytorium; a cel "
                 "wywoływany w odpowiedniej KOLEJNOŚCI, przed kompilacją. Wersja GENERATORA też "
                 "jest wejściem — po jego aktualizacji kod musi powstać od nowa."
             ),
             expect="Jawne wejścia i wyjścia z porównaniem znaczników czasu; szablon i wersja generatora w wejściach, osobny katalog pośredni."),

        Task(key="mvvm-u-dwukierunkowe-wiazanie", domain="mvvm", difficulty=5,
             tags=["statyczna"],
             title="MVVM: edycja pola raz trafia do modelu, raz nie",
             prompt=(
                 "Pole tekstowe jest powiązane dwukierunkowo, ale wartość trafia do modelu tylko "
                 "po opuszczeniu pola, a przy innym sposobie zamknięcia ekranu przepada. Opisz, "
                 "kiedy wiązanie przenosi wartość i jak to kontrolować."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["tryb wiązan", "tryb wiazan", "mode", "twoway", "jednokierunk", "aktualizacj"],
                 ["moment", "utrata", "fokus", "nacisn", "przycisk", "enter", "zmiana", "na bieżąco", "na biezaco"],
                 ["utrat", "przepad", "nie zapisan", "nie zatwierdzon", "nie zatwierdzon", "porzuc", "zamknięc", "zamkniec"],
                 ["jaw", "wymuś", "wymus", "zatwierdź", "zatwierdz", "przenieś", "przenies", "odczytaj wartość", "odczytaj wartosc"],
                 ["walidacj", "sprawdzen", "błąd", "blad", "niepoprawn", "przed zapisem", "przed zapisem"],
             ]),
             solution=(
                 "Wiązanie ma TRYB i MOMENT AKTUALIZACJI: domyślnie dwukierunkowe przenosi wartość "
                 "przy zmianie zawartości albo przy UTRACIE fokusu — zależnie od ustawienia "
                 "pola. Jeśli wartość idzie do modelu dopiero po OPUSZCZENIU pola, to zamknięcie "
                 "ekranu przyciskiem (bez opuszczenia) kończy się UTRATĄ wpisanej treści. "
                 "Kontrola: ustawić tryb jawne (dwukierunkowy) i moment aktualizacji na każdą "
                 "zmianę, jeśli potrzebna reakcja NA BIEŻĄCO, albo WYMUSIĆ zatwierdzenie "
                 "wartości przy akcji zapisu — wtedy przed zapisem trzeba ODCZYTAĆ wartość z "
                 "kontrolki. Trzecia rzecz: WALIDACJA. Przy aktualizacji na każdą zmianę "
                 "użytkownik widzi BŁĄD natychmiast, przy aktualizacji po opuszczeniu — dopiero "
                 "po wyjściu z pola; wybór wpływa na to, kiedy blokada zapisu staje się "
                 "zrozumiała. Zasada: dla każdego pola decyzja o trybie i momencie jest "
                 "świadoma, a akcja zapisu nie może polegać na tym, że fokus zdążył się zmienić."
             ),
             expect="Tryb i moment aktualizacji wiązania; przy zapisie wymusić przeniesienie wartości, walidacja zależna od momentu."),

        Task(key="nh-u-filtry-i-bezpieczenstwo", domain="nhibernate", difficulty=5,
             tags=["statyczna"],
             title="NHibernate: zapytanie zbudowane ze sklejania tekstu",
             prompt=(
                 "Warunki zapytania są budowane przez sklejanie tekstu z danymi od użytkownika, "
                 "a nazwy kolumn pochodzą z parametrów żądania. Opisz wynikające zagrożenia i "
                 "sposób budowania zapytań w tej warstwie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wstrzykni", "wstrzykniec", "iniekcj", "sql injection", "wstawien", "podstawien", "dane użytkownika", "dane uzytkownika"],
                 ["parametr", "parametryz", "wiązan", "wiazan", "placehold", "wartość podstawian", "wartosc podstawian"],
                 ["nazw kolumn", "identyfikator", "nie da się sparametryzować", "nie da sie sparametryzowac", "lista dozwolon", "biał", "bial"],
                 ["uprawnie", "ogranicz", "widok", "kontrol", "walidacj", "dozwolon", "whitelist"],
                 ["plan", "podręczn", "podreczn", "cache", "zapytanie przygotowan", "przygotowan", "powtarzaln"],
             ]),
             solution=(
                 "Sklejanie tekstu z DANYMI UŻYTKOWNIKA to WSTRZYNIĘCIE kodu do zapytania — "
                 "najprostsza droga do wycieku całej bazy. Wartości przekazuje się wyłącznie jako "
                 "PARAMETRY (WIĄZANE), nigdy przez wstawienie do tekstu. Druga, trudniejsza "
                 "sprawa: NAZW KOLUMN i kierunku sortowania nie da się sparametryzować jak "
                 "wartości — trzeba je ograniczyć do LISTY DOZWOLONYCH (białej listy) "
                 "zdefiniowanej w kodzie, a nie przyjmować z żądania. Dodatkowe warstwy: "
                 "UPRAWNIENIA konta bazy ograniczone do potrzebnych operacji, WIDOKI zamiast "
                 "bezpośredniego dostępu do tabel oraz WALIDACJA wejścia. Korzyść uboczna: "
                 "zapytania PARAMETRYZOWANE bywają przygotowywane raz i używane wielokrotnie, "
                 "więc zyskują na CACHE planu — bezpieczeństwo i wydajność idą tu razem. Trzeba "
                 "też pamiętać, że dane z bazy nie są „bezpieczne” w warstwie widoku — to osobna "
                 "historia."
             ),
             expect="Wstrzyknięcie przez sklejanie; parametry dla wartości, biała lista dla nazw kolumn, uprawnienia i widoki."),
    ]
    register(zadania)
