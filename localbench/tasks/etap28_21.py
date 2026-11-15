"""Etap 28 — partia 10d/2: kubernetes (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═══════════════════════════════════════════════════════════ KUBERNETES H ══
        Task(key="k8s-h-zasob-nie-startuje", domain="kubernetes", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kubernetes: nowy zasób wisi w oczekiwaniu bez komunikatu",
             prompt=(
                 "Po wdrożeniu nowej wersji usługi zasób pozostaje w stanie oczekiwania i nie "
                 "startuje, a w dzienniku aplikacji nie ma żadnych wpisów. Wyjaśnij, gdzie "
                 "szukać przyczyny i jakie warunki muszą być spełnione, by zasób ruszył."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["harmonogram", "scheduler", "przydzia", "przydziel", "wolny węzeł", "wolny wezel", "umieszcz"],
                 ["zdarzen", "opis zasobu", "describe", "event", "warunki gotow", "status zasobu"],
                 ["procesor", "cpu", "pamięci", "pamieci", "limit", "żądani", "zadan", "kwot"],
                 ["obraz", "image", "pobran", "rejestr", "tag", "sekret", "montowan", "montowanie"],
             ]),
             solution=(
                 "Pusta dziennik aplikacji oznacza, że proces NIGDY nie wystartował — problem "
                 "jest niżej. Trzeba czytać ZDARZENIA i OPIS zasobu (describe), bo tam widać "
                 "powód. Warunki: (1) HARMONOGRAM musi znaleźć WĘZEŁ z wolnymi zasobami — "
                 "przekroczone ŻĄDANIA procesora lub PAMIĘCI albo LIMIT KWOT trzymają zasób w "
                 "kolejce; (2) OBRAZ musi się pobrać — zły TAG, brak dostępu do REJESTRU albo "
                 "brak SEKRETU rejestru; (3) muszą rozwiązać się zależności zależne od "
                 "środowiska: montowane SEKRETY, konfiguracje, wolumeny. Częsty przypadek: "
                 "zasób czeka na wolumen, który jest przypinany do innej strefy."
             ),
             expect="Brak startu procesu; zdarzenia pokazują brak węzła z zasobami, problem z obrazem lub wolumenem."),

        Task(key="k8s-h-usluga-nie-osiagalna", domain="kubernetes", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kubernetes: usługa istnieje, ale nie kieruje ruchu",
             prompt=(
                 "Zasób usługi sieciowej jest utworzony i ma adres, ale ruch nie dochodzi do "
                 "aplikacji; zasoby aplikacji działają. Wyjaśnij, jak usługa wybiera odbiorców, "
                 "i co sprawdzić, gdy lista jest pusta."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["selektor", "wybór", "wybor", "etykiet", "label", "dopasowan", "zgodn"],
                 ["gotowośc", "gotowosc", "ready", "probe", "sond", "warunk", "przygotowan"],
                 ["port", "portu", "numer", "nazw", "kontener", "cel"],
                 ["selector", "opis", "describe", "endpoint", "punkty końcow", "punkty koncow", "lista"],
             ]),
             solution=(
                 "Usługa nie zna zasobów z nazwy — wybiera je przez SELEKTOR etykiet. Pusta lista "
                 "odbiorców oznacza, że (1) ETYKIETY zasobów nie są ZGODNE z selektorem (literówka "
                 "albo inny zestaw), (2) zasoby nie są GOTOWE, bo sonda gotowości (PROBE) je "
                 "odrzuca — dopóki nie przejdą, nie trafiają do usługi, (3) NUMER PORTU w "
                 "definicji usługi nie odpowiada portowi, na którym słucha KONTENER, albo nazwa "
                 "portu jest inna. Diagnostyka: OPIS usługi i lista PUNKTÓW KOŃCOWYCH — pusta "
                 "lista wskazuje na selektor lub gotowość, niepusta na problem z portem lub "
                 "samą aplikacją."
             ),
             expect="Selektor etykiet, gotowość przez sondę, zgodność portów; sprawdzić opis i punkty końcowe."),

        Task(key="k8s-h-aktualizacja-przerwala", domain="kubernetes", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kubernetes: wdrożenie nowej wersji zatrzymało się w połowie",
             prompt=(
                 "Aktualizacja zatrzymała się, część zasobów działa w starej wersji, część w "
                 "nowej, a kolejne próby nie ruszają. Wyjaśnij, dlaczego aktualizacja stoi, i "
                 "jak bezpiecznie wrócić do działającej wersji."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["gotow", "gotowosc", "ready", "probe", "sond", "nie przechodz", "nie wstaje"],
                 ["strategi", "rolling", "krocząc", "kroczac", "maksymaln", "partia", "fala"],
                 ["wycofan", "rollback", "poprzedni", "wstecz", "rewizj", "historia"],
                 ["przyczyn", "opis", "log", "zdarzen", "nie usuwaj", "zachowaj", "diagnoz"],
             ]),
             solution=(
                 "Aktualizacja krok po kroku (ROLLING) przesuwa zasoby partiami i czeka, aż nowe "
                 "będą GOTOWE. Jeśli nowa wersja nie przechodzi SONDY/albo nie startuje, "
                 "aktualizacja staje na progu dostępności i dalej nie idzie — to zachowanie "
                 "POPRAWNE, chroni przed pełną awarią. Postępowanie: (1) nie usuwać zasobów, "
                 "zebrać PRZYCZYNĘ z opisu, dzienników i zdarzeń; (2) WYCOFAĆ się do POPRZEDNIEJ "
                 "REWIZJI z HISTORII, żeby przywrócić działanie; (3) dopiero potem naprawić "
                 "przyczynę w nowej wersji. Uwaga: parametry strategii (maksymalna niedostępność "
                 "i maksymalny nadmiar) decydują, ile zapasu jest w trakcie — przy jednej "
                 "instancji nie ma gdzie się cofnąć bez przerwy, więc warto mieć zapas."
             ),
             expect="Aktualizacja czeka na gotowość nowych zasobów; wycofać do poprzedniej rewizji, potem diagnozować."),

        # ═══════════════════════════════════════════════════════════ KUBERNETES V ══
        Task(key="k8s-v-pamiec-limit", domain="kubernetes", difficulty=4,
             tags=["statyczna"],
             title="Kubernetes: aplikacja zabijana bez błędu w dzienniku",
             prompt=(
                 "Zasób co jakiś czas restartuje się bez śladu w dzienniku aplikacji; kod kończy "
                 "się nagle, bez wyjątku. Wyjaśnij, jaki mechanizm to powoduje, i jak odróżnić "
                 "dwa rodzaje limitu pamięci."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zabity", "zabi", "ubicie", "oob", "brak pamięci", "brak pamieci", "przekroczenie limitu"],
                 ["żądani", "zadan", "request", "gwarantowan", "przydział", "przydzial", "rezerwacj"],
                 ["143", "137", "sygnał", "sygnal", "wyjścia", "wyjscia", "ostatni stan", "powód zakończenia", "powod zakonczenia"],
                 ["próg", "prog", "wolniejsz", "średni", "sredni", "narast", "szczyt", "profiluj"],
             ]),
             solution=(
                 "Dwa mechanizmy wyglądają podobnie. (1) Przekroczenie LIMITU pamięci kontenera "
                 "kończy proces sygnałem zabicia (KOD 137) — w dzienniku aplikacji nie ma nic, "
                 "bo proces nie zdążył nic napisać; widać to w POWODZIE zakończenia i OSTATNIM "
                 "STANIE zasobu. (2) Przekroczenie ŻĄDAŃ (request) na węźle powoduje, że "
                 "HARMONOGRAM w ogóle nie umieści zasobu albo usunie go przy nacisku na pamięć "
                 "(ewiction) — też bez błędu aplikacji. Rozróżnienie: sprawdzić, czy to limit "
                 "kontenera, czy nacisk na węźle. Naprawa: ŻĄDANIA ustawić na realne zużycie w "
                 "SPOCZYNKU, LIMIT na SZCZYT z zapasem — ale nie na sztywno „dużo”, bo zbyt "
                 "wysoki limit pozwala jednemu zasobowi zjeść węzeł, a zbyt niski gwarantuje "
                 "zabijanie. Warto PROFILOWAĆ zużycie i ustalać wartości z danych, nie z "
                 "przeczucia."
             ),
             expect="Limit kontenera daje zabicie (kod 137), żądania na węźle dają brak miejsca; profilować zużycie."),

        Task(key="k8s-v-konfiguracja-w-obrazie", domain="kubernetes", difficulty=4,
             tags=["statyczna"],
             title="Kubernetes: ten sam obraz działa inaczej na dwóch środowiskach",
             prompt=(
                 "Ten sam pakiet aplikacji zachowuje się inaczej na dwóch instalacjach, choć "
                 "jego zawartość jest identyczna. Wyjaśnij, co jeszcze wpływa na zachowanie "
                 "procesu, i jak to uporządkować."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["konfiguracj", "zmiennych", "środowisk", "srodowisk", "env", "parametr", "ustawien"],
                 ["mapa", "mapy", "configmap", "sekret", "secret", "montowan", "wstrzykiwan", "wolumen"],
                 ["wartości domyśln", "wartosci domysln", "zaszy", "wbudowan", "ukryt", "cichy fallback", "cichym fallbackiem"],
                 ["jeden obraz", "ten sam obraz", "wszystkie środowisk", "wszystkich srodowisk", "zewnętrzn", "zewnetrzn", "rozdziel"],
             ]),
             solution=(
                 "Zachowanie procesu zależy nie tylko od OBRAZU, ale też od KONFIGURACJI "
                 "dostarczonej z zewnątrz: ZMIENNYCH środowiska, zamontowanych MAP i SEKRETÓW "
                 "oraz parametrów startowych. Trzy typowe przyczyny rozjazdu: (1) w obrazie "
                 "siedzą WARTOŚCI DOMYŚLNE, które na jednym środowisku są nadpisane, a na innym "
                 "nie — proces działa „po cichu” inaczej; (2) zmienna jest w jednym miejscu "
                 "literówką i aplikacja bierze fallback; (3) konfiguracja jest MONTOWANA jako "
                 "plik, więc zmiana w źródle nie odświeża procesu bez restartu. Porządek: "
                 "wszystkie ustawienia poza obrazem, JAWNE i wersjonowane, brak „magicznych” "
                 "domyślnych, ten sam szkielet konfiguracji na wszystkich środowiskach różniący "
                 "się tylko wartościami, a przy starcie walidacja obecności wymaganych "
                 "parametrów, żeby brak kończył się głośnym błędem, nie cichym fallbackiem."
             ),
             expect="Konfiguracja przez zmienne, mapy i sekrety; ukryte wartości domyślne w obrazie, walidacja na starcie."),

        Task(key="k8s-v-siec-miedzy-uslugami", domain="kubernetes", difficulty=4,
             tags=["statyczna"],
             title="Kubernetes: po włączeniu zasad sieci usługi przestały się widzieć",
             prompt=(
                 "Po wdrożeniu zasad ruchu sieciowego część usług przestała się nawzajem "
                 "osiągać, a inne działają. Wyjaśnij model tych zasad i jak je wdrażać bez "
                 "zrywania komunikacji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["domyśln", "domysln", "wszystko dozwolon", "wszystko dozwolon", "brak zasad", "otwart"],
                 ["odmow", "blokuj", "deny", "zezwolen", "allow", "wymienion", "jawnie"],
                 ["wybór", "wybor", "etykiet", "label", "kierunek", "ruch przychodz", "wychodz", "wychodz"],
                 ["obserwacj", "audyt", "tryb", "log", "najpierw", "etap", "stopniow", "stopniow"],
             ]),
             solution=(
                 "Zasady działają na zasadzie DOMYŚLNEGO OTWARCIA: dopóki nie ma żadnej, cały "
                 "ruch jest DOZWOLONY. Pierwsza zasada, która WYBIERA dany zasób etykietami, "
                 "przełącza go w tryb DOMYŚLNEGO ODMOWY — i od tej chwili przepuszczone jest "
                 "tylko to, co JAWNIE wymieniono, w DANYM KIERUNKU. Dlatego wdrożenie „wszystkich "
                 "zasad naraz” zrywa ruch: zapomniano o ruchu odpowiedzi, o usługach "
                 "systemowych (DNS!) i o sondach. Wdrażanie: (1) NAJPIERW obserwacja i tryb "
                 "tylko raportujący (albo rejestrowanie przepływów), żeby zobaczyć rzeczywiste "
                 "zależności; (2) potem zasady ETAPAMI, obszar po obszarze; (3) osobna zasada "
                 "dla DNS i sond; (4) reguła domyślnej odmowy dla całej przestrzeni nazw jako "
                 "ostatni krok, gdy wszystko jest opisane."
             ),
             expect="Domyślnie wszystko otwarte; pierwsza zasada wybierająca zasób zamyka. Wdrażać etapami, pamiętać o DNS i sondach."),

        # ═══════════════════════════════════════════════════════════ KUBERNETES U ══
        Task(key="k8s-u-dostep-do-sekretow", domain="kubernetes", difficulty=5,
             tags=["statyczna"],
             title="Kubernetes: sekrety widzi każdy w przestrzeni nazw",
             prompt=(
                 "Sekrety są przechowywane jako osobne zasoby, ale każdy, kto może tworzyć "
                 "zasoby w przestrzeni nazw, potrafi je odczytać i uruchomić własny kod. "
                 "Opisz model ochrony sekretów i jego granice."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["uprawnie", "rol", "rbac", "dostęp", "dostep", "polityk", "przywilej"],
                 ["get", "list", "wyświetl", "wyświetlenie", "podgląd", "podglad", "nie szyfruje", "base64"],
                 ["podstaw", "pods", "pośredni", "posredni", "własny zasób", "wlasny zasob", "wstrzykn"],
                 ["szyfrowan", "szyfrowanie", "w spoczynku", "magazyn", "zewnętrzn", "zewnetrzn", "vault", "kms"],
                 ["zakres", "przestrzeń nazw", "przestrzen nazw", "rozdziel", "izolacj", "odseparow"],
             ]),
             solution=(
                 "Sekret nie jest chroniony sam z siebie: jest zasobem, a prawa wynikają z "
                 "UPRAWNIEŃ. Domyślnie treść jest tylko zakodowana, nie SZYFROWANA, więc "
                 "odczyt zasobu = odczyt sekretu dla każdego z prawem GET/LIST. Groźniejsze: kto "
                 "może TWORZYĆ zasoby w przestrzeni nazw, ten może uruchomić WŁASNY OBRAZ i "
                 "zamontować cudzy sekret — czyli pośrednio go odczytać, nawet bez prawa "
                 "podglądu. Model ochrony: (1) RBAC zawężone do konkretnych nazw sekretów, a nie "
                 "całej przestrzeni; (2) SZYFROWANIE W SPOCZYNKU z kluczem w zewnętrznym "
                 "magazynie; (3) ROZDZIELENIE przestrzeni nazw i zespołów, żeby zakres praw był "
                 "mały; (4) lepsze podejście: nie montować sekretów wcale, tylko pobierać je z "
                 "zewnętrznego magazynu tożsamością zasobu. Granica: samo „używanie sekretów” "
                 "bez kontroli nad tym, kto tworzy zasoby, jest iluzją — ostateczną granicą jest "
                 "uprawnienie do uruchamiania kodu."
             ),
             expect="RBAC i brak szyfrowania domyślnie; tworzenie zasobów = odczyt pośredni; szyfrowanie, izolacja, magazyn zewnętrzny."),

        Task(key="k8s-u-wielosrodowiskowa-konfiguracja", domain="kubernetes", difficulty=5,
             tags=["statyczna"],
             title="Kubernetes: opisy zasobów rozjechały się między środowiskami",
             prompt=(
                 "Opisy zasobów dla trzech środowisk rozjechały się: każde ma własne kopie i "
                 "nikt nie wie, które są aktualne. Zaproponuj strukturę zarządzania nimi i "
                 "wskaż, co jest trudne w takim podejściu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["szablon", "template", "helm", "kustomiz", "baz", "podstawa", "wspóln", "wspoln"],
                 ["nakładk", "nakladk", "overlay", "wartości", "wartosci", "różnic", "roznic", "per środowisk", "per srodowisk"],
                 ["wersjonowan", "repozytorium", "git", "historia", "przegląd", "przeglad", "zmian"],
                 ["sekret", "dane wrażliw", "dane wrazliw", "poza repozytorium", "osobn", "szyfrowan"],
                 ["rozjazd", "dryf", "drift", "ręczn", "reczn", "zmian poza", "uzgodnien", "rekoncyliacj", "pilnowan"],
             ]),
             solution=(
                 "Struktura: JEDNA wspólna podstawa (SZABLON albo wspólna BAZA) plus cienkie "
                 "NAKŁADKI/WARTOŚCI różniące się per środowisko — nie trzy niezależne kopie, bo "
                 "te zawsze się rozjeżdżają. Wszystko w REPOZYTORIUM z historią i PRZEGLĄDEM, "
                 "żeby każda zmiana była widoczna. SEKRETY poza repozytorium (albo szyfrowane) i "
                 "wstrzykiwane w czasie wdrożenia. Trudne rzeczy: (1) RĘCZNE zmiany na klastrze "
                 "tworzą DRIFT, którego repozytorium nie widzi — potrzebne narzędzie pilnujące "
                 "zgodności (rekoncyliacja) i zakaz ręcznych zmian; (2) wartości per środowisko "
                 "kuszą, by dopisywać wyjątki, aż nakładki przestają być cienkie; (3) wersje "
                 "obrazów i zależności między zasobami wymagają jednolitego sposobu wydawania; "
                 "(4) ktoś musi odpowiadać za sprzątanie — bez tego powstają zasoby-sieroty."
             ),
             expect="Wspólna baza i cienkie nakładki, repozytorium z historią, sekrety poza; problemem drift i ręczne zmiany."),

        Task(key="k8s-u-obciazenie-i-skala", domain="kubernetes", difficulty=5,
             tags=["statyczna"],
             title="Kubernetes: automatyczne skalowanie nie nadąża za ruchem",
             prompt=(
                 "Automatyczne skalowanie dodaje zasoby dopiero po tym, jak usługa już się "
                 "dusi, a po szczycie trzyma nadmiar przez długi czas. Opisz, jak działa pętla "
                 "sterowania i co parametrami można poprawić, a czego nie da się naprawić."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["pętl", "petl", "okres", "interwał", "interwal", "co ile", "opóźnien", "opoznien"],
                 ["procesor", "pamięc", "pamiec", "użycie", "uzycie", "metryk", "wskaźnik", "wskaznik", "sygnał", "sygnal"],
                 ["próg", "prog", "cel", "docelow", "histereza", "stabilizacj", "zapobiegaj", "oscylacj"],
                 ["rozgrzew", "start", "uruchomien", "gotowośc", "gotowosc", "minut", "sekund", "narzut"],
                 ["kolejk", "liczba oczekuj", "liczba oczekuj", "zadań w kolejce", "zadan w kolejce", "zdarzeni", "metryk własn", "metryk wlasn"],
             ]),
             solution=(
                 "Skalowanie to PĘTLA STEROWANIA: co jakiś INTERWAŁ odczytuje METRYKĘ "
                 "(najczęściej użycie PROCESORA), porównuje z PROGIEM i zmienia liczbę kopii. "
                 "Stąd dwa objawy: opóźnienie reakcji (jeden lub dwa OKRESY, zanim metryka "
                 "odzwierciedli ruch) i długie trzymanie nadmiaru (potrzebna STABILIZACJA i "
                 "HISTEREZA, żeby nie oscylować, ale to spowalnia zejście). Co da się poprawić "
                 "parametrami: krótszy interwał, niższy próg, szybsze zejście, więcej gotowych "
                 "kopii na start (minimum). Czego nie da się naprawić: (1) NARZUT ROZGRZEWANIA "
                 "— nowa kopia dojrzewa dziesiątki sekund, więc przy gwałtownym szczycie zawsze "
                 "będzie opóźnienie; (2) metryka procesora jest opóźnionym wskaźnikiem dla usług "
                 "czekających na wejście–wyjście — lepiej skalować po DŁUGOŚCI KOLEJKI albo "
                 "metryce własnej; (3) skalowanie nie pomoże, jeśli wąskim gardłem jest baza. "
                 "Wniosek: planować zapas i skalowanie wyprzedzające (harmonogram), a nie liczyć "
                 "na reakcję w sekundach."
             ),
             expect="Pętla co interwał po metryce procesora; krótszy interwał i próg, ale narzut rozgrzewania i opóźniona metryka."),

        Task(key="k8s-v-trwalosc-danych", domain="kubernetes", difficulty=4,
             tags=["statyczna"],
             title="Kubernetes: dane zniknęły po przesunięciu zasobu na inny węzeł",
             prompt=(
                 "Aplikacja zapisywała pliki lokalnie i po restarcie na innym węźle plików nie "
                 "było. Wyjaśnij, dlaczego tak się dzieje, i opisz dwa różne sposoby "
                 "zapewnienia trwałości."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["ulotn", "efemeryczn", "lokalny", "ginie", "przepada", "nowy węzeł", "nowy wezel"],
                 ["wolumen", "volume", "montowan", "trwały", "trwaly", "podłącz", "podlacz"],
                 ["twierdzen", "trwałość", "trwalosc", "persistent", "pv", "pvc", "żądanie", "zadanie"],
                 ["współdziel", "wspoldziel", "wiele kopii", "wielu zasob", "dostęp", "dostep", "tryb", "jednocześnie", "jednoczesnie"],
             ]),
             solution=(
                 "System plików kontenera jest ULOTNY i ginie razem z zasobem — a przy restarcie "
                 "zasób powstaje na NOWYM WĘŻLE, więc nawet pliki zapisane na hoście by przepadły. "
                 "Dwa sposoby: (1) WOLUMEN trwały podłączany do zasobu, z TWIERDZENIEM/ŻĄDANIEM "
                 "określającym rozmiar i tryb dostępu — dane przeżywają restart, ale wolumen "
                 "zwykle przypina się do jednej strefy i jeden zasób zapisuje; (2) MAGAZYN "
                 "obiektowy albo usługa sieciowa — lepsza dla WSPÓŁDZIELENIA przez WIELE KOPII. "
                 "Wybór zależy od wzorca dostępu: plikowa baza wymaga jednego zapisującego, a "
                 "pliki tymczasowe mogą w ogóle nie wymagać trwałości. Częsty błąd: montowanie "
                 "wolumenu w katalogu, w którym obraz miał dane startowe — montowanie PRZESŁANIA "
                 "zawartość obrazu i aplikacja nie znajduje plików."
             ),
             expect="System plików kontenera jest ulotny; trwały wolumen albo magazyn sieciowy, zależnie od wzorca dostępu."),

        Task(key="k8s-u-rola-i-uprawnienia", domain="kubernetes", difficulty=5,
             tags=["statyczna"],
             title="Kubernetes: aplikacja ma uprawnienia, które pozwalają przejąć klaster",
             prompt=(
                 "Zespół nadał aplikacji szerokie uprawnienia, żeby „działało”, a audyt wykazał, "
                 "że przejęcie tej aplikacji pozwala przejąć cały klaster. Opisz, jak do tego "
                 "dochodzi, i jak ograniczyć uprawnienia bez psucia funkcji."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["uprawnie", "rol", "binding", "rbac", "najmniejsz", "najmniejszy zakres", "least"],
                 ["token", "poświadczen", "poswiadczen", "konto usługi", "service account", "sekret"],
                 ["tworzy", "tworzen", "podstaw", "własny zasób", "wlasny zasob", "escalat", "podniesien"],
                 ["przestrzeń nazw", "przestrzen nazw", "zakres", "globaln", "klastrow", "cluster"],
                 ["audyt", "przegląd", "przeglad", "narzędzi", "narzedzi", "wykry", "regularn", "skan"],
             ]),
             solution=(
                 "Klasyczna ścieżka eskalacji: aplikacja ma prawo TWORZYĆ zasoby albo czytać "
                 "SEKRETY, a jej POŚWIADCZENIA (TOKEN konta usługi) są dostępne w jej własnym "
                 "środowisku. Kto przejmie aplikację, ten przejmuje tożsamość i może uruchomić "
                 "własny kod z tymi uprawnieniami — a jeśli są one nadane na poziomie "
                 "KLASTRA/globalnym, kontrola jest całkowita. Ograniczanie: (1) RBAC według "
                 "NAJMNIEJSZEGO zakresu, wyłącznie w jednej PRZESTRZENI NAZW, z listą "
                 "konkretnych zasobów i czasowników; (2) nie dawać praw do tworzenia zasobów i "
                 "czytania sekretów, jeśli nie są konieczne; (3) nie montować tokenu tam, gdzie "
                 "niepotrzebny; (4) rozdzielić konta usługi per aplikacja, żeby jedna dziura nie "
                 "dawała wspólnej tożsamości; (5) AUDYT regularny i SKAN, który wykrywa "
                 "niebezpieczne kombinacje praw. Uczciwie: pełne bezpieczeństwo wymaga też "
                 "kontroli nad obrazami i procesem wdrażania, bo przejęcie łańcucha dostaw daje "
                 "to samo."
             ),
             expect="Token konta usługi i prawo tworzenia zasobów dają eskalację; RBAC w jednej przestrzeni, audyt i skan."),
    ]
    register(zadania)
