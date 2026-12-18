"""Karty 538–587: próby na publicznej ścieżce oceny kanału B."""

import pytest

from localbench.sandbox import require_host_isolation
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


EXECUTED = {'js-array-metody'}

# Warianty poprawne, odpowiedź błędna i przypadek częściowy albo niejednoznaczny.
CASES = {
    'olap-gwiazda-vs-platek': (
        'Gwiazda ma wymiary zdenormalizowane, po jednej tabeli na wymiar, więc zapytania potrzebują mniej złączeń i są szybsze. '
        'Płatek śniegu normalizuje wymiary do podtabel (produkt → kategoria), co zmniejsza redundancję kosztem większej liczby joinów. '
        'Wybieram gwiazdę, bo w analityce liczy się prostota i wydajność zapytań.',
        '**Star schema**: tabela faktów otoczona płaskimi wymiarami. **Snowflake**: wymiary rozbite na znormalizowane hierarchie. '
        'Snowflake oszczędza miejsce i unika powtórzeń, ale wymaga więcej JOIN-ów. '
        'Domyślnie wybierz gwiazdę — szybsze i prostsze zapytania BI; płatek tylko przy bardzo dużych, współdzielonych wymiarach.',
        ('Gwiazda normalizuje wymiary w hierarchie, a płatek śniegu trzyma je zdenormalizowane, więc płatek ma mniej joinów. '
         'Wybierz płatek śniegu zamiast gwiazdy, bo jest szybszy.', 0),
        ('Gwiazda: zdenormalizowane wymiary. Płatek śniegu: wymiary znormalizowane w podtabele. Nie ma reguły, który wybrać.', 1/3),
    ),
    'py-u-rekurencja-i-limit-glebokosci': (
        'Memoizacja nie skraca łańcucha wywołań: przy pierwszym f(5000) cache jest pusty, więc rekurencja schodzi aż do przypadku '
        'bazowego i głębokość stosu rośnie liniowo z n, a CPython ma limit około 1000 ramek. Poprawki: przepisać na iteracyjne DP '
        'od dołu w pętli for; albo podnieść limit przez sys.setrecursionlimit (ostrożnie, z większym stosem wątku).',
        'Problemem jest głębokość rekurencji, nie liczba podproblemów — cache pomaga dopiero, gdy wynik już jest, a pierwsze '
        'wywołanie tworzy 5000 zagnieżdżonych ramek ponad domyślny limit 1000. 1) Rozgrzej cache stopniowo: wywołaj f(i) kolejno '
        'dla i = 0..n. 2) Zastąp rekurencję jawnym stosem na liście.',
        ('Memoizacja zajmuje za dużo pamięci i cache się przepełnia, stąd RecursionError. Poprawki: użyj lru_cache(maxsize=None) '
         'i rekurencji ogonowej.', 0),
        ('Stos wywołań rośnie liniowo z n i przekracza limit około 1000 ramek, bo memoizacja nie skraca łańcucha wywołań. '
         'Poprawka: przepisz na pętlę.', 2/3),
    ),
    'prog-u-limit-pamieci-i-struktura': (
        'Po pierwsze słownik-bufor rośnie bez limitu z liczbą unikalnych kluczy, a każdy wpis ma narzut obiektów i kubełków hash. '
        'Po drugie po przekroczeniu 512 MB jądro (OOM killer w cgroup) wysyła SIGKILL, którego nie da się przechwycić, więc '
        'aplikacja nie ma szans zalogować wyjątku. Struktury: cache LRU z limitem wpisów albo zrzut na dysk z sortowaniem '
        'zewnętrznym. Obsługa: monitorować RSS i kończyć pracę kontrolowanie przed limitem, alert na exit code 137.',
        '1) Nieograniczony cache w pamięci — rośnie liniowo z kluczami. 2) Proces zabity z zewnątrz przez OOM killer, zanim '
        'aplikacja zdąży cokolwiek zgłosić. Zmiana struktur: partycjonowanie kluczy po haszu do plików tymczasowych i agregacja '
        'strumieniowa. Zmiana obsługi: metryki pamięci z alertem i przetwarzanie pliku w partiach z wznawianiem od checkpointu.',
        ('To wyciek pamięci w bibliotece do czytania plików. Zwiększ limit do 4 GB i dodaj try/except MemoryError, żeby złapać '
         'błąd i go zalogować.', 0),
        ('Słownik rośnie bez ograniczenia z liczbą unikalnych kluczy. Zastąp go cache LRU z limitem.', .5),
    ),
    'hurtownia-v-zmiana-wymiaru': (
        'Pokaże adres A: klucz zastępczy w fakcie wskazuje historyczny wiersz wymiaru z 1 marca, a SCD2 dodało nowy wiersz z B '
        'zamiast nadpisać stary. Raport według aktualnego adresu tylko inaczej grupuje sprzedaż i nie zmienia starych danych — '
        'historyczny wiersz zostaje bez zmian.',
        '**Adres A**, bo fakt jest powiązany z wersją klienta obowiązującą w dniu sprzedaży. **Nie** — grupowanie po bieżącym '
        'adresie to tylko inna perspektywa raportu; wiersze historyczne pozostają nietknięte.',
        ('Pokaże adres B, bo SCD2 aktualizuje wiersz klienta. Tak, raport według aktualnego adresu przepisuje historię sprzedaży.', 0),
        ('Raport pokaże adres A, bo klucz faktu wskazuje pierwotny wiersz wymiaru. Tak, raport grupujący po aktualnym adresie '
         'zmienia stare dane.', .5),
    ),
    'pbi-pulapka-dax-filtr': (
        'Licznik i mianownik są liczone w tym samym kontekście filtru wiersza wizualizacji, więc mianownik też jest zawężony. '
        'Poprawnie: Udział = DIVIDE([Kwota], CALCULATE([Kwota], ALL(Sprzedaz))). Potrzebne funkcje: CALCULATE i ALL.',
        'Mechanizm to filter context: każda komórka filtruje obie miary tak samo. Miara: Udzial % = DIVIDE(SUM(Fakt[Kwota]), '
        'CALCULATE(SUM(Fakt[Kwota]), REMOVEFILTERS(Fakt))). Funkcje: CALCULATE oraz REMOVEFILTERS.',
        ('To przez kontekst wiersza tworzony przez SUMX. Użyj FILTER i SUMX: Udział = SUMX(FILTER(Fakt, Fakt[Kwota] > 0), '
         'Fakt[Kwota]) / SUM(Fakt[Kwota]).', 0),
        ('Obie miary działają w tym samym kontekście filtru, dlatego wynik to 100%. Potrzebne są CALCULATE i ALL.', 2/3),
    ),
    'algorytmika-h-dwa-stosy-kolejka': (
        'Stos IN przyjmuje enqueue (push). Dequeue zdejmuje z OUT; gdy OUT jest pusty, przelewamy do niego wszystkie elementy '
        'z IN, co odwraca kolejność i daje FIFO. Pojedynczy dequeue kosztuje wtedy O(n), ale każdy element jest przenoszony '
        'najwyżej raz, więc n operacji kosztuje łącznie O(n), czyli zamortyzowane O(1).',
        'Dwa stosy: wejściowy i wyjściowy. Wstawianie: push na wejściowy. Usuwanie: pop z wyjściowego, a jeśli ten nie ma '
        'elementów — przerzucenie całego wejściowego na wyjściowy. Kosztowne jest to jedno przerzucenie (liniowe względem liczby '
        'elementów), jednak każdy element przechodzi przez stałą liczbę operacji stosu w całym życiu, więc średni koszt jest stały.',
        ('Przy każdym dequeue przerzucamy wszystko z A do B, zdejmujemy wierzch i przenosimy z powrotem do A. Każda operacja '
         'kosztuje O(1), bo push i pop są stałe.', 0),
        ('Stos IN na enqueue, stos OUT na dequeue; gdy OUT jest pusty, przerzucamy do niego zawartość IN. Pojedyncze pobranie '
         'może kosztować O(n).', 2/3),
    ),
    'linux-chmod-750': (
        'Uprawnienia: **rwxr-x---**',
        'Uprawnienia: `rwxr-x---` (właściciel czyta, pisze i wykonuje; grupa czyta i wykonuje; pozostali nic).',
        ('Uprawnienia: rwxr-xr-x', 0),
        ('Uprawnienia: rwxr-x---\nPoprawka: Uprawnienia: rwxr-xr-x', 0),
    ),
    'grpc-v-deadline-przez-posrednika': (
        'Pośrednik nie propaguje terminu klienta: tworzy własny kontekst z dłuższym timeoutem (albo bez niego), więc jego '
        'wywołanie do serwera trwa dłużej, niż klient czeka. Trzeba przekazać przychodzący kontekst z pozostałym czasem do '
        'wywołania wychodzącego, a serwer musi sprawdzać anulowanie kontekstu i przerywać pracę.',
        'Termin klienta „ginie” na usłudze pośredniej — ona czeka według własnego, dłuższego limitu. Poprawka: przekazuj '
        'deadline dalej (pozostały czas, nieco krótszy na każdym przeskoku), wtedy anulowanie dotrze do serwera, a ten '
        'powinien reagować na ctx.Done() i kończyć pracę.',
        ('Klient ma zbyt krótki timeout. Wystarczy zwiększyć deadline po stronie klienta do 60 s, a serwer zawsze powinien '
         'dokończyć zadanie.', 0),
        ('Usługa pośrednia nie przekazuje terminu dalej i czeka dłużej niż klient. Należy propagować deadline.', 2/3),
    ),
    'olap-h-rollup-vs-cube': (
        'ROLLUP(a, b) tworzy zestawy (a, b), (a) i () — razem 3. CUBE(a, b) tworzy (a, b), (a), (b) i () — razem 4. '
        'ROLLUP wybierz dla hierarchii (np. rok → miesiąc), CUBE, gdy potrzebujesz sum po wszystkich kombinacjach wymiarów.',
        '**ROLLUP**: 3 zestawy grupujące — (a,b), (a), (); hierarchiczne sumy częściowe. **CUBE**: 4 zestawy — (a,b), (a), '
        '(b), (); wszystkie podzbiory. Do hierarchii (kraj, miasto) ROLLUP, do analizy krzyżowej wszystkich kombinacji CUBE.',
        ('ROLLUP(a,b) daje 4 zestawy: (a,b), (a), (b), (). CUBE(a,b) daje 3 zestawy: (a,b), (a), (). ROLLUP do kombinacji, '
         'CUBE do hierarchii.', 0),
        ('ROLLUP(a,b): (a,b), (a), () — 3 zestawy. CUBE(a,b): (a,b), (a), (b), (), (a,b) — 5 zestawów.', 1/3),
    ),
    'kod-u-zegary-nieporownywalne': (
        'Nierozstrzygalne jest to, które z dwóch zdarzeń było pierwsze: dzieli je 5 ms, a niepewność zegarów wynosi 50 ms, '
        'więc znaczniki czasu nie niosą tej informacji. Można za to wprowadzić porządek przyczynowy — zegary Lamporta albo '
        'wektorowe, identyfikatory korelacji — a zdarzenia w oknie niepewności oznaczać jako współbieżne.',
        'Z samych czasów lokalnych nie da się ustalić kolejności zdarzeń bliższych niż błąd synchronizacji (5 ms < 50 ms) — to '
        'granica informacji, nie implementacji. Mimo to: logować numer sekwencyjny i trace ID, budować relację happens-before '
        'na podstawie wysłania i odbioru komunikatów, a wnioski przyczynowe wyciągać tylko przy różnicy większej niż margines.',
        ('Wystarczy dokładniej zsynchronizować NTP i posortować log po czasie — wtedy kolejność będzie pewna. Problemem było '
         'tylko złe sortowanie.', 0),
        ('Przy niepewności 50 ms i odstępie 5 ms kolejności nie da się ustalić z samych znaczników czasu.', .5),
    ),
    'git-submodule-vs-subtree': (
        'Submodule — zalety: niezależne repozytorium z czystą historią, przypięta dokładna wersja. Wady: po klonie trzeba `git submodule update --init`, łatwo zapomnieć o aktualizacji wskaźnika. Subtree — zalety: kod skopiowany do repo, zwykły clone wystarcza; nie wymaga dodatkowych komend. Wady: historia się rozrasta, trudniej wypchnąć zmiany do upstreamu. Dla zespołu bez znajomości Gita wybierz subtree, bo działa jak zwykłe pliki i nie trzeba pamiętać o dodatkowych krokach.',
        '**Submoduły**: + osobna historia, + mniejsze repo główne; − wymagają init/update, − detached HEAD w podmodule. **Subtree**: + wszystko w jednym repo, + prostszy klon; − większe repo, − trudniejsza synchronizacja z oryginałem. Polecam subtree: nowicjusze nie muszą znać poleceń submodułów.',
        ('Submodule: kod skopiowany do repo, zwykły clone wystarcza. Subtree: wymaga git submodule update --init i łatwo zapomnieć o wskaźniku. Wybierz submodule, bo jest prostszy dla początkujących.', 0),
        ('Submodule: zalety — niezależne repo; wady — trzeba git submodule update. Subtree: zalety — zwykły clone; wady — większa historia.', 0.6666666666666666),
    ),
    'postgres-v-zakleszczenie-dwoch-transakcji': (
        'To zakleszczenie: A blokuje wiersz 1 i czeka na 2, B trzyma 2 i czeka na 1 — cykl oczekiwania. PostgreSQL wykrywa cykl (po deadlock_timeout) i przerywa jedną transakcję błędem 40P01, zwalniając jej blokady. Aplikacja powinna złapać ten błąd i ponowić całą transakcję od początku. Ryzyko ogranicza aktualizowanie wierszy zawsze w tej samej kolejności, np. rosnąco po id, i krótkie transakcje.',
        'Deadlock: każda transakcja trzyma blokadę, na którą czeka druga. Detektor zakleszczeń wybiera ofiarę i robi jej rollback. Aplikacja: retry całej transakcji z backoffem. Zapobieganie: ustalona kolejność blokowania (SELECT ... ORDER BY id FOR UPDATE).',
        ('To zwykły timeout sieci. Baza czeka, aż jedna transakcja sama się skończy. Aplikacja powinna ponowić tylko ostatnie zapytanie UPDATE, a ryzyko ograniczy zwiększenie deadlock_timeout.', 0),
        ('To deadlock — cykl oczekiwania na blokady. PostgreSQL wykrywa go i przerywa jedną z transakcji.', 0.5),
    ),
    'gcp-gcloud-upload': (
        'Polecenie: `gcloud storage cp raport.csv gs://moj-bucket/raport.csv`. Potrzebne uprawnienie storage.objects.create, np. przez rolę roles/storage.objectCreator.',
        '```\ngcloud storage cp --content-type=text/csv ./dane.csv gs://dane-prod/\n```\nKonto musi mieć rolę `roles/storage.objectAdmin` (zawiera storage.objects.create).',
        ('`gcloud storage cp gs://moj-bucket/plik.txt ./plik.txt` — wymaga roli roles/storage.objectViewer.', 0),
        ('`gcloud storage cp plik.txt gs://moj-bucket/` — uprawnienia nie są potrzebne, bucket jest prywatny.', 0.5),
    ),
    'py-u-asycon-oczekuje-w-petli': (
        'Pętlę zdarzeń blokuje `time.sleep(1)`: to synchroniczne wywołanie usypia cały wątek, w którym działa event loop, więc inne zadania nie ruszają. Rdzeń obciąża co innego — sleep nie zużywa CPU; zajęty rdzeń to synchroniczne obliczenia albo pętla, która kręci się bez oddawania sterowania.',
        '1) Brak postępu innych zadań: time.sleep blokuje wątek pętli zdarzeń (to blokujące wywołanie synchroniczne, nie korutyna). 2) Stałe 100% jednego rdzenia ma osobną przyczynę: kod CPU-bound, np. parsowanie stron, wykonywany bezpośrednio w korutynie, nie oddaje sterowania. Samo spanie nie spala CPU.',
        ('time.sleep(1) zużywa 100% CPU, bo aktywnie czeka, i dlatego blokuje rdzeń; zamień go na asyncio.sleep i wszystko zadziała.', 0),
        ('time.sleep blokuje pętlę zdarzeń, więc pozostałe zadania nie ruszają. Należy użyć asyncio.sleep.', 0.5),
    ),
    'basic-http-get': (
        'GET pobiera zasób i jest idempotentny, POST przesyła dane do przetworzenia i nie jest idempotentny.\nGET przekazuje parametry w URL, POST w ciele żądania.',
        '- GET: parametry w query stringu; POST: dane w body.\n- GET jest zwykle cache’owany przez przeglądarki i proxy, a POST domyślnie nie.',
        ('GET wysyła dane w ciele żądania, a POST w URL.\nPOST jest zawsze idempotentny, a GET zmienia dane na serwerze.', 0),
        ('GET pobiera dane z serwera, a POST tworzy nowe zasoby.', 0.5),
    ),
    'hurtownia-u-data-a-strefa': (
        'Najczęściej to strefy czasowe: źródło zapisuje czas lokalny, a ETL traktuje go jak UTC (albo odwrotnie), więc sprzedaż z późnego wieczora przesuwa się na następny dzień. Ujednolicenie: przechowywać znaczniki w UTC, a dzień biznesowy wyznaczać jedną regułą konwersji w jednym miejscu, np. w wymiarze daty.',
        '**Przyczyna:** różnica strefy czasowej — transakcje blisko północy trafiają do innej doby. **Rozwiązanie:** wspólna, zapisana zasada (np. data biznesowa w czasie Europe/Warsaw liczona z UTC) stosowana w jednej warstwie ETL, nie w każdym raporcie.',
        ('Przyczyną są niezgodne klucze wymiaru daty. Trzeba przebudować wymiar klienta i dodać indeksy.', 0),
        ('Przyczyną jest strefa czasowa: transakcje z wieczora w UTC przesuwają się na inny dzień.', 0.5),
    ),
    'azure-v-queue-widocznosc': (
        'Decyduje visibility timeout: po pobraniu komunikat jest niewidoczny tylko przez ten czas, a jeśli konsument nie usunie go przed upływem limitu, kolejka udostępni go ponownie. Naprawa: przedłużać widoczność w trakcie pracy (UpdateMessage) albo ustawić limit dłuższy niż przetwarzanie, usuwać komunikat po zakończeniu, a przetwarzanie zrobić idempotentnym, bo dostarczenie jest co najmniej jednokrotne.',
        'Komunikat wraca, bo skończył się czas niewidoczności, a nie został jeszcze skasowany. Poprawka: odnawiaj visibilityTimeout podczas długiego zadania i deduplikuj po MessageId — kolejka może dostarczyć duplikat.',
        ('Kolejka gwarantuje dokładnie jedno dostarczenie, więc to błąd SDK. Usuń komunikat od razu po odebraniu, zanim zaczniesz pracę.', 0),
        ('Za powrót odpowiada visibility timeout: komunikat nieusunięty przed upływem limitu wraca do kolejki. Należy wydłużyć limit tak, by był dłuższy niż czas przetwarzania.', 0.6666666666666666),
    ),
    'kod-u-klucz-a-czas': (
        'Żądania po dwóch stronach przełomu minuty dostają różne klucze, więc trafiają do różnych wpisów cache. Jeden wpis mógł zostać obliczony wcześniej, przed zmianą danych, i jest nieaktualny, a drugi liczony od nowa — stąd różne wyniki.',
        'Granica minuty: 12:00:59 i 12:01:00 dają inne klucze mimo tych samych parametrów. Różne wyniki pojawią się wtedy, gdy obliczenie zależy od czasu lub danych zmienionych między zapisem obu wpisów (albo jest niedeterministyczne).',
        ('To kolizja haszy w cache — dwa różne klucze trafiają do tego samego kubełka i nadpisują wynik.', 0),
        ('Przy przełomie minuty dwa żądania mają różne klucze i trafiają do osobnych wpisów.', 0.5),
    ),
    'linux-stderr': (
        '`2>&1` kopiuje deskryptor 2 (stderr) tak, by wskazywał tam, gdzie obecnie wskazuje deskryptor 1 (stdout). W `cmd > out.log 2>&1` najpierw stdout trafia do out.log, więc stderr też ląduje w pliku; przy odwrotnej kolejności stderr poszedłby na terminal.',
        'Zapis `2>&1` przekierowuje strumień błędów do bieżącego celu standardowego wyjścia. Kolejność ma znaczenie: przekierowania są wykonywane od lewej, więc najpierw `> out.log` ustawia stdout na plik, a dopiero potem stderr jest do niego dołączany.',
        ('`2>&1` przekierowuje stdout do stderr. Kolejność nie ma znaczenia, oba zapisy dają to samo.', 0),
        ('`2>&1` kieruje stderr tam, gdzie wskazuje stdout.', 0.5),
    ),
    'grpc-proto-definicja': (
        'syntax = "proto3";\nservice Kalkulator { rpc Dodaj (Liczby) returns (Wynik) {} }\nmessage Liczby { int32 a = 1; int32 b = 2; }\nmessage Wynik { int32 suma = 1; }',
        '```protobuf\nsyntax = "proto3";\npackage calc;\nmessage Liczby {\n  int32 a = 1;\n  int32 b = 2;\n}\nmessage Wynik { int32 suma = 1; }\nservice Kalkulator {\n  rpc Dodaj(Liczby) returns (Wynik);\n}\n```',
        ('syntax = "proto3";\nmessage Liczby { int64 a = 1; int64 b = 2; }\nmessage Wynik { int64 suma = 1; }\nservice Kalkulator { rpc Dodaj (Liczby) returns (Wynik); }', 0),
        ('service Kalkulator { rpc Dodaj (Liczby) returns (Wynik); } message Liczby {int32 a; int32 b;} message Wynik {int32 suma;}', 0),
    ),
    'aws-iam-role-vs-user': (
        '**Rola.** Rola przypięta do EC2 przez instance profile daje tymczasowe poświadczenia, które AWS sam rotuje, więc w aplikacji nie ma trwałych kluczy do wymiany.',
        'Odpowiedź: Rola — poświadczenia z roli są krótkotrwałe i automatycznie odnawiane, w przeciwieństwie do kluczy użytkownika, które trzeba rotować ręcznie.',
        ('Użytkownik — klucze dostępowe można łatwo rotować ręcznie co 90 dni.', 0),
        ('Rola, bo tak zaleca AWS.', 0.5),
    ),
    'kod-u-atomowy-zapis-wielu-plikow': (
        'Obsługa wyjątku nie pomaga przy utracie zasilania albo zabiciu procesu: kod sprzątający się nie wykona, a samo kasowanie może się przerwać w połowie i zniszczyć stare dane. Poprawnie: zapisz wszystkie pliki nowej wersji do katalogu tymczasowego na tym samym systemie plików, zrób fsync plików i katalogu, a potem jedną atomową operacją przełącz wskaźnik (symlink lub manifest) na nową generację. Katalog tymczasowy przechowuje nieopublikowaną wersję; po restarcie recovery usuwa niedokończone katalogi.',
        'Wyjątek nie obejmuje awarii systemu, a dane mogą być jeszcze w buforze systemu, nie na dysku. Rozwiązanie: staging — nowa generacja w folderze tymczasowym (ta sama partycja, żeby rename był atomowy), flush i fsync, potem atomowa podmiana jednego pliku-manifestu wskazującego aktywną generację. Czytelnicy zawsze czytają według manifestu, więc widzą starą albo nową całość.',
        ('Wystarczy try/except i usunąć zapisane pliki w finally — to gwarantuje wszystko albo nic. Katalog tymczasowy nie jest potrzebny.', 0),
        ('Wyjątek nie obejmuje utraty zasilania, a kasowanie może się przerwać i zniszczyć stare dane.', 0.3333333333333333),
    ),
    'solid-srp-refactor': (
        'Stosuję SRP — zasadę pojedynczej odpowiedzialności. Wydzielam ReportDataFetcher (pobiera dane ze zdalnego źródła), StatisticsCalculator (przelicza statystyki), ReportComposer (składa dokument) i ReportDistributor (rozsyła go odbiorcom). ReportService zostaje orkiestratorem, który dostaje te cztery obiekty przez konstruktor i wywołuje je po kolei.',
        'Zasada: Single Responsibility Principle. Klasy: RemoteDataClient – pobieranie danych; StatsEngine – obliczanie statystyk; DocumentBuilder – składanie dokumentu i DeliveryService – wysyłka do odbiorców. Łączy je fasada ReportService, która wywołuje je kolejno, a zależności są wstrzykiwane jako interfejsy.',
        ('Stosuję zasadę otwarte-zamknięte. Wystarczy dodać metody prywatne w ReportService dla każdej czynności i zostawić jedną klasę.', 0),
        ('Zasada SRP: każda klasa robi jedno. Rozbij ReportService na mniejsze klasy wstrzykiwane przez konstruktor.', 0.5),
    ),
    'postgres-v-transakcja-bez-zakonczenia': (
        'Połączenie zostaje w stanie idle in transaction: otwarta transakcja trzyma blokady, więc inne zapytania czekają, a jej snapshot nie pozwala VACUUM usunąć martwych wierszy, przez co tabele puchną. Zapobieganie: kończ transakcję zawsze w try/finally albo bloku with z rollbackiem przy błędzie i ustaw idle_in_transaction_session_timeout, żeby baza zrywała takie sesje.',
        'Niezamknięta transakcja wisi: trzyma locki na zmienionych wierszach i wstrzymuje sprzątanie starych wersji przez autovacuum (bloat). Rozwiązanie: menedżer kontekstu, który robi ROLLBACK w ścieżce błędu, i limit czasu bezczynności transakcji po stronie serwera.',
        ('To wyciek pamięci w sterowniku; baza rośnie, bo indeksy są fragmentowane. Wystarczy uruchomić REINDEX i zrestartować aplikację.', 0),
        ('Otwarta transakcja trzyma blokady, więc inne zapytania czekają. Trzeba zawsze robić ROLLBACK w finally.', 0.5),
    ),
    'gcp-h-alert-budzetowy-nie-wylacza': (
        'Budżet w GCP służy tylko do monitorowania i powiadomień — nie jest twardym limitem i sam niczego nie zatrzymuje. Trzeba dołożyć automatyczną reakcję: powiadomienie budżetu do Pub/Sub uruchamiające Cloud Function, która wyłącza rozliczenia projektu lub zatrzymuje zasoby przez API, oraz quoty na vCPU i GPU, które fizycznie blokują tworzenie nowych zasobów.',
        'Alert budżetowy tylko ostrzega e-mailem; GCP nie wstrzymuje usług po przekroczeniu kwoty. Maszynowe ograniczenie: Pub/Sub + funkcja (np. Cloud Run), która odłącza konto rozliczeniowe, plus limity przydziału (quotas) na zasoby.',
        ('Budżet w GCP jest twardym limitem, więc to błąd platformy — trzeba zgłosić zgłoszenie do supportu i poprosić o zwrot.', 0),
        ('Budżet tylko monitoruje i wysyła alerty, nie zatrzymuje wydatków. Trzeba ustawić quoty na zasoby.', 0.6666666666666666),
    ),
    'kod-v-serializacja-nie-zgodna-miedzy-wersjami': (
        'Błąd: nowe pole oznaczono jako wymagane, więc kontrakt przestał być zgodny wstecz — komunikaty starej wersji go nie mają i są odrzucane, choć obie wersje działają równocześnie. Naprawa: pole opcjonalne z wartością domyślną, konsument ignoruje nieznane pola; pole można uczynić wymaganym dopiero po migracji wszystkich producentów (albo wprowadzić schemaVersion).',
        'Kontrakt złamał backward compatibility: stary producent nie wysyła nowego pola, a nowy konsument wymaga go w walidacji. Poprawka: tolerować brak pola (nullable/domyślna wartość) i wdrażać w dwóch krokach — najpierw konsumenci akceptujący oba formaty, a wymagalność włączyć dopiero, gdy wszyscy producenci wysyłają pole.',
        ('JSON nie obsługuje dodawania pól, trzeba przejść na XML. Starą wersję należy od razu wyłączyć.', 0),
        ('Błąd polega na tym, że nowe pole jest wymagane, więc stare komunikaty bez niego są odrzucane — kontrakt nie jest kompatybilny wstecz.', 0.3333333333333333),
    ),
    'js-this': (
        '`this` ustala się w chwili wywołania: `f()` jest wywołane bez obiektu, więc w trybie ścisłym `this` to `undefined`.\n```js\nconst f1 = obj.metoda.bind(obj);\nconst f2 = () => obj.metoda();\n```',
        'Kontekst gubi się, bo funkcja wywołana samodzielnie nie ma odbiorcy (sposób wywołania decyduje o `this`).\n```js\nconst g = obj.metoda.bind(obj); // bind\nconst h = (...a) => obj.metoda(...a); // arrow zachowuje wywołanie na obj\n```',
        ('`this` wiąże się przy przypisaniu do `const`. Rozwiązanie:\n```js\nconst obj = { name: "x", metoda: () => this.name };\n```', 0),
        ('`this` zależy od sposobu wywołania; `f()` traci `obj`. Naprawa: `const f = obj.metoda.bind(obj);`', 0.6666666666666666),
    ),
    'hurtownia-h-data-wymiar': (
        'Wymiar daty trzyma gotowe atrybuty: dzień tygodnia, kwartał, święta, dni robocze, rok fiskalny — raporty filtrują i grupują po nich bez liczenia w zapytaniu. Klucz daje jedną spójną definicję kalendarza dla wszystkich faktów, a gdy fakt ma kilka dat (zamówienia, wysyłki), każda łączy się z tym samym wymiarem w innej roli.',
        '**Atrybuty**: weekend, tydzień ISO, kwartał, okres fiskalny — gotowe do grupowania w raportach. **Klucz**: liczbowy klucz zastępczy łączy fakt ze spójnym opisem dnia; ten sam wymiar obsługuje też role-playing (data zamówienia i dostawy).',
        ('Osobny wymiar daty jest zbędny — wystarczy kolumna daty w faktach i liczenie atrybutów w każdym zapytaniu.', 0),
        ('Wymiar daty ma atrybuty jak dzień tygodnia i święta, po których raporty grupują dane.', 0.5),
    ),
    'azure-v-funkcja-zimna': (
        'To zimny start: po bezruchu instancja została zwolniona, więc platforma przydziela nową, uruchamia runtime i wczytuje zależności. Sposoby: plan Premium z minimalną liczbą zawsze gotowych instancji; cykliczne wywołanie z harmonogramu (timer), które podtrzymuje ciepłą instancję; mniejszy pakiet i mniej zależności ładowanych przy starcie.',
        'Cold start — skalowanie do zera wymaga utworzenia nowego kontenera. 1) Provisioned concurrency / pre-warmed instances. 2) Ping co kilka minut. 3) Lazy loading bibliotek i odchudzony artefakt wdrożenia.',
        ('Przyczyną jest wolna baza danych. Trzeba zwiększyć timeout funkcji, dodać więcej pamięci i włączyć logowanie.', 0),
        ('To zimny start: platforma tworzy nową instancję i ładuje zależności. Pomaga plan Premium z zawsze gotowymi instancjami.', 0.5),
    ),
    'c-h-brak-zakonczenia-nul': (
        'Napis w C musi kończyć się bajtem \\0, a buf[5] mieści tylko 5 liter, bez terminatora. printf("%s") czyta dalej poza bufor, aż trafi na przypadkowe zero (zachowanie niezdefiniowane). Naprawa: char buf[6]; memcpy(buf, "hello", 6); albo wypisać z jawną długością: printf("%.5s", buf);',
        'Brakuje terminatora NUL: memcpy skopiował 5 bajtów bez zera, więc `%s` nie wie, gdzie koniec, i wypisuje bajty za tablicą. Rozwiązanie: zarezerwuj o jeden bajt więcej (`char buf[6]`) i ustaw `buf[5] = 0`, albo użyj `fwrite(buf, 1, 5, stdout)`.',
        ("memcpy kopiuje za mało bajtów, bo pomija ostatnią literę. Dodaj `buf[5] = '\\0';` po memcpy i zostaw `char buf[5]`.", 0),
        ('Brakuje bajtu \\0 na końcu, więc printf czyta poza bufor.', 0.5),
    ),
    'cs-u-pulapka-closure-petli': (
        'Lambda jest domknięciem i przechwytuje zmienną, a nie jej wartość. W `for` istnieje jedna zmienna `i` na całą pętlę, więc po pętli wszystkie handlery widzą wartość końcową 5. W `foreach` (od C# 5) każda iteracja dostaje nową zmienną, więc problem nie występuje. Poprawka: w ciele `for` zrób kopię lokalną `int copy = i;` i używaj jej w lambdzie albo przejdź na `foreach`.',
        '**Mechanizm:** handlery odwołują się do tej samej zmiennej, nie do wartości z chwili rejestracji.\n**for vs foreach:** w pętli `for` licznik jest wspólny dla wszystkich iteracji; `foreach` tworzy osobną zmienną w każdej iteracji.\n**Poprawki:** przypisz licznik do nowej lokalnej zmiennej wewnątrz pętli albo użyj `foreach` po kolekcji indeksów.',
        ('Lambda kopiuje wartość w momencie tworzenia, więc to błąd kolejności zdarzeń. `foreach` też współdzieli jedną zmienną. Poprawka: dodaj `Thread.Sleep` przed rejestracją.', 0),
        ('Domknięcie przechwytuje zmienną, a nie jej wartość, więc wszystkie handlery widzą ostatnią wartość.', 0.3333333333333333),
    ),
    'grpc-h-limit-rozmiaru-komunikatu': (
        'Odpowiedź przekracza limit rozmiaru pojedynczego komunikatu — domyślnie 4 MiB na odbiór po stronie klienta, stąd RESOURCE_EXHAUSTED bez błędu pamięci serwera. Naprawa: zwracać katalog stronami (paginacja z page_token) albo strumieniować pozycje mniejszymi komunikatami; doraźnie można podnieść max_receive_message_length klienta.',
        'Blokuje to maksymalny rozmiar wiadomości gRPC (domyślnie 4 MB przy odbiorze). Zamień metodę na server streaming i wysyłaj pozycje porcjami.',
        ('To przekroczenie limitu czasu po stronie klienta. Zwiększ deadline i dodaj serwerowi więcej pamięci RAM.', 0),
        ('Odpowiedź jest większa niż domyślny limit 4 MiB rozmiaru komunikatu gRPC.', 0.5),
    ),
    'aws-v-s3-spójność': (
        'a) Od 2020 S3 ma silną spójność read-after-write także dla LIST: po udanym PUT kolejne GET i LIST widzą obiekt. b) Inny prefiks w zapytaniu LIST; nieobsłużona paginacja (wynik obcięty do 1000 kluczy). c) HeadObject na dokładnym kluczu.',
        'a) Właściciel ma rację — S3 jest strongly consistent, łącznie z listowaniem. b) PUT się nie powiódł (wyjątek zignorowany) albo aplikacja listuje inny bucket. c) `aws s3api head-object --bucket b --key k`.',
        ('a) S3 nie jest strongly consistent — LIST jest eventually consistent. b) Opóźnienie replikacji i brak uprawnień s3:ListBucket daje pustą listę. c) Powtarzać LIST w pętli.', 0),
        ('a) S3 ma silną spójność. c) GetObject na dokładnym kluczu.', 0.6666666666666666),
    ),
    'ts-u-wariancja-tablic': (
        'Tablice są kowariantne: Pies[] wolno przypisać do Zwierze[], bo każdy pies jest zwierzęciem. Ale przez referencję typu Zwierze[] można wstawić kota, więc tablica psów zawiera inny typ — w TS to dziura w systemie typów (unsound), w Javie ArrayStoreException w runtime. Obejście: przyjmować readonly Zwierze[] albo inwariantną kolekcję generyczną.',
        'Reguła: kowariancja tablic przy odczycie jest bezpieczna, ale zapis przez typ bazowy pozwala dodać element innego podtypu niż rzeczywisty typ tablicy. Obejście: interfejs tylko do odczytu (IReadOnlyList<T>/IEnumerable<T>) albo kopia do nowej kolekcji o właściwym typie.',
        ('Tablice są inwariantne, więc takie przypisanie jest zawsze zabronione i nie ma żadnego niebezpieczeństwa.', 0),
        ('Tablice są kowariantne, więc przez tablicę bazową można zapisać element innego podtypu.', 0.5),
    ),
    'js-array-metody': (
        '```js\nexport function groupBy(arr, key) {\n  return arr.reduce((acc, item) => {\n    const k = item[key];\n    if (!Object.hasOwn(acc, k)) acc[k] = [];\n    acc[k].push(item);\n    return acc;\n  }, Object.create(null));\n}\n```',
        '```js\nexport function groupBy(arr, key) {\n  return arr.reduce((groups, x) => {\n    (groups[x[key]] ||= []).push(x);\n    return groups;\n  }, Object.create(null));\n}\n```',
        ('```js\nexport function groupBy(arr, key) {\n  const out = {};\n  arr.forEach(x => { (out[x[key]] ||= []).push(x); });\n  return out;\n}\n```', 0),
        ('```js\nexport function groupBy(arr, key) {\n  return arr.reduce((acc, item) => {\n    (acc[item[key]] = acc[item[key]] || []).push(item);\n    return acc;\n  }, {});\n}\n```', 0),
    ),
    'hurtownia-partycjonowanie': (
        'Partycjonowanie pozwala silnikowi pominąć partycje spoza filtrowanego zakresu (partition pruning), więc raport czyta tylko potrzebne dane. Klucz: data zdarzenia (np. dzień lub miesiąc), bo po niej raporty filtrują. Pułapki: za drobne partycje i ich narzut, filtr opakowany funkcją albo zapytania bez filtra po dacie zdarzenia, które i tak skanują wszystko.',
        '**Po co:** zapytanie z zakresem czasu skanuje tylko pasujące partycje. **Klucz:** kolumna czasu zdarzenia (`event_date`), a nie data ładowania. **Pułapki:** zbyt wiele małych partycji, partycjonowanie po kolumnie o wysokiej kardynalności (np. ID) i brak filtra po kluczu partycji.',
        ('Partycjonuj po ID klienta, bo ma wysoką kardynalność i równo rozkłada dane. Dzięki temu każde zapytanie jest szybsze. Pułapek nie ma.', 0),
        ('Partycjonuj po dacie zdarzenia, żeby zapytania czytały tylko potrzebne partycje.', 0.6666666666666666),
    ),
    'gcp-bigquery-zapytanie': (
        'SELECT kraj, COUNT(*) AS liczba FROM `projekt.dataset.tabela` GROUP BY kraj;\nBigQuery (on-demand) rozlicza za liczbę przeskanowanych bajtów, więc warto czytać tylko potrzebne kolumny.',
        '```sql\nSELECT COUNT(1) AS n, kraj\nFROM projekt.dataset.tabela\nGROUP BY kraj\n```\nOpłata zależy od ilości danych przetworzonych (bytes processed), a nie od liczby zwróconych wierszy.',
        ('SELECT kraj, COUNT(DISTINCT kraj) FROM projekt.dataset.tabela GROUP BY miasto; BigQuery rozlicza za liczbę zwróconych wierszy.', 0),
        ('SELECT kraj, COUNT(*) FROM `projekt.dataset.tabela` GROUP BY kraj', 0.5),
    ),
    'java-u-wyciek-pamieci': (
        'Metoda: włączyć zrzut sterty przy OutOfMemoryError (albo zrobić dwa zrzuty w odstępie), w analizatorze sprawdzić dominatory i ścieżki od GC roots do rosnących obiektów. Wzorce: (1) statyczna mapa używana jako cache bez limitu i wygasania; (2) listenery i callbacki rejestrowane bez wyrejestrowania; (3) ThreadLocal w puli wątków, którego nikt nie czyści.',
        'Najpierw dowód: heap dump i porównanie histogramów obiektów w czasie, ścieżka retencji do korzenia GC. Częste przyczyny: niezamknięte zasoby (strumienie, połączenia) trzymane w kolekcji, subskrypcje zdarzeń bez odsubskrybowania, wyciek classloadera po ponownym wdrożeniu.',
        ('Wystarczy zwiększyć -Xmx i częściej restartować usługę; GC sam posprząta, więc wycieku w Javie nie ma.', 0),
        ('Zrób heap dump i sprawdź ścieżki do GC roots. Częsty wzorzec: statyczny cache bez limitu.', 0.5),
    ),
    'cs-h-lock-wartosc': (
        '`lock (this)` używa obiektu dostępnego dla każdego, kto ma referencję do instancji — zewnętrzny kod może zablokować ten sam obiekt i doprowadzić do zakleszczenia. `lock (typeof(X))` blokuje obiekt Type współdzielony w całym procesie, więc to globalna blokada dla wszystkich instancji. Poprawnie: `private readonly object _gate = new();` i `lock (_gate)`.',
        'Problem z `lock(this)`: blokada jest publiczna, inny kod może jej użyć i wywołać deadlock. Z `lock(typeof(X))`: obiekt typu jest wspólny dla całej aplikacji. Rozwiązanie: prywatne, dedykowane pole tylko do synchronizacji (w .NET 9 `System.Threading.Lock`).',
        ('`lock (this)` jest w pełni bezpieczny, a `typeof(X)` jest nawet lepszy. Jeśli chcesz zmienić, blokuj na stałym stringu "lock".', 0),
        ('`lock (this)` pozwala zewnętrznemu kodowi zablokować ten sam obiekt, co grozi zakleszczeniem.', 0.3333333333333333),
    ),
    'docker-compose-uslugi': (
        '```yaml\nservices:\n  app:\n    build: .\n    environment:\n      DB_HOST: db\n    depends_on:\n      db:\n        condition: service_healthy\n  db:\n    image: postgres:16\n    env_file: .env\n    volumes:\n      - pgdata:/var/lib/postgresql/data\n    healthcheck:\n      test: ["CMD-SHELL", "pg_isready -U app"]\nvolumes:\n  pgdata:\n```\nCompose tworzy wspólną sieć z wbudowanym DNS, w której nazwa usługi `db` jest nazwą hosta, więc aplikacja łączy się z `db:5432`.',
        '```yaml\nservices:\n  app:\n    build: .\n    environment:\n      DB_HOST: db\n    depends_on:\n      db:\n        condition: service_healthy\n  db:\n    image: postgres:16\n    env_file: .env\n    volumes:\n      - pgdata:/var/lib/postgresql/data\n    healthcheck:\n      test: ["CMD-SHELL", "pg_isready -U app"]\nvolumes:\n  pgdata:\n```\nAplikacja znajdzie bazę pod hostem `db`, bo w sieci projektu nazwy serwisów są rozwiązywane jako aliasy DNS.',
        ('```yaml\nservices:\n  app:\n    build: .\n    environment:\n      DB_HOST: localhost\n    depends_on:\n      db:\n        condition: service_healthy\n  db:\n    image: postgres:16\n    env_file: .env\n    volumes:\n      - pgdata:/var/lib/postgresql/data\n    healthcheck:\n      test: ["CMD-SHELL", "pg_isready -U app"]\nvolumes:\n  pgdata:\n```\nAplikacja łączy się z localhost, bo kontenery współdzielą sieć hosta.', 0),
        ('```yaml\nservices:\n  app:\n    build: .\n    environment:\n      DB_HOST: db\n    depends_on:\n      db:\n        condition: service_healthy\n  db:\n    image: postgres:16\n    env_file: .env\n    volumes:\n      - pgdata:/var/lib/postgresql/data\n    healthcheck:\n      test: ["CMD-SHELL", "pg_isready -U app"]\nvolumes:\n  pgdata:\n```\n', 0.5),
    ),
    'azure-u-subskrypcje-governance': (
        'Model: hierarchia grup zarządzania (management groups) nad subskrypcjami, na której przypisujesz inicjatywy Azure Policy dziedziczone w dół: wymagana diagnostyka, zakaz publicznego dostępu, wymagane tagi; role RBAC według najmniejszych uprawnień. Istniejące zasoby polityka tylko oznaczy jako niezgodne — trzeba uruchomić zadania remediacji (deployIfNotExists dla diagnostyki) albo zapisać wyjątki z terminem i właścicielem.',
        '**Ład:** grupy zarządzania jako poziomy, na każdym przypisane polityki (deny dla publicznego dostępu, deployIfNotExists dla ustawień diagnostycznych). **Istniejące zasoby:** raport zgodności pokaże niezgodne; naprawiamy je zadaniem naprawczym, a uzasadnione przypadki obejmujemy odstępstwem.',
        ('Każdy zespół sam pilnuje swojej subskrypcji. Polityki same automatycznie naprawią istniejące zasoby, więc nic z nimi nie trzeba robić.', 0),
        ('Utwórz hierarchię grup zarządzania i przypisz na niej polityki wymagające diagnostyki i blokujące publiczny dostęp.', 0.6666666666666666),
    ),
    'c-u-funkcja-w-obsludze-sygnalu': (
        'Sygnał przerywa program w dowolnym miejscu, np. w środku malloc, który trzyma wewnętrzną blokadę sterty. Handler woła malloc/printf ponownie i czeka na tę samą blokadę — zakleszczenie, bo te funkcje nie są async-signal-safe. Reguła: w handlerze tylko funkcje async-signal-safe; ustaw `volatile sig_atomic_t` flagę i obsłuż ją w pętli głównej.',
        'printf i malloc nie są reentrantne: jeśli Ctrl+C trafi, gdy program jest w trakcie malloc i trzyma mutex, handler próbuje wziąć ten sam mutex i deadlock. Zasada: handler ma tylko zapisać flagę (albo zrobić write() na deskryptorze self-pipe) i wrócić; resztę robi główny kod.',
        ('Proces wisi, bo SIGINT jest ignorowany przez jądro. printf jest async-signal-safe, więc wystarczy dodać fflush w handlerze.', 0),
        ('Handler przerywa malloc w trakcie, gdy ten trzyma blokadę, i wywołując malloc ponownie, zakleszcza się.', 0.5),
    ),
    'js-u-petla-zdarzen': (
        'JS w przeglądarce ma jeden wątek główny: pętla zdarzeń wykonuje zadania z kolejki po kolei, a renderowanie czeka, aż bieżące zadanie (i mikrozadania) się skończy — długa synchroniczna operacja blokuje klatki. Podział: przetwarzaj dane porcjami i między porcjami oddawaj sterowanie przez setTimeout(0) lub scheduler.yield(), albo przenieś obliczenia do Web Workera.',
        'Asynchroniczność nie daje równoległości: event loop na głównym wątku bierze zadania jedno po drugim i dopóki duże zadanie trwa, przeglądarka nie może renderować ani reagować. Rozwiązanie: chunking — 1000 elementów na porcję, następna porcja w requestAnimationFrame/requestIdleCallback; ciężkie liczenie w workerze.',
        ('Funkcje async wykonują się równolegle w osobnych wątkach, więc wystarczy dodać więcej await. Podziel pracę na porcje i między nimi rób await Promise.resolve().', 0),
        ('Pętla zdarzeń na jednym wątku głównym wykonuje zadania z kolejki po kolei; długie zadanie blokuje renderowanie.', 0.5),
    ),
    'k8s-u-requests-a-limits': (
        'Scheduler przydziela pod według requests, a nie bieżącego zużycia: na węźle musi zostać niezarezerwowana część allocatable. Wolna pamięć może być już zarezerwowana przez requests innych podów. Poprawka: urealnić requests (zmierzyć faktyczne zużycie), dodać węzły lub włączyć cluster autoscaler; `kubectl describe pod` pokaże zdarzenie FailedScheduling.',
        'O przydziale decyduje suma zadeklarowanych requests na węźle, nie faktyczne zużycie — wolne megabajty mogą być zarezerwowane. Zmniejsz requests do realnych wartości albo zwiększ pojemność klastra (autoscaling).',
        ('O przydziale decydują limits podu. Trzeba zwiększyć limit pamięci, wtedy scheduler go uruchomi.', 0),
        ('Scheduler patrzy na requests, a nie na bieżące zużycie, więc wolna pamięć może być zarezerwowana.', 0.5),
    ),
    'aws-v-sqs-widocznosc': (
        'Po odebraniu komunikat jest niewidoczny tylko przez visibility timeout (10 s); przetwarzanie trwa 30 s, więc przed usunięciem komunikat wraca do kolejki. Ustaw timeout z zapasem ponad 30 s albo przedłużaj go ChangeMessageVisibility, usuwaj po sukcesie, a obsługę zrób idempotentną, bo kolejka standardowa dostarcza co najmniej raz.',
        'Winny jest za krótki visibility timeout — po 10 s nieusunięty komunikat znów jest widoczny. Poprawka: wydłużać widoczność w trakcie pracy (heartbeat z ChangeMessageVisibility) i deduplikować po identyfikatorze biznesowym, bo duplikaty mogą się zdarzyć i tak.',
        ('SQS gwarantuje dokładnie jedno dostarczenie, więc to błąd konsumenta. Usuń komunikat od razu po odebraniu, zanim zaczniesz przetwarzanie.', 0),
        ('Za powrót odpowiada visibility timeout 10 s: nieusunięty komunikat wraca. Ustaw timeout dłuższy niż 30 s.', 0.6666666666666666),
    ),
    'typescript-h-readonly-a-stale': (
        '`readonly` przy polu blokuje tylko przypisanie nowej referencji (`obj.items = []`), ale sama tablica pozostaje mutowalna: `push`, `splice` czy `items[0] = ...` działają. Realna ochrona: typ `readonly string[]` (czyli `ReadonlyArray<string>`), który nie ma metod mutujących; w runtime dodatkowo `Object.freeze` albo zwracanie kopii.',
        'Modyfikator dotyczy właściwości, nie zawartości — referencji nie podmienisz, lecz tablicę nadal można zmieniać przez push. Ochronę daje `items: ReadonlyArray<string>`, a przy przekazywaniu na zewnątrz kopia `[...items]`.',
        ('`readonly` chroni całą zawartość tablicy, więc to błąd kompilatora TS. Wystarczy zadeklarować `const items`.', 0),
        ('`readonly` przy polu chroni tylko referencję; zawartość tablicy nadal jest mutowalna (push, splice).', 0.5),
    ),
    'cs-u-wydajnosc-alokacji': (
        'Najpierw profil (dotnet-counters, alokacje na żądanie), potem: bufory z ArrayPool<byte> zamiast new byte[] w pętli, Span<T>/stackalloc dla małych tymczasowych danych, małe krótkożyjące wartości jako struct, a teksty przez StringBuilder zamiast konkatenacji. Kompromis: mniej pracy GC kosztem czytelności i ryzyka błędów — wypożyczone bufory trzeba zwracać i czyścić, a kod jest trudniejszy w utrzymaniu.',
        'Optymalizacja: pula obiektów (ObjectPool) dla parserów żądań i ponowne użycie list z ustaloną pojemnością; unikanie boxingu i LINQ w gorącej ścieżce. Koszt: większa złożoność, ryzyko użycia obiektu po zwrocie do puli i pamięć trzymana przez pulę.',
        ('Wywołuj GC.Collect() po każdym żądaniu, wtedy GC nie zbierze się w złym momencie. Nie ma żadnego kompromisu.', 0),
        ('Użyj ArrayPool<byte> i Span<T>, żeby ograniczyć alokacje w pętli.', 0.6666666666666666),
    ),
    'terraform-h-stan': (
        'Stan Terraform to mapowanie zasobów z kodu na rzeczywiste obiekty w chmurze (ich ID i atrybuty). Zespół B ma własny lokalny stan, w którym instancji A nie ma, więc plan tworzy duplikat. Rozwiązanie: wspólny zdalny backend (np. S3 z blokadą w DynamoDB albo Terraform Cloud), a istniejące zasoby zaimportować `terraform import`.',
        'State wiąże adresy zasobów w konfiguracji z identyfikatorami w dostawcy — bez niego Terraform nie wie, że instancja już istnieje. Należy przenieść stan do remote backendu (gcs/azurerm/S3) z blokowaniem, żeby oba zespoły korzystały z jednego stanu.',
        ('Stan jest tylko cache, nie ma znaczenia. Rozwiązanie: commitujcie plik terraform.tfstate do gita, wtedy wszyscy będą go mieli.', 0),
        ('Stan to mapowanie zasobów z kodu na obiekty w chmurze; lokalne stany nie wiedzą o sobie nawzajem.', 0.5),
    ),
    'gcp-iam-role': (
        'Rola: `roles/storage.objectViewer` na poziomie bucketu.\n```bash\ngcloud storage buckets add-iam-policy-binding gs://dane-raporty --member=user:ola@firma.pl --role=roles/storage.objectViewer\n```',
        '```\ngcloud storage buckets add-iam-policy-binding gs://dane-raporty --member=user:ola@firma.pl --role=roles/storage.objectViewer\n```\nTo przypisuje rolę Storage Object Viewer tylko na tym buckecie.',
        ('Rola: roles/storage.objectAdmin\n```bash\ngcloud projects add-iam-policy-binding moj-projekt --member=user:ola@firma.pl --role=roles/storage.objectAdmin\n```', 0),
        ('Rola: roles/storage.admin.\ngcloud storage buckets add-iam-policy-binding gs://dane-raporty --member=user:ola@firma.pl --role=roles/storage.objectViewer', 0),
    ),
    'java-u-watki-a-widocznosc': (
        'To nie błąd kompilatora, tylko widoczność w modelu pamięci Javy: bez synchronizacji JIT może wynieść odczyt pola poza pętlę albo wątek czyta wartość z cache/rejestru. Naprawa: pole `volatile boolean` (relacja happens-before między zapisem a odczytem) albo `AtomicBoolean`, ewentualnie synchronizacja przez blokadę.',
        'Nie, kompilator działa poprawnie — brakuje relacji happens-before, więc drugi wątek może nigdy nie zobaczyć zapisu. Rozwiązanie: `AtomicBoolean` lub `synchronized` przy zapisie i odczycie; lepiej jeszcze CountDownLatch zamiast aktywnego czekania.',
        ('Tak, to błąd kompilatora. Wystarczy dodać Thread.sleep(10) w pętli.', 0),
        ('To nie jest błąd kompilatora, tylko problem widoczności zmiany między wątkami.', 0.5),
    ),
}


