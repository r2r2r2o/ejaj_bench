"""Karty 388–437: odpowiedzi wyprowadzone z poleceń, None oznacza wzorzec."""

import pytest

from localbench.tasks import get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


CASES = {
    'crypto-euler-phi': [
        ('**φ(36) = 12**', 1),
        ('φ(36) = 36 × (1 − 1/2) × (1 − 1/3) = 12.', 1),
        ('phi(36) = 12 lub 18.', 0),
        ('phi(36) = 18 (12 to błąd).', 0),
        ('phi(36) = 12. Poprawka: 18.', 0),
    ],
    'alg-schody-kroki': [
        ('**Sposoby:** 89', 1),
        ('f(9) + f(8) = 55 + 34.\nSposoby: 89.', 1),
        ('Sposoby: 89 albo 55.', 0),
        ('Sposoby: 55 (89 to błąd).', 0),
        ('Sposoby: 89. Korekta: 90.', 0),
    ],
    'prog-v-wyscig-przy-tworzeniu-pliku': [
        ("Oba procesy mogą zobaczyć brak pliku przed zapisem. `open(sciezka, 'x')` tworzy wyłącznie nowy plik, "
         "atomowo; `FileExistsError` oznacza konflikt, nie nadpisanie.", 1),
        ('Między sprawdzeniem a zapisem inny proces może utworzyć plik. Użyj atomowego '
         '`os.open` z flagami `O_CREAT | O_EXCL | O_WRONLY`.', 1),
        ("Procesy ścigają się między sprawdzeniem a zapisem; naprawa to `open(path, 'w')`.", 0.5),
        ("Wyścig, atomowość, O_EXCL, nadpisanie, FileExistsError.", 0),
        ("`exists` rezerwuje plik; problemem jest parser CSV. Dodaj mutex.", 0),
        ("Oba widzą brak pliku i dopiero potem zapisują. Nie używaj `open(path, 'x')`.", 0.5),
    ],
    'ds-u-wybor-struktury-do-zadania': [
        ('Przynależność: zbiór haszujący, średnio O(1). Zadania według wagi: kolejka priorytetowa '
         'na kopcu. Ostatnie otwarcia: LRU na mapie i liście dwukierunkowej. Porównaj koszt '
         'częstych operacji oraz narzut pamięci.', 1),
        ('Do sprawdzania, czy widziano klucz, użyj hash set. Kolejkę obsłuży kopiec priorytetowy. '
         'Historię ostatnich unikalnych otwarć utrzymuj w słowniku z kolejnością, '
         'przenosząc ponownie otwarty element na początek. Rozważ koszt wyszukiwania i rozmiar danych.', 1),
        ('Kopiec do sprawdzania przynależności, zbiór bez kolejności do zadań, losowy wpis do historii.', 0),
        ('Do zadań według wagi użyj kolejki priorytetowej na kopcu.', 0.25),
        ('Hash, kopiec, LRU, złożoność, pamięć.', 0),
    ],
    'ml-przeuczenie': [
        ('Model zapamiętuje szum treningu zamiast uogólniać. Błąd na treningu spada, '
         'ale na walidacji rośnie; zastosuj wcześniejsze zatrzymanie.', 1),
        ('Overfitting: model dopasowuje się do szczegółów treningu i źle generalizuje. '
         'Accuracy w treningu jest wysoka, w teście niska. Pomaga regularyzacja L2.', 1),
        ('Model ma duży błąd i na treningu, i na walidacji; to na pewno overfitting. '
         'Dodaj więcej warstw.', 0),
        ('Przeuczenie to zapamiętywanie szumu treningu zamiast uogólniania.', 1 / 3),
        ('Trening, walidacja, regularyzacja, szum, generalizacja.', 0),
    ],
    'debug-h-zero-jako-falsz': [
        ('W Pythonie zero jest falsy, więc `not 0` jest prawdziwe. Ustal, że przy braku '
         'wyniku funkcja zwraca `None`, i sprawdzaj `wynik is None`.', 1),
        ('`not policz()` myli poprawne zero z błędem, bo 0 ma wartość logiczną False; '
         'niech funkcja zgłasza wyjątek przy błędzie zamiast zwracać wynik błędu.', 1),
        ('Zero jest fałszem, więc naprawa to `if wynik == 0: return blad()`.', 0.5),
        ('Zero jest prawdą, zatem not 0 daje fałsz.', 0),
        ('Falsy, is None, brak rozróżnienia, test graniczny.', 0),
    ],
    'linux-chmod': [
        ('Właściciel: 6 = 110 (rw-); grupa: 4 = 100 (r--); pozostali: 0 = 000 (---).', 1),
        ('Użytkownik może czytać i zapisywać, grupa tylko czytać, inni nic; nikt nie może wykonywać. '
         'Cyfry: 6, 4, 0; binarnie `110 100 000`.', 1),
        ('Właściciel: 6 = 110 (rw-); grupa: 4 = 100, wykonuje; inni: 0 = 000 (---).', 2 / 3),
        ('Właściciel: 0 = 000 (---); grupa: 6 = 110 (rw-); inni: 4 = 100 (r--).', 0),
        ('6 4 0; binarnie 111 100 000, właściciel: r-x, grupa: rw-, inni: r--.', 0),
    ],
    'soap-podstawy': [
        ('Koperta XML ma opcjonalny nagłówek i ciało (w nim Fault przy błędzie). '
         'SOAP zwykle używa HTTPS. REST jest stylem architektonicznym opartym na zasobach.', 1),
        ('SOAP jest protokołem komunikatów XML: Envelope zawiera Header i Body. '
         'Typowy transport to HTTP, a w REST operacje odnoszą się do zasobów bez obowiązkowej koperty.', 1),
        ('Envelope zawiera Header i Body w XML. REST to protokół kopert z operacjami RPC. Transport to HTTP.', 0.5),
        ('SOAP to JSON bez koperty, zwykle po FTP; REST i SOAP to ta sama specyfikacja.', 0),
        ('Envelope header body xml http rest.', 0),
    ],
    'crypto-u-hash-a-mac': [
        ('W podatnym hashu znacznik ujawnia stan wewnętrzny, więc konstrukcja z prefiksem tajnym '
         'nie zapewnia autentyczności rozszerzonych wiadomości. Użyj standardowego HMAC.', 1),
        ('Atak przedłużenia jest możliwy, bo niektóre iteracyjne hashe pozwalają kontynuować '
         'obliczenie z wartości skrótu bez znajomości klucza. Poprawnym zamiennikiem jest HMAC-SHA256.', 1),
        ('Ten schemat należy zastąpić standardowym HMAC.', 0.5),
        ('Length extension, stan wewnętrzny, Merkle–Damgård, HMAC.', 0),
        ('Każdy hash chroni przed przedłużeniem; wystarczy ponownie zahaszować sam komunikat.', 0),
    ],
    'alg-plecak-has_num': [
        ('**Wartość: 9**, przedmioty: (3, 4) i (4, 5).', 1),
        ('Przedmioty: drugi i trzeci (wagi 3 i 4); wartość: 9.', 1),
        ('Wartość: 9, przedmioty: (1,1) i (5,7).', 0.5),
        ('Wartość: 8, przedmioty: (3,4) i (4,5).', 0.5),
        ('Wartość: 9 albo 8, przedmioty: wszystkie.', 0),
    ],
    'git-tag': [
        ('```bash\ngit tag -a v1.0.0 -m "Release 1.0.0"\ngit push origin v1.0.0\n```\n'
         'Adnotowany przechowuje autora i komunikat, lekki jest wskaźnikiem na commit.', 1),
        ("```bash\ngit tag -m 'Release 1.0.0' v1.0.0\ngit push origin refs/tags/v1.0.0\n```\n"
         "Tag lekki to odniesienie do commita, a adnotowany jest osobnym obiektem z metadanymi.", 1),
        ('git tag -a v1.0.0 -m "Wrong"; git push origin v1.0.0', 1 / 3),
        ('git tag v1.0.0; git push upstream v1.0.0', 0),
        ('git tag -d v1.0.0; git push origin main', 0),
    ],
    'rest-h-idempotencja-patch': [
        ('Ten sam PUT do tego samego URI ponownie ustawia ten sam stan. Przy POST zapisany '
         'Idempotency-Key pozwala zwrócić poprzedni wynik bez powtórzenia operacji. Po utracie '
         'rejestru POST może wykonać operację drugi raz i stworzyć duplikat.', 1),
        ('PUT z tym samym ciałem nadal zastępuje ten sam zasób. POST z kluczem rozpoznanym '
         'w pamięci serwera nie tworzy duplikatu; po zapomnieniu klucza POST może dodać drugi zasób.', 1),
        ('PUT dopisze nowy zasób; POST z kluczem i bez pamięci nadal zawsze zwróci stary wynik.', 0),
        ('PUT pozostawia zasób w tym samym stanie po identycznym ponowieniu.', 1 / 3),
        ('Nadpisanie duplikat rejestr 409.', 0),
    ],
    'ml-h-rozklad-trening-test': [
        ('To wyciek danych: średnia i odchylenie użyte przy uczeniu zależały od zbioru testowego.', 1),
        ('Informacja z testu przedostała się do treningu, bo parametry skalowania dopasowano '
         'przed podziałem. Fit skalera należy zrobić wyłącznie na części treningowej.', 1),
        ('To overfitting spowodowany zbyt wieloma epokami treningu.', 0),
        ('Przeciek informacji, trening, odchylenie, statystyki, zawyżony.', 0),
        ('StandardScaler znał jedynie trening, a test był całkowicie niezależny, więc to data leakage.', 0),
    ],
    'debug-h-mutacja-listy': [
        ('Po usunięciu następny element przesuwa się w lewo, ale iterator zwiększa indeks. '
         'Iteruj po kopii albo zbuduj `[x for x in lista if x >= 0]`. To normalna semantyka mutacji podczas iteracji.', 1),
        ('Usunięcie przesuwa indeksy pozostałych pozycji; iterator przechodzi mimo to do następnego indeksu. '
         'Rozwiązania: `for x in lista[:]` z usuwaniem oryginału, albo filtrowanie `filter(lambda x: x >= 0, lista)`. '
         'To oczekiwane zachowanie, a nie błąd Pythona.', 1),
        ('Iterator zwiększa indeks, choć usunięcie przesuwa następny element w lewo.', 0.25),
        ('Kopia, iterator, indeks, zachowanie, zgodne.', 0),
        ('Python usuwa elementy dowolnie. Poprawka: ta sama pętla z remove dwa razy.', 0),
    ],
    'edge-timezone': [
        ('W Warszawie zegar skacze z 02:00 na 03:00, więc 02:30 nie istnieje (DST gap); '
         'zapisuj poprawnie ustalone chwile jako UTC.', 1),
        ('To luka czasu letniego, a nie fold: miejscowa 02:30 jest pomijana. '
         'Zapisuj timestamp Unix, po uprzedniej walidacji czasu lokalnego.', 1),
        ('02:30 występuje dwa razy podczas wiosennej zmiany; przechowuj znaczniki jako UTC.', 0.5),
        ('Godzina nie istnieje, bo przy zmianie na czas letni zegar przeskakuje do 03:00.', 0.5),
        ('gap, fold, UTC, aware, DST', 0),
    ],
    'ds-avl-rotacja': [
        ('**Korzeń: 20**, rotacja: pojedyncza w prawo w węźle 30.', 1),
        ('Korzeniem jest 20; wykonano prawą rotację LL.', 1),
        ('Korzeń: 20, rotacja: w lewo.', 0.5),
        ('Korzeń: 30, rotacja: w prawo.', 0.5),
        ('Korzeń: 20 lub 30, rotacja: lewo albo prawo.', 0),
    ],
    'crypto-v-hash-do-hasel': [
        ('Skróty plików mają szybko wykrywać zmianę danych. Szybki hash haseł ułatwia '
         'masowe zgadywanie po wycieku bazy; użyj kosztownego Argon2id z osobną solą na hasło.', 1),
        ('Dla pliku liczy się wydajne porównanie skrótu, a dla hasła koszt każdej próby. '
         'Szybkie SHA-256 pozwala sprawdzać wiele kandydatów; bcrypt celowo spowalnia weryfikację.', 1),
        ('W plikach szybki skrót ma wykrywać zmianę. Hasła zabezpieczamy pojedynczym SHA-256.', 0.5),
        ('GPU, słownik, iteracje, integralność.', 0),
        ('Szybki skrót chroni hasła, ponieważ im szybszy, tym trudniej zgadywać.', 0),
    ],
    'alg-v-hash-kolizje': [
        ('Kolizje skupiają klucze w jednym kubełku, którego łańcuch trzeba przeszukać w O(n). '
         'Obrona: haszowanie z tajnym ziarnem i zamiana długich kubełków w zrównoważone drzewa.', 1),
        ('Wiele kluczy trafia do tego samego kubełka, więc lista ma liniowy koszt. '
         'Stosuj losowy klucz funkcji skrótu oraz drzewo czerwono-czarne zamiast długiej listy.', 1),
        ('Kolizje skupiają klucze w jednym kubełku; przejście długiej listy kosztuje O(n).', 1 / 3),
        ('Kolizje, kubełek, liniowość, ziarno, drzewo.', 0),
        ('Kolizje rozdzielają wartości równomiernie i przywracają stały koszt; wystarczy wyłączyć ziarno.', 0),
    ],
    'linux-cron': [
        ('Wpis: `*/5 * * * * /usr/local/bin/job`', 1),
        ('```cron\n0,5,10,15,20,25,30,35,40,45,50,55 * * * * /usr/local/bin/job\n```', 1),
        ('Wpis: 5 * * * * /usr/local/bin/job', 0),
        ('Wpis: * */5 * * * /usr/local/bin/job', 0),
        ('Wpis: */5 * * * * /usr/local/bin/job-old', 0),
    ],
    'soap-h-namespace-a-wersja': [
        ('Mylą się URI przestrzeni nazw koperty SOAP 1.1 i 1.2. '
         'Sama nazwa Envelope ma inny QName przy innym URI.', 1),
        ('Klient nadaje Envelope z `xmlns` dla wersji 1.2, a serwer oczekuje koperty SOAP 1.1; '
         'zgodna składnia XML nie oznacza zgodnej przestrzeni nazw.', 1),
        ('To wyłącznie inna pisownia prefiksu: zmiana env na s pomaga nawet przy tym samym URI.', 0),
        ('Namespace, koperta, kontrakt, WSDL.', 0),
        ('Koperty SOAP 1.1 i 1.2 używają tego samego URI, więc przyczyną jest brak HTTP.', 0),
    ],
    'ml-walidacja-krzyzowa': [
        ('Podziel dane na k foldów. Ucz k razy: za każdym razem waliduj na jednym innym foldzie, '
         'a trenuj na reszcie; uśrednij wyniki. W szeregu czasowym losowy podział może uczyć na '
         'przyszłości względem testu, więc potrzebny jest podział chronologiczny.', 1),
        ('K-fold: k części, każda raz jako walidacja, pozostałe k−1 do treningu. '
         'Szereg dziel rosnąco w czasie (walk-forward), bo nie wolno przewidywać przeszłości z przyszłych danych.', 1),
        ('Każda z k części raz jest testem, reszta jest treningiem. Szereg też zawsze permutujemy losowo.', 0.5),
        ('Zawsze używamy tej samej walidacji i dopasowujemy model na wszystkich k częściach.', 0),
        ('k części k-1 fold walidacja przyszłość walk-forward.', 0),
    ],
    'debug-v-referencja-wspoldzielona': [
        ('Mnożenie zewnętrznej listy kopiuje referencję do tego samego wiersza. '
         'Użyj `[[0 for _ in range(3)] for _ in range(3)]`. Przegląd kodu wykryje mnożenie '
         'listy zawierającej mutowalny wiersz. `[[0]*3 for _ in range(3)]` jest poprawne, '
         'bo każda iteracja tworzy nową listę.', 1),
        ('Wiersze wskazują ten sam obiekt przez powielenie referencji. Zapis `[[0]*3 for _ in range(3)]` '
         'jest prawidłowy: tworzy osobny wiersz na iterację. Przed startem linter może zgłosić '
         'mnożenie listy mutowalnego obiektu.', 1),
        ('Mnożenie powiela referencję do listy, więc wiersze współdzielą obiekt.', 0.25),
        ('Referencja range analiza statyczna poprawne mnożenie.', 0),
        ('Każdy wiersz jest odrębnym obiektem. Naprawa: ponownie `[[0]*3]*3`. '
         'Wariant z for jest błędny, bo mnoży zero.', 0),
    ],
    'git-worktree': [
        ('`git worktree add ../hotfix hotfix` — ta sama gałąź nie może być domyślnie aktywna '
         'równocześnie w dwóch drzewach roboczych.', 1),
        ('```bash\ngit worktree add -b nowa ../nowa\n```\nGit nie pozwala domyślnie wyewidencjonować '
         'już używanego brancha w innym worktree.', 1),
        ('git worktree add ../hotfix hotfix', 0.5),
        ('git worktree list; Git normalnie pozwala mieć tę samą gałąź w obu katalogach.', 0),
        ('git clone origin; ograniczenie to rozmiar historii.', 0),
    ],
    'rest-v-429-retry-after': [
        ('Poczekaj co najmniej tyle, ile wskazuje Retry-After (sekundy albo data HTTP). '
         'Bez nagłówka użyj backoff z jitterem; po kilku próbach zakończ.', 1),
        ('Ponowienie dopiero w terminie wskazanym przez Retry-After; przy jego braku '
         'narastające odstępy z losowym rozrzutem, z limitem prób i maksymalnym czasem oczekiwania.', 1),
        ('Natychmiast ponów mimo Retry-After i rób to bez limitu.', 0),
        ('Odczekaj czas podany w Retry-After przed następną próbą.', 1 / 3),
        ('Limit zapytań Retry-After jitter respektowanie.', 0),
    ],
    'crypto-rsa-wykladniki': [
        ('**n = 3233; φ(n) = 3120; d = 2753**.', 1),
        ('d: 2 753\nn: 3 233\nphi: 3 120', 1),
        ('n = 3120, phi = 3233, d = 2753', 1 / 3),
        ('n = 3233, phi = 3120, d = 2753 lub 413', 2 / 3),
        ('n = 17, phi = 413, d = 3233', 0),
    ],
    'alg-u-union-find': [
        ('Union-find łączy zbiory przez union i porównuje reprezentantów przez find. '
         'Kompresja ścieżek i łączenie według rangi dają amortyzowane O(α(n)), '
         'gdzie α to odwrotna funkcja Ackermanna.', 1),
        ('Użyj DSU z wyszukiwaniem reprezentanta i łączeniem zbiorów. Spłaszczaj ścieżki '
         'przy find i podpinaj mniejsze drzewo pod większe; koszt amortyzowany to O(α(n)) '
         '(odwrotność funkcji Ackermanna).', 1),
        ('Union-find z operacjami union i find, kompresją ścieżek i łączeniem według rozmiaru. '
         'Koszt amortyzowany to O(n).', 0.75),
        ('Find union kompresja ranga α(n) amortyzacja.', 0),
        ('Zwykły stos, bez kompresji i bez łączenia według rangi. Koszt to O(n).', 0),
    ],
    'basic-zmienne': [
        ('`let` i `var` można przepisać, a wiązania `const` nie można przypisać ponownie.', 1),
        ('Do let/var można przypisać inną wartość; const blokuje ponowne przypisanie, choć '
         'nie zamraża zawartości obiektu.', 1),
        ('let i var są niezmienne, ale const można przypisać ponownie.', 0),
        ('const całkowicie zamraża obiekt, więc nie da się zmieniać jego pól; let można przypisać ponownie.', 0),
        ('const referencja let var mutacja.', 0),
    ],
    'ds-h-tablica-mieszajaca-kolizje': [
        ('Decyduje współczynnik zapełnienia: elementy / kubełki. Powiększ tablicę i '
         'przelicz rozmieszczenie kluczy (rehash), aby zmniejszyć liczbę kolizji.', 1),
        ('Load factor rośnie z 1 do 11 przy tej samej liczbie kubełków. Zwiększenie liczby '
         'kubełków i ponowne zahaszowanie wpisów obniża obciążenie.', 1),
        ('Współczynnik wypełnienia to liczba wpisów podzielona przez liczbę kubełków.', 0.5),
        ('Naprawa: rehash do mniejszej tablicy, żeby zmniejszyć współczynnik zajętości.', 0),
        ('Współczynnik, kolizja, rehash, O(1).', 0),
    ],
    'ml-u-niezbalansowane-klasy': [
        ('Klasyfikator zawsze NIE ma 99% trafności. Sama accuracy nie dowodzi wykrywania '
         'oszustw; użyj czułości dla oszustw razem z precyzją lub PR-AUC.', 1),
        ('Bazowy model zawsze mówi „nie”: 99 na 100 transakcji to legalne, czyli 99%. '
         'Badany model może mieć tyle samo poprawnych klasyfikacji bez wykrycia oszustwa. '
         'F1 klasy oszustw łączy precyzję i recall.', 1),
        ('Model zawsze NIE ma 1%; 99% dowodzi świetnego wykrywania. Accuracy wystarcza.', 0),
        ('Zawsze NIE daje 99% dokładności.', 1 / 3),
        ('99% zawsze recall false positive macierz pomyłek.', 0),
        ('Model zawsze NIE ma 99%. Model jest bezużyteczny: 99% oznacza zawsze NIE. '
         'Potrzebna jest czułość i precyzja.', 0.5),
    ],
    'debug-u-dwa-objawy-jedna-przyczyna': [
        ('Nowy filtr uprawnień odrzuca część poprawnych wierszy przed sumowaniem '
         'i spowalnia wykonanie, bo każdy rekord sprawdza dodatkowym zapytaniem.', 1),
        ('Zmiana na INNER JOIN do tabeli słownika gubi niewystępujące tam rekordy, '
         'a kosztowne złączenie bez indeksu wydłuża zapytanie.', 1),
        ('Utrata indeksu sprawia, że zapytanie jest wolniejsze, ale nie zmienia sum.', 0),
        ('Filtr odrzuca wiersze, więc sumy są zaniżone.', 0.5),
        ('Logi, plan, wiersze, koszt, hipoteza, porównanie.', 0),
    ],
    'linux-edge-pusty-glob': [
        ('Domyślnie Bash poda literalne `*.csv`. Pierwsza naprawa: `shopt -s nullglob`; '
         'druga: w pętli `[ -e "$f" ] || continue`.', 1),
        ('Bez plików glob pozostaje nierozwiniętym wzorcem i pętla wykona się raz. '
         'Można włączyć `nullglob` przez `shopt -s nullglob` lub dodać `if [ -e "$f" ]; then process "$f"; fi`.', 1),
        ('Pętla się nie wykona w domyślnym Bashu. Włącz `shopt -u nullglob`.', 0),
        ('Bez dopasowań pętla dostaje literalne `*.csv`; włącz `shopt -s nullglob`.', 2 / 3),
        ('-e, nullglob, literalnie, pętla.', 0),
    ],
    'soap-v-bezpieczenstwo-podpis': [
        ('Podpis cyfrowy obejmuje ciało i wszystkie istotne nagłówki, których integralność '
         'chcemy potwierdzić. Nadawca podpisuje kluczem prywatnym, a odbiorca weryfikuje '
         'zaufanym kluczem publicznym nadawcy, by potwierdzić pochodzenie i brak zmian.', 1),
        ('Należy podpisać treść i potrzebne pola nagłówka; niepodpisane pola nie są chronione. '
         'Odbiorca sprawdza podpis kluczem publicznym z zaufanego certyfikatu nadawcy.', 1),
        ('Wystarczy zaszyfrować treść kluczem odbiorcy, wtedy dowolny podpis jest zbędny.', 0),
        ('Podpis cyfrowy obejmuje treść i nagłówki, których integralność ma być chroniona.', 0.5),
        ('Podpis, treść, certyfikat, nagłówek.', 0),
        ('Podpis cyfrowy obejmuje treść i nagłówki. Nadawca podpisuje kluczem publicznym, '
         'a odbiorca weryfikuje kluczem prywatnym nadawcy.', 0.5),
    ],
    'crypto-xor': [
        ('Wynik: **0x61**. Przy powtórzeniu klucza XOR szyfrogramów usuwa klucz i odsłania XOR wiadomości.', 1),
        ('`0x41 ^ 0x20 = 0x61`; dwóch wiadomości nie wolno szyfrować tym samym kluczem '
         'jednorazowym, bo kombinacja szyfrogramów ujawnia relację między tekstami jawnymi.', 1),
        ('Wynik: 0x62, ale powtórzenie klucza pozwala wyeliminować go przez XOR szyfrogramów.', 0.5),
        ('Wynik: 0x61. Można wielokrotnie używać klucza, to nie osłabia poufności.', 0.5),
        ('Wynik: 0x61 lub 0x16; ponowienie klucza jest bezpieczne.', 0),
    ],
    'alg-master-theorem': [
        ('**T(n) = O(n log n)**', 1),
        (r'\(T(n)=\Theta(n\log_2 n)\), bo praca po \(n\) powtarza się na każdym poziomie.', 1),
        ('T(n) = O(n²); O(n log n) nie jest właściwą klasą.', 0),
        ('T(n) = O(n log n) lub O(n²).', 0),
        ('T(n) = O(n log n log n).', 0),
    ],
    'basic-git-init': [
        ('```bash\ngit init\ngit add -A\ngit commit -m "init"\n```', 1),
        ("```bash\ngit init && git add --all && git commit --message='init'\n```", 1),
        ('git init; git add .; git commit -m "fix init"', 2 / 3),
        ('git commit -m init; git add --all; git init', 0),
        ('git init --bare; git add file.txt; git commit --amend', 0),
    ],
    'rest-paginacja': [
        ('Wybierz keyset z unikalnym kluczem porządku, bo przesunięcia stron przy usuwaniu '
         'powodują pominięcia. `GET /items?limit=100&cursor=abc`; w ciele `next_cursor`.', 1),
        ('Stronicowanie kursorowe: stabilnie sortuj po id i szukaj rekordów po ostatnim id, '
         'aby nowe lub skasowane rekordy nie przesuwały offsetu. Parametry `after` i `page_size`, '
         'pole `nextPageToken` w odpowiedzi.', 1),
        ('Używaj offsetu, który gwarantuje brak duplikatów po usuwaniu; parametry to `offset` i `limit`.', 0),
        ('Wybierz stronicowanie kursorowe; nie zależy od przesuwania pozycji rekordów.', 0.5),
        ('keyset offset duplicate skip cursor limit next_cursor.', 0),
    ],
    'ml-precision-recall': [
        ('Precyzja = TP/(TP+FP), czułość = TP/(TP+FN). W screeningu priorytetem jest czułość, '
         'bo nie chcemy przegapić choroby; dla automatycznego blokowania poczty ważniejsza '
         'precyzja, bo szkoda blokować prawidłowe wiadomości.', 1),
        ('Precyzja to odsetek prawdziwych trafień wśród przewidzianych pozytywów, '
         'a czułość to odsetek wykrytych wśród wszystkich rzeczywistych pozytywów. '
         'Czułość ważniejsza dla wykrywania pożaru, precyzja dla odrzucania przelewów.', 1),
        ('Precyzja = TP/(TP+FN), recall = TP/(TP+FP).', 0),
        ('Precyzja = TP/(TP+FP), recall = TP/(TP+FN).', 0.5),
        ('Prawdziwe trafienia, false positive, false negative, spam, choroba.', 0),
    ],
    'debug-v-cache-przy-obciazeniu': [
        ('Cache współdzielony ma klucz bez identyfikatora użytkownika, więc odczyt trafia '
         'w wynik innego konta. Uruchom test równoległy na różnych kontach i śledź klucze '
         'oraz właściciela wyników.', 1),
        ('Wątki nadpisują globalny bufor między zapisem a odczytem. Potwierdź przez '
         'równoległy test z różnymi użytkownikami i sprawdzenie, czy wyniki się mieszają.', 1),
        ('Wspólny cache z kluczem bez użytkownika może zwracać wynik poprzedniego konta.', 0.5),
        ('Dodaj RAM, bo sto żądań powoduje błędy mnożenia; odtwórz na jednym koncie.', 0),
        ('Globalny klucz kontekst obciążenie wątki.', 0),
    ],
    'prog-debug-strategia': [
        ('1. Zbierz logi błędnych żądań z piątku po 22.\n'
         '2. Porównaj parametry dotkniętych i zdrowych kont.\n'
         '3. Odtwórz żądanie z tymi danymi i ustawionym zegarem na piątek.\n'
         '4. Zweryfikuj hipotezę o zadaniu cyklicznym, wyłączając je w środowisku testowym.', 1),
        ('Zbierz logi i metryki z okna awarii.\nPorównaj konfiguracje grupy dotkniętych kont.\n'
         'Odtwórz dane i czas piątkowy w testach.\nSprawdź hipotezę przez test z odtworzoną konfiguracją.', 1),
        ('1. Logi.\n2. Test.\n3. Diagnoza.\n4. Naprawa.', 0),
        ('Zbierz logi z piątku.\nPorównaj konfigurację kont.', 0),
        ('1. Odtwórz przypadek.\n2. Odtwórz przypadek.\n3. Odtwórz przypadek.\n4. Odtwórz przypadek.', 0),
    ],
    'ds-v-stos-a-rekurencja': [
        ('Każde zagnieżdżone wywołanie odkłada ramkę na ograniczonym stosie; wolna sterta '
         'nie zwiększa jego limitu. Zamień rekurencję na iterację z jawnym stosem na stercie.', 1),
        ('Stos wywołań się wyczerpuje, bo aktywne wywołania zużywają po jednej ramce. '
         'Przepisz na pętlę z akumulatorem albo jawny stos zachowujący kolejność pracy.', 1),
        ('Stos zapełniają ramki rekurencji; naprawą jest tylko zwiększenie sterty.', 0.5),
        ('To błąd sterty: dołóż RAM, nie ma związku z wywołaniami.', 0),
        ('Ramka, stos, iteracja, heap, tail.', 0),
    ],
    'crypto-h-losowosc-klucza': [
        ('Zwykły PRNG nadaje się do symulacji: jest deterministyczny i ten sam seed '
         'daje tę samą sekwencję. Klucze generuje się CSPRNG, zaprojektowanym tak, by '
         'wyniku nie dało się praktycznie przewidzieć, zasilanym entropią systemu.', 1),
        ('Standardowa biblioteka oferuje także generator niekryptograficzny; znając jego '
         'stan, można przewidzieć wyjścia. Kryptograficzny generator korzysta z entropii '
         'i ma chronić przed przewidywaniem kolejnych wartości.', 1),
        ('PRNG i CSPRNG mają identyczne gwarancje, a stały seed poprawia bezpieczeństwo.', 0),
        ('Zwykły generator jest deterministyczny, więc przy znanym ziarnie wynik jest powtarzalny.', 0.5),
        ('Ziarno CSRP losowość entropia.', 0),
    ],
    'alg-u-pamiec-a-czas': [
        ('Przy dużym wejściu wybierz liniowy, jeśli pamięć mieści się w budżecie i liczy się '
         'czas odpowiedzi. Przy małym wejściu albo gdy liniowy powoduje wymianę na dysk '
         'lub OOM, wybierz kwadratowy z małą pamięcią.', 1),
        ('Porównaj pomiary dla rzeczywistego n i limit RAM. Wersja kwadratowa jest rozsądna '
         'przy małych danych i gdy wersja liniowa przestaje mieścić się w pamięci; '
         'liniowa wygrywa, kiedy duże dane mieszczą się w RAM.', 1),
        ('Liniowe wygrywa, gdy dane mieszczą się w RAM i n jest dość duże.', 0.5),
        ('Zawsze liniowe: O(n) daje najlepszy czas i pamięć dla dowolnego wejścia.', 0),
        ('Pamięć czas limit trade-off skalowanie.', 0),
    ],
    'linux-h-null-separator': [
        ('Zwykłe xargs dzieli po białych znakach, które mogą być częścią nazwy. '
         'Użyj `find . -type f -print0 | xargs -0 process`, by oba końce używały NUL.', 1),
        ("Rozdzielanie rekordów po nowej linii rozcina nazwy. Producent musi kończyć je "
         "bajtem NUL (`find -print0`), a odbiorca czytać NUL (`while IFS= read -r -d '' f; do …; done`).", 1),
        ('Nazwy są rozcinane na białych znakach. Wystarczy do zwykłego find dodać xargs bez -0.', 0.5),
        ('print0 xargs read separator spacje.', 0),
        ('Problem jest w kodowaniu UTF-8, trzeba przemianować pliki; spacje są bez znaczenia.', 0),
    ],
    'soap-u-korelacja-i-diagnostyka': [
        ('Nadaj żądaniu unikalny identyfikator korelacji i przekazuj go w nagłówku do każdej '
         'kolejnej usługi. Każda zapisuje go w logu wraz ze swoim błędem i czasem.', 1),
        ('Wdroż śledzenie rozproszone: ten sam trace ID propaguj w kontekście każdego '
         'wywołania, a spany wszystkich usług z czasem i statusem zbieraj w jednym miejscu.', 1),
        ('Nadaj identyfikator i przekaż identyfikator korelacji do każdej usługi.', 0.5),
        ('Każda usługa samodzielnie wybierze inny numer żądania, którego nie przekazuje.', 0),
        ('Ślad log monitor dalej czas.', 0),
    ],
    'ml-u-dryf-a-progi': [
        ('Zmienił się rozkład danych lub zależność etykiety od cech: dryf. '
         'Monitoruj metryki i cechy na bieżących oknach, porównuj je z okresem bazowym '
         'i alarmuj po przekroczeniu progu.', 1),
        ('To możliwy concept drift: te same cechy nie przewidują już wyniku tak samo. '
         'Porównuj wyniki na nowych oznaczonych danych z metrykami z czasu wdrożenia.', 1),
        ('Spadek może wynikać z dryfu populacji, czyli zmiany rozkładu cech wejściowych.', 0.5),
        ('Model samoistnie zmienił wagi, bo dane pozostały identyczne; wyłącz monitoring.', 0),
        ('Dryf cech monitoring prób okna.', 0),
    ],
    'debug-h-blad-tylko-po-restarcie': [
        ('Proces po zimnym starcie używa zależności przed inicjalizacją; wcześniejszy '
         'stan maskował błąd. Odtwórz czysty start i porównaj w logach kolejność inicjalizacji.', 1),
        ('Po restarcie nie ma wcześniej rozgrzanego cache, którego używa inicjalizator. '
         'Uruchom nowy proces na czystym środowisku i śledź w logach moment wczytania konfiguracji.', 1),
        ('Możliwa jest zła kolejność inicjalizacji: komponent czyta dane, zanim drugi je ustawi.', 0.5),
        ('Nie ma przyczyny związanej z uruchamianiem. Zignoruj błąd i zakładaj poprawność testów.', 0),
        ('Stan kolejność inicjalizacji log zimny start.', 0),
    ],
    'git-pulapka-force-push': [
        ('Znajdź ostatni poprawny commit w reflogu lokalnego klonu i utwórz na nim branch '
         'ratunkowy, po czym przywróć brakujące zmiany przez PR. Zablokuj force push '
         'na main w ochronie gałęzi.', 1),
        ('Odczytaj stary hash z klonu, który ma poprzedni main, i odtwórz na nim gałąź '
         'ratunkową. Włącz branch protection zakazujące nadpisywania main.', 1),
        ('Znajdź stary commit w reflogu i utwórz na nim nową gałąź. Na przyszłość zawsze używaj --force.', 0.5),
        ('reflog force-with-lease branch protection', 0),
        ('Skasuj reflog i chroń main wyłącznie powtórzeniem push --force.', 0),
    ],
    'rest-u-idempotencja-put': [
        ('PUT jest idempotentne: ponowienie tego samego żądania nie powinno stworzyć '
         'kolejnego zasobu. Powiąż PUT z URI konkretnego zasobu i wykonuj upsert po jego stałym ID.', 1),
        ('Dwa identyczne PUT powinny kończyć się tym samym stanem. Serwer przy każdym '
         'żądaniu ma zastępować reprezentację pod tym samym adresem, a nie generować nowy identyfikator.', 1),
        ('Idempotentny PUT po identycznym ponowieniu powinien dać ten sam stan końcowy.', 0.5),
        ('Poprawny PUT tworzy nowy ID przy każdej próbie; trzeba zmienić tylko status na 201.', 0),
        ('PUT idempotencja identyfikator POST ponownie.', 0),
    ],
    'crypto-cezar': [
        ('**Szyfrogram: NRPSXWHU**.', 1),
        ('Szyfrogram: `NRPSXWHU` (przesunięcie +3).', 1),
        ('Szyfrogram: NRPSXWHU albo NRPXXWHU.', 0),
        ('Szyfrogram: NRPSXWHUX.', 0),
        ('Szyfrogram: NRPXXWHU. NRPSXWHU to błąd.', 0),
    ],
    'alg-greedy-kontrprzyklad': [
        ('**Zachłanny:** 3 (4+1+1); **optymalny:** 2 (3+3).', 1),
        ('Optymalny: 2 monety. Zachłanny: 3 monety.', 1),
        ('Zachłanny: 2, optymalny: 3.', 0),
        ('Zachłanny: 3 albo 2, optymalny: 2.', 0.5),
        ('Zachłanny: 3, optymalny: 3 (nie 2).', 0.5),
    ],
}


def _cases():
    for key, cases in CASES.items():
        yield pytest.param(key, None, 1, id=f'{key}-wzorzec')
        for index, (answer, score) in enumerate(cases, 1):
            yield pytest.param(key, answer, score, id=f'{key}-{index}')
        yield pytest.param(key, cases[0][0] + '\nTo nieprawda, jest dokładnie odwrotnie.', 0,
                           id=f'{key}-odwolanie')


@pytest.mark.parametrize(('key', 'answer', 'expected'), list(_cases()))
def test_author_card(key, answer, expected):
    task = get_task(key)
    if answer is None:
        answer = reference_solution(task)
    score, detail = evaluate_response_b(task, answer)
    assert score == pytest.approx(expected), detail
