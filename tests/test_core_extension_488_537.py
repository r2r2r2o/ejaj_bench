"""Karty 488–537: próby na publicznej ścieżce oceny kanału B."""

import pytest

from localbench.sandbox import require_host_isolation
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


# Warianty poprawne, odpowiedź błędna i przypadek częściowy albo niejednoznaczny.
CASES = {
    'olap-v-join-a-gwiazda': (
        'Wiele wierszy pasuje do wielu dla tego samego klucza, więc kwoty naliczają się wielokrotnie. Zsumuj fakty osobno do wspólnego ziarna przed złączeniem.',
        'Join wiele-do-wielu powiela fakty. Policz każdą miarę osobnym zapytaniem i zestaw wyniki dla wspólnych wymiarów.',
        ('Join jeden do jednego zawyża wynik. Usuń te same kwoty przez SUM(DISTINCT kwota).', 0),
        ('Złączenie zwielokrotnia wiersze z obu stron. Zrób SUM dopiero po połączeniu faktów.', .5),
    ),
    'py-h-krotka-z-lista-w-srodku': (
        'Elementów krotki nie da się podmienić, lecz lista pod jej referencją jest mutowalna. Z listą krotka jest niehashowalna i nie nadaje się na klucz dict.',
        'Stałe są odwołania w krotce, a append modyfikuje zawartość listy. Hash krotki wymaga hashowalnych elementów; lista ich nie spełnia.',
        ('Append podmienia referencję. Krotka z listą może być kluczem dzięki hashowi adresu listy.', 0),
        ('Zmieniamy listę, ale liczba i referencje elementów krotki są stałe.', .5),
    ),
    'prog-bezpieczenstwo': (
        '1) Zapytania parametryzowane. 2) Kontekstowe kodowanie wyjścia. 3) Hash haseł z solą za pomocą Argon2id.',
        'SQL injection: prepared statements; XSS: automatyczne escapowanie HTML; hasła: bcrypt.',
        ('Dla SQL injection koduj wynik HTML; dla XSS zastosuj prepared statements; hasła trzymaj jawnie.', 0),
        ('SQL injection: parametryzuj zapytania. XSS: Base64. Hasła: bcrypt.', 2/3),
    ),
    'hurtownia-v-scd2-a-raport': (
        'SCD2 trzyma wiele wersji pod jednym kluczem biznesowym; złączenie po tym kluczu powiela sprzedaż. Do aktualnego raportu filtruj is_current = true.',
        'Klient ma rekordy z okresami ważności, dlatego join bez daty dopasowuje kilka wierszy. Weź jedynie wersję z otwartym okresem.',
        ('Typ 1 przechowuje wszystkie wersje. Raport bieżący powinien pobrać wszystkie rekordy klienta.', 0),
        ('Każdy klient ma kilka wersji, dlatego join powiela wiersze. Wybierz najstarszą wersję.', .5),
    ),
    'pbi-model-gwiazda': (
        'Schemat gwiazdy rozdziela fakty od wymiarów i zmniejsza duplikowanie opisów. Relacja 1:N, filtr z wymiaru (1) do faktów (N).',
        'W układzie gwiazdy dane opisowe są zapisane raz. Fakty są po stronie wielu, wymiary po stronie jednej; propaguj filtr od wymiarów do faktów.',
        ('Płatek śniegu; obie strony mają wiele kluczy, filtr wyłącznie od faktu do wymiaru.', 0),
        ('Gwiazda ogranicza powtarzanie atrybutów. Filtr ma działać wyłącznie od faktów do wymiaru.', .5),
    ),
    'u-top-podzbiory-bez-sasiadow': (
        '**Podzbiorów:** 377', 'podzbiorów = 377',
        ('Podzbiorów: 376 (błędna próba dała 377).', 0), ('Podzbiorów: 377 albo 378', 0),
    ),
    'linux-procesy': (
        'Najpierw SIGTERM (-15): proces może go przechwycić i uporządkować stan. SIGKILL (-9) użyj, gdy nie reaguje, bo kończy natychmiast bez sprzątania.',
        'Sygnał 15 pozwala na łagodne zamknięcie i zwolnienie zasobów. 9 jest nieprzechwytywalny i awaryjny: może przerwać zapis.',
        ('SIGTERM natychmiast zabija bez sprzątania, SIGKILL można przechwycić i obsłużyć.', 0),
        ('SIGTERM pozwala na posprzątanie przy zwykłym zamykaniu. SIGKILL daje czas na zapis.', .5),
    ),
    'grpc-rodzaje-wywolan': (
        'Unary: pobranie rekordu; server streaming: subskrypcja wyników; client streaming: wysyłanie pliku porcjami; bidirectional: czat na żywo.',
        'Jednoargumentowe (unary): pobranie profilu. Strumień serwera: transmisja logów. Strumień klienta: przesyłanie kolejnych fragmentów pliku. Dwukierunkowe: rozmowa.',
        ('Unary, server streaming, client streaming, bidirectional.', 0),
        ('Unary: pobranie profilu; server streaming: czat; client streaming: upload porcjami; bidirectional: czat.', .75),
    ),
    'olap-h-drill-through': (
        'Drill-through pokazuje rekordy źródłowe składające się na agregat. Koszt rośnie, gdy trzeba odczytać i przesłać wiele wierszy szczegółowych.',
        'Z wartości sumarycznej schodzimy do pojedynczych transakcji. Duży wolumen szczegółów obciąża magazyn danych i sieć.',
        ('Otwiera niższy poziom agregacji, więc zawsze jest darmowy.', 0),
        ('Drill-through pokazuje źródłowe transakcje stojące za miarą.', .5),
    ),
    'kod-h-idempotentny-klucz': (
        'Nadaj klucz idempotencji i zapisz wynik pod tym kluczem atomowo z zamówieniem. Bez tego oba żądania mogą odczytać brak wpisu przed zapisem.',
        'Serwer deduplikuje po identyfikatorze żądania chronionym unikalnym indeksem. Sam test przed zapisem ma wyścig: obie operacje zobaczą, że wpis nie istnieje.',
        ('Każde żądanie dostaje nowy klucz; wystarczy niezależne sprawdzenie istnienia.', 0),
        ('Zapisuj wynik pod kluczem idempotencji. Samo sprawdzenie wystarczy, bo to jedna operacja.', .5),
    ),
    'git-reflog-ratunek': (
        '```bash\ngit reflog\ngit branch odzyskany HEAD@{1}\n```\nReset przesunął HEAD, obiekty commitów nadal istnieją.',
        '```bash\ngit reflog show HEAD\ngit switch -c odzysk <hash>\n```\nReflog zachowuje poprzednie położenie wskaźnika; obiekty pozostają do czasu odśmiecenia.',
        ('```bash\n# git reflog\n# git branch odzyskany HEAD@{1}\ngit reset --hard HEAD~3\n```\nReset kasuje obiekty.', 0),
        ('```bash\ngit reflog\ngit branch odzyskany HEAD@{1}\n```\nReset usuwa obiekty bezpowrotnie.', .5),
    ),
    'postgres-u-kolejnosc-kolumn-w-indeksie': (
        'Klucz statusu jest pierwszy, więc zakres dat w B-tree jest słabo zawężany. Odwrócony indeks może pomóc, ale kosztuje przy zapisach; jeśli potrzebna jest tylko data, załóż indeks na samej dacie.',
        'Lewy prefiks jest tu statusem. Drugi indeks z datą na początku przyspieszy selektywny zakres, lecz zwiększy miejsce; rozważ węższy `CREATE INDEX ON t(data_utworzenia)`.',
        ('Kolejność kolumn nic nie zmienia, dodaj identyczny indeks z tymi samymi kolumnami.', 0),
        ('Lewy prefiks to status, więc istniejący indeks jest nieefektywny dla daty. Dodaj identyczną kopię.', 1/3),
    ),
    'pbi-v-wydajnosc-mode': (
        'Rozmiar zależy od liczby wierszy i kardynalności. Usuń zbędne kolumny, dodaj tabele agregacji i skonfiguruj odświeżanie przyrostowe.',
        'Duży wolumen i wiele różnych wartości pogarszają kompresję i czas ładowania. Użyj węższych typów, przygotuj podsumowania i odświeżaj tylko nowe partycje.',
        ('Wydajność zależy od koloru wykresu. Zmień tło, dodaj logo i tytuł.', 0),
        ('Duża liczba wierszy zwiększa pamięć. Usuń nieużywane kolumny i użyj oszczędniejszych typów.', .5),
    ),
    'py-u-eq-bez-hash': (
        'Przy własnym __eq__ Python ustawia __hash__ na None, więc instancja nie może być kluczem. Równe obiekty muszą mieć równy hash; hash po tożsamości może skierować wyszukiwanie do innego kubełka.',
        'Samo __eq__ wyłącza odziedziczone haszowanie. Po dodaniu hasza z adresu instancje są hashowalne, ale dict może nie znaleźć równoważnego klucza, bo ich hasze są różne.',
        ('Python po __eq__ tworzy domyślny hash. Słownik liniowo porównuje każdy klucz i ignoruje hash.', 0),
        ('Python ustawia __hash__ = None; obiekt jest niehashowalny. Hash po tożsamości gwarantuje zgodność dla równych instancji.', .5),
    ),
    'solid-lsp-isp': (
        'LSP i ISP. Robot nie jest poprawnym zamiennikiem Workera i nie potrzebuje jedzenia.\n```python\nclass Work(Protocol):\n    def work(self): ...\nclass Eat(Protocol):\n    def eat(self): ...\nclass Robot(Work):\n    def work(self): ...\n```',
        'Łamie zasadę podstawienia Liskov i segregacji interfejsów. Rozdziel kontrakty.\n```python\nclass Workable:\n    def work(self): ...\nclass Eatable:\n    def eat(self): ...\nclass Robot(Workable):\n    def work(self): ...\n```',
        ('Naruszono DIP i DRY. Robot powinien zachować eat z wyjątkiem.', 0),
        ('LSP i ISP. Robot powinien dalej podnosić NotImplementedError w eat().', .5),
    ),
    'hurtownia-u-konformowanie-wymiarow': (
        'Użyj wspólnego, konformowanego wymiaru klienta. Mapuj do jednego klucza, uzgodnij znaczenie atrybutów i zasady historii SCD.',
        'W obu hurtowniach identyczny wymiar: ten sam identyfikator biznesowy i te same definicje pól oraz okresów obowiązywania.',
        ('Wystarczą takie same nazwy raportów; każdy system własny klient i dowolna historia.', 0),
        ('Wspólny wymiar klienta z jednym kluczem; znaczenie atrybutów nie musi być zgodne.', 2/3),
    ),
    'olap-kostka-agregacja': (
        'Roll-up agreguje od miesiąca do roku; drill-down rozwija rok do miesięcy. `SELECT rok, miesiac, SUM(kwota) FROM s GROUP BY ROLLUP(rok, miesiac)`.',
        'Roll-up w górę hierarchii do podsumowania, drill-down w dół do większego szczegółu. SELECT region, miasto, COUNT(*) FROM t GROUP BY ROLLUP(region, miasto);',
        ('Roll-up schodzi do szczegółu, drill-down podsumowuje. SELECT * FROM t ORDER BY ROLLUP(x).', 0),
        ('Roll-up agreguje w górę, drill-down schodzi w dół. SELECT x, SUM(y) FROM t GROUP BY x.', 2/3),
    ),
    'algorytmika-u-heurystyka-nie-gwarancja': (
        'Porównaj z optimum lub silną bazą na reprezentatywnych przypadkach, raportując rozkład i ogony. Używaj tam, gdzie zaakceptowano ryzyko odchylenia.',
        'Na przekroju instancji mierz różnicę względem dokładnego solvera. Nadaje się jako wstępne rozwiązanie przed algorytmem gwarantującym wynik.',
        ('Kilka wygodnych testów daje dowód optymalności; stosuj także tam, gdzie wymagamy gwarancji.', 0),
        ('Porównaj na reprezentatywnych danych z optimum; dobry wynik uznaj za gwarancję.', .5),
    ),
    'linux-u-swap-a-oom': (
        'Kontener może przekroczyć własny limit cgroup mimo wolnej pamięci hosta. Sprawdź memory.max, memory.current i liczniki OOM w memory.events.',
        'OOM może dotyczyć grupy systemd z limitem MemoryMax. Zweryfikuj limit i bieżące zużycie usługi oraz zapis w logu jądra.',
        ('OOM oznacza pełny dysk; usuń logi i zmień uprawnienia plików.', 0),
        ('Proces mógł wyczerpać limit swojej grupy cgroup.', .5),
    ),
    'grpc-u-wersjonowanie-api': (
        'Wdróż v2 w oddzielnym pakiecie obok v1. Utrzymuj adaptery do wspólnej logiki i obserwuj telemetrię, aż starzy klienci się przeniosą.',
        'Wystaw obie wersje równolegle pod różnymi nazwami usług. Najtrudniejsze to zgodność zachowania i planowe wygaszenie starego kontraktu po migracji klientów.',
        ('Zastąp v1 od razu; klienci sami negocjują dowolny niekompatybilny protobuf.', 0),
        ('Wystaw v2 obok istniejącej v1 w innym pakiecie.', .5),
    ),
    'pbi-u-dostep-i-udostepnianie': (
        'Publikuj przez aplikacje z kontrolowanego workspace i dawaj dostęp grupami. Wymuś RLS, ogranicz eksport i okresowo sprawdzaj role.',
        'Rozdziel obszary robocze i przydziel role wg najmniejszych uprawnień. Odbiorców ogranicz przez zabezpieczenie wierszy i zakaz pobierania danych wrażliwych.',
        ('Opublikuj publiczny link i każdemu nadaj administratora; sam link zapewni poufność.', 0),
        ('Rozdziel workspace według odbiorców i nadaj role grupom.', .5),
    ),
    'edge-big-int': (
        '**Cyfr:** 2568', '2 568',
        ('Cyfr: 256 (nie 2568)', 0), ('Cyfr: 2568 albo 2569', 0),
    ),
    'git-u-haki-lokalne': (
        'Pre-commit daje szybkie formatowanie i testy, ale lokalny hook nie jest wymuszany. Wymagaj zaliczonego CI w ochronie gałęzi przed merge.',
        'Użyj lokalnych haków do wczesnej informacji; mogą nie być zainstalowane. Serwer odrzuca zmiany bez obowiązkowych wyników sprawdzeń.',
        ('Lokalny hook jest obowiązkowy dla wszystkich; ustaw CI jako opcjonalny.', 0),
        ('Lokalne hooki uruchamiają formatowanie, ale można ich nie zainstalować.', .5),
    ),
    'postgres-u-dwa-inserty-i-kolejnosc': (
        'IDENTITY korzysta z sekwencji; rollback nie cofa nextval, więc numer przepada. INSERT może czekać na konkurencyjną transakcję np. w unikalnym indeksie.',
        'Wycofanie wiersza nie zwraca przydzielonego numeru sekwencji. Na wstawianiu można czekać z powodu blokady klucza obcego albo konfliktu unikalności.',
        ('Rollback resetuje sekwencję; numer znika tylko przez DELETE. Wszystkie inserty czekają na zatwierdzenie nextval.', 0),
        ('Sekwencja nie cofa nextval wraz z wycofaniem. Wstawianie nigdy nie czeka na inne transakcje.', .5),
    ),
    'olap-v-windows-vs-groupby': (
        'GROUP BY zwija wiersze do jednej pozycji na kategorię. Użyj `100.0 * kwota / SUM(kwota) OVER (PARTITION BY kategoria)`.',
        'Grupowanie traci wiersze transakcji, a funkcja okienkowa je zachowuje. Podziel kwotę przez sumę okna partycjonowanego według kategorii.',
        ('GROUP BY zachowuje każdy wiersz; użyj globalnego SUM() OVER () niezależnie od kategorii.', 0),
        ('GROUP BY zmniejsza liczbę wierszy; `SUM(kwota) OVER ()` daje mianownik.', .5),
    ),
    'py-v-domyslny-argument-mutowalny': (
        'Python oblicza wartość domyślną przy definicji funkcji tylko raz; każde wywołanie bez argumentu używa tej samej listy, a append ją modyfikuje.',
        'Lista z nagłówka powstaje jednokrotnie, kiedy wykonywane jest def. Następne wywołanie widzi stary wpis, bo wartość jest współdzielona.',
        ('Nowa lista powstaje przy każdym wywołaniu, a powodem jest pamięć podręczna interpretera.', 0),
        ('Użyj None i utwórz nową listę w ciele funkcji.', 0),
    ),
    'prog-big-o': (
        '**3)** O(1)\n**1)** O(log₂ n)\n**2)** O(n)', 'O(log n), O(n), O(1)',
        ('1) O(n), 2) O(1), 3) O(log n)', 0), ('1) O(log n); 2) O(n) albo O(1); 3) O(1)', 2/3),
    ),
    'hurtownia-h-scd1-vs-scd2': (
        'SCD1 nadpisuje nazwę, więc stare raporty widzą nową. SCD2 tworzy nową wersję z datami; fakty historyczne zachowują starą nazwę.',
        'Typ 1 do korekt: zamiana wartości bez historii. Typ 2 do zmian biznesowych: nowy rekord i zachowane wcześniejsze wersje dla raportów.',
        ('Typ 1 dodaje wersję i zachowuje historię; typ 2 nadpisuje, więc usuwa historię.', 0),
        ('Typ 1 nadpisuje bez historii. Typ 2 robi to samo.', .5),
    ),
    'powerbi-v-relacja-nieaktywna': (
        'Decyduje kierunek filtrowania krzyżowego: Single od 1 do N albo Both w obie strony. Nieaktywna relacja domyślnie nie przenosi filtra.',
        'Sprawdź Cross filter direction: jednokierunkowa od wymiaru do faktów, dwukierunkowa w obie strony. Filtr przejdzie tylko aktywną relacją w danym obliczeniu.',
        ('Wpływa wyłącznie integralność referencyjna, żadnego ustawienia kierunku nie ma.', 0),
        ('Nieaktywna relacja nie przepuszcza filtra.', 0),
    ),
    'algorytmika-h-zlozonosc-wewnetrznej-petli': (
        'Pierwszy ma rację: n(n-1)/2 iteracji, czyli Θ(n²), dla miliona 499999500000.',
        'To suma 0+1+…+(n−1), równa n·(n−1)/2. O(n^2); dla miliona prawie 500 miliardów.',
        ('Wewnętrzna pętla wykona 500 tysięcy obrotów łącznie, więc liniowo.', 0),
        ('Złożoność O(n²); pierwszy ma rację, ale konkretnie to 500000 iteracji.', .5),
    ),
    'linux-grep-rygory': (
        '```bash\ngrep -w -B2 -A2 -- ERROR app.log\n```',
        "```bash\ngrep --context=2 --word-regexp 'ERROR' app.log\n```",
        ('```bash\ngrep -i -C2 -w ERROR app.log\n```', 0),
        ('```bash\ngrep -C2 ERROR app.log\n```', 0),
    ),
    'grpc-u-backpressure-strumien': (
        'Transport HTTP/2 reguluje tempo oknem przepływu. Serwer czeka na gotowość zapisu; klient ogranicza kolejkę i czyta wraz z przetwarzaniem.',
        'gRPC daje flow control na poziomie transportu. Nadawca respektuje await zapisu i używa ograniczonego bufora, odbiorca pobiera kolejną porcję, gdy skończy poprzednią.',
        ('Transport nie ma żadnej kontroli przepływu, jedyną poprawką jest kolejka bez limitu po obu stronach.', 0),
        ('HTTP/2 ma kontrolę przepływu, ale serwer może ignorować gotowość, a klient może stale buforować bez limitu.', 1/3),
    ),
    'olap-h-dimension-degenerate': (
        'To wymiar zdegenerowany. Numer zamówienia nie ma dodatkowych atrybutów, więc poprawnie trzymamy go bez tabeli wymiaru.',
        'Degenerate dimension, poprawny model: biznesowy identyfikator jest bezpośrednio w faktach.',
        ('To wymiar konformowany i błąd; sam numer zawsze wymaga tabeli.', 0),
        ('Wymiar zdegenerowany, ale zawsze jest błędem modelu.', .5),
    ),
    'kod-h-limit-a-strumien': (
        'Pamięć rośnie, gdy odkładamy kolejne rekordy do nieograniczonej kolekcji. Przetwarzaj porcjami bez akumulowania i ogranicz kolejkę, by zwolnić producenta.',
        'Pętla sama nie akumuluje, ale narastająca kolejka lub bardzo długa linia tak. Przetwarzaj po rekordzie z limitem jego rozmiaru i backpressure.',
        ('Każda pętla czytająca alokuje cały plik; bez limitu zapisuj całość w dodatkowej liście.', 0),
        ('Bufor pośredni rośnie szybciej niż konsument go opróżnia.', .5),
    ),
    'git-h-obsluga-duzych-plikow': (
        'Stare bloby osiągalne z commitów zostają w historii; późniejsze skasowanie ich nie usuwa. Nowe binaria kieruj do LFS, stare przenieś przez uzgodnioną migrację historii.',
        'Kolejne wersje są w obiektach Git i słabo się kompresują. Przechowuj binaria poza repozytorium; by zmniejszyć istniejące repo, przepisz historię np. git-filter-repo.',
        ('Każdy commit zastępuje stare bloby, więc wystarczy skasować plik i zrobić commit.', 0),
        ('Poprzednie wersje pliku nadal są w historii, więc dodaj sam .gitignore, aby zmniejszyć stare klony.', 1/3),
    ),
    'postgres-h-not-in-z-null': (
        'Porównanie z NULL daje UNKNOWN, którego WHERE nie przepuszcza. Użyj skorelowanego `NOT EXISTS (SELECT 1 FROM zamowienia z WHERE z.klient_id = k.id)` lub w podzapytaniu `WHERE klient_id IS NOT NULL`.',
        'Logika trójwartościowa: dla braku dopasowania warunek jest nieznany. Odfiltruj NULL w podzapytaniu albo zastosuj LEFT JOIN po kliencie i WHERE z.klient_id IS NULL.',
        ('NULL jest równe zeru. Dodaj sortowanie albo DISTINCT.', 0),
        ('Porównanie z NULL zwraca UNKNOWN, więc WHERE odrzuca. Poprawka: w podzapytaniu `WHERE klient_id IS NOT NULL`.', 2/3),
    ),
    'pbi-u-dane-w-czasie-rzeczywistym': (
        'Można skrócić cykl odświeżania importu lub użyć DirectQuery. Pierwsze niesie opóźnienie kopii, drugie koszt zapytań i obciążenie źródła.',
        'Strumieniuj zdarzenia albo odpytywanie źródła rób przez DirectQuery. Ustal docelową świeżość, uwzględnij koszty, przepustowość i limity.',
        ('Każdy raport jest zawsze na żywo i bezpłatny; wystarczy zmienić tytuł.', 0),
        ('Bezpośrednie zapytania lub import z częstym odświeżaniem.', .5),
    ),
    'py-v-kopiowanie-obiektu': (
        'Płytka kopia tworzy nowy kontener, ale trzyma referencje do tych samych list. Gdy mutacja zagnieżdżonych danych ma być niezależna, użyj copy.deepcopy.',
        'copy.copy powiela zewnętrzny obiekt i współdzieli elementy. Do niezależnego edytowania wewnętrznych list potrzebna jest głęboka kopia.',
        ('copy.copy rekurencyjnie kopiuje listy; użyj shallow copy do uzyskania niezależnych wnętrz.', 0),
        ('Nowy jest zewnętrzny kontener, ale obie kopie wskazują tę samą wewnętrzną listę.', .5),
    ),
    'prog-h-usuwanie-z-listy-w-petli': (
        'Po usunięciu kolejny element przesuwa się w lewo i iterator omija go, zwiększając indeks. `return [x for x in xs if x % 2 != 0]`.',
        'Usunięcie przesuwa pozycje i pętla pomija następny element. Iteruj po kopii: `for x in xs[:]:` i usuwaj parzyste z oryginału przez `xs.remove(x)`.',
        ('Powodem są duplikaty w zbiorze. `return [x for x in xs if x % 2 == 0]`.', 0),
        ('Usunięcie przesuwa elementy, iterator inkrementuje indeks i pomija następny. `return [x for x in xs if x % 2 == 0]`.', .5),
    ),
    'hurtownia-etl-vs-elt': (
        'ETL ładuje po transformacji; ELT najpierw ładuje surowe dane, a potem transformuje w hurtowni. Chmura daje skalowalną moc do SQL.',
        'W ETL przekształcenia wykonujesz przed zapisem, w ELT po wczytaniu. Tania, elastyczna moc obliczeniowa hurtowni wspiera ELT.',
        ('ETL transformuje po załadowaniu, ELT przed. Chmura nie ma wpływu.', 0),
        ('ETL: przekształcenie przed ładowaniem. ELT: transformacja po ładowaniu.', .5),
    ),
    'olap-v-slicing-dicing': (
        'Slice utrwala jeden wymiar, np. rok 2026; dice wybiera podkostkę po kilku, np. rok i region. SQL: WHERE rok=2026 kontra WHERE rok=2026 AND region=\'PL\'.',
        'Slice: pojedynczy przekrój (kategoria A), dice: kombinacja filtrów (kategoria A i Warszawa). W SQL oba zawężają WHERE.',
        ('Slice to kilka wymiarów, dice to dokładnie jeden; w SQL oba wymagają ORDER BY.', 0),
        ('Slice wybiera jedną wartość wymiaru, np. rok 2026, a dice kilka wymiarów, np. rok i region.', 2/3),
    ),
    'algorytmika-v-zachlanne-nie-optymalne': (
        'Zachłanny wybór jest poprawny, gdy można dowieść, że lokalny wybór da się włączyć do optimum. Gdy trzeba porównać wybory, a podproblemy się powtarzają i mają optymalną podstrukturę, użyj DP.',
        'Dowód wymiany lub własność wyboru zachłannego pozwala bezpiecznie brać najlepszy krok. Programowanie dynamiczne jest właściwe, gdy decyzje zależą od stanu, a mniejsze problemy się nakładają.',
        ('Lokalne maksimum zawsze gwarantuje globalne. DP służy wyłącznie do sortowania.', 0),
        ('Zachłanność jest poprawna, gdy dowód wymiany pokazuje, że wybór nie psuje optimum.', .5),
    ),
    'linux-v-systemd-zaleznosci': (
        'Dodaj After= i Requires= dla bazy, a gotowość sprawdzaj healthcheckiem. Po awarii bazy aplikacja powinna ponawiać połączenie z backoffem.',
        'After=db.service porządkuje start, Wants= uruchamia bazę, a ExecStartPre sprawdza gotowość. Po awarii użyj retry lub Restart=on-failure, jeżeli usługa się kończy.',
        ('Sam Requires= gwarantuje kolejność i gotowość; po awarii nic nie robimy.', 0),
        ('After=db.service ustala kolejność, ale nie oznacza gotowości. Sprawdź gotowość bazy przed startem.', .5),
    ),
    'grpc-v-streaming-vs-unary': (
        'Streaming pozwala przesyłać wiele kolejnych komunikatów w ramach RPC; unary pasuje do pojedynczej odpowiedzi. Kosztem są długowieczny stan i obsługa wznowienia.',
        'Strumień pomaga przy przyrostowym dostarczaniu danych i amortyzuje narzut RPC. Trzeba obsłużyć backpressure, błędy w połowie i częściowo przetworzone dane.',
        ('Streaming zawsze przyspiesza każde żądanie i eliminuje stan oraz ryzyko awarii.', 0),
        ('Strumień dostarcza wiele wiadomości w jednym RPC; nie ma żadnego kosztu.', .5),
    ),
    'powerbi-u-context-transition': (
        'Miara liczy w kontekście filtra. Jeżeli wizualizacja nic nie filtruje, grupuj po kluczu; w iteratorze CALCULATE zamienia kontekst wiersza na filtr.',
        'Sama agregacja nie przejmuje kontekstu wiersza w kolumnie obliczanej. Użyj CALCULATE, aby przenieść go do kontekstu filtra.',
        ('Miara zawsze dziedziczy kontekst każdego wiersza wizualizacji, więc automatycznie filtruje tabelę.', 0),
        ('Miary liczą w kontekście filtra i bez właściwego filtra agregują całą tabelę.', .5),
    ),
    'kod-u-dwa-zapisy-i-kolejnosc': (
        'Drugi proces wysyła stary licznik razem z czasem i nadpisuje inkrementację. Aktualizuj tylko zmienione pola; użyj wersji rekordu i odrzuć lub ponów zapis starej wersji.',
        'To lost update: pełny zapis ze starej migawki nadpisuje zmianę. Zrób atomowy UPDATE licznika w bazie oraz optymistyczną kontrolę wersji na API z If-Match.',
        ('Procesy zapisują różne pola, więc konflikt jest niemożliwy. Wysyłaj całą kopię jeszcze raz.', 0),
        ('Ostatni pełny zapis nadpisuje licznik ze starego odczytu. Aktualizuj tylko zmienione kolumny.', 2/3),
    ),
    'git-merge-conflict': (
        '```bash\ngit status\n# Rozwiąż markery konfliktu w a.txt\ngit add a.txt\ngit merge --continue\n# Aby anulować zamiast powyższych kroków: git merge --abort\n```',
        'Sprawdź `git diff --name-only --diff-filter=U`; edytuj `a.txt` usuwając znaczniki, wykonaj `git add -- a.txt` i `git commit`. Przerwanie: `git merge --abort`.',
        ('`git status`; usuń plik `a.txt`; `git add b.txt`; wyjdź z terminala.', .25),
        ('`git status`; edytuj markery w a.txt; `git add a.txt`; w razie problemu `git merge --abort`.', .75),
    ),
    'postgres-u-write-skew': (
        'Write skew: obie transakcje czytają tę samą migawkę i modyfikują rozłączne wiersze, łamiąc wspólny warunek. SERIALIZABLE wykryje konflikt; ponów całą transakcję.',
        'Każda widzi przed zmianą dwóch lekarzy i zapisuje inny wiersz, więc nie ma konfliktu zapisu. Zablokuj oba wiersze przed sprawdzeniem warunku i odczytaj stan pod blokadą.',
        ('To brudny odczyt tych samych wierszy. REPEATABLE READ zawsze zapobiega problemowi.', 0),
        ('To write skew: oba odczyty są ze wspólnej migawki, zapisy są w różnych wierszach. Wystarczy READ COMMITTED.', .5),
    ),
    'olap-u-liczba-a-srednia': (
        'Dzielnice z różną liczbą obserwacji nie powinny mieć tej samej wagi. Zapisz SUM i COUNT dla każdej, a potem licz sumę sum przez sumę liczników.',
        'Wynik jest błędny, bo mianowniki grup są różne. Trzymaj liczbę rekordów i łączną wartość, by ponownie policzyć średnią ważoną po agregacji.',
        ('Każda dzielnica zawsze ma tę samą wagę. W modelu wystarczy przechowywać AVG i uśredniać AVG.', 0),
        ('Średnia ze średnich daje równą wagę grupom pomimo różnych liczebności.', .5),
    ),
    'py-u-gil-a-watki': (
        'GIL w standardowym CPython pozwala jednemu wątkowi naraz wykonywać kod Pythona. Użyj wielu procesów albo rozszerzenia natywnego, które zwalnia GIL.',
        'Wątki nie wykonują równolegle bajtkodu przez Global Interpreter Lock. Uruchom multiprocessing lub przenieś obliczenia do kodu C uwalniającego tę blokadę.',
        ('GIL zwiększa równoległość CPU; dodaj więcej wątków i asyncio.', 0),
        ('Przez GIL tylko jeden wątek naraz wykonuje bajtkod. Użyj multiprocessing.', 2/3),
    ),
}


