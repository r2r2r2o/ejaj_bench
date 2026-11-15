# -*- coding: utf-8 -*-
"""Dane etapu 35."""

U2 = [
    (
        'mat-u-dowod-nie-wprost',
        'matematyka',
        'Matematyka: dowód nie wprost o pierwiastku (U)',
        ('Udowodnij, że pierwiastek z dwóch nie jest liczbą wymierną. Wskaż, gdzie dokładnie '
 'wykorzystujesz założenie i do jakiej sprzeczności dochodzisz.'),
        [['niewymiern', 'nie jest wymiern'],
 ['najmniejsz', 'skrócon', 'skrocen', 'względnie pierwsz', 'wzglednie pierwsz'],
 ['parzyst', '2k', 'dwa'],
 ['sprzecznoś', 'sprzecznos', 'sprzeczne']],
        ('Załóżmy NIEWPROST, że pierwiastek z dwóch jest WYMIERNY, czyli równy ułamkowi p/q w postaci '
 'SKRÓCONEJ (względnie pierwsze, q różne od zera). Po podniesieniu do kwadratu dostajemy 2q² = p², '
 'więc p² jest PARZYSTE, a stąd p jest parzyste: p = 2k. Po podstawieniu 2q² = 4k², czyli q² = '
 '2k², więc q też jest parzyste. To SPRZECZNOŚĆ z założeniem, że ułamek był skrócony — oba są '
 'parzyste, więc mają wspólny dzielnik dwa. Wniosek: założenie było fałszywe, więc pierwiastek z '
 'dwóch nie jest wymierny. Kluczowy krok to SKRÓCENIE ułamka na początku; bez niego sprzeczność '
 'nie wynika.'),
    ),
    (
        'logika-u-kwantyfikatory',
        'logika',
        'Logika: kolejność kwantyfikatorów (U)',
        ('Zdania „dla każdego ucznia istnieje nauczyciel, który go uczy” i „istnieje nauczyciel, który '
 'uczy każdego ucznia” wyglądają podobnie. Wskaż różnicę i podaj, kiedy pierwsze jest prawdziwe, a '
 'drugie fałszywe.'),
        [['kolejnoś', 'kolejnosc', 'kolejność kwantyfikatorów', 'kolejnosc kwantyfikatorow'],
 ['∀∃', 'dla każdego istnieje', 'każdy ma swojego', 'kazdy ma swojego'],
 ['∃∀', 'istnieje dla każdego', 'jeden nauczyciel', 'ten sam nauczyciel'],
 ['silniejsz', 'slabsz', 'słabsze', 'slabsze', 'pociąga', 'pociaga', 'wynika']],
        ('Różnica jest w KOLEJNOŚCI KWANTYFIKATORÓW. Pierwsze zdanie: dla każdego ucznia istnieje '
 'nauczyciel — każdy uczeń ma SWOJEGO, ale różni uczniowie mogą mieć różnych nauczycieli (∀∃). '
 'Drugie: istnieje JEDEN nauczyciel, TEN SAM dla wszystkich (∃∀). Drugie jest SILNIEJSZE: pociąga '
 'pierwsze, ale nie odwrotnie. Dlatego sytuacja szkolna może spełniać pierwsze (każdy ma jakiegoś '
 'nauczyciela), a nie spełniać drugiego (nie ma jednej osoby uczącej wszystkich) — i tylko wtedy '
 'drugie jest fałszywe. W logice kolejność kwantyfikatorów zmienia znaczenie, a nie tylko styl.'),
    ),
    (
        'xml-u-schema-a-typ',
        'xml',
        'XML: walidacja schematem odrzuca poprawny dokument (U)',
        ('Dokument wygląda poprawnie i przechodzi parsowanie, a walidacja schematem kończy się błędem '
 'typu. Co najczęściej się nie zgadza i jak to diagnozować?'),
        [['przestrzeń nazw', 'przestrzen nazw', 'namespace', 'xmlns'],
 ['kolejnoś', 'kolejnosc', 'sekwencj', 'sequence', 'all'],
 ['xs:', 'xsd:', 'datatype', 'data w złym formacie'],
 ['parsowanie mówi', 'parsowanie mowi', 'walidatora', 'oczekiwany typ'],
 ['dokument jest poprawnie zbudowany', 'poprawnie zbudowany'],
 ['porównać xmlns', 'porownac xmlns', 'kolejność w sequence', 'kolejnosc w sequence']],
        ('Najczęstsze przyczyny: PRZESTRZEŃ NAZW (NAMESPACE) różni się od oczekiwanej — ta sama nazwa '
 'elementu w innym xmlns to inny element, a schemat go nie zna; KOLEJNOŚĆ elementów nie odpowiada '
 'definicji (sequence wymaga kolejności, all dopuszcza dowolną); albo TYP wartości nie spełnia '
 'definicji typu (np. data w złym formacie, liczba z przecinkiem zamiast kropki). Parsowanie '
 'przechodzi, bo dokument jest poprawnie zbudowany, a WALIDACJA sprawdza dodatkowo zgodność ze '
 'SCHEMATEM. Diagnostyka: czytać komunikat walidatora — wskazuje element i oczekiwany typ; '
 'porównać xmlns w dokumencie i w schemacie; sprawdzić definicję typu i kolejność w sequence. '
 'Zasada: parsowanie mówi „to jest XML”, walidacja mówi „to jest ten XML”.'),
    ),
    (
        'csv-u-przyrost-wierszy',
        'csv',
        'CSV: import dubluje wiersze przy każdym uruchomieniu (U)',
        ('Proces importuje plik CSV co godzinę i po kilku dniach tabela ma wielokrotnie więcej wierszy niż '
 'plik. Jak wykryć duplikaty i jak zaprojektować import?'),
        [['klucz', 'identyfikator', 'business key'],
 ['upsert', 'merge', 'aktualizuj', 'wstaw albo'],
 ['duplikat', 'dubl', 'powtórz', 'powtorz'],
 ['hash', 'suma kontrolna', 'znacznik', 'data modyfikacji', 'wersj'],
 ['idempotent', 'powtórzone uruchomienie', 'powtorzone uruchomienie'],
 ['ograniczeni', 'unique', 'klucz obcy', 'wymusić go'],
 ['idempotent', 'powtórzone uruchomienie', 'powtorzone uruchomienie'],
 ['ograniczeni', 'unique', 'klucz obcy', 'wymusić go']],
        ('Import wstawia (insert) bezwarunkowo, więc każde uruchomienie dokłada cały plik. Wykrycie '
 'duplikatów: porównać liczbę wierszy z liczbą unikalnych KLUCZY, a nie z liczbą rekordów. Projekt '
 'importu: (1) zdefiniować KLUCZ biznesowy (albo kilka kolumn) i wymusić go ograniczeniem w '
 'tabeli; (2) używać UPSERT/MERGE, który wstawia nowe i AKTUALIZUJE istniejące; (3) przy dużych '
 'plikach porównywać HASH albo DATĘ MODYFIKACJI, żeby przetwarzać tylko zmienione wiersze; (4) '
 'zapisywać znacznik ostatniego udanego importu. Dodatkowo: import powinien być idempotentny — '
 'powtórzone uruchomienie nie może zmienić wyniku.'),
    ),
    (
        'regex-u-katastroficzne-cofanie',
        'regex',
        'Regex: katastroficzne cofanie się (U)',
        ('Wyrażenie zagnieżdżone z kwantyfikatorami działa na krótkich tekstach, a na dłuższych zawiesza '
 'aplikację. Wyjaśnij mechanizm i podaj dwie poprawki.'),
        [['cofani', 'backtracking', 'cofa'],
 ['wykładnicz', 'wykladnicz', '2^n', 'eksponenc'],
 ['zagnieżdżon', 'zagniezdzon', 'kwantyfikator'],
 ['atomow', 'possessive', 'klas', 'negacj', 'uporz']],
        ('Silnik cofa się (BACKTRACKING) po wszystkich możliwych podziałach tekstu. Przy ZAGNIEŻDŻONYCH '
 'KWANTYFIKATORACH (np. (a+)+) liczba kombinacji rośnie WYKŁADNICZO z długością tekstu — stąd '
 'zawieszenie na dłuższych danych. Poprawki: (1) usunąć zagnieżdżenie przez KLASĘ NEGACJI albo '
 'zmianę struktury, żeby każdy znak był testowany raz; (2) użyć kwantyfikatorów ATOMOWYCH '
 '(possessive) albo grup bez cofania, a w silnikach, które to wspierają — trybu liniowego. Trzecia '
 'droga: ograniczyć długość danych wejściowych i dodać limit czasu. Zasada: wyrażenie, które '
 '„działa na przykłądzie”, może być katastrofalne na danych produkcyjnych — testować na długich, '
 'powtarzalnych tekstach.'),
    ),
    (
        'stat-u-test-wielokrotny',
        'statystyka',
        'Statystyka: wiele testów bez korekty (U)',
        ('Zespół porównuje dwadzieścia wariantów i znajduje jeden „istotny” wynik. Czy to dowód? Jak '
 'policzyć ryzyko i co zrobić?'),
        [['wielokrotn', 'wielokrotnego', 'wielu testów', 'wielu testow'],
 ['fałszyw', 'falszyw', 'przypadk', 'losow'],
 ['korekt', 'bonferroni', 'holm', 'fdr', 'benjamini'],
 ['poziom istotnoś', 'poziomu istotnosci', 'alfa', 'α', '0,05']],
        ('Przy DWUDZIESTU niezależnych testach na poziomie istotności 0,05 oczekujemy jednego FAŁSZYWEGO '
 'trafienia nawet wtedy, gdy żaden wariant naprawdę nie działa — prawdopodobieństwo co najmniej '
 'jednego wynosi około 64%. Sam „istotny” wynik bez KOREKTY na WIELOKROTNOŚĆ nie jest więc '
 'dowodem. Poprawki: korekta Bonferroniego (podzielić POZIOM ISTOTNOŚCI przez liczbę testów), '
 'metoda Holma (mocniejsza, krokowa) albo kontrola odsetka fałszywych odkryć (FDR, '
 'Benjamini-Hochberg) przy wielu porównaniach eksploracyjnych. Dodatkowo: potwierdzić wynik na '
 'nowych danych i podać przedział ufności, a nie tylko wartość p.'),
    ),
    (
        'alg-u-pamiec-a-czas',
        'algorytmy',
        'Algorytmy: kompromis pamięć–czas (U)',
        ('Jedno rozwiązanie liczy wynik w czasie kwadratowym bez dodatkowej pamięci, drugie w czasie '
 'liniowym, ale zużywa dużo pamięci. Jak wybrać i kiedy kompromis się odwraca?'),
        [['bez dodatkowej pamięci', 'bez dodatkowej pamieci', 'małym zbiorze', 'malym zbiorze'],
 ['trade-off', 'zamian', 'wymian'],
 ['limit', 'ogranicz', 'brakuje', 'wyczerp'],
 ['punkt przecięcia', 'punkt przeciecia', 'skal']],
        ('Wybór zależy od tego, który zasób jest ograniczeniem: przy małym zbiorze różnica czasu jest '
 'nieistotna, a prostsze rozwiązanie bez dodatkowej PAMIĘCI jest bezpieczniejsze. Przy dużych '
 'danych liniowe rozwiązanie wygrywa, dopóki PAMIĘĆ się mieści — a gdy przekroczy LIMIT, algorytm '
 'zaczyna używać wymiany na dysk i staje się wolniejszy niż wersja kwadratowa. Praktyka: liczyć '
 'nie złożoność, a konkretny ROZMIAR danych i dostępną pamięć; rozważyć rozwiązanie pośrednie '
 '(przetwarzanie w kawałkach, struktura kompaktowa) i mierzyć. Kompromis odwraca się przy wzroście '
 'n: pamięć rośnie liniowo, a czas kwadratowy — kwadratowo, więc punkt przecięcia istnieje i warto '
 'go policzyć, a nie zgadywać.'),
    ),
    (
        'py-u-gil-a-watki',
        'python',
        'Python: wątki nie przyspieszają obliczeń (U)',
        ('Program liczący w pętli uruchomiony w wielu wątkach działa tyle samo co w jednym. Co jest '
 'przyczyną i jakie są dwie drogi wyjścia?'),
        [['gil', 'global interpreter lock', 'blokad interpretera'],
 ['proces', 'multiprocessing', 'wielu procesów', 'wielu procesow'],
 ['cpu', 'obliczeni', 'obliczen'],
 ['i/o', 'wejścia', 'wejscia', 'czekani', 'sieciow']],
        ('Przyczyną jest GIL (Global Interpreter Lock): jeden wątek naraz wykonuje kod Pythona, więc praca '
 'OBLICZENIOWA (CPU) nie przyspiesza. Wątki pomagają tylko przy operacjach WEJŚCIA/WYJŚCIA (I/O) — '
 'tam wątek czekający zwalnia GIL i inne mogą działać. Dwie drogi wyjścia: (1) PROCESY zamiast '
 'wątków (multiprocessing), z osobnym interpreterem i pamięcią dla każdego; (2) przenieść ciężką '
 'pętlę do biblioteki w C (numpy) albo innego języka, która zwalnia GIL. Wybór zależy od '
 'charakteru pracy: I/O — wątki lub asynchroniczność, CPU — procesy. Dodatkowy koszt procesów to '
 'serializacja danych między nimi.'),
    ),
    (
        'yaml-u-wiele-dokumentow',
        'yaml',
        'YAML: kilka dokumentów w jednym pliku (U)',
        ('Plik zawiera kilka dokumentów rozdzielonych linią trzech myślników, a narzędzie wczytuje tylko '
 'pierwszy. Jak to obsłużyć poprawnie i o czym pamiętać przy konfiguracji?'),
        [['trzy myślniki', 'trzy myslniki', 'separator'],
 ['dokument', 'dokumenty'],
 ['wszystkie dokumenty', 'wszystkich dokumentów', 'strumień', 'strumien'],
 ['separator', 'wielu dokumentów', 'wielu dokumentow']],
        ('Trzy myślniki to separator DOKUMENTÓW — plik jest strumieniem wielu dokumentów, a standardowy '
 'odczyt jednym wywołaniem zwraca TYLKO pierwszy. Trzeba czytać w PĘTLI i zbierać WSZYSTKIE '
 'dokumenty, albo użyć funkcji, która robi to od razu. W KONFIGURACJI i manifestach (np. '
 'Kubernetes) to standard: jeden plik, wiele obiektów. Uwagi: komentarz na początku i karcz wielu '
 'dokumentów wpływa na to, gdzie postawić separator; a narzędzia bywają niekonsekwentne, więc '
 'warto sprawdzić, czy obsługują wszystkie dokumenty. Diagnostyka: policzyć separatory w pliku i '
 'porównać z liczbą wczytanych obiektów.'),
    ),
    (
        'ps-u-blad-a-terminacja',
        'powershell',
        'PowerShell: polecenie nie zatrzymuje skryptu (U)',
        ('Skrypt ma kończyć się na błędzie, ale mimo błędu leci dalej. Co decyduje o tym, czy błąd jest '
 'kończący, i jak wymusić zatrzymanie?'),
        [['erroraction', 'erroractionpreference', 'silentlycontinue', 'stop'],
 ['kończąc', 'konczac', 'terminat', 'nie kończ', 'nie koncz'],
 ['try', 'catch', 'throw'],
 ['kod', 'exit', 'wynik']],
        ('PowerShell rozróżnia błędy KOŃCZĄCE i niekończące: większość błędów zewnętrznych jest '
 'niekończąca i nie zatrzymuje skryptu. Steruje się tym parametrem ERRORACTION (albo zmienną '
 'preferencji), ustawiając STOP. Aby złapać takie błędy, trzeba objąć kod blokiem TRY/CATCH z '
 'ErrorAction Stop, albo użyć THROW w miejscu, gdzie błąd ma przerwać pracę. Dodatkowo kod wyjścia '
 'skryptu trzeba ustawić jawnie (EXIT z kodem), bo sam wyjątek nie oznacza niepowodzenia dla '
 'wywołującego. Uwaga: parametry polecenia mają pierwszeństwo przed preferencją, więc lokalne '
 'SilentlyContinue potrafi ukryć błąd.'),
    ),
    (
        'windbg-u-heap-nie-usunieta',
        'windbg',
        'WinDbg: pamięć rośnie mimo zwalniania (U)',
        ('Aplikacja zużywa coraz więcej pamięci, a w kodzie widać zwolnienia. Jak ustalić, co naprawdę '
 'zajmuje pamięć, nie zgadując?'),
        [['heap', 'stert'],
 ['statystyk', '!heap -s', '-stat'],
 ['wyciek', 'rośnie', 'rosnie'],
 ['alokacj', 'stack', 'wywołań', 'wywolan']],
        ('Zamiast zgadywać, trzeba zmierzyć: w debuggerze wyświetlić STATYSTYKI STERTY i porównać je w '
 'dwóch punktach czasu (po starcie i po wielu operacjach). Jeśli rozmiar rośnie, to WYCIEK — i '
 'wtedy szukać, która ALOKACJA go powoduje: włączyć śledzenie alokacji i zobaczyć STOS WYWOŁAŃ dla '
 'najczęstszych. Uwaga na kierunek: brak zwolnienia po stronie aplikacji nie znaczy, że kod nie '
 'wywołuje free — może to robić w innej ścieżce, albo zwalniany jest inny wskaźnik niż '
 'zaalokowany. Pomaga też porównanie liczby alokacji i zwolnień. Zasada: mierzyć na stercie, a nie '
 'wnioskować z kodu; różnica między dwoma zrzutami mówi więcej niż przegląd źródeł.'),
    ),
    (
        'winforms-u-forma-blokuje',
        'winforms',
        'WinForms: okno zamarza podczas długiej operacji (U)',
        ('Po kliknięciu przycisku okno przestaje reagować, nie odrysowuje się i nie da się go przesunąć, '
 'choć operacja trwa poprawnie. Jaka jest przyczyna i dwa sposoby naprawy?'),
        [['wątek interfejsu', 'watku interfejsu', 'ui', 'główn'],
 ['blokuj', 'blokad', 'zajęt', 'zajet', 'czeka'],
 ['backgroundworker', 'task', 'async', 'await', 'wątek robocz'],
 ['progres', 'postęp', 'postep', 'enable', 'raportuj']],
        ('Długa operacja wykonuje się w WĄTKU INTERFEJSU, który w tym czasie nie obsługuje komunikatów — '
 'okno nie odrysowuje się i nie reaguje, bo pętla komunikatów jest ZAJĘTA. Dwa sposoby: (1) '
 'przenieść pracę do wątku roboczego (BackgroundWorker, Task) i raportować POSTĘP przez '
 'powiadomienia do wątku interfejsu; (2) napisać operację asynchronicznie z await, jeśli składa '
 'się z operacji wejścia/wyjścia. W obu wariantach trzeba zablokować ponowne kliknięcie (wyłączyć '
 'przycisk) i pokazać postęp, żeby użytkownik wiedział, że program pracuje. Zasada: wątek '
 'interfejsu ma tylko rysować i obsługiwać zdarzenia — nigdy czekać.'),
    ),
    (
        'wpf-u-kolekcja-a-widok',
        'wpf',
        'WPF: dodanie do listy nie odświeża widoku (U)',
        ('Lista w widoku nie pokazuje nowych elementów, choć w kodzie są dodawane. Zmiana istniejących '
 'działa. Czym różni się aktualizacja elementu od zmiany kolekcji?'),
        [['observablecollection', 'observable'],
 ['zwykła lista', 'zwykla lista', 'milczy', 'nie robi'],
 ['observablecollection', 'zgłasza takie zmiany'],
 ['asymetria', 'element powiadamia', 'kolekcja nie wie']],
        ('Widok obserwuje dwa różne powiadomienia. Zmiana KOLEKCJI wymaga kolekcji, która powiadamia o '
 'dodaniu i usunięciu — zwykła lista tego nie robi, więc widok nie wie o nowych elementach. '
 'OBSERVABLECOLLECTION zgłasza takie zmiany. Zmiana WŁAŚCIWOŚCI istniejącego elementu to inny '
 'mechanizm: element musi implementować INOTIFYPROPERTYCHANGED, bo kolekcja nie wie o modyfikacji '
 'pola. Stąd asymetria: aktualizacja istniejących działa (element powiadamia), a dodawanie nie '
 '(lista milczy). Naprawa: używać OBSERVABLECOLLECTION dla listy i implementować powiadomienia w '
 'elemencie. Uwaga: podmiana całej kolekcji pod tym samym obiektem też nie odświeży widoku, jeśli '
 'nie zgłosi się zmiany właściwości.'),
    ),
    (
        'wcf-u-wyjatek-a-fault',
        'wcf',
        'WCF: wyjątek po stronie usługi nie dociera do klienta (U)',
        ('Usługa rzuca wyjątek domenowy, a klient dostaje ogólny błąd komunikacji bez szczegółów. Dlaczego '
 'i jak przekazać błąd w kontrolowany sposób?'),
        [['faultcontract', 'fault', 'soap fault'],
 ['enabledetail', 'includeexceptiondetail', 'szczegół', 'szczegol'],
 ['kontrakt', 'contract', 'atrybut'],
 ['try', 'catch', 'fasada', 'opakuj']],
        ('Domyślnie szczegóły wyjątków nie są przesyłane, bo mogłyby ujawnić informacje o wnętrzu usługi — '
 'klient dostaje SOAP FAULT bez danych. Poprawne rozwiązanie to KONTRAKT błędu: zdefiniować typ '
 'błędu i oznaczyć operację atrybutem FAULTCONTRACT, a w usłudze przechwycić wyjątek i zgłosić '
 'FAULT z danymi domenowymi. Szczegóły techniczne można włączyć parametrem '
 'IncludeExceptionDetailInFaults, ale tylko w środowisku testowym — na produkcji to luka w '
 'bezpieczeństwie. Zasada: błąd domenowy jest częścią KONTRAKTU, a nie ukrytym wyjątkiem; klient '
 'powinien rozróżniać błędy biznesowe od awarii komunikacji.'),
    ),
    (
        'azure-u-managed-identity',
        'azure',
        'Azure: sekret w konfiguracji zamiast tożsamości (U)',
        ('Aplikacja łączy się z usługą za pomocą hasła zapisanego w konfiguracji. Jak to zastąpić '
 'tożsamością zarządzaną i co się zmienia w uprawnieniach?'),
        [['managed identity', 'tożsamość zarządzan', 'tozsamosc zarzadzan', 'msi'],
 ['rol', 'rbac'],
 ['sekret', 'hasło', 'haslo', 'klucz'],
 ['token', 'zamiast', 'eliminuj', 'usuwa']],
        ('Tożsamość zarządzana (MANAGED IDENTITY) daje aplikacji TOKEN wystawiany przez platformę, więc '
 'znika potrzebę trzymania SEKRETU. Aplikacja otrzymuje tożsamość (systemową albo przypisaną przez '
 'użytkownika), a dostęp nadaje się przez ROLE (RBAC) na docelowym zasobie — zamiast hasła w '
 'konfiguracji. Zmiany w uprawnieniach: trzeba przyznać roli dostęp do zasobu i usunąć stary '
 'KLUCZ; rotacja przestaje być potrzebna, bo token jest krótkotrwały. W kodzie wystarczy użyć '
 'domyślnego dostawcy poświadczeń, który sam sięgnie po tożsamość. Zasada: hasła i klucze w '
 'konfiguracji ELIMINUJE się, a nie „lepiej chroni” — tożsamość ma być nadawana przez platformę.'),
    ),
    (
        'gcp-u-sa-impersonacja',
        'gcp',
        'GCP: klucz konta usługi zamiast impersonacji (U)',
        ('Aplikacja używa pliku klucza konta usługi. Jak zastąpić go impersonacją i jakie role są '
 'potrzebne w łańcuchu?'),
        [['token', 'krótkotrwały', 'krotkotrwaly'],
 ['tokencreator', 'service account token creator'],
 ['nie ma klucza', 'zysk', 'wycieku', 'rotacji'],
 ['dwie warstwy', 'łańcuchu', 'lancuchu', 'rejestrowany']],
        ('Zamiast PLIKU KLUCZA można użyć IMPERSONACJI: aplikacja (albo użytkownik) ma prawo wygenerować '
 'krótkotrwały TOKEN dla konta usługi, a nie trzymać jego klucz. Potrzebne są dwie warstwy '
 'UPRAWNIEŃ: tożsamość wywołująca musi mieć ROLE „Service Account Token Creator” na koncie '
 'docelowym, a samo konto usługi musi mieć role na zasobach, do których sięga. Zysk: nie ma klucza '
 'do wycieku i rotacji, a dostęp jest ograniczony w czasie i rejestrowany. Alternatywy: konto '
 'usługi przypisane do zasobu obliczeniowego albo tożsamość obciążenia dla klastrów. Zasada: '
 'klucze kont usług są ostatecznością — w łańcuchu ma być impersonacja.'),
    ),
    (
        'grpc-u-backpressure-strumien',
        'grpc',
        'gRPC: strumień bez kontroli tempa (U)',
        ('Serwer wysyła strumień danych szybciej, niż klient je przetwarza, i pamięć rośnie. Kto '
 'kontroluje tempo w gRPC i co trzeba zrobić po obu stronach?'),
        [['serwer może wysyłać', 'serwer moze wysylac', 'nadmiar'],
 ['konsument', 'odczytuje', 'czyta', 'kolejkuje'],
 ['partiami', 'w locie', 'ograniczać liczbę', 'ograniczac liczbe'],
 ['kolejką', 'kolejka', 'bez odczytu rośnie', 'bez odczytu rosnie']],
        ('W gRPC strumieniowym nie ma automatycznej kontroli tempa, jeśli kod nie czyta: serwer może '
 'wysyłać, dopóki nie zapełni BUFORÓW, a nadmiar zostaje w pamięci. Kontrola (BACKPRESSURE) polega '
 'na tym, że strona wysyłająca czeka, gdy BUFOR jest pełny — mechanizm działa tylko wtedy, gdy '
 'KONSUMENT faktycznie ODCZYTUJE strumień i nie kolejkuje bez ograniczeń. Po stronie serwera: '
 'wysyłać partiami, honorować wynik wysłania i ograniczać liczbę komunikatów w locie; po stronie '
 'klienta: przetwarzać na bieżąco i ograniczać rozmiar STRUMIENIA oraz ROZMIAR komunikatu. Jeśli '
 'klient celowo jest wolniejszy, protokół musi zawierać potwierdzenia tempa (np. wysyłanie na '
 'żądanie). Zasada: strumień nie jest kolejką — bez odczytu rośnie pamięć.'),
    ),
    (
        'olap-u-liczba-a-srednia',
        'olap',
        'OLAP: średnia ze średnich (U)',
        ('Raport liczy średnią wartość z gotowych średnich z dzielnic, a wynik różni się od średniej po '
 'wszystkich rekordach. Dlaczego i co trzeba zmienić w modelu?'),
        [['średnia ze średnich', 'srednia ze srednich'],
 ['wag', 'mianownik', 'liczebnoś', 'liczebnos'],
 ['sum', 'licznik', 'agregat addytywn'],
 ['nie jest addytywn', 'nieaddytywn', 'addytywn'],
 ['ta sama zasada', 'procent', 'wskaźnik'],
 ['przechodzenie', 'spójne', 'spojne', 'w górę', 'w gore']],
        ('Średnia NIE JEST miarą ADDYTYWNĄ — nie da się jej poprawnie zsumować ani uśrednić z gotowych '
 'wartości, bo każda z nich ma inny MIANOWNIK. Policzona „średnia ze średnich” daje każdej '
 'dzielnicy tę samą wagę, niezależnie od LICZBY rekordów, i stąd różnica. Poprawnie: w modelu '
 'trzymać LICZNIK (SUMA) i MIANOWNIK (LICZBA), a średnią liczyć jako ich iloraz na każdym '
 'poziomie. Wtedy przechodzenie w górę i w dół jest spójne. Ta sama zasada dotyczy wskaźników i '
 'procentów. Zasada: jeśli miara nie jest addytywna, model musi przechowywać składniki, z których '
 'ją policzyć.'),
    ),
    (
        'hurtownia-u-data-a-strefa',
        'hurtownia',
        'Hurtownia: fakt przypisany do złego dnia (U)',
        ('Raport dzienny pokazuje sprzedaż w innym dniu niż system źródłowy. Wymiary i klucze się '
 'zgadzają. Co najczęściej jest przyczyną przy datach i jak to ujednolicić?'),
        [['stref', 'strefa', 'timezone', 'utc'],
 ['czas', 'godzin'],
 ['konwersj', 'konwersje', 'przeliczan'],
 ['jeden', 'jednolit', 'ujednolic', 'wspóln', 'wspoln'],
 ['umowa biznesowa', 'umowa'],
 ['w jednym miejscu', 'jednym miejscu', 'nie w każdym zapytaniu', 'zapytaniu']],
        ('Najczęstsza przyczyna to STREFY CZASOWE: system źródłowy zapisuje CZAS lokalny albo UTC, a '
 'hurtownia przelicza inaczej — transakcja z późnego wieczora trafia do następnego albo '
 'poprzedniego DNIA. Drugi powód: data dokumentu versus data księgowania. Poprawka: przyjąć '
 'JEDNOLITĄ zasadę (najczęściej UTC w warstwie przechowywania, a przeliczanie na czas lokalny '
 'dopiero przy raporcie) i ustalić, która GODZINA decyduje o dniu. Wymiar daty powinien mieć '
 'zdefiniowaną strefę, a KONWERSJA ma być w jednym miejscu, nie w każdym zapytaniu. Zasada: doba w '
 'hurtowni to umowa biznesowa — musi być zapisana i stosowana wszędzie.'),
    ),
    (
        'ml-u-dryf-a-progi',
        'ml',
        'ML: model traci jakość bez zmiany kodu (U)',
        ('Model działał dobrze przez pół roku, a potem dokładność spadła, choć nic nie zmieniono. Jakie '
 'zjawisko to tłumaczy i jak je wykrywać?'),
        [['dryf', 'drift', 'przesunięcie rozkładu', 'przesuniecie rozkladu'],
 ['danych', 'cech', 'rozkład', 'rozklad'],
 ['monitor', 'metryk', 'jakoś', 'jakos'],
 ['okres', 'regularn', 'porówn', 'porown', 'prób', 'prob']],
        ('To DRYF danych (przesunięcie ROZKŁADU): zmienia się populacja, z której przychodzą dane, albo '
 'związek między CECHAMI a wynikiem, więc model nauczony na starej populacji traci jakość bez '
 'zmiany kodu. Wykrywanie: MONITOROWAĆ metryki jakości na bieżących danych (skuteczność, '
 'kalibrację) i rozkłady cech wejściowych, porównując JE z okresem bazowym; alarm, gdy odchylenie '
 'przekracza próg. Pomaga podział na okna czasowe i testy statystyczne na różnice rozkładów. '
 'Reakcja: douczenie na nowych danych, przegląd cech, a czasem zmiana procesu biznesowego. Zasada: '
 'model to produkt, który się starzeje — trzeba go MIERZYĆ regularnie, a nie tylko wdrożyć.'),
    ),
    (
        'nuget-u-lock-file',
        'nuget',
        'NuGet: przywracanie bierze inne wersje na serwerze (U)',
        ('Lokalnie budowanie daje inne wersje pakietów niż na serwerze budowania, choć plik projektu się '
 'nie zmienił. Co sprawia, że przywracanie nie jest odtwarzalne?'),
        [['lock', 'pliku blokady', 'packages.lock.json'],
 ['restore', 'przywrac'],
 ['tranzytywn', 'pośredni', 'posredni', 'zależnoś', 'zaleznos'],
 ['zmienn', 'zakres', 'widełk', 'widelk', 'gwiazdk']],
        ('Przywracanie może wybrać różne WERSJE zależności TRANZYTYWNYCH, bo zakresy wersji dopuszczają '
 'wieloznaczność, a w międzyczasie mogły pojawić się nowsze pakiety. Rozwiązanie: włączyć plik '
 'BLOKADY (packages.lock.json) i przywracać w trybie LOCKED — wtedy RESTORE musi użyć dokładnie '
 'zapisanych wersji i kończy się błędem, jeśli się nie da. Dodatkowo: unikać ZAKRESÓW i gwiazdek w '
 'wersjach zależności bezpośrednich, a podnosić wersje świadomie. Dzięki temu budowanie na '
 'serwerze jest odtwarzalne. Zasada: to, co nie jest zapisane w repozytorium, nie jest odtwarzalne '
 '— plik blokady jest częścią kodu.'),
    ),
    (
        'soap-u-ws-security',
        'soap',
        'SOAP: uwierzytelnianie w nagłówku a bezpieczeństwo (U)',
        ('Usługa SOAP wymaga uwierzytelnienia, a zespół dopisuje nazwę użytkownika i hasło do treści '
 'żądania. Co jest nie tak i jakie są poprawne warianty?'),
        [['ws-security', 'wss', 'wsse', 'nagłówk'],
 ['hasło', 'haslo', 'plain', 'jawn'],
 ['podpis', 'szyfrowan', 'podpisan', 'certyfikat'],
 ['https', 'tls', 'transport']],
        ('Dopisanie DANYCH do treści żądania jest niepoprawne: uwierzytelnienie należy do NAGŁÓWKA '
 'bezpieczeństwa (WS-SECURITY albo nagłówki HTTP), a nie do ładunku, bo tylko wtedy da się je '
 'poddać obróbce przez warstwę protokołu. Hasło przesyłane JAWNIE w komunikacie jest niebezpieczne '
 '— potrzebny jest HTTPS/TLS w warstwie TRANSPORTU, a przy wyższych wymaganiach PODPIS i '
 'SZYFROWANIE części komunikatu (WS-Security z certyfikatami). Poprawne warianty: uwierzytelnienie '
 'w nagłówku z hasłem (tylko po TLS), token (SAML albo binarny), podpisany element z kluczem. '
 'Zasada: nie wymyślać własnego schematu — korzystać z WS-Security i TLS, a dane logowania trzymać '
 'w nagłówku, nie w treści.'),
    ),
    (
        'webforms-u-sesja-a-postać',
        'webforms',
        'WebForms: dane z formularza giną przy powrocie (U)',
        ('Użytkownik wraca przyciskiem wstecz i wysyła formularz ponownie, a dane są nieaktualne albo '
 'pojawia się ostrzeżenie o ponownym przesłaniu. Jak to obsłużyć poprawnie?'),
        [['postback', 'post-a', 'post'],
 ['prg', 'post-redirect-get', 'przekierowania'],
 ['przycisk wstecz', 'odświeżenie', 'odswiezenie'],
 ['znacznik przetworzenia', 'już się wykonała', 'juz sie wykonala']],
        ('Po ponownym przesłaniu (POSTBACK) przeglądarka wysyła te same dane jeszcze raz, bo poprzednia '
 'odpowiedź była wynikiem POST-a, a nie przekierowania. Rozwiązanie to wzorzec PRG '
 '(Post-Redirect-Get): po udanym przetworzeniu formularza zrobić PRZEKIEROWANIE, a wynik pokazać '
 'na osobnym żądaniu GET. Wtedy przycisk wstecz nie powtarza POST-a, a odświeżenie nie wysyła '
 'danych ponownie. Dane jednorazowe trzeba zabezpieczyć — ViewState i SESJA mogą je odtworzyć, ale '
 'nie powinny, jeśli formularz został już przetworzony; warto zapisywać znacznik przetworzenia '
 'albo jednorazowy token. Dodatkowo: przy ponownym POST należy sprawdzić, czy operacja już się '
 'wykonała, i nie wykonywać jej drugi raz.'),
    ),
]
