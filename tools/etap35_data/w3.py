# -*- coding: utf-8 -*-
"""Dane etapu 35, czesc V — druga polowa: 32 zadania (krotki 6-polowe)."""

V2 = [
    (
        'py-v-domyslny-argument-mutowalny',
        'python',
        'Python: wspólny domyślny argument (V)',
        ('Funkcja dopisuje element do listy przekazanej jako argument domyślny. Pierwsze wywołanie daje '
 'jeden element, drugie — dwa, choć lista nie była przekazana. Dlaczego?'),
        [['wspól', 'wspol', 'ten sam obiekt', 'jedn'],
 ['definicj', 'raz', 'przy tworzeniu funkcji'],
 ['none', 'żaden', 'zaden'],
 ['kopi', 'list()', 'nowa list']],
        ('Argumenty domyślne są obliczane RAZ, przy DEFINICJI funkcji, a nie przy każdym wywołaniu — więc '
 'lista utworzona w nagłówku jest JEDNYM, WSPÓLNYM obiektem dla wszystkich wywołań. Dopisanie '
 'elementu trwa w niej między wywołaniami, stąd drugie wywołanie widzi już jeden element. '
 'Poprawka: jako domyślną wartość podać NONE (albo inny niezmienny znacznik) i wewnątrz funkcji '
 'utworzyć NOWĄ listę, gdy argument nie został podany. Ta sama pułapka dotyczy słowników i '
 'zbiorów. Warto też nie mutować argumentu przekazanego przez wywołującego, chyba że jest to '
 'jawnie udokumentowane.'),
    ),
    (
        'yaml-v-tabulator',
        'yaml',
        'YAML: tabulator psuje dokument (V)',
        ('Plik YAML w edytorze wygląda poprawnie, a parser zgłasza błąd wcięcia. Winne są znaki, których '
 'nie widać. Co to takiego i jak to naprawić hurtowo?'),
        [['tabulator', 'tab', '\\t'],
 ['spacj', 'spacja', 'odstęp', 'odstep'],
 ['niedozwolon', 'nie wolno', 'zakazan', 'błąd wcięcia', 'blad wciecia'],
 ['zamień', 'zamien', 'konwertuj', 'rozwiń', 'rozwin']],
        ('W YAML do wcięć wolno używać wyłącznie SPACJI — TABULATOR jest ZAKAZANY, bo jego szerokość '
 'zależy od kontekstu i parser nie może jednoznacznie ustalić struktury. Edytory często wstawiają '
 'tabulatory automatycznie, stąd dokument wygląda dobrze, a parser zgłasza BŁĄD WCIĘCIA w miejscu, '
 'gdzie wcięcie „wygląda” poprawnie. Naprawa: ZAMIEŃ wszystkie tabulatory na ustaloną liczbę '
 'spacji (dwa albo cztery) i ustaw w edytorze zamianę tabulatora na spacje dla plików yaml. '
 'Dodatkowo warto pilnować spójności liczby spacji w całym pliku, bo mieszanie poziomów wcięć też '
 'daje błędy. Sprawdzenie: podejrzeć znaki białe (np. cat -A) — tabulator pokaże się jako ^I.'),
    ),
    (
        'ps-v-obiekt-a-tekst',
        'powershell',
        'PowerShell: obiekt a tekst w potoku (V)',
        ('Polecenie zwraca jedną wartość przy jednym elemencie i tablicę przy wielu, a porównanie '
 'zachowuje się różnie. Co decyduje o wyniku i jak wymusić stały typ?'),
        [['obiekt', 'obiektu'],
 ['potok', 'pipeline'],
 ['opakowuje wynik', 'opakowanie', '@() opakowuje'],
 ['operator @()', '[array]', 'rzutowanie']],
        ('PowerShell przesyła POTOKIEM OBIEKTY, a nie tekst. Gdy polecenie zwraca JEDEN element, wynikiem '
 'jest ten obiekt; gdy wiele — TABLICA. Stąd porównania i właściwości zachowują się inaczej: dla '
 'jednego obiektu `.Count` może nie istnieć, a porównanie działa na obiekcie, nie na kolekcji. '
 'Wymuszenie stałego typu: operator @() opakowuje wynik w TABLICĘ zawsze, a [array] robi to samo '
 'przez RZUTOWANIE. Zasada: jeśli wynik ma być kolekcją, zawsze opakowuj w @(...), zwłaszcza przy '
 'potokach, które mogą zwrócić zero, jeden albo wiele elementów. Drugi nawyk: liczyć przez '
 '@(...).Count, nie przez .Count na gołym wyniku.'),
    ),
    (
        'windbg-v-symbol-path',
        'windbg',
        'WinDbg: stos bez nazw funkcji (V)',
        ('Debugger pokazuje adresy zamiast nazw funkcji, choć symbole są opublikowane. Co jest przyczyną i '
 'jak to sprawdzić?'),
        [['symbol', 'symbole'],
 ['ścieżk', 'sciezk', 'path', 'pobierz', 'cache'],
 ['wersj', 'niezgodn', 'nie pasuj', 'build'],
 ['lr', 'rejestr', 'stos', 'inspekcj']],
        ('Brak NAZW funkcji to prawie zawsze problem ze ŚCIEŻKĄ symboli albo ich zgodnością z binariem. '
 'Debugger musi mieć ustawioną ścieżkę (np. serwer symboli i lokalny CACHE), a binaria muszą '
 'odpowiadać dokładnie tej WERSJI, dla której symbole opublikowano — inny BUILD i symbole są '
 'odrzucane. Drugi częsty powód: adresy na stosie nie są rozpoznane, bo wątek nie ma poprawnego '
 'kontekstu albo jest to stos wywołań w innym module. Diagnostyka: sprawdzić komunikat o ładowaniu '
 'symboli, wymusić ponowne wczytanie (reload) i porównać znacznik wersji binariów. Do ręcznego '
 'odczytu stosu używa się REJESTRÓW i wskaźników stosu (np. polecenia inspekcji stosu po '
 'adresach), ale bez symboli odczyt jest tylko zgadywaniem.'),
    ),
    (
        'winforms-v-invoke-a-begininvoke',
        'winforms',
        'WinForms: `Invoke` a `BeginInvoke` (V)',
        ('Aktualizacja kontrolki z wątku roboczego raz działa synchronicznie i blokuje wątek, raz wykonuje '
 'się po zakończeniu metody. Od czego zależy wybór i kiedy prowadzi to do zakleszczenia?'),
        [['invoke'],
 ['begininvoke'],
 ['zakleszcz', 'deadlock', 'czeka', 'blokuj'],
 ['wątek interfejsu', 'watku interfejsu', 'ui', 'komunikatu']],
        ('INVOKE wykonuje delegat SYNCHRONICZNIE: wątek roboczy czeka, aż wątek INTERFEJSU wykona metodę, '
 'więc blokuje się na czas obsługi. BEGININVOKE tylko odkłada delegat do KOLEJKI i wraca '
 'natychmiast, więc metoda kończy się, zanim kontrolka zostanie zaktualizowana. Zakleszczenie '
 'powstaje, gdy wątek roboczy ma Invoke, a wątek interfejsu czeka na niego (np. na wynik albo na '
 'zakończenie wątku) — oba czekają na siebie. Zasada: z wątku roboczego używać BeginInvoke, gdy '
 'nie jest potrzebny wynik; Invoke tylko wtedy, gdy trzeba znać wynik, i nigdy nie wywoływać go '
 'pod blokadą trzymaną przez wątek interfejsu. Nowoczesna alternatywa to await i asynchroniczne '
 'metody zamiast ręcznego marshalingu.'),
    ),
    (
        'wpf-v-inotifypropertychanged',
        'wpf',
        'WPF: widok nie reaguje na zmianę właściwości (V)',
        ('Pole zmienia się w kodzie, ale kontrolka na ekranie nie. Nie ma błędu wiązania. Co trzeba dodać, '
 'by widok się odświeżył?'),
        [['inotifypropertychanged', 'propertychanged'],
 ['nazw', 'kwargs', 'caller member', 'callermember'],
 ['binding', 'właściwośc', 'wlasciwosc', 'właściwości', 'wlasciwosci'],
 ['wywołać zdarzenie', 'wywolac zdarzenie', 'propertychanged z nazwą', 'setterze', 'seterze']],
        ('Wiązanie działa jednokierunkowo od modelu do widoku tylko wtedy, gdy model POWIADAMIA o zmianie. '
 'Trzeba zaimplementować INOTIFYPROPERTYCHANGED i w seterze każdej WŁAŚCIWOŚCI wywołać zdarzenie '
 'PropertyChanged z NAZWĄ tej właściwości. Nazwa musi się zgadzać — literówka albo brak nazwy '
 '(null) powoduje, że widok nie odświeża się, choć wartość się zmieniła i żadnego błędu nie widać. '
 'Warto używać atrybutu CallerMemberName, żeby nazwę generował kompilator. Drugi powód milczenia: '
 'modyfikacja pola z pominięciem setera — wtedy zdarzenie nie jest wywoływane. Uwaga na kolekcje: '
 'dla listy potrzebne jest ObservableCollection, nie zwykła lista.'),
    ),
    (
        'wcf-v-maxrozmiar-wiadomosci',
        'wcf',
        'WCF: duża wiadomość odrzucona przez serwer (V)',
        ('Metoda działa dla małych żądań, a przy większych kończy się błędem komunikacji. Komunikat mówi o '
 'przekroczeniu limitu. Jakie limity trzeba podnieść razem i dlaczego same nie wystarczą?'),
        [['maxreceivedmessagesize', 'maxreceive'],
 ['maxarraylength', 'maxstringcontentlength', 'maxbytesperread'],
 ['binding', 'konfiguracj', 'config'],
 ['wszystkie', 'razem', 'spójn', 'spojn', 'kilka limitów', 'kilka limitow']],
        ('WCF ma KILKA niezależnych limitów rozmiaru i błąd pojawia się przy pierwszym przekroczonym: '
 'maxReceivedMessageSize (cała wiadomość), maxArrayLength i maxStringContentLength (pojedyncze '
 'elementy), a także maxBytesPerRead. Podniesienie tylko jednego nie pomaga, bo wiadomość zatrzyma '
 'się na następnym — dlatego trzeba je ustawić RAZEM, spójnie, w BINDINGU (w konfiguracji). Limity '
 'muszą być zgodne po obu stronach: klient też może odrzucić dużą odpowiedź. Praktyka: podnosić '
 'świadomie do wartości wynikającej z największego realnego ładunku, a nie „na maksa”, bo duże '
 'limity zwiększają ryzyko wyczerpania pamięci. Przy naprawdę dużych danych lepiej przenieść '
 'ładunek poza wiadomość (przekazanie referencji do pliku) niż rozdmuchiwać limity.'),
    ),
    (
        'azure-v-queue-widocznosc',
        'azure',
        'Azure: komunikat kolejki przetworzony dwa razy (V)',
        ('Funkcja przetwarza komunikat kolejki, a przy dłuższym zadaniu ten sam komunikat wraca i jest '
 'przetwarzany ponownie. Co decyduje o powrocie i jak to naprawić?'),
        [['widocznośc', 'widocznosc', 'visibilitytimeout', 'visibility'],
 ['timeout', 'limit czasu'],
 ['idempotent', 'duplikat', 'dwa razy'],
 ['przedłuż', 'przedluz', 'renew', 'odśwież', 'odswiez']],
        ('Za powrót odpowiada VISIBILITYTIMEOUT: po odebraniu komunikat jest ukryty tylko na zadany czas, '
 'a jeśli konsument nie usunie go wcześniej, kolejka udostępni go ponownie. Gdy zadanie trwa '
 'dłużej niż TIMEOUT, komunikat wraca w trakcie pracy. Naprawa: ustawić limit dłuższy niż '
 'najdłuższe przetwarzanie albo PRZEDŁUŻAĆ widoczność w trakcie pracy (odnawianie). Niezależnie od '
 'tego funkcja musi być IDEMPOTENTNA, bo kolejki gwarantują co najmniej jedno dostarczenie — '
 'DUPLIKAT jest normalnym zdarzeniem. Warto też kierować powtarzające się błędy do kolejki '
 'trującej, zamiast pozwalać na nieskończone ponowienia.'),
    ),
    (
        'gcp-v-iam-dziedziczenie',
        'gcp',
        'GCP: uprawnienie z organizacji nadpisane na projekcie (V)',
        ('Użytkownik ma rolę w organizacji, a w projekcie i tak dostaje odmowę. Jak działa dziedziczenie '
 'uprawnień i co może odebrać dostęp mimo roli?'),
        [['hierarchii', 'organizacja, foldery, projekt'],
 ['folder', 'projekt, zasób', 'zasob'],
 ['deny', 'polityki odmowy', 'polityka odmowy', 'warunku przypiętego'],
 ['pierwszeństwo', 'pierwszenstwo', 'sumują', 'zezwolenia się sumują']],
        ('Uprawnienia w GCP DZIEDZICZĄ się z góry hierarchii: organizacja, foldery, projekt, zasób — i '
 'suma obowiązuje w dół. Rola nadana w ORGANIZACJI powinna działać w projekcie, więc odmowa musi '
 'pochodzić z dodatkowego mechanizmu: polityki ODMOWY (deny), która ma pierwszeństwo przed '
 'zezwoleniami; WARUNKU przypiętego do roli (np. ograniczenie czasu albo źródła); albo roli '
 'nadanej na niższym poziomie z mniejszym zakresem, gdy polityka nie łączy ról. Sprawdzenie: '
 'przejrzeć skuteczne uprawnienia i polityki odmowy w całej ścieżce od organizacji do zasobu, a '
 'nie tylko w projekcie. Zasada: zezwolenia się sumują, ale ODMOWY mają pierwszeństwo, dlatego '
 '„mam rolę” nie znaczy „mam dostęp”.'),
    ),
    (
        'grpc-v-deadline-przez-posrednika',
        'grpc',
        'gRPC: termin nie jest przekazywany dalej (V)',
        ('Klient ustawia termin żądania, ale usługa pośrednia czeka dłużej, niż klient czeka. Klient '
 'dostaje błąd, a serwer kończy pracę bez odbiorcy. Co jest nie tak?'),
        [['deadline', 'termin'],
 ['propagacj', 'przekaz', 'przekazuj', 'przekazania'],
 ['kontekst', 'context'],
 ['anulow', 'cancel', 'przerwan']],
        ('Termin (DEADLINE) jest częścią KONTEKSTU wywołania i musi być PRZEKAZANY do kolejnych wywołań. '
 'Jeśli usługa pośrednia tworzy nowy kontekst bez terminu, jej wywołanie do zaplecza nie ma '
 'ograniczenia i trwa dłużej niż czeka klient — ten dostaje błąd przekroczenia, a zaplecze pracuje '
 'dalej bez odbiorcy, marnując zasoby. Poprawnie: przekazywać kontekst przychodzący (albo jego '
 'termin) do wywołań wychodzących, wtedy ANULOWANIE i przekroczenie terminu rozchodzą się po całym '
 'łańcuchu. Drugi błąd to ignorowanie sygnału anulowania w długich pętlach — trzeba sprawdzać stan '
 'kontekstu. Termin powinien być krótszy po każdej stronie, żeby zapas czasu wystarczył na '
 'odpowiedź.'),
    ),
    (
        'olap-v-join-a-gwiazda',
        'olap',
        'OLAP: złączenie dwóch tabel faktów (V)',
        ('Raport łączy dwie tabele faktów po wspólnym wymiarze i liczby się zawyżają. Sumy są większe niż '
 'w raportach pojedynczych. Co się dzieje i jak to policzyć poprawnie?'),
        [['fan-out', 'rozmnoż', 'rozmnozen', 'kartezjańsk', 'kartezjansk', 'iloczyn'],
 ['ziarnistośc', 'ziarnistos', 'poziom szczegół', 'poziom szczegol'],
 ['agregacj', 'przed złączeniem', 'przed zlaczeniem', 'osobno'],
 ['wspóln', 'wspoln', 'wspólny wymiar', 'wspolny wymiar'],
 ['miary', 'osobnych zapytaniach', 'osobne zapytanie']],
        ('Złączenie dwóch tabel faktów po WSPÓLNYM wymiarze daje efekt FAN-OUT: każdy wiersz jednej tabeli '
 'łączy się z wieloma wierszami drugiej, więc liczby są ROZMNOŻONE (w skrajnym przypadku to '
 'ILOCZYN kartezjański grup). Sumy rosną, choć dane są poprawne. Naprawa: AGREGACJA PRZED '
 'ZŁĄCZENIEM — zsumować każdą tabelę osobno do wspólnego ZIARNISTOŚCI i dopiero potem połączyć '
 'wyniki. Wtedy każda liczba jest liczona raz. Druga droga: policzyć miary w osobnych zapytaniach '
 'i połączyć na poziomie raportu. Zasada: nigdy nie łączyć dwóch tabel faktów bez wcześniejszej '
 'agregacji do tego samego POZIOMU SZCZEGÓŁOWOŚCI.'),
    ),
    (
        'hurtownia-v-scd2-a-raport',
        'hurtownia',
        'Hurtownia: historia zmian a raport bieżący (V)',
        ('Raport po wdrożeniu historii zmian pokazuje każdy klient wielokrotnie, a sumy sprzedaży rosną. '
 'Jak przechowywana jest historia i jak zapytać o stan bieżący?'),
        [['kilka wersji', 'wersji tego samego klienta', 'okresem obowiązywania'],
 ['aktualn', 'bieżąc', 'biezac', 'ważn', 'wazn'],
 ['zawyżone', 'zawyszkone', 'policzona wielokrotnie'],
 ['aktualności', 'aktualnosci', 'wersja bieżąca', 'wersji obowiązującej'],
 ['test kontrolny', 'liczba wierszy powinna', 'liczba transakcji']],
        ('Historia typu SCD (wolno zmieniające się wymiary) trzyma KILKA WERSJI tego samego klienta, każdą '
 'z okresem obowiązywania. Raport bez WARUNKU wybiera wszystkie WERSJE, więc sprzedaż zostaje '
 'policzona wielokrotnie i SUMY są ZAWYŻONE, a klient pojawia się wiele razy. Poprawnie: filtrować '
 'po AKTUALNOŚCI (wersja bieżąca, np. znacznik albo otwarty okres) albo po dacie zdarzenia — '
 'przypisać sprzedaż do wersji OBOWIĄZUJĄCEJ w dniu transakcji. Wybór zależy od pytania: „stan '
 'bieżący” wymaga filtra wersji, „stan historyczny” wymaga przypisania po dacie i OGRANICZENIA do '
 'jednego wiersza na zdarzenie. Test kontrolny: liczba wierszy powinna się zgadzać z liczbą '
 'transakcji.'),
    ),
    (
        'ml-v-wyciek-target-encoding',
        'ml',
        'ML: kodowanie kategorii z wyciekiem celu (V)',
        ('Model po zakodowaniu zmiennej kategorycznej średnią wartością celu ma świetne wyniki w walidacji '
 'i słabe na produkcji. Co przecieka i jak to zrobić poprawnie?'),
        [['kodowanie średnią celu', 'widzi swoją własną wartość'],
 ['całym zbiorze', 'calym zbiorze', 'razem z wierszem'],
 ['out-of-fold', 'krzyżowej', 'krzyzowej'],
 ['wygładzać', 'wygladzac', 'średniej globalnej', 'sredniej globalnej']],
        ('Kodowanie średnią celu jest WYCIEKIEM, gdy liczy się je na CAŁYM zbiorze razem z wierszem, który '
 'potem jest oceniany: wiersz „widzi” swoją własną wartość celu, więc model dostaje informację, '
 'której nie będzie miał na produkcji. Na produkcji kodowanie liczy się z danych historycznych bez '
 'bieżącej obserwacji, stąd spadek. Poprawnie: liczyć kodowanie OUT-OF-FOLD (w KRZYŻOWEJ '
 'walidacji, dla każdego folda z pozostałych), a średnią WYGŁADZAĆ ku średniej globalnej, żeby '
 'rzadkie kategorie nie były kodowane pojedynczymi obserwacjami. Przy podziale czasowym kodowanie '
 'musi używać tylko danych z przeszłości.'),
    ),
    (
        'nuget-v-central-package',
        'nuget',
        'NuGet: wersja pakietu nadpisana przez inny projekt (V)',
        ('Rozwiązanie ma wiele projektów i każdy deklaruje wersję tego samego pakietu. Budowanie '
 'przechodzi lokalnie, a na serwerze bierze się inna wersja. Jak to ujednolicić?'),
        [['central', 'directory.packages.props', 'zarządzanie wersjami'],
 ['managepackagesversionscentrally', 'centrally'],
 ['rozjazd', 'najwyższą', 'najwyzsza', 'najbliższą', 'najblizsza'],
 ['directory.packages.props', 'managepackageversionscentrally']],
        ('Wersje pakietów są przenoszone do jednego pliku (Directory.Packages.props) i zarządzane '
 'CENTRALNIE: projekt deklaruje tylko użycie pakietu, a wersja jest w JEDNYM miejscu dla '
 'WSZYSTKICH PROJEKTÓW. Włącza to właściwość ManagePackageVersionsCentrally. Wcześniej każdy '
 'projekt mógł mieć własną WERSJĘ, a NuGet wybierał najwyższą albo najbliższą — stąd rozjazd '
 'między maszyną a serwerem. Dodatkowo warto pilnować pliku blokady (lock file) i przywracania z '
 'niego, żeby wersje były odtwarzalne. Efekt: konflikt wersji przestaje być możliwy, a '
 'podniesienie wersji to jedna zmiana w jednym pliku, widoczna w przeglądzie kodu.'),
    ),
    (
        'soap-v-wsdl-niezgodny',
        'soap',
        'SOAP: klient wygenerowany z innej wersji WSDL (V)',
        ('Usługa działa, a klient wysyła żądanie, które serwer odrzuca jako niepoprawne. WSDL jest '
 'dostępny. Co najczęściej się nie zgadza i jak sprawdzić?'),
        [['wsdl'],
 ['namespace', 'przestrzeń nazw', 'przestrzen nazw'],
 ['generuj', 'wygenerowan', 'regeneracj', 'odśwież', 'odswiez'],
 ['wersj', 'schemat', 'xsd', 'kontrakt']],
        ('Najczęściej nie zgadza się KONTRAKT: klient został WYGENEROWANY z innej WERSJI WSDL albo innego '
 'SCHEMATU (XSD), więc elementy mają inne NAMESPACE, inną kolejność albo inne typy. SOAP jest '
 'czuły na przestrzeń nazw — ta sama nazwa w innym NAMESPACE to inny element, a serwer odrzuca '
 'żądanie jako niepoprawne, bez wyjaśnienia. Diagnostyka: porównać WSDL, z którego wygenerowano '
 'klienta, z tym publikowanym obecnie; sprawdzić komunikaty walidacji po stronie serwera. Naprawa: '
 'REGENERACJA klienta z aktualnego WSDL (albo uzgodnienie wersji kontraktu) i ponowne wdrożenie. '
 'Zasada: przy SOAP traktować WSDL jak wersjonowany KONTRAKT, a nie dokumentację — każda zmiana '
 'wymaga regeneracji klientów.'),
    ),
    (
        'webforms-v-viewstate-ukryty',
        'webforms',
        'WebForms: dane giną mimo `ViewState` (V)',
        ('Kontrolka trzyma listę wyborów w `ViewState`, ale po ogłoszeniu zmiany przez zdarzenie wyboru '
 'lista jest pusta. Co dzieje się z `ViewState` i jak temu zapobiec?'),
        [['viewstate'],
 ['postback', 'odświeżeni', 'odswiezeni', 'przesłani'],
 ['inicjalizacj', 'init', 'load', 'wypełnij ponownie', 'wypelnij ponownie'],
 ['page_load', 'odtworz', 'odbuduj', 'nie jest odtwarzany', 'nie jest odtwarzana']],
        ('W WebForms VIEWSTATE jest odtwarzany w określonej kolejności cyklu życia strony: po '
 'INICJALIZACJI, a przed zdarzeniami. Jeśli dane są wypełniane dopiero w Page_Load po POSTBACKU i '
 'nadpisują to, co przyszło, albo kontrolka jest tworzona dynamicznie ZA PÓŹNO, to lista zostaje '
 'pusta. Przy dynamicznych kontrolkach trzeba je ODTWORZYĆ (odbudować) przy każdym żądaniu w tym '
 'samym miejscu cyklu, w którym powstały. Dodatkowe powody: wyłączony ViewState dla kontrolki, za '
 'duży rozmiar ukrytego pola (obcinany), albo zebranie danych z ViewState przed jego odtworzeniem. '
 'Zasada: budować kontrolki w Init, a dane uzupełniać potem — nigdy odwrotnie.'),
    ),
    (
        'docker-v-arg-a-env',
        'docker',
        'Docker: `ARG` nie jest widoczny w kontenerze (V)',
        ('Wartość przekazana podczas budowania jest dostępna w instrukcji budowania, a w uruchomionym '
 'kontenerze już jej nie ma. Co to za różnica i jak ją przenieść?'),
        [['istnieje tylko', 'tylko w czasie'],
 ['env'],
 ['przenieść do env', 'przeniesc do env', 'przenieść'],
 ['środowiska uruchomionego', 'srodowiska uruchomionego', 'w obu fazach']],
        ('ARG istnieje TYLKO w czasie BUDOWANIA obrazu — nie trafia do środowiska uruchomionego kontenera '
 'i nie jest zapisany jako zmienna środowiskowa. Aby wartość była dostępna w kontenerze, trzeba ją '
 'przenieść do ENV (albo ustawić na stałe w obrazie). Odwrotnie: ENV jest widoczne w obu fazach. '
 'Uwaga bezpieczeństwa: ARG nie jest dobrym miejscem na sekrety, bo wartość budowania zostaje w '
 'historii obrazu — lepiej używać sekretów budowania. Druga uwaga: ARG z wartością domyślną '
 'obowiązuje, gdy nie podano innej, a ENV nadpisuje wartość z ARG dopiero po jej przypisaniu.'),
    ),
    (
        'k8s-v-probe-a-ruchu',
        'kubernetes',
        'Kubernetes: gotowość a ruch do poda (V)',
        ('Nowy pod wstaje, ale nie dostaje ruchu, choć proces nasłuchuje. Kontrola żywotności przechodzi. '
 'Co decyduje o wysłaniu ruchu i jak to sprawdzić?'),
        [['gotowo', 'gotowos', 'readiness'],
 ['liveness', 'żywotnoś', 'zywotnos'],
 ['endpoint', 'usług', 'uslug', 'serwis'],
 ['service', 'selektor', 'label', 'etykiet', 'port']],
        ('O wysyłaniu ruchu decyduje GOTOWOŚĆ (readiness), a nie żywotność (liveness): dopóki pod nie jest '
 'gotowy, nie trafia do ENDPOINTÓW USŁUGI, nawet jeśli proces działa i odpowiada na kontrolę '
 'żywotności. Sprawdzenie: stan gotowości poda, jego wpis w endpointach USŁUGI, poprawność '
 'SELEKTORA i ETYKIET oraz zgodność PORTU w usłudze z portem kontenera. Częste przyczyny: kontrola '
 'gotowości sprawdza złą ścieżkę (dostaje 404) albo za krótki czas oczekiwania przy wolnym '
 'starcie. Naprawa: poprawna ścieżka i progi, a przy długim starcie osobna kontrola startowa. '
 'Zasada: liveness mówi „restartuj”, readiness „wysyłaj ruch” — mylenie ich kończy się restartami '
 'działającej aplikacji.'),
    ),
    (
        'vb-v-option-strict',
        'vbnet',
        'VB.NET: konwersja bez zgody kompilatora (V)',
        ('Przypisanie tekstu do liczby kompiluje się bez błędu i daje zero zamiast wyjątku. Jaka opcja na '
 'to pozwala i co się zmieni po jej włączeniu?'),
        [['option strict', 'optionstrict'],
 ['konwersj', 'konwersje', 'rzutowan'],
 ['późn', 'pozn', 'late binding', 'późne wiązanie', 'pozne wiazanie'],
 ['błąd kompilacji', 'blad kompilacji', 'kompilator']],
        ('Za ciche konwersje odpowiada wyłączony OPTION STRICT (domyślnie w projektach dziedziczonych bywa '
 'Off). Wtedy kompilator pozwala na KONWERSJE zawężające bez jawnego rzutowania i na PÓŹNE '
 'WIĄZANIE, więc błąd wychodzi dopiero w czasie działania albo daje zero. Po włączeniu Option '
 'Strict kompilator wymaga jawnej KONWERSJI i zgłasza BŁĄD KOMPILACJI w miejscach, gdzie typy nie '
 'pasują. Efekt: błędy typów łapie się na etapie budowania, a nie na produkcji. Włączenie w '
 'istniejącym projekcie zwykle ujawnia wiele miejsc — warto to robić stopniowo, projekt po '
 'projekcie. Option Strict On nie zastępuje Option Explicit On, który wymaga deklarowania '
 'zmiennych.'),
    ),
    (
        'pg-v-autovacuum-blokada',
        'postgres',
        'PostgreSQL: autovacuum nie nadąża po masowym usuwaniu (V)',
        ('Po usunięciu większości wierszy tabela zajmuje tyle samo miejsca, zapytania zwalniają, a pliki '
 'rosną. Co robi autovacuum i jak to naprawić?'),
        [['autovacuum', 'vacuum'],
 ['martw', 'martwe wiersze', 'dead tuple', 'nieużytk'],
 ['bloat', 'rozmiar', 'puchnie', 'nie zwraca miejsca', 'nie zwraca miejsca'],
 ['full', 'przebudow', 'przebuduj', 'pg_repack']],
        ('Usunięcie wierszy w PostgreSQL nie zwalnia miejsca — oznacza je jako MARTWE. Odzyskiwanie '
 'przestrzeni i aktualizację statystyk robi AUTOVACUUM, ale przy masowym usuwaniu nie nadąża (albo '
 'jest wyłączone dla tabeli), więc pliki rosną i powstaje BLOAT — tabela puchnie, a skany czytają '
 'martwe wiersze, stąd spadek wydajności. Naprawa: uruchomić VACUUM (zwalnia miejsce do ponownego '
 'użycia w obrębie tabeli), a gdy plik ma się faktycznie zmniejszyć — VACUUM FULL (blokuje tabelę, '
 'przepisuje ją od zera) albo narzędzie do przebudowy online (pg_repack). Dodatkowo urealnić progi '
 'autovacuum (skala przy dużych tabelach) i sprawdzić, czy nie trzyma blokady długotrwała '
 'transakcja, która uniemożliwia sprzątanie.'),
    ),
    (
        'orm-v-n-plus-jeden',
        'orm',
        'ORM: N+1 zapytań przy leniwym ładowaniu (V)',
        ('Lista zamiast jednego zapytania wywołuje setki zapytań do bazy i strona ładuje się kilka sekund. '
 'Kod wygląda niewinnie. Co się dzieje i jak to naprawić bez wyłączania ORM-a?'),
        [['n+1', 'n + 1', 'sto zapytań', 'setki zapytań', 'setki zapytan'],
 ['leniw', 'lazy'],
 ['join', 'eager', 'fetch', 'include', 'podczyt'],
 ['jedno', 'jednym zapytaniu', 'zbiorcz', 'wsadow']],
        ('To klasyczny problem N+1: pętla po liście rekordów odwołuje się do LENIWEJ kolekcji, więc każdy '
 'element generuje OSOBNE zapytanie — jedno na listę plus N na szczegóły. Kod wygląda niewinnie, '
 'bo dostęp do właściwości nie sygnalizuje zapytania. Naprawa: PODCZYTAĆ dane z góry '
 '(eager/fetch/include) tak, by całość powstała w JEDNYM zapytaniu z JOIN-em, albo pobrać '
 'szczegóły ZBIORCZO jednym zapytaniem po kluczach z listy. Druga droga: projekcja do DTO z '
 'dokładnie potrzebnymi polami — wtedy nie ma czego doczytywać. Diagnostyka: licznik zapytań na '
 'żądanie; jeśli rośnie liniowo z liczbą elementów, to N+1.'),
    ),
    (
        'ef-v-tracking-a-projekcja',
        'entityframework',
        'EF: encja śledzona a projekcja (V)',
        ('Zapytanie pobiera encje, modyfikuje je lokalnie dla raportu, a przy zapisie zmiany trafiają do '
 'bazy. Jak pobrać dane bez skutków ubocznych i kiedy to nie wystarcza?'),
        [['asnotracking', 'no-tracking', 'no tracking'],
 ['tracking', 'śledzen', 'sledzen'],
 ['projekcj', 'select', 'dto', 'anonimow'],
 ['savechanges', 'zapis', 'modyfikacj', 'modyfikacj']],
        ('Domyślnie EF ŚLEDZI pobrane encje, więc każda zmiana właściwości jest wykrywana i przy '
 'najbliższym ZAPISIE trafia do bazy — także wtedy, gdy chodziło tylko o raport. Rozwiązanie '
 'pierwsze: ASNOTRACKING dla odczytu, który nie ma nic zapisywać. Drugie, mocniejsze: PROJEKCJA do '
 'DTO (albo typu anonimowego), która w ogóle nie tworzy encji śledzonych i pobiera tylko potrzebne '
 'kolumny. Projekcja bywa jednak niewystarczająca, gdy potrzebne są relacje i modyfikacja w kilku '
 'krokach — wtedy lepiej rozdzielić model odczytu od modelu zapisu. Zasada: śledzenie włączać '
 'świadomie, a raporty pisać na projekcjach.'),
    ),
    (
        'sqlite-v-jeden-pisarz',
        'sqlite',
        'SQLite: zapis blokuje wszystkich (V)',
        ('Aplikacja z wieloma wątkami dostaje błędy „baza zajęta”, choć czyta równolegle. Jak działa '
 'blokowanie w SQLite i co poprawić?'),
        [['jeden pisarz', 'jednego pisarza', 'tylko jednego'],
 ['wal', 'write-ahead'],
 ['bazy zajętej', 'busy timeout', 'limit oczekiwania'],
 ['kolejce', 'serializowan', 'jednym wątku', 'jednym watku']],
        ('SQLite dopuszcza wielu CZYTELNIKÓW, ale tylko JEDNEGO pisarza w danej chwili — zapis jest '
 'SERIALIZOWANY i blokuje bazę. Przy domyślnym trybie dziennikowym długi zapis blokuje też '
 'czytających, stąd błędy „baza zajęta”. Poprawki: włączyć tryb WAL, który pozwala czytać podczas '
 'zapisu, ustawić limit oczekiwania (busy timeout) zamiast natychmiastowego błędu oraz zbierać '
 'zapisy w JEDNYM wątku albo KOLEJCE, żeby nie konkurowały. Wydajność podnosi też grupowanie wielu '
 'zapisów w jednej transakcji. Zasada: SQLite jest świetny dla jednego pisarza i wielu '
 'czytelników; przy dużym współbieżnym zapisie potrzebny jest serwer bazodanowy.'),
    ),
    (
        'kt-v-kontrakty-null',
        'kotlin',
        'Kotlin: `!!` ukrywa brak wartości (V)',
        ('Kod kompiluje się z operatorem `!!`, a w czasie działania wybucha wyjątkiem w miejscu, które '
 '„nie może się zdarzyć”. Jak zaprojektować to bez operatora i czym zastąpić?'),
        [['!!', 'non-null', 'non null'],
 ['null', 'brak wartości', 'brak wartosci'],
 ['?.', 'elvis', '?:'],
 ['wymagaj', 'walidacj', 'sprawdz', 'wymagaj niepustego']],
        ('Operator !! mówi kompilatorowi „uwierz mi, tu nie ma null” — i przenosi sprawdzenie na czas '
 'działania, gdzie kończy się wyjątkiem. Zamiast tego: używać bezpiecznego dostępu (?.) i '
 'operatora ELVIS (?:) z sensowną wartością domyślną, a przy wejściu do funkcji WALIDOWAĆ '
 'argumenty (require/check) i zwracać błąd domenowy. Jeśli brak wartości jest normalnym stanem, '
 'ogłosić to w typie (typ z null) i obsłużyć jawnie; jeśli nie jest — wymagać niepustego typu na '
 'granicy systemu i konwertować raz. Zasada: null powinien być widoczny w typie i obsłużony w '
 'jednym miejscu, a nie ukryty wykrzyknikiem rozsianym po kodzie.'),
    ),
    (
        'android-v-kontekst-wyciek',
        'android',
        'Android: kontekst aktywności trzymany w obiekcie (V)',
        ('Aplikacja z czasem zużywa coraz więcej pamięci, a po obrocie ekranu rośnie liczba aktywności w '
 'pamięci. Co jest przyczyną i jak to poprawić?'),
        [['kontekst aktywności', 'kontekstu aktywności', 'kontekstu ekranu'],
 ['wyciek pamięci', 'wyciek pamieci'],
 ['applicationcontext', 'kontekstu aplikacji'],
 ['singleton', 'statyczny', 'dłużej niż aktywność', 'dluzej niz aktywnosc']],
        ('Obiekt żyjący dłużej niż AKTYWNOŚĆ (singleton, obiekt STATYCZNY, wątek w tle) trzyma jej '
 'KONTEKST, więc aktywność nie może zostać zwolniona — to WYCIEK pamięci. Po każdym obrocie ekranu '
 'powstaje nowa aktywność, a stara zostaje w pamięci, stąd rosnąca liczba. Poprawka: w miejscach '
 'długotrwałych używać kontekstu APLIKACJI (ApplicationContext), a nie aktywności; nie '
 'przechowywać widoków ani kontekstu aktywności w polach statycznych; zwalniać rejestracje i '
 'wywołania zwrotne w odpowiednim momencie CYKLU życia. Diagnostyka: narzędzie do podglądu pamięci '
 'i śledzenie wycieków pokaże, kto trzyma referencję. Zasada: obiekt dłuższy niż ekran nie może '
 'znać kontekstu ekranu.'),
    ),
    (
        'androidsdk-v-uprawnienie-odmowa',
        'androidsdk',
        'Android SDK: uprawnienie zadeklarowane, a dostęp odmówiony (V)',
        ('Manifest zawiera deklarację uprawnienia, a wywołanie kończy się błędem bezpieczeństwa. Na '
 'nowszym systemie działa jeszcze inaczej. Co trzeba sprawdzić?'),
        [['requestpermissions', 'poprosić', 'poprosic', 'prośb', 'prosb'],
 ['tylko zapowiedź', 'tylko zapowiedz', 'niebezpiecznych'],
 ['poziom api', 'poziomie api', 'wersji systemu'],
 ['cofnąć zgodę', 'cofnac zgode', 'stan zgody']],
        ('Deklaracja w manifeście to tylko zapowiedź — dla uprawnień NIEBEZPIECZNYCH trzeba jeszcze '
 'POPROSIĆ o zgodę w czasie działania i sprawdzić jej STAN. Bez tego wywołanie kończy się błędem '
 'bezpieczeństwa. Druga oś: POZIOM API zmienia zasady — niektóre uprawnienia od pewnej WERSJI '
 'systemu działają inaczej (np. dostęp do plików, powiadomienia, lokalizacja w tle), więc kod musi '
 'obsługiwać różne warianty. Trzecia: użytkownik może ODMÓWIĆ albo cofnąć zgodę, więc ścieżka '
 'odmowy musi być obsłużona, a nie tylko ścieżka sukcesu. Diagnostyka: sprawdzić, czy prośba jest '
 'wysyłana, jaki jest wynik i czy kod działa na docelowym poziomie API.'),
    ),
    (
        'wniosk-v-regula-a-wyjatek',
        'wnioskowanie',
        'Wnioskowanie: reguła i wyjątek w jednym zbiorze (V)',
        ('Zbiór faktów zawiera regułę „jeśli A to B” oraz fakt „A i nie B”. System nie zgłasza błędu, a '
 'odpowiedzi są dziwne. Co to znaczy logicznie i jak to wykryć?'),
        [['niespójny', 'niespojny', 'sprzeczny'],
 ['nie a albo b', 'równoważna', 'rownowazna'],
 ['z fałszu wynika', 'z falszu wynika', 'wynika wszystko'],
 ['walidacja konsystencji', 'konsystencji', 'przed wnioskowaniem']],
        ('Reguła „jeśli A to B” jest równoważna zdaniu „nie A albo B”. Zbiór z faktem „A i nie B” wymusza, '
 'że A jest prawdziwe i B fałszywe — wtedy reguła jest FAŁSZYWA. Zbiór jest więc NIESPÓJNY '
 '(SPRZECZNY) i zgodnie z logiką wynika z niego wszystko, dlatego system „nie zgłasza błędu”, a '
 'odpowiedzi są dowolne: z fałszu wynika każde zdanie. To nie błąd wnioskowania, a wadliwa baza '
 'wiedzy. Wykrywanie: walidacja KONSYSTENCJI przed wnioskowaniem — sprawdzić, czy żaden fakt nie '
 'przeczy REGULE, i zgłosić konflikt zamiast odpowiadać. W systemach produkcyjnych dodaje się '
 'priorytety i obsługę wyjątków, ale wyjątek musi być jawny, a nie ukryty w danych.'),
    ),
    (
        'bledy-v-retry-bez-idempotencji',
        'bledy',
        'Błędy: ponawianie operacji niezidempotentnej (V)',
        ('Po timeoucie system ponawia operację i powstają dwa zamówienia. Operacja nie jest idempotentna. '
 'Jak bezpiecznie ponawiać?'),
        [['idempotent', 'idempotencj'],
 ['klucz', 'identyfikator', 'token'],
 ['duplikat', 'dwa razy', 'powtór', 'powtorz'],
 ['zapisz', 'rejestr', 'stan', 'sprawdz']],
        ('Ponawianie jest bezpieczne tylko dla operacji IDEMPOTENTNYCH — takich, których wielokrotne '
 'wykonanie daje ten sam skutek. Zamówienie tworzone bez zabezpieczenia taką operacją nie jest, '
 'stąd DUPLIKAT po timeoucie. Rozwiązanie: nadać żądaniu KLUCZ idempotencji generowany przez '
 'klienta i przechowywać go razem z wynikiem; powtórne żądanie z tym samym kluczem zwraca ZAPISANY '
 'wynik zamiast wykonywać operację ponownie. Drugi wariant: przed ponowieniem SPRAWDZIĆ STAN (czy '
 'rekord już istnieje) — ale to działa tylko wtedy, gdy stan da się jednoznacznie rozpoznać po '
 'danych żądania. Zasada: timeout nie znaczy „nie wykonano”, więc każde ponowienie musi być '
 'zabezpieczone kluczem albo sprawdzeniem stanu.'),
    ),
    (
        'anomalie-v-zmiana-poziomu',
        'anomalie',
        'Anomalie: zmiana poziomu zamiast skoku (V)',
        ('Detektor oparty na progach nie zauważył awarii, bo wartość zmieniła się stopniowo — po każdym '
 'kroku różnica była mała, a po godzinie była dwa razy większa. Jak wykryć takie zjawisko?'),
        [['dryf', 'drift', 'pełzani', 'pelzani', 'powoln'],
 ['poziom', 'poziomu', 'bazow'],
 ['różnic', 'roznicy', 'pochodn', 'przyrost', 'nachyleni'],
 ['okno', 'dług', 'dlug', 'trend', 'regresj']],
        ('Detektor progowy porównuje wartość z PROGIEM, więc wolny DRYF (PEŁZANIE) przechodzi '
 'niezauważony: każdy pojedynczy krok jest mały, choć poziom BAZOWY przesunął się znacząco. '
 'Wykrywanie wymaga innej miary: patrzeć na PRZYROSTY (RÓŻNICE między kolejnymi punktami) albo na '
 'NACHYLENIE trendu, a nie na samą wartość. Drugi sposób: porównywać z POZIOMEM z przeszłego OKNA '
 '(średnia z ostatnich godzin albo dni) i wykrywać trwałe odchylenie, a nie pojedynczy punkt. '
 'Trzeci: model resztowy — uczyć przewidywania i patrzeć na błąd, który rośnie przy dryfie. '
 'Praktyka: łączyć detekcję skoków z detekcją trendu, bo to różne klasy anomalii.'),
    ),
    (
        'wzorce-v-fabryka-a-di',
        'wzorce',
        'Wzorce: fabryka a wstrzykiwanie zależności (V)',
        ('Kod tworzy obiekty przez fabrykę z instrukcją warunkową, a jednocześnie korzysta z kontenera '
 'zależności. Role się mieszają. Kiedy co stosować?'),
        [['tworzenie obiektów', 'tworzenie obiektow', 'odpowiada za tworzenie'],
 ['wstrzykiwanie zależności', 'wstrzykiwanie zaleznosci', 'dostarczenie'],
 ['konstruktory', 'tworzenia obiektów', 'polityka wyboru'],
 ['wstrzyknięta', 'wstrzyknieta', 'rejestracja w kontenerze']],
        ('FABRYKA odpowiada za TWORZENIE obiektów, gdy wybór typu jest częścią logiki (na podstawie '
 'danych, konfiguracji, czasu). WSTRZYKIWANIE ZALEŻNOŚCI odpowiada za DOSTARCZENIE gotowych '
 'zależności do obiektu i przenosi decyzję o implementacji poza niego. Mieszanie ról kończy się '
 'tym, że fabryka sięga do kontenera, a kontener zna szczegóły tworzenia — powstaje ukryta '
 'ZALEŻNOŚĆ i kod przestaje być testowalny. Zasada: kontener buduje graf na starcie, a fabryka '
 'jest zwykłą zależnością wstrzykniętą tam, gdzie wybór naprawdę zależy od DANYCH. Jeśli fabryka '
 'tylko woła konstruktory bez warunków, jest zbędna — wystarczy rejestracja w kontenerze. Jeśli '
 'kontener musi znać POLITYKĘ wyboru, to sygnał, że wybór należy do fabryki.'),
    ),
    (
        'algorytmika-v-zachlanne-nie-optymalne',
        'algorytmika',
        'Algorytmika: zachłanność daje wynik gorszy od optymalnego (V)',
        ('Algorytm zachłanny wybiera lokalnie najlepszy krok i daje rozwiązanie o 20% gorsze od '
 'optymalnego. Kiedy zachłanność jest poprawna, a kiedy trzeba programowania dynamicznego?'),
        [['wybór zachłanny', 'wybor zachlanny', 'własność wyboru'],
 ['lokalny optymum', 'lokalne optimum', 'nie wraca'],
 ['programowanie dynamiczne', 'zapamiętuje wyniki', 'zapamietuje wyniki'],
 ['kontrprzykład', 'kontrprzyklad', 'optymalną podstrukturę', 'optymalna podstrukture']],
        ('Zachłanność wybiera LOKALNIE najlepszy krok i nie wraca — jest poprawna tylko wtedy, gdy problem '
 'ma własność wyboru zachłannego (lokalny optymum prowadzi do globalnego). Gdy tej własności nie '
 'ma, wynik bywa gorszy, bo wczesna decyzja blokuje lepsze rozwiązanie. PROGRAMOWANIE DYNAMICZNE '
 'sprawdza wszystkie istotne warianty, ale zapamiętuje wyniki PODPROBLEMÓW — jest potrzebne, gdy '
 'problem ma optymalną PODSTRUKTURĘ, a podproblemy się powtarzają. Test: policzyć kontrprzykład '
 'dla zachłanności (mała instancja, gdzie wybór zachłanny przegrywa). Jeśli istnieje, zachłanność '
 'nie jest poprawna. Uwaga: heurystyka zachłanna bywa przydatna jako przybliżenie, ale wtedy '
 'trzeba znać gwarancję błędu.'),
    ),
    (
        'prob-v-wariancja-iloczynu',
        'probabilistyka',
        'Probabilistyka: wariancja iloczynu a niezależność (V)',
        ('Dwie zmienne niezależne mają wariancje 4 i 9. Ktoś policzył wariancję iloczynu jako 36. Czy to '
 'poprawne i jaki jest wzór?'),
        [['nie jest poprawne', 'nie jest poprawne', 'to nie jest poprawne'],
 ['e[x', 'e[x²', 'e[x^2'],
 ['e[x²]', 'e[x2]', 'średnich zero', 'srednich zero'],
 ['61', '16 + 9']],
        ('Nie, to NIE JEST POPRAWNE. Wariancja iloczynu nie jest iloczynem wariancji — ten wzór dotyczy '
 'sumy zmiennych niezależnych, nie iloczynu. Poprawny wzór dla niezależnych X i Y: Var(XY) = '
 'E[X²]·E[Y²] - (E[X]·E[Y])², a równoważnie Var(XY) = Var(X)·Var(Y) + Var(X)·(E[Y])² + '
 'Var(Y)·(E[X])². Przy średnich zero wzory upraszczają się do iloczynu wariancji, ale to '
 'szczególny przypadek. Dla wariancji 4 i 9 oraz średnich 1 i 2 wynik to 36 + 4·4 + 9·1 = 36 + 16 '
 '+ 9 = 61, a nie 36. Wartość 36 to iloczyn wariancji — poprawny tylko przy zerowych średnich.'),
    ),
    (
        'powerbi-v-relacja-nieaktywna',
        'powerbi',
        'Power BI: relacja nieaktywna nie filtruje (V)',
        ('Dwie tabele są połączone relacją, ale wizualizacja nie reaguje na filtr z jednej z nich, choć w '
 'modelu widać połączenie. Co decyduje o kierunku filtrowania?'),
        [['nieaktywn', 'nie aktywn', 'kreskowan', 'przerywan'],
 ['kierunek', 'jednokierunkow', 'dwukierunkow'],
 ['userelationship', 'activate', 'aktywuj'],
 ['filtr', 'filtrowani', 'filtruje', 'przepływ']],
        ('Relacja w modelu ma KIERUNEK filtrowania: jednokierunkowy (od strony „jeden” do „wiele”) lub '
 'dwukierunkowy. Jeśli filtr nie przechodzi, to najczęściej relacja jest NIEAKTYWNA (na diagramie '
 'rysowana linią PRZERYWANĄ), bo aktywna może być tylko jedna między dwiema tabelami — pozostałe '
 'służą jako role (np. data zamówienia i data dostawy). Naprawa: użyć funkcji USERELATIONSHIP w '
 'miarach, żeby w danym obliczeniu AKTYWOWAĆ właściwą relację, albo zmienić kierunek filtrowania, '
 'jeśli model tego wymaga. Uwaga: dwukierunkowy FILTR bywa potrzebny, ale potrafi tworzyć '
 'niejednoznaczne ścieżki i pogarszać wydajność. Diagnostyka: sprawdzić, która relacja jest '
 'aktywna i czy ścieżka filtra nie jest zablokowana.'),
    ),
]
