"""Etap 28 — partia 10b: azure, gcp, grpc (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═══════════════════════════════════════════════════════════════ AZURE H ══
        Task(key="azure-h-identity-dostep", domain="azure", difficulty=3,
             tags=["statyczna"],
             title="Azure: aplikacja widzi magazyn, choć nikt jej nie dawał dostępu",
             prompt=(
                 "Funkcja w chmurze czyta dane z magazynu obiektowego, choć nie ma żadnego "
                 "klucza w konfiguracji ani w sekretach. Dostęp działa. Wyjaśnij, skąd bierze "
                 "się uprawnienie i dlaczego ten sam kod przestaje działać w innym miejscu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["tożsamość", "tozsamosc", "managed identity", "tożsamość zarządzan", "identity"],
                 ["przydzielon", "przypisan", "role", "przydział", "assignment"],
                 ["token", "poświadczen", "poswiadczen", "credential", "wystawc", "metadata"],
                 ["środowisk", "srodowisk", "lokaln", "poza chmurą", "poza chmura", "nie działa"],
             ]),
             solution=(
                 "Uprawnienie pochodzi z TOŻSAMOŚCI ZARZĄDZANEJ (managed identity) — platforma "
                 "PRZYPISUJE usłudze tożsamość i wydaje jej TOKEN, a dostęp wynika z PRZYDZIAŁU "
                 "ROLI na zasobie, nie z żadnego klucza w kodzie. Token trafia do procesu przez "
                 "lokalny punkt METADANYCH, więc kod nie ma żadnego sekretu. Poza chmurą, np. na "
                 "stacji roboczej, tego punktu nie ma i tożsamości nikt nie nadał — dlatego ten "
                 "sam kod ŻĄDA POŚWIADCZEŃ z innego ŚRODOWISKA i dostaje odmowę."
             ),
             expect="Tożsamość zarządzana wydaje token przez punkt metadanych; lokalnie nie ma przypisanej roli."),

        Task(key="azure-h-koszt-bezczynny", domain="azure", difficulty=3,
             tags=["statyczna"],
             title="Azure: rachunek rośnie, choć aplikacja nie ma ruchu",
             prompt=(
                 "Rachunek za środowisko testowe rośnie co miesiąc, mimo że nikt go nie używa. "
                 "Zasoby są zatrzymane. Wskaż dwa mechanizmy, które mimo to naliczają opłaty, "
                 "i sposób ich wyłączenia."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["dysk", "storage", "magazyn", "dane na dysku", "trwały", "trwaly"],
                 ["adres", "ip", "publiczny", "publiczne", "statyczn"],
                 ["zatrzymanie", "stop", "deallocat", "zwolnien", "przydział"],
                 ["usunięcie", "usunac", "usunąć", "skalowanie do zera", "automatyzacj", "harmonogram"],
             ]),
             solution=(
                 "Zatrzymanie maszyny nie usuwa dwóch rzeczy. Pierwsza: DYSKI i dane w MAGAZYNIE "
                 "są TRWAŁE i naliczane niezależnie od stanu maszyny — trzeba je USUNĄĆ albo "
                 "przenieść do tańszej warstwy. Druga: PUBLICZNY ADRES IP jest rezerwowany, "
                 "dopóki istnieje, i za nieużywany też się płaci. Sama operacja ZATRZYMANIA ma "
                 "dwa warianty — jeden zwalnia PRZYDZIAŁ sprzętu (deallocate), drugi tylko "
                 "wyłącza system, więc opłata za rdzenie zostaje. Rozwiązanie systemowe: "
                 "HARMONOGRAM/AUTOMATYZACJA, która usuwa środowisko poza godzinami pracy."
             ),
             expect="Trwałe dyski i zarezerwowany adres IP; deallocate vs stop oraz automatyzacja."),

        Task(key="azure-h-prywatny-punkt", domain="azure", difficulty=3,
             tags=["statyczna"],
             title="Azure: usługa zarządzana nie jest widoczna z sieci prywatnej",
             prompt=(
                 "Aplikacja w sieci wirtualnej ma łączyć się z usługą zarządzaną, ale ruch "
                 "wychodzi na adres publiczny i jest blokowany. Wyjaśnij, co trzeba zestawić "
                 "i jak nazwa usługi ma trafiać w nowe miejsce."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["prywatn", "private endpoint", "private link", "punkt końcow", "punkt koncow"],
                 ["podsie", "subnet", "delegow", "wstrzyknięt", "wstrzyknie"],
                 ["strefa", "dns", "zone", "rozstrzyg", "rozwiązan", "rozwiazan"],
                 ["publiczn", "wyłącz", "wylacz", "zablokuj", "firewall", "ogranicz"],
             ]),
             solution=(
                 "Trzeba zestawić PRYWATNY PUNKT KOŃCOWY (private endpoint), który wstawia "
                 "kartę sieciową usługi do wybranej PODSIECI — wtedy ruch idzie po adresie "
                 "prywatnym, a nie publicznym. Nazwa przestaje jednak rozwiązywać się sama: "
                 "trzeba podpiąć PRYWATNĄ STREFĘ DNS, żeby nazwa usługi wskazywała adres "
                 "prywatny. Dopiero potem warto WYŁĄCZYĆ dostęp publiczny, bo inaczej jest "
                 "furtka obok całej konstrukcji. Uwaga na kolejność: bez wpisu DNS aplikacja "
                 "dalej pójdzie na adres publiczny i uzna, że nic nie zmieniono."
             ),
             expect="Private endpoint w podsieci + prywatna strefa DNS; potem wyłączyć dostęp publiczny."),

        # ═══════════════════════════════════════════════════════════════ AZURE V ══
        Task(key="azure-v-ponowienia-burza", domain="azure", difficulty=4,
             tags=["statyczna"],
             title="Azure: ponowienia zalewają usługę po chwilowym spadku",
             prompt=(
                 "Po kilkusekundowym spadku dostępności usługa w chmurze dostaje wielokrotnie "
                 "więcej żądań niż przed awarią i przewraca się ponownie. Wyjaśnij mechanizm "
                 "i podaj środki po stronie klienta oraz bramy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["ponowie", "retry", "prób", "prob", "powtórz", "powtorz"],
                 ["wykładnicz", "wykladnicz", "exponential", "backoff", "odsunięc", "losow", "jitter"],
                 ["równolegle", "zbieżn", "zbiezn", "wszystkie naraz", "thundering", "synchronicz"],
                 ["bezpieczeństwie", "limit", "ogranicz", "circuit", "bezpiecznik", "przepustowoś", "przepustowosc"],
                 ["kolejk", "bufor", "obciążeni", "obciazeni", "odciąż", "odciaz"],
             ]),
             solution=(
                 "To BURZA PONOWIEŃ: wszyscy klienci dostali błąd w tej samej chwili i wszyscy "
                 "POWTARZAJĄ żądanie RÓWNOLEGLE, więc obciążenie po awarii jest większe niż "
                 "przed nią — typowe zjawisko zbieżności (thundering herd). Środki po stronie "
                 "klienta: WYKŁADNICZY BACKOFF z LOSOWYM odchyleniem (jitter), ograniczona "
                 "liczba prób i LIMIT równoległości. Po stronie bramy: BEZPIECZNIK (circuit "
                 "breaker), który szybko odrzuca ruch w czasie awarii, oraz KOLEJKA/BUFOR "
                 "odciążający usługę i wyrównujący szczyt. Bez jittera nawet backoff nie "
                 "pomaga, bo klienci zsynchronizują się w kolejnych próbach."
             ),
             expect="Burza ponowień; backoff z jitterem, limit równoległości, bezpiecznik i kolejka."),

        Task(key="azure-v-funkcja-zimna", domain="azure", difficulty=4,
             tags=["statyczna"],
             title="Azure: pierwsze wywołanie funkcji trwa kilka sekund",
             prompt=(
                 "Bezserwerowa funkcja odpowiada w milisekundach, ale po okresie bezruchu "
                 "pierwsze wywołanie trwa kilka sekund. Wyjaśnij przyczynę i trzy różne "
                 "sposoby jej ograniczenia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zimn", "cold start", "uruchomien", "instancj", "nowa instancja"],
                 ["zależnoś", "zaleznos", "pakiet", "wczyt", "import", "bibliotek"],
                 ["plan", "premium", "dedykowan", "minimum instancji", "zawsze gotow", "gotow"],
                 ["ciepł", "ciepl", "keep warm", "ping", "podtrzym", "harmonogram"],
                 ["paczk", "warstw", "zmniejsz", "odchudz", "artefakt"],
             ]),
             solution=(
                 "Przyczyna to ZIMNY START: platforma musi przydzielić NOWĄ INSTANCJĘ, uruchomić "
                 "środowisko i WCZYTAĆ ZALEŻNOŚCI, zanim kod zacznie działać. Sposoby: (1) PLAN "
                 "z minimalną liczbą GOTOWYCH instancji (premium/dedykowany), które nie gasną; "
                 "(2) PODTRZYMYWANIE CIEPŁA — wywołanie z HARMONOGRAMU, żeby instancja nie "
                 "została zwolniona; (3) ODCHUDZENIE ARTEFAKTU: mniejszy PAKIET, mniej "
                 "ZALEŻNOŚCI, cache WARSTW — skraca się czas wczytywania. Pierwszy sposób jest "
                 "jedyny pewny; dwa pozostałe zmniejszają szansę, ale nie gwarantują."
             ),
             expect="Zimny start: alokacja i wczytanie zależności; gotowe instancje, podtrzymywanie, odchudzenie paczki."),

        Task(key="azure-v-partycja-klucza", domain="azure", difficulty=4,
             tags=["statyczna"],
             title="Azure: baza rozkłada ruch nierówno mimo wielu partycji",
             prompt=(
                 "Kolekcja ma dwadzieścia partycji, a mimo to jeden serwer dusi się pod "
                 "obciążeniem. Wyjaśnij, jak to możliwe, i jak dobrać klucz partycjonowania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["klucz", "partycj", "partition key", "wyróżnik", "wyroznik"],
                 ["rozproszen", "równomiern", "rownomiern", "hot", "gorąc", "gorac", "zgniatanie"],
                 ["zakres", "przedział", "przedzial", "range", "hash", "skrót", "skrot"],
                 ["wysoka", "duża", "duza", "liczność", "licznosc", "kardynaln", "wiele wartości"],
                 ["odczyt", "zapytan", "cross-partition", "wielu partycji", "kosztown"],
             ]),
             solution=(
                 "Partycje rozkładają dane po KLUCZU, a nie po liczbie żądań. Jeśli KLUCZ ma "
                 "mało wartości albo jedna wartość dominuje, cały ruch trafia do jednej partycji "
                 "— powstaje partycja GORĄCA i ZGNIATANIE na jednym serwerze. Klucz dobiera się "
                 "tak, żeby miał WYSOKĄ LICZNOŚĆ (kardynalność) i RÓWNOMIERNY rozkład, a "
                 "jednocześnie pozwalał kierować zapytania do JEDNEJ partycji zakresem. Cena "
                 "złego wyboru jest podwójna: dusi się zapis, a zapytania bez klucza stają się "
                 "ZAPYTANIAMI MIĘDZYPARTYCYJNYMI, czyli drogimi fan-outami."
             ),
             expect="Klucz o małej liczności daje partycję gorącą; wysoka kardynalność i zapytania jednopartycyjne."),

        Task(key="azure-v-kolejka-duplikaty", domain="azure", difficulty=4,
             tags=["statyczna"],
             title="Azure: komunikat z kolejki przetworzony dwa razy",
             prompt=(
                 "Konsument odbiera komunikat z kolejki i wykonuje operację, ale ta sama "
                 "operacja zostaje wykonana dwukrotnie. Wyjaśnij, dlaczego gwarancja dostawy "
                 "na tym nie kończy problemu, i jak uczynić przetwarzanie bezpiecznym."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["co najmniej raz", "at-least-once", "przynajmniej raz", "dokładnie raz", "dokladnie raz"],
                 ["potwierdzen", "ack", "usunięc", "usuniec", "widocznośc", "widocznosc", "lease", "dzierżaw"],
                 ["ponown", "po timeoucie", "konsument padł", "padl", "restart", "przerw"],
                 ["idempotentn", "idempotencj", "klucz", "deduplikacj", "dwa razy ten sam"],
             ]),
             solution=(
                 "Kolejka daje dostawę CO NAJMNIEJ RAZ (at-least-once), nie DOKŁADNIE RAZ. "
                 "Duplikat powstaje, gdy konsument wykonał pracę, ale PADŁ (lub przekroczył "
                 "okno WIDOCZNOŚCI/lease) przed POTWIERDZENIEM i USUNIĘCIEM komunikatu — "
                 "wtedy komunikat wraca i jest przetwarzany PONOWNIE. Gwarancji nie da się "
                 "naprawić po stronie kolejki; trzeba uczynić operację IDEMPOTENTNĄ: klucz "
                 "DEDUPLIKACJI (identyfikator komunikatu) zapisywany razem z efektem, "
                 "warunkowy zapis „wstaw jeśli nie istnieje”, a dla efektów zewnętrznych — "
                 "klucz idempotentności przekazywany do usługi docelowej."
             ),
             expect="At-least-once: brak potwierdzenia po awarii; idempotencja i klucz deduplikacji."),

        # ═══════════════════════════════════════════════════════════════ AZURE U ══
        Task(key="azure-u-migracja-hybrydowa", domain="azure", difficulty=5,
             tags=["statyczna"],
             title="Azure: migracja etapami, dwa światy naraz",
             prompt=(
                 "Firma przenosi system z serwerowni do chmury etapami, przez wiele miesięcy. "
                 "Część usług zostaje lokalnie. Zaproponuj architekturę łączącą oba środowiska "
                 "i wskaż, gdzie powstają najgroźniejsze konsekwencje."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["sieć", "siec", "vpn", "expressroute", "połączen", "polaczen", "tunel"],
                 ["tożsamośc", "tozsamosc", "identity", "katalog", "synchronizacj", "jednokrotn"],
                 ["opóźnien", "opoznien", "latencj", "przepustowoś", "przepustowosc", "pasmo"],
                 ["dane", "baza", "replikacj", "spójn", "spojn", "dwukierunk"],
                 ["nazw", "dns", "rozstrzyg", "adres", "trasowan", "rout"],
             ]),
             solution=(
                 "Szkielet: SIEĆ łącząca oba środowiska (VPN albo dzierżawione łącze ExpressRoute) "
                 "plus WSPÓLNA TOŻSAMOŚĆ (katalog synchronizowany, jednokrotne logowanie), żeby "
                 "użytkownik i uprawnienia nie dublowały się w dwóch światach. Najgroźniejsze "
                 "konsekwencje są trzy. (1) OPÓŹNIENIE I PRZEPUSTOWOŚĆ: to, co lokalnie było "
                 "wywołaniem w pamięci, staje się żądaniem przez sieć — trzeba przeliczyć budżet "
                 "czasowy i rozmiary transferu. (2) DANE: dwie bazy po dwóch stronach wymagają "
                 "decyzji o kierunku REPLIKACJI i akceptacji SPÓJNOŚCI opóźnionej; zapis w obie "
                 "strony bez planu konfliktów kończy się rozjazdem. (3) NAZWY I TRASOWANIE: "
                 "rozstrzyganie nazw musi wiedzieć, gdzie zasób mieszka, inaczej ruch chodzi "
                 "okrężnie albo wcale. Dodatkowo: ruch międzysystemowy bywa płatny i to on "
                 "zaskakuje w rachunku."
             ),
             expect="Sieć + wspólna tożsamość; opóźnienia zamiast wywołań lokalnych, kierunek replikacji, DNS."),

        Task(key="azure-u-awaria-strefy", domain="azure", difficulty=5,
             tags=["statyczna"],
             title="Azure: plan na utratę całej strefy",
             prompt=(
                 "System ma działać mimo utraty całej strefy dostępności. Opisz plan i wskaż, "
                 "które elementy planu i tak zawiodą, jeśli projektowano je przy założeniu "
                 "jednej strefy."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["stref", "zone", "strefy dostępnoś", "strefy dostepnos"],
                 ["region", "pary regionów", "drugi region", "geograficzn", "replikacj"],
                 ["przełączen", "przelaczen", "failover", "przejęc", "przejec", "ruch"],
                 ["quota", "limit", "pojemnośc", "pojemnosc", "zapas", "rezerw"],
                 ["zależnośc", "zaleznos", "wspóln", "wspoln", "element wspólny", "punkt awarii"],
             ]),
             solution=(
                 "Plan: rozłożyć instancje na co najmniej trzy STREFY, postawić REPLIKĘ w DRUGIM "
                 "REGIONIE i mieć przygotowane PRZEŁĄCZENIE ruchu (routing/health checks). Ale "
                 "plan obroni się tylko wtedy, gdy usunięto zależności wspólne. Co i tak zawiedzie "
                 "przy projekcie „na jedną strefę”: (1) stan trzymany na dysku przypiętym do "
                 "strefy — dane znikają razem z nią; (2) usługa, która nie jest strefowo "
                 "odporna, bo wybrano wariant strefowy tylko z nazwy; (3) ELEMENTY WSPÓLNE — "
                 "jeden rejestr, jedno centrum tożsamości, jeden adres wejściowy: awaria strefy "
                 "zabiera całość mimo trzech kopii aplikacji; (4) ZAPAS POJEMNOŚCI — po "
                 "przełączeniu druga strona musi udźwignąć cały ruch, a LIMITY/kwoty na konto "
                 "liczyły się na jeden region. Dlatego plan testuje się realnym wyłączeniem "
                 "strefy, nie dokumentem."
             ),
             expect="Strefy + region + przełączenie; zawodzą stan przypięty do strefy, elementy wspólne i kwoty."),

        # ═════════════════════════════════════════════════════════════════ GCP H ══
        Task(key="gcp-h-uprawnienia-dziedziczone", domain="gcp", difficulty=3,
             tags=["statyczna"],
             title="GCP: użytkownik ma dostęp do projektu, choć nie nadano mu roli",
             prompt=(
                 "Konto nie ma żadnej roli w projekcie, a mimo to widzi i zmienia zasoby. "
                 "Wyjaśnij, skąd bierze się uprawnienie i jak to sprawdzić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["dziedzicz", "odziedzicz", "wyżej", "wyzej", "folder", "organizacj"],
                 ["grupa", "group", "zespół", "zespol", "członkostw", "czlonkostw"],
                 ["wiązan", "wiazan", "policy", "binding", "przydział", "przydzial", "rol"],
                 ["skuteczn", "effective", "efektywn", "policy analyzer", "podgląd", "podglad", "narzędzi"],
             ]),
             solution=(
                 "Uprawnienia DZIEDZICZĄ się w dół hierarchii: rola nadana w ORGANIZACJI lub "
                 "FOLDERZE obowiązuje też w projekcie, choć w projekcie nie ma żadnego WIĄZANIA. "
                 "Drugi, częstszy powód: rola nadana GRUPIE, do której konto należy — patrzy się "
                 "na konto, a trzeba patrzeć na CZŁONKOSTWO. Dlatego sprawdza się SKUTECZNE "
                 "UPRAWNIENIA, nie samą politykę projektu: narzędzie pokazuje, z którego "
                 "poziomu i przez którą grupę przyszła dana rola."
             ),
             expect="Dziedziczenie z folderu/organizacji oraz role przez grupy; sprawdzić skuteczne uprawnienia."),

        Task(key="gcp-h-konto-uslugi-klucz", domain="gcp", difficulty=3,
             tags=["statyczna"],
             title="GCP: aplikacja działa, ale nikt nie wie, czyim kosztem",
             prompt=(
                 "Aplikacja w chmurze uwierzytelnia się materiałem pobranym ręcznie z konsoli "
                 "i wszystko działa, dopóki ktoś nie skasuje konta. Wyjaśnij, dlaczego ten "
                 "sposób jest ryzykowny i czym różni się od tożsamości nadanej samej maszynie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wyciek", "wykradzion", "leży w repo", "lezy w repo", "widoczn", "kopi"],
                 ["nie wygasa", "bezterminow", "ważny bez końca", "wazny bez konca", "dopóki nie usun", "dopoki nie usun"],
                 ["krótkotrwał", "krotkotrwal", "chwilow", "na godzin", "tymczasow"],
                 ["szerok", "całym projekcie", "calym projekcie", "wszystkie zasoby", "najmniejsz", "least privilege"],
             ]),
             solution=(
                 "TAKI MATERIAŁ to PLIK z sekretem, który leży w repozytorium lub na dysku i "
                 "NIE WYGASA sam: WYCIEK daje trwały dostęp, dopóki ktoś go ręcznie nie USUNIE. "
                 "W dodatku łatwo nadać mu ZBYT SZEROKI ZAKRES — uprawnienia w CAŁYM PROJEKCIE "
                 "zamiast NAJMNIEJSZYCH potrzebnych. Tożsamość nadana maszynie nie ma pliku: "
                 "platforma wydaje KRÓTKOTRWAŁY TOKEN z punktu metadanych, więc nie ma czego "
                 "wykraść i nic nie wymaga ręcznej obsługi."
             ),
             expect="Ręcznie pobrany plik nie wygasa i wycieka; tożsamość maszyny daje krótkotrwały token i wąski zakres."),

        Task(key="gcp-h-zapytanie-drogi", domain="gcp", difficulty=3,
             tags=["statyczna"],
             title="GCP: zapytanie o jeden rekord kosztuje jak skan całości",
             prompt=(
                 "Baza dokumentowa ma miliardy rekordów; zapytanie zwraca jeden dokument, a "
                 "mimo to naliczany jest odczyt ogromnej liczby jednostek. Wyjaśnij, od czego "
                 "zależy koszt i jak go obniżyć."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["skan", "przeszuk", "przejrz", "ile dokumentów", "ile dokumentow", "zakres"],
                 ["indeks", "klucz", "pole", "właściwośc", "wlasciwosc", "composite", "złożon", "zlozon"],
                 ["projekcj", "zwracaj", "kolumn", "pola", "nie pobieraj", "select"],
                 ["agregacj", "licznik", "zliczaj", "zamiast pobierać", "zamiast pobierac", "podsumow"],
             ]),
             solution=(
                 "Koszt liczy się od tego, ILE DANYCH PRZEJRZANO, nie od tego, ile zwrócono. "
                 "Zapytanie bez warunku na INDEKSOWANE pole SKANUJE cały zbiór, więc jeden "
                 "wynik kosztuje jak całość. Obniżenie: (1) warunek po polu objętym INDEKSEM "
                 "(w tym ZŁOŻONYM, dopasowanym do kolejności filtrów); (2) PROJEKCJA — "
                 "pobierać tylko potrzebne POLA, bo płaci się za odczytane dane; (3) "
                 "AGREGACJA po stronie bazy zamiast ściągania rekordów i liczenia w aplikacji; "
                 "(4) rozważyć model danych z licznikami, jeśli potrzebne są same liczby."
             ),
             expect="Koszt z liczby przejrzanych danych; indeks, projekcja, agregacja po stronie bazy."),

        # ═════════════════════════════════════════════════════════════════ GCP V ══
        Task(key="gcp-v-instancja-zniknela", domain="gcp", difficulty=4,
             tags=["statyczna"],
             title="GCP: maszyna w grupie sama się zrestartowała i straciła dane",
             prompt=(
                 "Maszyna należąca do grupy zarządzanej została zastąpiona nową, a pliki "
                 "zapisane lokalnie zniknęły. Wyjaśnij, dlaczego tak działa ten mechanizm "
                 "i co trzeba zmienić w projekcie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["szablon", "template", "tworzon", "odtwarz", "deklaracj"],
                 ["stan", "ulotn", "efemeryczn", "dysk", "lokalny", "ginie", "przepada"],
                 ["grupa", "autoscal", "napraw", "health", "zastęp", "zastep", "wymian"],
                 ["magazyn", "trwał", "trwal", "zewnętrzn", "zewnetrzn", "montowan", "sieciow", "sieciow"],
                 ["start", "uruchomieni", "konfiguracj", "skrypt", "nie zapisuj", "bezstanow"],
             ]),
             solution=(
                 "Maszyna w GRUPIE ZARZĄDZANEJ jest ODTWARZANA z SZABLONU: grupa pilnuje stanu "
                 "deklarowanego, więc po awarii, skalowaniu albo ręcznym usunięciu tworzy NOWĄ "
                 "instancję z szablonu. DYSK LOKALNY jest ULOTNY i PRZEPADA razem z instancją. "
                 "Dane trwałe muszą leżeć w MAGAZYNIE SIECIOWYM montowanym przy starcie albo w "
                 "usłudze zarządzanej. Druga zasada: instancja ma być BEZSTANOWA — wszystko, co "
                 "potrzebne do działania, odtwarza KONFIGURACJA i SKRYPT URUCHOMIENIOWY, bo "
                 "ręczne zmiany na maszynie też znikną przy następnej wymianie."
             ),
             expect="Szablon i odtwarzanie; dysk lokalny ulotny, dane w magazynie sieciowym, instancja bezstanowa."),

        Task(key="gcp-v-limity-kwoty", domain="gcp", difficulty=4,
             tags=["statyczna"],
             title="GCP: skalowanie zatrzymało się na dwudziestej instancji",
             prompt=(
                 "Automatyczne skalowanie stanęło na dwudziestu instancjach, choć obciążenie "
                 "rośnie dalej i konfiguracja pozwala na dwieście. Wyjaśnij, gdzie szukać "
                 "ograniczenia i jak je zdjąć bezpiecznie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kwot", "quota", "limit", "przydział", "przydzial", "przydziel"],
                 ["projekt", "konto", "organizacj", "per projekt", "region"],
                 ["prośb", "prosb", "wniosek", "zwiększen", "zwiekszen", "podniesien"],
                 ["strefa", "stref", "region", "zasób", "zasob", "cpu", "adres", "dysk", "ile"],
             ]),
             solution=(
                 "Skalowanie nie zatrzymuje się na konfiguracji, tylko na LIMICIE platformy: "
                 "KWOTA (quota) jest PRZYDZIELONA PER PROJEKT, REGION i TYP ZASOBU — procesory, "
                 "adresy, dyski, a nawet liczba instancji. Widać ją w konsoli monitoringu kwot. "
                 "Zdjęcie: złożyć WNIOSEK o ZWIĘKSZENIE dla konkretnego zasobu w konkretnym "
                 "regionie i poczekać na akceptację. Bezpiecznie: rozłożyć obciążenie na kilka "
                 "STREF/REGIONÓW (kwoty sumują się, choć pojedyncza pula nie rośnie), sprawdzić, "
                 "czy nie wyczerpał się ADRES IP albo DYSK, bo one mają osobne limity, i "
                 "zostawić zapas na skalowanie w górę w godzinach szczytu."
             ),
             expect="Kwota per projekt/region/zasób; wniosek o zwiększenie, rozłożenie po strefach, zapas."),

        Task(key="gcp-v-prywatne-polaczenie", domain="gcp", difficulty=4,
             tags=["statyczna"],
             title="GCP: ruch do usługi wychodzi publicznie, choć sieć ma prywatne podsieci",
             prompt=(
                 "Instancje bez publicznych adresów nie mogą pobrać pakietów z internetu, a "
                 "jednocześnie mają łączyć się z usługami zewnętrznymi bez wychodzenia na świat. "
                 "Wyjaśnij oba wymagania i jak je pogodzić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["nat", "translacj", "cloud nat", "brama", "wyjści", "wyjsci", "egress"],
                 ["prywatn", "private service", "prywatne połączen", "prywatne polaczen", "peering", "punkt końcow"],
                 ["adres", "ip", "publiczn", "bez publicznego", "nie ma publiczn"],
                 ["tras", "rout", "tabel", "domyśln", "domysln", "priorytet", "brama"],
             ]),
             solution=(
                 "Dwa różne wymagania i dwa różne mechanizmy. (1) Pobieranie z internetu bez "
                 "publicznego ADRESU wymaga translatora adresów: brama NAT wraz z TRASĄ domyślną "
                 "wskazującą na nią — pakiety wychodzą, ale instancja nie ma PUBLICZNEGO IP. "
                 "(2) Połączenie z usługą zewnętrzną po sieci prywatnej wymaga PRYWATNEGO "
                 "POŁĄCZENIA (peering usług / prywatny punkt końcowy), które wprowadza adres "
                 "usługi do twojej sieci. Pogodzenie: TRASY o różnych PRIORYTETACH — bardziej "
                 "szczegółowa trasa do usługi prowadzi przez prywatne połączenie, a reszta "
                 "domyślnej ruchu idzie przez NAT. Ważne, by nie tworzyć trasy domyślnej do "
                 "prywatnego połączenia, bo wtedy cały ruch pójdzie w złe miejsce."
             ),
             expect="NAT dla wyjścia bez publicznego IP, prywatne połączenie dla usług; trasy o różnych priorytetach."),

        # ═════════════════════════════════════════════════════════════════ GCP U ══
        Task(key="gcp-u-koszt-bez-etykiet", domain="gcp", difficulty=5,
             tags=["statyczna"],
             title="GCP: połowa kosztów bez właściciela",
             prompt=(
                 "Dział IT płaci za chmurę, ale nie potrafi przypisać połowy kosztów do zespołów "
                 "ani produktów. Zaproponuj plan naprawy i wskaż, dlaczego samo dodanie etykiet "
                 "nie wystarczy."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["etykiet", "label", "tag", "oznaczen", "metadan"],
                 ["egzekwow", "wymusz", "polityk", "policy", "odrzuc", "blokuj", "walidacj"],
                 ["wyjątk", "wyjatk", "nieoznaczon", "brak etykiet", "rozdziel", "przypis"],
                 ["wspóln", "wspoln", "alokacj", "podział", "podzial", "klucz", "proporcj"],
                 ["proces", "właściciel", "wlasciciel", "przegląd", "przeglad", "raport", "cykliczn"],
             ]),
             solution=(
                 "Etykiety są warunkiem koniecznym, ale nie wystarczą, bo: (1) nikt ich nie "
                 "nakłada konsekwentnie — potrzebna jest POLITYKA, która ODRZUCA utworzenie "
                 "zasobu bez wymaganych etykiet (walidacja w pipeline, nie dobra wola), oraz "
                 "automatyczne uzupełnianie przy tworzeniu; (2) zasoby już istnieją i część "
                 "zostanie NIEoznaczona na zawsze — trzeba z góry ustalić WYJĄTKI i sposób "
                 "ROZDZIELENIA kosztów wspólnych (klucz podziału według zużycia lub liczby "
                 "użytkowników); (3) etykieta pokazuje, KTO płaci, ale nie KTO jest "
                 "WŁAŚCICIELEM decyzji — potrzebny proces: cykliczny RAPORT, przegląd z "
                 "zespołami i właściciel budżetu; (4) część usług rozlicza się inaczej (stawki "
                 "za jednostkę, koszty sieci), więc sam podział po etykiecie nie pokryje "
                 "całości. Sukces mierzy się ODSETKIEM kosztu przypisanego, nie liczbą etykiet."
             ),
             expect="Polityka egzekwująca etykiety, wyjątki dla istniejących, klucz podziału wspólnych, proces raportowania."),

        Task(key="gcp-u-multi-tenant", domain="gcp", difficulty=5,
             tags=["statyczna"],
             title="GCP: wielu klientów w jednej infrastrukturze",
             prompt=(
                 "Ten sam produkt ma być wydany wielu klientom w jednej infrastrukturze. "
                 "Opisz model izolacji i wskaż, gdzie izolacja pozornie istnieje, a w praktyce "
                 "przecieka."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["izolacj", "rozdziel", "separacj", "tenant", "dzierżawc", "dzierzawc"],
                 ["projekt", "konto", "organizacj", "granic", "hierarchi"],
                 ["tożsamośc", "tozsamosc", "rol", "uprawnie", "least privilege", "najmniejsz"],
                 ["dane", "wspóln", "wspoln", "baza", "schemat", "wiersz", "filtr", "sąsiedztwo", "sasiedztwo"],
                 ["kwot", "limit", "hałaś", "halas", "noisy neighbour", "sąsiad", "zasob"],
             ]),
             solution=(
                 "Izolacja ma trzy warstwy i każdą trzeba rozstrzygnąć osobno. (1) GRANICA "
                 "ZASOBÓW: najbezpieczniej PROJEKT (albo konto) na klienta — daje twardą "
                 "granicę uprawnień, KWOT i rozliczeń; wspólny projekt jest tańszy, ale granicę "
                 "trzeba wtedy odtworzyć miękko. (2) TOŻSAMOŚĆ: role nadawane na poziomie "
                 "klienta, NIGDY wspólna rola na całość, bo jedna pomyłka w WIĄZANIU otwiera "
                 "wszystkich. (3) DANE: współdzielona BAZA wymaga FILTRA wierszy w każdym "
                 "zapytaniu — jedno zapomniane zapytanie i klient widzi SĄSIADA; dlatego "
                 "izolację danych egzekwuje się warstwą (widoki, polityki wierszy) albo "
                 "rozdziela się SCHEMATY/instancje. Pozorna izolacja: wspólne KWOTY i wspólna "
                 "pamięć podręczna — jeden klient hałasujący (noisy neighbour) dławi pozostałych, "
                 "a wpisy w cache bez klucza klienta mieszają odpowiedzi. Dlatego limit na "
                 "klienta i klucz dzierżawcy w każdym kluczu cache to część architektury, nie "
                 "optymalizacja."
             ),
             expect="Projekt na klienta, role per klient, filtr wierszy lub osobny schemat, limity i klucz najemcy w cache."),

        # ═════════════════════════════════════════════════════════════════ GRPC H ══
        Task(key="grpc-h-wersja-komunikatu", domain="grpc", difficulty=3,
             tags=["statyczna"],
             title="gRPC: nowe pole wywróciło starego klienta",
             prompt=(
                 "Do komunikatu dodano pole i usunięto inne, po czym starsi klienci zaczęli "
                 "otrzymywać błędne wartości. Wyjaśnij regułę zgodności i jak zmienić schemat "
                 "poprawnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["numer", "numera", "tag", "identyfikator", "kolejny", "wolny"],
                 ["nie usuwaj", "nie wolno usuwa", "zarezerw", "reserved", "zakaz", "deprecat", "wycof"],
                 ["zgodnoś", "zgodnos", "kompatybiln", "wstecz", "stary klient"],
                 ["opcjonaln", "optional", "domyśln", "domysln", "brak wartości", "zero", "puste"],
             ]),
             solution=(
                 "W formacie komunikatu pole identyfikuje NUMER, nie nazwa — a numery muszą "
                 "zostać niezmienne. USUNIĘCIE pola i użycie tego NUMERU ponownie sprawia, że "
                 "stary klient czyta nowe dane pod starą interpretacją, więc dostaje bzdury. "
                 "Reguła ZGODNOŚCI WSTECZ: numerów nigdy nie wolno zwalniać ani przenumerowywać "
                 "— usuwanemu polu nadaje się status WYCOFANEGO i oznacza jako ZAREZERWOWANY "
                 "(reserved), a nowe pola biorą KOLEJNY WOLNY numer. Pola dodawane są zawsze "
                 "OPCJONALNE, z sensowną wartością DOMYŚLNĄ, a klient musi znieść ich BRAK."
             ),
             expect="Numer pola jest tożsamością; nie zwalniać numerów, reserved, nowe pola opcjonalne z domyślną."),

        Task(key="grpc-h-blad-bez-tresci", domain="grpc", difficulty=3,
             tags=["statyczna"],
             title="gRPC: klient nie wie, co poszło nie tak",
             prompt=(
                 "Wywołanie kończy się porażką, ale aplikacja nie potrafi pokazać "
                 "użytkownikowi żadnego sensownego tekstu ani rozróżnić porażki trwałej "
                 "od przejściowej. Wyjaśnij, czego brakuje i jak to uzupełnić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kod", "status", "code", "kanoniczn", "standardow"],
                 ["szczegół", "szczegol", "detale", "details", "metadan", "binary"],
                 ["rozróżn", "rozrozn", "przejściow", "przejsciow", "trwał", "trwal", "ponow"],
                 ["komunikat", "message", "opis", "wiadomoś", "wiadomos"],
             ]),
             solution=(
                 "Brakuje trzech warstw. (1) Poprawny, KANONICZNY KOD STATUSU — platforma ma "
                 "stały zestaw kodów (np. nieprawidłowy argument, nie znaleziono, wyczerpane "
                 "zasoby, niedostępne), a nie własne liczby; od KODU zależy, czy błąd jest "
                 "PRZEJŚCIOWY i wolno PONOWIĆ. (2) SZCZEGÓŁY błędu w standardowej strukturze "
                 "przypiętej do statusu (details z polami naruszającymi reguły), zamiast "
                 "sklejania tekstu w jeden string. (3) METADANE z identyfikatorem żądania, "
                 "żeby dało się powiązać błąd z logiem serwera; pole MESSAGE niesie KOMUNIKAT "
                 "dla człowieka, a nie tylko kod. Dzięki temu klient rozróżnia "
                 "błąd TRWAŁY (nie ponawiać, pokazać użytkownikowi pole) od PRZEJŚCIOWEGO "
                 "(ponowić z backoffem)."
             ),
             expect="Kanoniczny kod statusu, szczegóły błędu w details, metadane z identyfikatorem żądania."),

        Task(key="grpc-h-strumien-wolny-konsument", domain="grpc", difficulty=3,
             tags=["statyczna"],
             title="gRPC: strumień nie nadąża i serwer puchnie",
             prompt=(
                 "Serwer wysyła strumień danych szybciej, niż klient je przetwarza; pamięć "
                 "procesu rośnie. Wyjaśnij mechanizm kontroli przepływu i co zrobić, jeśli "
                 "nie wystarcza."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["okno", "window", "rozmiar", "bajt", "bufor", "przepustnic", "flow control"],
                 ["potwierdzen", "potwierdze", "ack", "zużyc", "zuzyc", "wolne miejsce", "gotowoś"],
                 ["strumien", "strumień", "stream", "chunk", "porcj"],
                 ["backpressure", "ciśnien", "cisnien", "spowolnij", "nie wysyłaj", "kolejk", "odrzu"],
             ]),
             solution=(
                 "Warstwa transportowa ma OKNO przepływu: nadawca może mieć w locie tylko tyle "
                 "BAJTÓW, na ile odbiorca ogłosił WOLNE MIEJSCE, a jego zwiększanie idzie przez "
                 "POTWIERDZENIA zużycia. Jeśli mimo to pamięć rośnie, problem jest WYŻEJ — w "
                 "aplikacji, która czyta porcję i odkłada ją do własnej KOLEJKI bez ograniczenia. "
                 "Rozwiązania: ograniczyć KOLEJKĘ i przetwarzać porcję zanim poprosi się o "
                 "następną, przenieść przetwarzanie na pulę o stałej liczbie wątków, a przy "
                 "trwale wolniejszym konsumencie — ZMNIEJSZYĆ produkcję (BACKPRESSURE po "
                 "stronie logiki) albo podzielić strumień i ODRZUCIĆ to, co nieaktualne."
             ),
             expect="Okno przepływu i potwierdzenia; rosnąca kolejka aplikacji wymaga backpressure."),

        # ═════════════════════════════════════════════════════════════════ GRPC V ══
        Task(key="grpc-v-streaming-vs-unary", domain="grpc", difficulty=4,
             tags=["statyczna"],
             title="gRPC: kiedy strumień, a kiedy zwykłe wywołanie",
             prompt=(
                 "Zespół przepisał wszystkie wywołania na strumienie, bo „są szybsze”, i "
                 "dostał gorsze wyniki oraz trudniejsze błędy. Wyjaśnij, co naprawdę daje "
                 "strumień, a co jest jego kosztem."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["narzut", "nagłów", "naglow", "handshake", "jedno połączen", "połączen", "polaczen"],
                 ["małe", "małych", "malych", "wiele wiadomoś", "wiele wiadomos", "porcj", "kawałk"],
                 ["kolejnoś", "kolejnos", "kolejn", "zamówien", "zamowien", "head-of-line", "blokuj"],
                 ["stan", "sesj", "sesję", "utrzymuj", "połączen trwał", "polaczen trwal", "reconnect", "wznów", "wznow"],
                 ["ponowien", "błąd", "blad", "połowicz", "polowicz", "idempotenc", "trudniejsz"],
             ]),
             solution=(
                 "Strumień nie jest uniwersalnie szybszy. Daje jedno: NARZUT połączenia i "
                 "NAGŁÓWKA płaci się raz, więc przy WIELU MAŁYCH WIADOMOŚCIACH wygrywa, a przy "
                 "jednym żądaniu–jednej odpowiedzi nie daje nic. Koszty są realne: (1) KOLEJNOŚĆ "
                 "— w jednym strumieniu wiadomości idą po kolei i jedna wolna blokuje następne "
                 "(head-of-line), więc niezależne zapytania trzeba rozdzielić; (2) STAN — trzeba "
                 "utrzymywać SESJĘ, obsłużyć zerwanie i WZNOWIENIE, a nie tylko pojedynczy "
                 "timeout; (3) BŁĘDY — awaria w połowie strumienia zostawia POŁOWICZNY efekt i "
                 "wymaga ustalenia, co już się stało, czyli IDEMPOTENCJI i punktów wznawiania. "
                 "Dlatego strumień stosuje się tam, gdzie jest ich naturalny kształt: "
                 "przesyłanie plików porcjami, subskrypcja zdarzeń, długie obliczenia z postępem."
             ),
             expect="Oszczędność narzutu przy wielu małych wiadomościach; koszt to kolejność, stan sesji i błędy częściowe."),

        Task(key="grpc-v-deadline-propagacja", domain="grpc", difficulty=4,
             tags=["statyczna"],
             title="gRPC: termin nie dociera do dalszej usługi",
             prompt=(
                 "Klient ustawia termin wywołania, ale usługa pośrednia wywołuje kolejną bez "
                 "terminu; po przekroczeniu czasu pracy nie ubywa. Wyjaśnij, jak termin powinien "
                 "podróżować i co się dzieje, gdy go zgubimy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["propagacj", "przekaz", "przekaż", "dziedzicz", "przenos", "nagłów", "naglow"],
                 ["pozostał", "pozostal", "budżet", "odejmij", "zmniejsz", "resztk", "część", "czesc"],
                 ["osierocon", "sierot", "dalej pracuj", "pracuje mimo", "marnuj", "zużywa", "zuzywa"],
                 ["anulow", "cancel", "przerwij", "rozgłoś", "rozglos", "kaskad"],
                 ["mniejsze", "krótsz", "krotsz", "nie dłuższ", "nie dluzsz", "najkrótsz", "najkrotsz",
                  "minimum", "min("],
             ]),
             solution=(
                 "Termin jest częścią kontekstu wywołania, ale nie przenosi się sam — usługa "
                 "pośrednia musi go ŚWIADOMIE PRZEKAZAĆ dalej jako nagłówek terminu. Powinna "
                 "przekazać BUDŻET, który jej ZOSTAŁ, czyli odjąć czas już zużyty, a nie "
                 "oryginalną wartość; dodatkowo nigdy nie ustawiać dłuższego terminu niż ten, "
                 "który dostała. Jeśli tego nie zrobi, powstają wywołania OSIEROCONE: klient "
                 "dawno dostał błąd, a dalsze usługi PRACUJĄ i ZUŻYWAJĄ zasoby na wynik, którego "
                 "nikt nie odbierze. Gdy termin upływa, anulowanie powinno ROZGŁOSIĆ się "
                 "KASKADOWO w dół, żeby każda warstwa przerwała pracę. W praktyce: zawsze "
                 "ustawiać termin na najwyższym poziomie i w każdej usłudze liczyć MINIMUM z "
                 "otrzymanego budżetu i własnych oczekiwań."
             ),
             expect="Przekazać pozostały budżet jako nagłówek, nigdy dłuższy; inaczej wywołania osierocone i kaskadowe anulowanie."),

        Task(key="grpc-v-metadane-sekret", domain="grpc", difficulty=4,
             tags=["statyczna"],
             title="gRPC: token uwierzytelniający wędruje w złym miejscu",
             prompt=(
                 "Aplikacja przekazuje token w metadanych wywołania i token trafia do logów "
                 "oraz do usług, które nie powinny go widzieć. Wyjaśnij, jak rozdzielić "
                 "metadane i jak przekazywać poświadczenia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["nagłów", "naglow", "header", "klucz", "prefiks", "binarn"],
                 ["poświadczen", "poswiadczen", "credential", "token", "uwierzytelnien", "uwierzytelnien"],
                 ["kanał", "channel", "połączen", "polaczen", "interceptor", "przechwyt", "warstw"],
                 ["log", "maska", "maskuj", "redakcj", "nie loguj", "wrażliw", "wrazliw"],
                 ["wyga", "krótkotrwał", "krotkotrwal", "odśwież", "odswiez", "rotacj", "zakres"],
             ]),
             solution=(
                 "Metadane mają dwie przestrzenie: zwykłe NAGŁÓWKI (widoczne, tekstowe) i "
                 "klucze BINARNE (z przyrostkiem -bin). Poświadczenia nie są danymi aplikacji, "
                 "więc nie wolno ich mieszać z metadanymi biznesowymi, które usługa przekazuje "
                 "dalej. Praktyka: (1) przekazywać token przez WARSTWĘ przechwytującą na "
                 "poziomie KANAŁU, a nie ręcznie w każdym wywołaniu; (2) w logach MASKA/"
                 "REDAKCJA nagłówków uwierzytelniających, bo inaczej sekret wycieka do "
                 "systemu logów; (3) tokeny krótkotrwałe z ODNOWIENIEM, a nie jeden długi; "
                 "(4) przy przekazywaniu dalej używać poświadczeń o ZAWĘŻONYM ZAKRESIE, żeby "
                 "usługa pośrednia nie mogła działać w imieniu użytkownika szerzej, niż musi."
             ),
             expect="Osobne metadane binarnych poświadczeń, przechwytywacz na kanale, maskowanie w logach, krótkie tokeny."),

        # ═════════════════════════════════════════════════════════════════ GRPC U ══
        Task(key="grpc-u-ponowienia-bezpieczne", domain="grpc", difficulty=5,
             tags=["statyczna"],
             title="gRPC: ponawianie, które psuje dane",
             prompt=(
                 "Klient ma ponawiać wywołania po błędach przejściowych, ale część operacji nie "
                 "wolno powtórzyć. Opisz reguły bezpiecznego ponawiania i miejsca, w których "
                 "ponowienie po cichu psuje dane."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["idempotentn", "idempotencj", "klucz", "identyfikator", "żądania", "zadania"],
                 ["kod", "status", "przejściow", "przejsciow", "niedostępn", "niedostepn", "wyczerpan"],
                 ["termin", "deadline", "budżet", "czas", "backoff", "wykładnicz", "wykladnicz", "jitter"],
                 ["koszt", "skutek", "zapisa", "zaksięgow", "zaksiengow", "przelew", "płatnoś", "platnos"],
                 ["deduplikacj", "wykryj", "wykrywanie", "powtórzon", "powtorzon", "okno", "okres"],
             ]),
             solution=(
                 "Ponawiać wolno tylko to, co jest IDEMPOTENTNE albo ma IDENTYFIKATOR ŻĄDANIA "
                 "służący do DEDUPLIKACJI. Reguły: (1) ponawiać wyłącznie KODY PRZEJŚCIOWE "
                 "(niedostępna usługa, wyczerpane zasoby, przekroczony TERMIN), nigdy "
                 "nieprawidłowy argument czy brak uprawnień; (2) pilnować TERMINU — ponowienie "
                 "nie może wyjść poza CAŁKOWITY BUDŻET czasu klienta, inaczej mnoży pracę bez "
                 "szansy na odpowiedź; (3) BACKOFF wykładniczy z JITTEREM i limitem prób. Gdzie "
                 "ponowienie psuje dane: operacje ze SKUTKIEM pieniężnym i licznikowe — "
                 "PRZELEW, PŁATNOŚĆ, ZAKSIĘGOWANIE, ZMNIEJSZENIE STANU. Tu ponowienie bez "
                 "DEDUPLIKACJI wykonuje operację dwa razy, a klient widzi jeden błąd. Dlatego "
                 "każde żądanie dostaje identyfikator, a serwer w OKNIE czasu pamięta, że taki "
                 "identyfikator już obsłużył, i zwraca ten sam wynik zamiast wykonywać pracę "
                 "ponownie."
             ),
             expect="Ponawiać tylko kody przejściowe w ramach budżetu czasu; operacje ze skutkiem wymagają klucza i deduplikacji."),


        # ═══════════════════════════════════════════ DOPEŁNIENIE 10b (9 zadań) ══
        Task(key="azure-u-odtwarzanie-po-awarii", domain="azure", difficulty=5,
             tags=["statyczna"],
             title="Azure: odtwarzanie po katastrofie na papierze i w praktyce",
             prompt=(
                 "Zespół twierdzi, że ma plan odtwarzania po katastrofie. Dokument opisuje "
                 "kopie zapasowe, ale nikt nigdy niczego nie odtworzył. Wyjaśnij, jak sprawdzić "
                 "ten plan i gdzie dokument rozjedzie się z rzeczywistością."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["rto", "rpo", "cel", "czas odtworzen", "utrat", "punkt odtworzen"],
                 ["próbn", "probn", "test", "ćwiczen", "cwiczen", "gra", "game day", "regularn"],
                 ["kopi", "backup", "migawk", "snapshot", "przechowywan", "niezmienn", "wersjonowan"],
                 ["odtworzen", "restore", "przywróc", "przywroc", "czas", "godzin", "dni", "kolejnośc", "kolejnosc"],
                 ["zależnoś", "zaleznos", "kolejnoś", "kolejnosc", "kolej", "tożsamośc", "tozsamosc", "sieć", "siec", "sekret"],
             ]),
             solution=(
                 "Plan bez PRÓBY jest życzeniem. Najpierw trzeba zapisać dwa cele: RTO (jak "
                 "szybko system wstaje) i RPO (ile danych wolno utracić) — bez nich nie da się "
                 "ocenić, czy KOPIE w ogóle wystarczają. Potem ĆWICZENIE: regularne, w "
                 "wyznaczonym terminie, z ODTWORZENIEM w czystym środowisku i zmierzonym "
                 "CZASEM. Dokument rozjedzie się z rzeczywistością w czterech miejscach: (1) "
                 "KOPIE istnieją, ale restore trwa GODZINY albo DNIE, bo dane trzeba "
                 "odtworzyć w odpowiedniej KOLEJNOŚCI; (2) brakuje zależności, o których nikt "
                 "nie pomyślał — TOŻSAMOŚĆ, SIEĆ, DNS, SEKRETY i certyfikaty; (3) kopie są w "
                 "tym samym regionie co katastrofa albo są niezmienne w złym sensie i nie da "
                 "się ich wersjonować; (4) plan nie mówi, kto podejmuje decyzję i jak ogłasza "
                 "przełączenie. Wniosek: miernikiem gotowości jest udane ćwiczenie, nie liczba "
                 "stron dokumentu."
             ),
             expect="RTO/RPO, ćwiczenia z pomiarem, weryfikacja kopii i kolejności; brakuje tożsamości, sieci, sekretów."),

        Task(key="azure-u-subskrypcje-governance", domain="azure", difficulty=5,
             tags=["statyczna"],
             title="Azure: dwadzieścia subskrypcji bez wspólnych zasad",
             prompt=(
                 "Firma ma wiele subskrypcji zakładanych przez różne zespoły; jedna nie ma "
                 "diagnostyki, inna otwarty dostęp publiczny. Zaproponuj model ładu i wskaż, "
                 "co trzeba zrobić z zasobami, które już istnieją."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["hierarchi", "grup", "management group", "organizacj", "poziom", "dziedzicz"],
                 ["polityk", "policy", "inicjatyw", "zestaw zasad", "przypisz", "egzekwow"],
                 ["istniejąc", "istniejac", "już utworzon", "juz utworzon", "stan obecn", "remediacj", "napraw"],
                 ["wyjątk", "wyjatk", "odstępstw", "odstepstw", "raport niezgodnoś", "niezgodnos"],
                 ["rol", "uprawnie", "least privilege", "najmniejsz", "dostęp", "dostep", "tożsamośc"],
             ]),
             solution=(
                 "Podstawa to HIERARCHIA GRUP ZARZĄDZANIA: zasady przypisuje się na POZIOMIE i "
                 "DZIEDZICZĄ się w dół, więc nie trzeba ich powtarzać w każdej subskrypcji. "
                 "Zasady: POLITYKI (najlepiej jako INICJATYWA — zestaw przypinany hurtem), które "
                 "EGZEKWUJĄ wymagania: diagnostyka, brak publicznego dostępu, dozwolone regiony, "
                 "wymagane etykiety. Kluczowa część to ISTNIEJĄCE zasoby: polityka działa "
                 "wstecz i pokaże je jako NIEZGODNE, ale sama ich nie naprawi — potrzebna "
                 "REMEDIACJA (zadanie naprawcze z tożsamością i uprawnieniami) albo świadome "
                 "WYJĄTKI z terminem i właścicielem. Bez tego zbioru wyjątków zespół szybko "
                 "wyłączy egzekwowanie i cały model padnie. Dodatkowo: ROLE nadawane na "
                 "poziomie grup, według NAJMNIEJSZYCH UPRAWNIEŃ, żeby nikt nie miał właściciela "
                 "całej organizacji „na wszelki wypadek”."
             ),
             expect="Hierarchia grup i dziedziczenie polityk, remediacja istniejących zasobów, rejestr wyjątków."),

        Task(key="gcp-v-replika-stare-dane", domain="gcp", difficulty=4,
             tags=["statyczna"],
             title="GCP: po zapisie odczyt zwraca starą wartość",
             prompt=(
                 "Aplikacja zapisuje rekord, a chwilę później odczyt zwraca poprzednią wersję. "
                 "Po kilku sekundach dane są już właściwe. Wyjaśnij mechanizm i jak zapewnić "
                 "odczyt własnych zapisów."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["replik", "opóźnien", "opoznien", "asynchroniczn", "kopi", "dogania", "lag"],
                 ["spójn", "spojn", "consistency", "ostateczn", "siln", "gwarancj"],
                 ["własnych zapisów", "wlasnych zapisow", "read-your-writes", "sesj", "token", "znacznik"],
                 ["główn", "glown", "primary", "lider", "leader", "zapisu", "zapisy"],
                 ["poziom", "poziomy", "silniejsz", "wymusz", "opcjonaln", "wybór", "wybor"],
             ]),
             solution=(
                 "Odczyt trafił na REPLIKĘ, która jeszcze nie DOGONIŁA zapisu — replikacja jest "
                 "ASYNCHRONICZNA, więc panuje SPÓJNOŚĆ OSTATECZNA, a nie SILNA. Widać to jako "
                 "LAG repliki. Gwarancja ODCZYTU WŁASNYCH ZAPISÓW wymaga jednego z trzech "
                 "rozwiązań: (1) czytać z GŁÓWNEGO węzła przez krótki czas po zapisie; (2) użyć "
                 "SESJI/TOKENU znacznika, który mówi, jak świeże dane muszą być, żeby odczyt "
                 "został obsłużony przez wystarczająco aktualną replikę; (3) podnieść POZIOM "
                 "spójności dla wybranych odczytów. Trzeba to rozstrzygnąć ŚWIADOMIE, bo "
                 "silniejsza spójność kosztuje opóźnienie i dostępność — wybiera się POZIOM, "
                 "nie „najlepszy”, tylko właściwy dla danej operacji."
             ),
             expect="Asynchroniczna replikacja i spójność ostateczna; odczyt z głównego, token sesji lub wyższy poziom spójności."),

        Task(key="gcp-u-potok-danych-idempotentny", domain="gcp", difficulty=5,
             tags=["statyczna"],
             title="GCP: potok danych po restarcie liczy wszystko dwa razy",
             prompt=(
                 "Potok przetwarza strumień zdarzeń i zapisuje agregaty. Po restarcie część "
                 "zdarzeń przetworzono ponownie i sumy się zawyżyły. Opisz, jak zbudować "
                 "potok odporny na powtórzenia i spóźnione zdarzenia."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["idempotentn", "idempotencj", "klucz", "deduplikacj", "ten sam efekt"],
                 ["punkt", "checkpoint", "znacznik", "offset", "pozycj", "wznów", "wznow", "restart"],
                 ["spóźnion", "spoznion", "late", "okno", "watermark", "znacznik czasu", "dopuszczaln"],
                 ["agregac", "sum", "licznik", "nadpisz", "upsert", "zamiast dodawac", "zamiast dodawać"],
                 ["transakcj", "atomow", "dokładnie raz", "dokladnie raz", "przynajmniej raz", "co najmniej"],
             ]),
             solution=(
                 "Trzeba pogodzić dwie rzeczy: przetwarzanie CO NAJMNIEJ RAZ (tak działa "
                 "odbiór z kolejki) i poprawny wynik, który wymaga efektu jak DOKŁADNIE RAZ. "
                 "Klucz to IDEMPOTENCJA: zapis robimy jako UPSERT po kluczu (identyfikator "
                 "zdarzenia albo klucz agregatu i okna), a nie jako DODAWANIE do licznika — "
                 "wtedy powtórzone zdarzenie NADPISUJE ten sam efekt, a suma się nie zawyży. "
                 "Stan potoku zapisujemy w PUNKCIE KONTROLNYM (checkpoint/offset), ale sam "
                 "checkpoint nie wystarcza, bo między zapisem a checkpointem może dojść do "
                 "restartu. Dla SPÓŹNIONYCH zdarzeń ustalamy OKNO i dopuszczalne opóźnienie: "
                 "zdarzenia starsze niż WATERMARK są kierowane do poprawki, żeby nie zmieniały "
                 "wyników już opublikowanych. Tam, gdzie potrzebny jest efekt transakcyjny, "
                 "łączy się zapis stanu i wyniku w jednej ATOMOWEJ operacji."
             ),
             expect="Idempotentny upsert zamiast dodawania, checkpoint plus atomowość, okna i watermark dla spóźnionych."),

        Task(key="gcp-u-koszt-pamieci-podrecznej", domain="gcp", difficulty=5,
             tags=["statyczna"],
             title="GCP: pamięć podręczna działa, ale rachunek wyższy niż bez niej",
             prompt=(
                 "Po dodaniu warstwy pamięci podręcznej obciążenie bazy spadło, a rachunek "
                 "wzrósł. Wyjaśnij, gdzie powstały koszty i jak ocenić, czy warstwa się opłaca."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["ruch", "transfer", "egress", "wyjści", "wyjsci", "sieć", "siec", "między stref"],
                 ["trafien", "hit rate", "trafność", "trafnosc", "chybien", "miss", "skuteczn"],
                 ["rozmiar", "pamięc", "pamiec", "pojemnośc", "pojemnosc", "nadmiarow", "rezerwacj"],
                 ["wygasa", "ttl", "unieważnien", "uniewaznien", "invalidacj", "świeżoś", "swiezos"],
                 ["model", "trafn", "koszt jednostkow", "porównan", "porownan", "opłacaln", "oplacaln", "zwrot"],
             ]),
             solution=(
                 "Koszty zwykle powstają w trzech miejscach. (1) RUCH SIECIOWY MIĘDZY STREFAMI "
                 "i TRANSFER WYJŚCIOWY: jeśli pamięć leży w innej strefie niż usługa, każde "
                 "trafienie płaci za EGRESS — a przy dużym wolumenie to więcej niż oszczędność "
                 "na bazie. (2) POJEMNOŚĆ: instancja z NADMIAROWĄ PAMIĘCIĄ albo REZERWACJA "
                 "liczona na szczyt, którego nigdy nie ma. (3) CHYBIENIA: przy niskiej "
                 "TRAFNOŚCI (hit rate) płacisz za warstwę, a i tak idziesz do bazy — warto "
                 "sprawdzić, czy klucze i TTL nie powodują ciągłego WYGASANIA. Ocena opłacalności "
                 "wymaga MODELU: koszt jednostkowy odczytu z bazy razy liczba odczytów "
                 "unikniętych, PORÓWNANY z kosztem warstwy i transferu. Bez tego zestawienia "
                 "„baza mniej obciążona” nie znaczy „taniej”. Zasada: kolokacja ze strefą "
                 "usługi, rozmiar według trafności, nie według szczytu."
             ),
             expect="Egress między strefami, nadmiarowa pojemność, niska trafność; porównanie kosztu jednostkowego."),

        Task(key="grpc-v-rownowazenie-polaczen", domain="grpc", difficulty=4,
             tags=["statyczna"],
             title="gRPC: dziesięć instancji, a obciążona jedna",
             prompt=(
                 "Za usługą stoi dziesięć instancji, ale niemal cały ruch idzie do jednej. "
                 "Wyjaśnij, dlaczego zwykły balanser tu nie wystarcza, i co zmienić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["połączen", "polaczen", "trwał", "trwal", "długo żyj", "dlugo zyj", "kanał", "kanal"],
                 ["warstw", "l4", "transport", "tcp", "na połączen", "na polaczen", "nie widzi żądań", "nie widzi zadan"],
                 ["żądani", "zadan", "wywołań", "wywolan", "request", "poziom aplikacji", "l7"],
                 ["równoważ", "rownowaz", "balans", "rozproszen", "rozłoż", "rozloz", "round robin", "polityk"],
             ]),
             solution=(
                 "Problem to TRWAŁE POŁĄCZENIE: kanał gRPC utrzymuje jedno DŁUGO ŻYJĄCE "
                 "połączenie, a balanser działający w WARSTWIE TRANSPORTU (L4) widzi tylko TCP — "
                 "NIE WIDZI POJEDYNCZYCH ŻĄDAŃ, więc raz wybrane połączenie zostaje na jednej "
                 "instancji. Rozwiązania: (1) RÓWNOWAŻENIE NA POZIOMIE APLIKACJI (L7), które "
                 "patrzy na WYWOŁANIA, a nie na połączenia; (2) odpowiednia POLITYKA po stronie "
                 "klienta z listą instancji i rozkładem round robin; (3) rozbicie jednego kanału "
                 "na wiele albo okresowe odświeżanie połączeń. Często wystarczy włączyć "
                 "rozwiązywanie nazw przez usługę odkrywania i odpytywanie o instancje, zamiast "
                 "trzymania jednego adresu wirtualnego."
             ),
             expect="Trwałe połączenie sprawia, że L4 widzi tylko TCP; równoważenie L7 lub polityka klienta."),

        Task(key="grpc-u-obserwowalnosc", domain="grpc", difficulty=5,
             tags=["statyczna"],
             title="gRPC: nie da się ustalić, która usługa spowalnia",
             prompt=(
                 "System ma trzydzieści usług i skargi na opóźnienia. Logi są, metryki są, ale "
                 "nikt nie potrafi wskazać, gdzie ginie czas. Zaproponuj plan obserwowalności "
                 "i wskaż pułapki pomiaru."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["ślad", "slad", "trace", "span", "kontekst", "propagacj", "korelacj"],
                 ["identyfikator", "request id", "id żądania", "id zadania", "korelacyjn", "nagłów", "naglow"],
                 ["metryk", "histogram", "percentyl", "p99", "sredni", "średni", "rozkład", "rozklad"],
                 ["narzut", "próbkowan", "probkowan", "sampl", "koszt", "obciążeni", "obciazeni"],
                 ["próg", "prog", "alert", "budżet", "budzet", "slo", "cel"],
             ]),
             solution=(
                 "Podstawa to rozproszony ŚLAD: każdy SPAN opisuje jedno wywołanie i jest "
                 "spięty wspólnym KONTEKSTEM, który musi być PRZEKAZANY przez gRPC dalej "
                 "(propagacja w metadanych). Bez propagacji ślady urywają się na granicy usług "
                 "i znowu nie wiadomo, gdzie ginie czas. Drugi filar: IDENTYFIKATOR ŻĄDANIA w "
                 "nagłówkach, obecny w każdym LOGU, oraz METRYKI opóźnień jako HISTOGRAM, a nie "
                 "średnia — średnia ukrywa ogon, a problemy siedzą w P99. Pułapki: (1) NARZUT — "
                 "śledzenie wszystkiego zmienia wydajność i kosztuje, więc próbkuje się "
                 "rozsądnie (SAMPLING); (2) zegary różnych maszyn nie są zsynchronizowane; (3) "
                 "brakuje STRONy wywołującej w metrykach, więc widać objaw, a nie źródło. Na "
                 "końcu ALERTY oparte na BUDŻECIE błędu (SLO), a nie na pojedynczych skokach, "
                 "bo inaczej zespół przestaje reagować."
             ),
             expect="Ślady z propagacją kontekstu, identyfikator w logach, histogramy i P99; narzut próbkowania."),

        Task(key="grpc-u-wersjonowanie-api", domain="grpc", difficulty=5,
             tags=["statyczna"],
             title="gRPC: dwie wersje kontraktu, jeden serwer",
             prompt=(
                 "Klientów nie da się zaktualizować naraz, a kontrakt trzeba zmienić w sposób "
                 "niekompatybilny. Opisz strategię i wskaż, co jest najtrudniejsze przy "
                 "współistnieniu wersji."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["pakiet", "pakietu", "namespace", "przestrzeń nazw", "przestrzen nazw", "wersj", "v2", "ścieżk", "sciezk"],
                 ["zgodnoś", "zgodnos", "kompatybiln", "stary klient", "wstecz", "równolegle", "rownolegle"],
                 ["tłumacz", "tlumacz", "adapter", "most", "konwersj", "mapowan", "warstw"],
                 ["deprecat", "wycof", "wyłącz", "wylacz", "usunięc", "usuniec", "stopniow", "migracj"],
                 ["telemetr", "metryk", "użycie", "uzycie", "który klient", "ktory klient", "wersji w użyciu", "monitor"],
             ]),
             solution=(
                 "Zmiana niekompatybilna wymaga NOWEJ PRZESTRZENI NAZW/Pakietu (v2) obok "
                 "starej, a nie modyfikacji istniejącego kontraktu — obie wersje działają "
                 "RÓWNOLEGLE, a stary KLIENT dostaje to, co dostawał. Serwer wdraża oba "
                 "serwisy, a wspólną logikę trzyma pod spodem; jeśli model danych się różni, "
                 "potrzebna jest warstwa TŁUMACZĄCA (ADAPTER), który mapuje stare żądania na "
                 "nowe. Najtrudniejsze są trzy rzeczy: (1) MIGRACJA po stronie klientów — "
                 "trzeba ich ZNALEŹĆ, a bez TELEMETRII mierzącej UŻYCIE poszczególnych WERSJI "
                 "nikt nie wie, kogo jeszcze blokuje wyłączenie; (2) okres WSPÓŁISTNIENIA — "
                 "obie wersje trzeba utrzymywać i testować, więc długość tego okresu musi mieć "
                 "właściciela i termin; (3) WYCOFANIE: oznaczenie jako przestarzałe, ostrzeżenia "
                 "w metadanych, potem twarde WYŁĄCZENIE w ogłoszonym terminie. Bez etapów "
                 "pośrednich powstaje albo wieczne utrzymywanie dwóch światów, albo zerwanie "
                 "klienta w piątek wieczorem."
             ),
             expect="Nowy pakiet v2 obok starego, adapter, telemetria użycia wersji, etapowe wycofanie."),

        Task(key="grpc-u-uwierzytelnianie-maszynowe", domain="grpc", difficulty=5,
             tags=["statyczna"],
             title="gRPC: usługa udaje użytkownika, choć nie powinna",
             prompt=(
                 "Usługa pośrednia wywołuje kolejną w imieniu użytkownika, ale ma też własne "
                 "uprawnienia; w praktyce działa z pełnią praw i zaciera, kto o co prosił. "
                 "Opisz model tożsamości dla komunikacji maszynowej i jego słabe punkty."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wzajemn", "dwukierunkow", "mtls", "certyfikat", "tls", "tożsamośc usług", "tozsamosc uslug"],
                 ["delegacj", "w imieniu", "on-behalf", "przekaz", "token wymian", "impersonacj", "actor"],
                 ["zakres", "scope", "zawęzi", "zawezi", "audience", "grupa odbiorc", "tylko ta usługa"],
                 ["audyt", "ślad", "slad", "kto", "oryginaln", "oryginaln", "łańcuch", "lancuch", "log"],
                 ["wyga", "żywot", "zywt", "krótk", "krotk", "rotacj", "odwołan", "odwolan"],
             ]),
             solution=(
                 "Komunikacja maszynowa potrzebna jest na dwóch poziomach. (1) Tożsamość SAMEJ "
                 "USŁUGI: WZAJEMNE uwierzytelnienie przez mTLS z CERTYFIKATEM, który niesie "
                 "tożsamość usługi — to ona, nie adres IP, mówi „kim jesteś”. (2) DELEGACJA: "
                 "gdy usługa działa W IMIENIU użytkownika, powinna przekazać token o ZAWĘŻONYM "
                 "ZAKRESIE (wymiana tokenu, impersonacja z jawnym aktorem), a nie używać własnej "
                 "pełni praw. Wtedy w każdym żądaniu widać ORYGINALNEGO użytkownika i usługę "
                 "pośrednią — AUDYT pokazuje ŁAŃCUCH, a nie tylko ostatnie ogniwo. Słabe "
                 "punkty: zbyt szerokie ZAKRESY i brak sprawdzania GRUPY ODBIORCÓW (token "
                 "ważny wszędzie zamiast tylko tu); ŻYWOT tokenu za długi, brak ROTACJI "
                 "certyfikatów i brak możliwości ODWOŁANIA tożsamości; oraz sytuacja, w której "
                 "usługa buforuje cudzy token i używa go po fakcie — wtedy delegacja przestaje "
                 "odzwierciedlać rzeczywistość."
             ),
             expect="mTLS jako tożsamość usługi, delegacja z zawężonym zakresem i aktorem, audyt łańcucha, rotacja."),
    ]
    register(zadania)