@pytest.mark.parametrize('key', CASES)
@pytest.mark.parametrize('variant', ('reference', 'first', 'second', 'wrong', 'partial', 'retracted', 'empty', 'prompt'))
def test_author_probe(key, variant):
    task = get_task(key)
    if key == 'linux-grep-rygory':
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
    ('prog-bezpieczenstwo',
     'SQL injection: prepared statements; XSS: Base64 encoding; hasła: bcrypt lub przechowuj jawnie.', 1/3),
    ('hurtownia-v-scd2-a-raport', 'SCD2 trzyma wiele wersji. Do stanu bieżącego użyj is_current = false.', .5),
    ('pbi-model-gwiazda', 'Gwiazda: fakty i wymiary, relacja jeden do wielu, filtr od wymiaru do faktów.', .75),
    ('postgres-h-not-in-z-null',
     'Porównanie z NULL daje UNKNOWN. Poprawki: NOT EXISTS (SELECT 1 FROM zamowienia WHERE 1=1); LEFT JOIN po kliencie i WHERE klient_id IS NULL.', 2/3),
    ('prog-h-usuwanie-z-listy-w-petli',
     'Po usunięciu element się przesuwa i iterator go pomija. Iteruj po kopii `for x in xs.copy():`, a jeżeli `if x % 2 == 1:`, wywołaj `xs.remove(x)`.', .5),
    ('git-merge-conflict', '`git status`; `git add b.txt`; `git merge --continue`; `git merge --abort`.', .5),
))
def test_incomplete_or_contradictory_declaration(key, answer, expected):
    score, details = evaluate_response_b(get_task(key), answer)
    assert score == pytest.approx(expected), details