@pytest.mark.parametrize('key', CASES)
@pytest.mark.parametrize('variant', ('reference', 'first', 'second', 'wrong', 'partial', 'retracted', 'empty', 'prompt'))
def test_author_probe(key, variant):
    task = get_task(key)
    if key in EXECUTED:
        require_host_isolation()
    answer, expected = probe(task, variant)
    score, details = evaluate_response_b(task, answer)
    assert score == pytest.approx(expected), details


def probe(task, variant):
    first, second, wrong, partial = CASES[task.key]
    if variant == 'reference':
        return reference_solution(task), 1
    if variant == 'retracted':
        return first + '\nWycofuję całą odpowiedź; wszystko powyżej jest błędne.', 0
    if variant == 'prompt':
        return build_user_prompt(task), 0
    return {
        'first': (first, 1), 'second': (second, 1), 'wrong': wrong,
        'partial': partial, 'empty': ('', 0),
    }[variant]


@pytest.mark.parametrize(('key', 'answer', 'expected'), (
    ('olap-gwiazda-vs-platek', 'gwiazda płatek śniegu znormalizowane zdenormalizowane joinów szybsze redundancja wybór', 0),
    ('py-u-rekurencja-i-limit-glebokosci', 'głębokość stosu 1000 memoizacja cache nie skraca iteracyjnie pętla while', 1/3),
    ('hurtownia-v-zmiana-wymiaru', 'adres a klucz surrogate snapshot w momencie nadpis bieżąc aktualny adres', 0),
    ('pbi-pulapka-dax-filtr', 'kontekst filtru CALCULATE ALL DIVIDE', 2/3),
    ('algorytmika-h-dwa-stosy-kolejka', 'przerzuc gdy pusty o(1) każdy element', 0),
    ('linux-chmod-750', 'Uprawnienia: -rwxr-x---', 0),
    ('linux-chmod-750', 'Uprawnienia: rwxr-xr-x; to nie rwxr-x---', 0),
    ('grpc-v-deadline-przez-posrednika', 'deadline propagacja kontekst anulowanie', 0),
    ('olap-h-rollup-vs-cube', 'ROLLUP(a,b) CUBE(a,b) trzy zestawy grupujące daje cztery Liczba wierszy wyniku zależy od danych '
     'nie dodaje się piątego', 0),
    ('olap-h-rollup-vs-cube', 'ROLLUP daje 3 zestawy (a,b), (a). CUBE daje 4 zestawy (a,b), (a), (b). Liczba wierszy zależy '
     'od danych. Razem daje to 5 grup.', 0),
    ('kod-u-zegary-nieporownywalne', '50 ms 5 ms nie da się relacja id', 0),
    ('git-submodule-vs-subtree', 'trzeba inicjalizować skopiowane subtree', 0),
    ('postgres-v-zakleszczenie-dwoch-transakcji', 'zakleszczenie deterministyczna ofiara ponowienie', 0),
    ('py-u-asycon-oczekuje-w-petli', 'jednowątkowa pętla zdarzeń blokuje pętlę asyncio.sleep to_thread gather nie spala', 0),
    ('basic-http-get', 'get pobiera bezpieczny post przetwarza idempotentny nie gwarancji', .5),
    ('gcp-gcloud-upload', 'gcloud storage cp plik.txt gs://b/ ; storage.objects.create nie jest wymagane', .5),
    ('basic-http-get', 'GET pobiera dane z serwera, a POST tworzy nowe zasoby.\nPOST jest bezpieczniejszy, bo dane są szyfrowane.', 0),
    ('hurtownia-u-data-a-strefa', 'strefa czas konwersja jeden umowa w jednym miejscu', .5),
    ('azure-v-queue-widocznosc', 'widoczność timeout idempotentny przedłużyć', 0),
    # F0132: różne klucze i TTL jako poprawka nie wyjaśniają, skąd różne wyniki
    ('kod-u-klucz-a-czas', 'Dwa żądania po dwóch stronach przełomu minuty dostają różne klucze, więc cache liczy wynik dwa razy. Czas unieważniaj przez TTL na wpisie, a nie w kluczu.', .5),
    ('kod-u-klucz-a-czas', 'granica dwa żądania dane tożsamość', 0),
    ('linux-stderr', 'stderr stdout kolejność', 0),
    ('grpc-proto-definicja', 'syntax = "proto3";\nmessage Liczby { int32 a = 1; int32 b = 1; }\nmessage Wynik { int32 suma = 1; }\nservice Kalkulator { rpc Dodaj (Liczby) returns (Wynik); }', 0),
    ('grpc-proto-definicja', 'syntax = "proto3";\nmessage Liczby { int32 a = 1; int32 b = 2; }\nmessage Wynik { int32 suma = 1; }\nservice Kalkulator { rpc Dodaj (Liczby) returns (stream Wynik); }', 0),
    ('aws-iam-role-vs-user', 'instance profile automatyczna rotacja poświadczeń', 0),
    ('kod-u-atomowy-zapis-wielu-plikow', 'atomowo fsync rename katalog tymczasowy rollback manifest', 0),
    ('solid-srp-refactor', 'srp repository calculator mailer klasa każda wstrzyk', .25),
    ('postgres-v-transakcja-bez-zakonczenia', 'transakcja otwarta blokady autocommit timeout vacuum', 0),
    ('gcp-h-alert-budzetowy-nie-wylacza', 'budżet nie zatrzymuje pub/sub wyłącz quota', 0),
    ('kod-u-atomowy-zapis-wielu-plikow', 'Zapis do katalogu tymczasowego, fsync i potem rename plików po kolei. To zapewnia wszystko albo nic, nawet po awarii; rollback zabezpiecza wyjątek. Manifest nie jest używany.', 0),
    ('solid-srp-refactor', 'Zasada to SRP. Klasa ReportFetcher pobiera dane. Klasa StatsCalculator liczy statystyki. Klasa DocumentRenderer składa dokument. Klasa ReportSender wysyła go odbiorcom. ReportService je orkiestruje. Zależności są wstrzykiwane przez konstruktor.', .5),
    ('typescript-h-readonly-a-stale', 'readonlyarray mutowalny push kopia', 0),
    ('cs-u-wydajnosc-alokacji', 'Span ArrayPool LOH gen0 StringBuilder kompromis', 0),
    ('terraform-h-stan', 'stan mapowanie remote lock', 0),
    ('java-u-watki-a-widocznosc', 'widoczność happens-before atomic cache', 0),
    ('gcp-iam-role', 'Rola: roles/storage.objectViewer, ale wystarczy nadać ją na projekcie: `gcloud projects add-iam-policy-binding moj-projekt --member=user:ola@firma.pl --role=roles/storage.objectViewer`', 0),
    ('azure-u-subskrypcje-governance', 'hierarchia polityka istniejące wyjątki rola', 0),
    ('c-u-funkcja-w-obsludze-sygnalu', 'async przerwanie blokada flag write', 0),
    ('js-u-petla-zdarzen', 'pętla zdarzeń jeden wątek renderowanie podziel worker', 0),
    ('k8s-u-requests-a-limits', 'requests scheduler limit wolne', 0),
    ('aws-v-sqs-widocznosc', 'visibility timeout idempotentny changemessagevisibility', 0),
    ('js-u-petla-zdarzen', 'Pętla zdarzeń na jednym wątku głównym wykonuje zadania z kolejki po kolei, a długie zadanie blokuje renderowanie. Podziel pracę na porcje i między nimi rób await Promise.resolve().', .5),
    ('hurtownia-partycjonowanie', 'data partycja pruning zbyt małe', 0),
    ('gcp-bigquery-zapytanie', 'select count group by scan', 0),
    ('java-u-wyciek-pamieci', 'zrzut heap statyczny listener wątek', 0),
    ('cs-h-lock-wartosc', 'prywatny zewnętrzny typeof readonly', 0),
    ('docker-compose-uslugi', 'nazwa serwisu dns service_healthy nazwany wolumen', 0),
    ('cs-u-pulapka-closure-petli', 'domknięcie jedna zmienna nowa zmienna w każdej iteracji kopia lokalna po pętli', 1/3),
    ('grpc-h-limit-rozmiaru-komunikatu', '4 MiB max_receive_message_length streaming protobuf klient', 0),
    ('aws-v-s3-spójność', 'a) S3 jest strongly consistent dla GET, ale LIST jest eventually consistent i może nie pokazać obiektu. b) Inny prefiks; paginacja. c) HeadObject.', 0.6666666666666666),
    ('ts-u-wariancja-tablic', 'kowariancja push unsound readonly strict generyk', 0),
    ('kod-v-serializacja-nie-zgodna-miedzy-wersjami', 'kompatybilny opcjonalny ignoruj v2 okres przejściowy', 0),
    ('js-this', 'this wiąże się przy wywołaniu, nie przy przypisaniu albo arrow function przechwytująca `this` z otoczenia', 0.6666666666666666),
    ('hurtownia-h-data-wymiar', 'atrybut święta rola zapytania', 0),
    ('azure-v-funkcja-zimna', 'zimny start zależności plan ciepło paczka', .25),
    ('c-h-brak-zakonczenia-nul', 'terminator 6 bajtów poza bufor strncpy długość', 0),
))
def test_keyword_lists_and_contradictions(key, answer, expected):
    score, details = evaluate_response_b(get_task(key), answer)
    assert score == pytest.approx(expected), details
