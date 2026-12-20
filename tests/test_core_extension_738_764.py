"""Karty 738–764: próby na publicznej ścieżce oceny kanału B."""

import pytest

from localbench.sandbox import require_host_isolation
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


EXECUTED = set()

# Warianty poprawne, odpowiedź błędna i przypadek częściowy.
CASES = {
    'mvvm-pulapka-logika-w-codebehind': (
        'Widok w MVVM ma tylko prezentować dane. Zapis do bazy w obsłudze kliknięcia wiąże logikę z kontrolkami — tego kodu nie '
        'uruchomisz bez okna. Przenieś zapis do modelu widoku jako komendę (ICommand, np. RelayCommand) i powiąż ją w XAML: '
        'Command="{Binding ZapiszCommand}". W testach jednostkowych tworzysz model widoku z atrapą repozytorium i wywołujesz '
        'Execute — bez uruchamiania interfejsu.',
        '**Dlaczego łamie wzorzec:** View zawiera logikę biznesową i dostęp do danych, więc warstwy są sklejone.\n'
        '**Jak przenieść:** metoda Zapisz w ViewModelu wystawiona przez DelegateCommand; przycisk ma Command związany bindingiem.\n'
        '**Testy:** ViewModel testuję bez okna, z mockiem serwisu bazy.',
        ('Obsługa Click w code-behind jest w MVVM w porządku, bo plik widoku to część warstwy prezentacji. Wystarczy przenieść '
         'zapytanie SQL do klasy statycznej i wywołać ją z Click. Mechanizm: zdarzenie Click. Testy jednostkowe nic nie zyskują, '
         'i tak trzeba testować przez UI.', 0),
        ('Logika zapisu w code-behind łamie MVVM, bo wiąże widok z bazą. Przenieś ją do ViewModelu jako ICommand.', 2 / 3),
    ),
    'winforms-watki-ui': (
        'Kontrolki WinForms mają powinowactwo wątku: uchwyt okna należy do wątku UI, który go utworzył i obsługuje pętlę '
        'komunikatów. Dostęp z innego wątku nie jest bezpieczny, więc WinForms rzuca InvalidOperationException. Poprawnie: '
        'if (label1.InvokeRequired) label1.BeginInvoke(new Action(() => label1.Text = "ok")); else label1.Text = "ok";',
        '**Przyczyna:** WinForms nie jest bezpieczny wątkowo; kontrolką może zarządzać tylko wątek, który ją stworzył.\n'
        '**Poprawka:** this.Invoke((MethodInvoker)delegate { textBox1.Text = wynik; });',
        ('Wyjątek rzuca, bo kontrolka jest zablokowana przez garbage collector. Najprościej ustawić '
         'Control.CheckForIllegalCrossThreadCalls = false i aktualizować z dowolnego wątku; Invoke( ) jest zbędne.', 0),
        ('Kontrolkę może zmieniać tylko wątek, który ją utworzył — stąd wyjątek.', .5),
    ),
    'wpf-datacontext': (
        'DataContext to obiekt, z którego bindingi biorą dane, gdy nie podano Source. Jest dziedziczony przez elementy potomne '
        '(dziedziczenie wartości właściwości zależnej), więc ustawiony na oknie obowiązuje w całym drzewie. Na oknie: '
        'public MainWindow() { InitializeComponent(); DataContext = new MainViewModel(); }',
        '**Czym jest:** domyślne źródło danych dla wiązań w elemencie i jego dzieciach.\n'
        '**Dziedziczenie:** właściwość zależna z dziedziczeniem wartości w dół drzewa — kontrolki potomne korzystają z kontekstu '
        'rodzica.\n**Ustawienie w XAML:**\n<Window.DataContext>\n  <local:MainViewModel />\n</Window.DataContext>',
        ('DataContext to styl okna i nie jest dziedziczony — każda kontrolka musi mieć własny.', 0),
        ('DataContext jest źródłem danych dla bindingów i dziedziczy się od rodzica do dzieci w drzewie.', 2 / 3),
    ),
    'ef-h-kolumna-not-null-w-migracji': (
        'Na produkcji tabela ma już wiersze. Migracja dodaje kolumnę NOT NULL bez wartości domyślnej, więc istniejące rekordy '
        'musiałyby dostać NULL — baza odrzuca operację. Pusta baza nie ma wierszy. Nullable = true tylko maskuje problem. '
        'Lepiej: w migracji podaj defaultValue: "BRAK".',
        '**Przyczyna:** stare rekordy nie mają wartości dla nowej kolumny Kod, a ograniczenie NOT NULL tego zabrania.\n'
        '**Rozwiązanie:** kolumna opcjonalna → wypełnienie danych UPDATE-em → AlterColumn na wymaganą (NOT NULL).',
        ('Błąd wynika z tego, że migracja nie została zastosowana na produkcji w tej samej wersji EF. Najlepiej ustawić '
         'Nullable = true na stałe — wartość domyślna nie pomoże, a istniejące wiersze nie mają z tym nic wspólnego.', 0),
        ('Istniejące wiersze dostają NULL i łamią NOT NULL. Rozwiązanie: ustaw Nullable = true, to wystarczy.', .5),
    ),
    'webforms-h-viewstate-wielokrotnosc': (
        'Przyczyną jest kolejność: przy postbacku najpierw odtwarzany jest stan (LoadViewState) i wartości z formularza '
        '(LoadPostData), a potem wykonuje się Page_Load, który bezwarunkowo nadpisuje wpis. Inicjalizuj w if (!IsPostBack).',
        '**Etap:** Page_Load — wykonuje się przy KAŻDYM żądaniu, także zwrotnym, już po załadowaniu danych z posta.\n'
        '**Naprawa:** sprawdzaj Page.IsPostBack.',
        ('Przyczyną jest etap Render: ViewState jest zapisywany po Page_Load i nadpisuje pole. Wyłącz ViewState, wtedy wartość '
         'zostanie.', 0),
        ('Etap Page_Load. Wartość wraca do starej z ViewState.', 0),
    ),
    'orm-podstawy': (
        'ORM (Object-Relational Mapping) odwzorowuje tabele bazy na klasy, a wiersze na obiekty, i sam buduje zapytania. Korzyści: '
        'mniej powtarzalnego kodu dostępu do danych oraz parametryzacja, która chroni przed SQL injection. Surowy SQL wolę przy '
        'raportach z agregacjami i funkcjami okna oraz przy masowych operacjach (np. aktualizacja miliona wierszy).',
        '**ORM:** warstwa, która mapuje encje na rekordy relacyjnej bazy.\n**Korzyści:** 1) typowane zapytania LINQ sprawdzane '
        'przez kompilator, 2) śledzenie zmian i migracje schematu.\n**Surowy SQL:** 1) krytyczne wydajnościowo zapytanie, gdzie ORM '
        'generuje zły plan, 2) import hurtowy (bulk insert).',
        ('ORM to system kontroli wersji bazy danych. Korzyści: szybszy SQL i mniej pamięci. Surowy SQL nigdy nie jest lepszy — ORM '
         'zawsze generuje optymalne zapytania.', 0),
        ('ORM mapuje tabele na obiekty. Korzyść: mniej kodu. Surowy SQL: raporty.', 2 / 3),
    ),
    'nh-pulapka-session-lifecycle': (
        'Kolekcja jest mapowana leniwie: NHibernate zwraca proxy, które pobiera dane dopiero przy pierwszym dostępie — przez sesję. '
        'Po zakończeniu jednostki pracy sesja jest zamknięta, więc proxy rzuca LazyInitializationException. Rozwiązania: (1) sesja '
        'na całe żądanie (session-per-request), a dostęp do kolekcji przed jej zamknięciem; (2) pobranie z wyprzedzeniem: '
        'query.Fetch(x => x.Pozycje) albo projekcja do DTO w zapytaniu.',
        '**Mechanizm:** leniwe ładowanie potrzebuje otwartej sesji; gdy ISession zostanie zamknięta (Dispose), dociągnięcie '
        'kolekcji się nie uda.\n**Zasięg sesji:** jedna sesja na żądanie HTTP, zamykana dopiero po wyrenderowaniu odpowiedzi.\n'
        '**Wcześniejsze pobranie:** eager fetch — JoinFetch w kryteriach lub NHibernateUtil.Initialize(encja.Kolekcja) przed '
        'zamknięciem sesji.',
        ('Wyjątek wynika z braku indeksu na tabeli kolekcji. Rozwiązania: trzymaj jedną statyczną sesję przez cały czas działania '
         'aplikacji i dodaj indeks.', 0),
        ('Kolekcja jest leniwa i po zamknięciu sesji nie da się jej dociągnąć. Rozwiązanie: Fetch w zapytaniu, zanim sesja się '
         'zamknie.', 2 / 3),
    ),
    'wcf-h-kontrakt-wiadomosci': (
        'Decyduje kontrakt danych i DataContractSerializer: do komunikatu trafiają tylko składowe oznaczone [DataMember] w klasie '
        'z [DataContract]. Prywatne pole bez [DataMember] nie jest serializowane, więc klient go nie dostaje.',
        '**Mechanizm:** serializacja WCF (DataContractSerializer). Gdy typ nie ma atrybutów, serializowane są tylko publiczne pola '
        'i właściwości — prywatne pole pomija się, mimo że ma wartość.',
        ('Decyduje binding: basicHttpBinding obcina prywatne pola w transporcie. Trzeba przejść na netTcpBinding.', 0),
        ('Prywatnych pól nie da się serializować w WCF nawet z [DataMember]; decyduje DataContractSerializer.', 0),
    ),
    'mvvm-h-komenda-a-stan': (
        'Brakuje CanExecute: komenda zawsze zwraca true, więc przycisk jest aktywny. CanExecute powinno sprawdzać właściwości '
        'modelu widoku (np. czy Nazwa nie jest pusta), a setter tych właściwości ma wywołać ZapiszCommand.RaiseCanExecuteChanged().',
        '**Czego brakuje:** warunku dostępności polecenia (metoda CanExecute w ICommand).\n**Powiązanie:** CanExecute czyta stan '
        'formularza; po każdej zmianie pola zgłaszam zdarzenie CanExecuteChanged (np. CommandManager.InvalidateRequerySuggested()).',
        ('Brakuje ustawienia IsEnabled=false w code-behind po kliknięciu. CanExecuteChanged odświeża się samo, nic nie trzeba '
         'wywoływać.', 0),
        ('Brakuje CanExecute opartego na stanie danych.', .5),
    ),
    'winforms-modalny': (
        'ShowDialog() otwiera okno modalnie: blokuje okno nadrzędne, a kod czeka do zamknięcia i dostaje DialogResult. Show() '
        'otwiera okno niemodalne — metoda wraca od razu i można dalej pracować w innych oknach.',
        '| Metoda | Zachowanie |\n|---|---|\n| `ShowDialog()` | wstrzymuje wykonanie kodu do zamknięcia okna, zwraca `DialogResult` |\n'
        '| `Show()` | wraca natychmiast, okna działają równolegle |',
        ('Show() otwiera modalnie. ShowDialog() jest niemodalny i nie blokuje.', 0),
        ('ShowDialog() jest modalny.', 0),
    ),
    'wpf-u-dostepnosc-i-ux': (
        'Klawiatura: ustaw logiczny TabIndex i KeyboardNavigation, widoczny fokus (FocusVisualStyle) i klawisze dostępu (_Zapisz) dla głównych akcji. Czytnik ekranu: każda kontrolka potrzebuje AutomationProperties.Name albo etykiety powiązanej przez Label.Target / AutomationProperties.LabeledBy; własne kontrolki muszą mieć AutomationPeer z właściwą rolą, inaczej czytnik widzi jeden przycisk. Proces: dostępność jako kryterium akceptacji, test z Narratorem i Accessibility Insights przed każdym wydaniem oraz punkt w checkliście przeglądu kodu.',
        '**Co poprawić:**\n- obsługa bez myszy — kolejność tabulacji, fokus, skróty klawiszowe;\n- nazwy i role dla UI Automation (AutomationProperties.Name, HelpText).\n**Proces:** wymaganie w definicji ukończenia, automatyczne testy dostępności w CI i ręczny test z czytnikiem NVDA.',
        ('WPF nie wspiera czytników ekranu, więc nic się nie da zrobić. Wystarczy dodać ToolTip do przycisków i zwiększyć kontrast.', 0),
        ('Trzeba dodać obsługę klawiatury (Tab, fokus) i nazwy AutomationProperties.Name dla czytnika.', 2 / 3),
    ),
    'ef-migracje': (
        'Tworzenie: dotnet ef migrations add DodajKlienta (w konsoli PMC: Add-Migration). Zastosowanie: dotnet ef database update (Update-Database). Zderzenie: obie gałęzie wygenerowały migracje od tego samego stanu i każda zmieniła plik ModelSnapshot — po scaleniu snapshot ma konflikt albo nie zawiera zmian drugiej gałęzi, a kolejność migracji wynika ze znaczników czasu. Zaradzenie: po scaleniu z main usuń swoją niezastosowaną migrację (dotnet ef migrations remove), przegeneruj ją na aktualnym snapshocie; scalaj często i trzymaj jedną migrację na PR.',
        '**Polecenia:** `Add-Migration Init` tworzy migrację, `Update-Database` ją stosuje.\n**Konflikt:** dwie gałęzie zmieniają ten sam snapshot modelu, więc przy merge powstaje konflikt.\n**Rada:** rozwiąż konflikt w snapshocie, a potem dodaj pustą migrację scalającą (dotnet ef migrations add Merge), która odtworzy spójny snapshot.',
        ('Migracje tworzy się poleceniem dotnet ef migrate, a stosuje dotnet ef apply. Konflikty biorą się z różnych wersji .NET; rozwiązanie: dodaj ModelSnapshot do .gitignore.', 0),
        ('dotnet ef migrations add X tworzy migrację, dotnet ef database update ją stosuje.', .5),
    ),
    'webforms-cykl-zycia': (
        'PreInit → Init → InitComplete → (LoadViewState, LoadPostData) → PreLoad → Load → zdarzenia kontrolek (Click) → LoadComplete → PreRender → SaveStateComplete → Render → Unload. Wartości z formularza są wczytywane w LoadPostData, czyli po Init, a przed Load — w Page_Load są już dostępne.',
        '1. PreInit\n2. Init\n3. Load\n4. obsługa zdarzeń postbacku\n5. PreRender\n6. Render\n7. Unload\n\nDane wysłane formularzem trafiają do kontrolek przed Load (ProcessPostData), więc w Load można je odczytać.',
        ('Init → Load → Render → PreRender → Unload. Wartości z formularza czytane są w PreInit.', 0),
        ('PreInit, Init, Load, PreRender, Render, Unload.', .5),
    ),
    'orm-u-warstwy-a-model': (
        'Rozdziel trzy modele: encje trwałości (mapowane przez ORM), model dziedzinowy z regułami biznesowymi i DTO / modele widoku dla interfejsu i testów kontraktowych. Między warstwami mapujesz. Interfejs i logika nie zależą wtedy od schematu bazy — zmiana kolumny dotyka tylko encji i mapowania, a model dziedziny nie zna ORM-a. Koszty: dodatkowy kod mapowania i duplikacja pól, więcej klas do utrzymania oraz ryzyko rozjechania się modeli.',
        '**Podział:** warstwa danych ma encje, warstwa aplikacji używa obiektów domenowych, a UI dostaje DTO; na granicach są mapery.\n**Efekt:** schemat jest odizolowany — UI i testy nie znają tabel.\n**Koszty:** narzut mapowania (AutoMapper albo ręczny), więcej typów, wolniejszy start projektu.',
        ('Najlepiej używać encji wszędzie — to najprostsze. Podział nie ma żadnych kosztów, a zmiany schematu i tak trzeba robić wszędzie.', 0),
        ('Encje zostają w warstwie danych, UI dostaje DTO. Dzięki temu zmiana schematu nie dotyka interfejsu. Kosztem jest kod mapowania.', 5 / 6),
    ),
    'mvvm-u-walidacja-async': (
        'Model widoku trzyma stan walidacji: NieSprawdzono / Sprawdzanie / Dostępna / Zajęta. CanExecute komendy Zapisz zwraca true tylko dla stanu Dostępna, więc w trakcie zapytania przycisk jest wyłączony. Po odpowiedzi ustawiasz stan i wywołujesz SaveCommand.RaiseCanExecuteChanged(). Przy każdej zmianie nazwy anulujesz poprzednie zapytanie (CancellationToken), żeby stara odpowiedź nie nadpisała nowej, a serwer przy zapisie i tak sprawdza unikalność.',
        '**Stan:** flaga IsValidating = true na czas await; Zapisz.CanExecute => !IsValidating && IsNameAvailable.\n**Odświeżenie:** po zakończeniu zapytania zgłoś CanExecuteChanged.\n**Wyścigi:** ignoruj odpowiedzi dla nieaktualnej wartości; ostateczna weryfikacja po stronie serwera przy zapisie.',
        ('Najprościej wywołać walidację synchronicznie przez .Result w setterze, wtedy przycisk zawsze ma aktualny stan. Walidacja na serwerze przy zapisie jest zbędna.', 0),
        ('Dodaj flagę IsChecking; dopóki trwa sprawdzanie, CanExecute zwraca false.', .5),
    ),
    'winforms-u-forma-blokuje': (
        'Przyczyna: długa operacja działa w wątku UI, więc pętla komunikatów stoi — okno nie przetwarza WM_PAINT ani ruchu myszy. Naprawy: (1) async/await z asynchronicznym I/O (await client.GetAsync(...)), (2) BackgroundWorker z ReportProgress, który aktualizuje pasek postępu w wątku interfejsu.',
        '**Przyczyna:** handler kliknięcia wykonuje całą pracę synchronicznie na głównym wątku, który powinien obsługiwać zdarzenia i odrysowanie.\n**Naprawa 1:** await Task.Run(() => Licz()); w handlerze async void.\n**Naprawa 2:** osobny wątek roboczy (Thread / ThreadPool) i Invoke do aktualizacji kontrolek.',
        ('Przyczyną jest za mało pamięci RAM. Naprawa: wywołuj Application.DoEvents() w pętli albo zwiększ priorytet procesu.', 0),
        ('Długa praca blokuje wątek interfejsu. Przenieś ją do BackgroundWorker.', .75),
    ),
    'wpf-h-tryb-wiazania': (
        'UpdateSourceTrigger steruje tylko tym, kiedy wartość z kontrolki trafia do źródła (kierunek kontrolka → właściwość). Odświeżenie widoku po zmianie z kodu to kierunek odwrotny i wymaga, by klasa źródła implementowała INotifyPropertyChanged i w setterze zgłaszała PropertyChanged.',
        '**Przyczyna:** brak powiadomienia o zmianie — właściwość nie podnosi zdarzenia PropertyChanged (albo wiązanie ma Mode=OneTime / OneWayToSource).\n**Dlaczego UpdateSourceTrigger nie pomógł:** dotyczy tylko przenoszenia wartości z kontrolki do źródła, nie ze źródła do widoku.',
        ('Przyczyną jest UpdateSourceTrigger=PropertyChanged — trzeba wrócić do LostFocus i ustawić Mode=OneWayToSource, wtedy widok się odświeży.', 0),
        ('Klasa nie implementuje INotifyPropertyChanged, więc widok nie wie o zmianie.', .5),
    ),
    'ef-v-executeupdate-i-tracker': (
        'ExecuteUpdate wysyła UPDATE prosto do bazy z pominięciem change trackera, więc encje już śledzone w kontekście mają stare wartości. Kolejne śledzące zapytanie wykonuje SQL, ale rozpoznanie tożsamości zwraca tę samą instancję i nie nadpisuje jej właściwości. Poprawki: odczyt przez AsNoTracking() albo w nowym kontekście; ewentualnie context.Entry(e).Reload() lub ChangeTracker.Clear() po ExecuteUpdate.',
        '**Co się dzieje:** operacja masowa nie aktualizuje obiektów w pamięci kontekstu — tracker nadal trzyma stare kopie i zapytanie zwraca te same obiekty.\n**Poprawka 1:** wykonać ExecuteUpdate przed wczytaniem encji do kontekstu.\n**Poprawka 2:** po aktualizacji wyczyścić tracker: context.ChangeTracker.Clear().',
        ('EF Core rzeczywiście gubi zmiany przy ExecuteUpdate — trzeba wywołać SaveChanges() po ExecuteUpdate, wtedy dane zostaną zatwierdzone. Albo wykonaj ExecuteUpdate w osobnym kontekście.', 0),
        ('ExecuteUpdate omija tracker, a śledzone encje mają stare wartości. Poprawka: AsNoTracking przy odczycie. Druga: wykonaj ExecuteUpdate w osobnym, krótko żyjącym kontekście.', .75),
    ),
    'webforms-u-sesja-a-postać': (
        'Zastosuj wzorzec Post/Redirect/Get: po udanym przetworzeniu POST zrób Response.Redirect na stronę wyniku, którą przeglądarka pobierze GET-em — wtedy wstecz i odświeżenie nie wysyłają formularza ponownie. Dodatkowo nadaj formularzowi jednorazowy token (np. w ukrytym polu i sesji) i odrzucaj ponowne przesłanie z tym samym tokenem, żeby operacja nie wykonała się dwa razy.',
        '**PRG:** POST → przekierowanie 303 → GET strony potwierdzenia.\n**Ochrona przed duplikatem:** serwer sprawdza, czy zamówienie o tym identyfikatorze już zostało przetworzone (klucz idempotencji), i nie wykonuje go drugi raz.',
        ('Wystarczy dodać w JavaScript history.forward(), żeby zablokować przycisk wstecz, albo użyć Server.Transfer zamiast przekierowania.', 0),
        ('Po przetworzeniu formularza przekieruj (Response.Redirect) na stronę wyniku — wzorzec PRG.', .5),
    ),
    'mvvm-v-komunikacja-okien': (
        'Model widoku tworzy okno, czyli zależy od typów warstwy widoku — wzorzec zakłada, że model widoku nie zna widoku, więc tego kodu nie przetestujesz bez ekranu. Rozwiązanie: interfejs IDialogService (lub INavigationService) wstrzykiwany do modelu widoku; implementacja w warstwie widoku otwiera okno. W teście podstawiasz atrapę usługi i sprawdzasz, czy model widoku poprosił o otwarcie okna.',
        '**Złamanie:** ViewModel odwołuje się do klasy Window, więc łączy logikę prezentacji z widokiem.\n**Komunikacja:** ViewModel wysyła komunikat przez messengera (np. WeakReferenceMessenger), a widok go subskrybuje i sam pokazuje okno.\n**Test:** sprawdzam, że komunikat został wysłany — bez uruchamiania okien.',
        ('To nie łamie wzorca — model widoku może tworzyć okna. Testy wystarczy uruchamiać z prawdziwym oknem w tle.', 0),
        ('Model widoku nie powinien znać okien. Użyj IDialogService wstrzykiwanego przez konstruktor.', 2 / 3),
    ),
    'winforms-u-doevents': (
        'Przetwarzanie komunikatów w pętli (Application.DoEvents) otwiera ponowne wejście: użytkownik może drugi raz kliknąć przycisk albo zamknąć formularz, a ich handlery wykonają się w środku trwającej operacji, na wpół zmienionym stanie. Praca nadal idzie w wątku UI. Właściwie: przenieś ją do Task.Run i czekaj przez await, postęp raportuj przez IProgress<T>, a na czas pracy wyłącz przycisk.',
        '**Dlaczego źle:** DoEvents pozwala na reentrancy — zagnieżdżone zdarzenia (kolejne kliknięcia, zamknięcie okna) uruchamiają się w trakcie długiej operacji i psują stan.\n**Właściwie:** BackgroundWorker z ReportProgress i obsługą CancelAsync.',
        ('DoEvents to dobre rozwiązanie — okno odświeża się i nie ma żadnych skutków ubocznych. Można też dodać Thread.Sleep(10) w pętli.', 0),
        ('DoEvents powoduje reentrancy: handlery kliknięć wykonują się w środku operacji.', .5),
    ),
    'wpf-binding': (
        'XAML: <TextBox Text="{Binding Nazwa, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}" />. ViewModel musi implementować INotifyPropertyChanged i w setterze Nazwa wywoływać PropertyChanged.',
        '```xml\n<TextBox Text="{Binding Path=Nazwa, Mode=TwoWay}"/>\n```\nViewModel implementuje `INotifyPropertyChanged` (zdarzenie PropertyChanged po zmianie Nazwa).',
        ('<TextBox Text="{Binding Nazwa, Mode=OneWay}" /> ViewModel dziedziczy po DependencyObject, INotifyPropertyChanged nie jest potrzebny.', 0),
        ('<TextBox Text="{Binding Nazwa, Mode=TwoWay}" />', .5),
    ),
    'ef-podstawy': (
        'DbContext to sesja / jednostka pracy: zapytania, śledzenie zmian encji przez ChangeTracker i zapis przez SaveChanges. Domyślnie wyniki zapytań są śledzone — kontekst trzyma dla każdej encji wpis i migawkę wartości, żeby wykryć zmiany. AsNoTracking() wyłącza śledzenie dla zapytania. Warto przy raporcie tylko do odczytu z tysiącami wierszy: bez wpisów w trackerze zużycie pamięci jest dużo mniejsze.',
        '**Sesja:** obiekt kontekstu łączy się z bazą, mapuje encje i zapisuje zmiany (SaveChanges).\n**Domyślnie:** tracking — każda encja ma wpis w change trackerze.\n**Wyłączenie:** `.AsNoTracking()`.\n**Kiedy:** lista do wyświetlenia (read-only), bo nie trzymamy kopii stanu każdej encji w pamięci.',
        ('DbContext to połączenie z bazą. Domyślnie zapytania nie są śledzone; AsTracking() włącza śledzenie, które oszczędza pamięć przy dużych raportach.', .25),
        ('DbContext to jednostka pracy z DbSetami. Domyślnie zapytania są śledzone przez change tracker, co kosztuje pamięć. Dla odczytu tylko do odczytu można wyłączyć śledzenie — wtedy jest szybciej i bez zapisu.', .5),
    ),
    'webforms-u-wydajnosc-strony': (
        'Najpierw pomiar: włącz trace strony (Trace="true") i profiler SQL, policz zapytania na jedno żądanie i sprawdź czas każdego oraz plany wykonania. Zwykle wychodzi N+1 i pobieranie całej tabeli do GridView. Porządkowanie: stronicowanie po stronie bazy (OFFSET/FETCH) zamiast w pamięci, jedno zapytanie z JOIN zamiast pętli, indeksy pod kolumny filtrów, cache słowników i ładowanie danych tylko gdy !IsPostBack lub zmieniły się filtry.',
        '**Diagnoza:** MiniProfiler / Application Insights pokażą czasy i liczbę zapytań na żądanie.\n**Porządkowanie:** projekcja tylko potrzebnych kolumn, paginacja w SQL, buforowanie danych rzadko zmienianych.',
        ('Dodaj więcej RAM serwerowi i włącz ViewState dla wszystkich kontrolek, żeby nie trzeba było ładować danych.', 0),
        ('Zmierz czasy profilerem SQL i policz zapytania na żądanie.', .5),
    ),
    'mvvm-u-dwukierunkowe-wiazanie': (
        'Wiązanie TwoWay przenosi wartość do źródła w momencie wyznaczonym przez UpdateSourceTrigger; dla TextBox.Text domyślnie jest to LostFocus, więc gdy ekran zamknie się bez utraty fokusu (np. skrótem klawiszowym albo przyciskiem, który nie przejmuje fokusu), wpis przepada. Kontrola: ustaw UpdateSourceTrigger=PropertyChanged, żeby każda zmiana trafiała od razu, albo Explicit i wywołuj BindingExpression.UpdateSource() przy zapisie. Pamiętaj, że przy PropertyChanged walidacja odpala się przy każdym znaku.',
        '**Kiedy:** dwukierunkowe wiązanie aktualizuje model dopiero po utracie fokusu (domyślny trigger LostFocus pola tekstowego).\n**Problem:** zamknięcie okna klawiszem Esc nie odbiera fokusu, więc wartość nie zostaje zatwierdzona.\n**Kontrola:** UpdateSourceTrigger=PropertyChanged albo przed zapisem wymuś aktualizację: GetBindingExpression(TextBox.TextProperty).UpdateSource().',
        ('Wiązanie dwukierunkowe zawsze przenosi wartość natychmiast po każdym znaku, więc problem to błąd w modelu. Ustaw Mode=OneWay, wtedy wartość nie przepadnie.', 0),
        ('Domyślnie TextBox aktualizuje źródło przy LostFocus (UpdateSourceTrigger), więc zamknięcie bez utraty fokusu gubi wpis.', .5),
    ),
    'winforms-u-layout-dpi': (
        'Przy wyłączonym AutoScaleMode (None) i stałych Location/Size nic się nie przeskaluje: na monitorze 150% tekst w większej czcionce systemowej zostanie przycięty, kontrolki będą na siebie nachodzić, a po zmianie rozmiaru okna puste miejsca zostaną po prawej. Projekt: AutoScaleMode = Dpi (lub Font), układ z Anchor/Dock i kontenerami TableLayoutPanel/FlowLayoutPanel zamiast współrzędnych, w manifeście / app.config PerMonitorV2 DPI awareness, żeby okno przeskalowało się przy przeniesieniu na inny monitor bez rozmycia.',
        '**Co pęknie:** napisy przycinane, przyciski nachodzące na siebie, rozmyte okno skalowane bitmapowo przez system.\n**Układ:** kontenery TableLayoutPanel i Dock zamiast pikseli, AutoScaleMode.Dpi, a w app.manifest deklaracja świadomości DPI per monitor (PerMonitorV2).',
        ('Nic nie pęknie — Windows sam przeskaluje każdą aplikację idealnie. Wystarczy ustawić większą czcionkę.', 0),
        ('Tekst się przytnie, a kontrolki będą nachodzić na siebie.', .5),
    ),
    'winforms-h-errorprovider': (
        'Do tego służy komponent ErrorProvider. W zdarzeniu Validating wywołujesz errorProvider1.SetError(txtEmail, "Niepoprawny adres"); obok pola pojawia się migająca ikona z wykrzyknikiem, a komunikat widać w podpowiedzi po najechaniu myszą. Usunięcie: errorProvider1.SetError(txtEmail, string.Empty) albo errorProvider1.Clear() dla wszystkich pól.',
        '**Komponent:** `ErrorProvider`.\n**Przypisanie:** `ep.SetError(poleNazwa, "Pole wymagane")`.\n**Widok:** czerwona ikona przy kontrolce, tekst w tooltipie.\n**Usunięcie:** `ep.SetError(poleNazwa, "")`.',
        ('Użyj MessageBox.Show przy każdym błędzie — WinForms nie ma komponentu do błędów przy polach.', 0),
        ('ErrorProvider.SetError(txt, "Błąd") pokazuje ikonę przy polu.', .75),
    ),
}

EXTRA = (
    ('mvvm-pulapka-logika-w-codebehind', 'code-behind command test viewmodel', 0),
    ('mvvm-pulapka-logika-w-codebehind', 'Problemem jest code-behind. Przenieś to do ViewModelu. Testy jednostkowe będą prostsze.', 0),
    ('mvvm-pulapka-logika-w-codebehind', 'Logika w widoku łamie MVVM. Przenieś ją do ViewModelu i podepnij przez ICommand. Zyskujesz '
     'testowalność bez UI. Ale tak naprawdę to nieprawda — zostaw Click w code-behind, MVVM tego nie zabrania.', 0),
    ('mvvm-pulapka-logika-w-codebehind', 'MVVM wymaga, by widok nie zawierał logiki — zapis do bazy w code-behind sprzęga widok z '
     'dostępem do danych. Zamiast obsługi Click użyj Command w ViewModelu (RelayCommand). Testy: ViewModel testujesz w izolacji, '
     'z atrapą repozytorium.', 1),
    ('winforms-watki-ui', 'invoke thread cross-thread', 0),
    ('winforms-watki-ui', 'Można bezpośrednio modyfikować kontrolki z dowolnego wątku roboczego, jeśli użyjesz lock. Invoke( ) '
     'służy tylko do zdarzeń.', 0),
    ('winforms-watki-ui', 'Kontrolki może modyfikować tylko wątek, który je utworzył (wątek UI). Rozwiązanie: '
     'label1.BeginInvoke(() => label1.Text = x); Można też ustawić CheckForIllegalCrossThreadCalls = false, ale to zły pomysł — '
     'ukrywa wyścig.', 1),
    ('wpf-datacontext', 'datacontext dziedziczy drzewo this window', 0),
    ('wpf-datacontext', 'DataContext to kolor tła. Dziedziczy się w drzewie od rodzica do dzieci. this.DataContext = vm;', 2 / 3),
    ('wpf-datacontext', 'DataContext to styl okna. Nie jest dziedziczony — każda kontrolka musi mieć własny. Ustawiasz go: '
     'this.DataContext = new MainViewModel();', 1 / 3),
    ('ef-h-kolumna-not-null-w-migracji', 'istniejące wiersze default trzy etapy backfill nullable', 0),
    ('ef-h-kolumna-not-null-w-migracji', 'Przyczyną jest brak indeksu na kolumnie Kod. Dodaj indeks i użyj wartości domyślnej.', .5),
    ('ef-h-kolumna-not-null-w-migracji', 'Tabela produkcyjna ma już dane, a nowa kolumna nie ma dla nich wartości — NULL łamie NOT '
     'NULL. Nullable = true tymczasowo jest OK jako pierwszy krok: dodaj kolumnę jako nullable, uzupełnij UPDATE-em, potem '
     'zmień ją na NOT NULL.', 1),
    ('webforms-h-viewstate-wielokrotnosc', 'viewstate postback w page_load ispostback', 0),
    ('webforms-h-viewstate-wielokrotnosc', 'Winny jest etap PreRender, który resetuje kontrolki. Ustaw wartość w Page_Init '
     'zamiast Page_Load.', 0),
    ('webforms-h-viewstate-wielokrotnosc', 'Page_Load wykonuje się przy każdym postbacku, więc kod przypisujący wartość działa '
     'ponownie i nadpisuje wpis. Owiń go w if (!IsPostBack).', 1),
    ('orm-podstawy', 'mapowanie obiekt tabela sql wydajność raport bulk', 0),
    ('orm-podstawy', 'ORM mapuje obiekty na tabele i generuje SQL. Korzyści: mniej kodu i ochrona przed SQL injection.', 2 / 3),
    ('nh-pulapka-session-lifecycle', 'leniwe zamknięta dto fetch request scope', 0),
    ('nh-pulapka-session-lifecycle', 'Leniwe ładowanie wymaga otwartej sesji, a ta jest już zamknięta, stąd wyjątek.', 1 / 3),
    ('nh-pulapka-session-lifecycle', 'Proxy kolekcji potrzebuje otwartej sesji, a ta jest już zamknięta. Rozwiązania: jedna '
     'statyczna sesja przez cały czas działania aplikacji; albo JoinFetch w zapytaniu przed zamknięciem sesji.', 2 / 3),
    ('wcf-h-kontrakt-wiadomosci', 'datacontract publiczne serializacja atrybut', 0),
    ('wcf-h-kontrakt-wiadomosci', 'To kwestia serializacji.', 0),
    ('mvvm-h-komenda-a-stan', 'canexecute raisecanexecutechanged właściwości viewmodel', 0),
    ('mvvm-h-komenda-a-stan', 'Trzeba po zmianie danych wywołać RaiseCanExecuteChanged.', .5),
    ('mvvm-h-komenda-a-stan', 'Warunek w poleceniu:\n```csharp\nnew RelayCommand(Zapisz, canExecute: () =>\n    '
     '!string.IsNullOrWhiteSpace(Nazwa));\n```\nPo zmianie Nazwa wywołaj ZapiszCommand.RaiseCanExecuteChanged().', 1),
    ('winforms-modalny', 'showdialog modal show niemodal', 0),
    ('winforms-modalny', 'ShowDialog() blokuje okno nadrzędne do zamknięcia. Show() też blokuje.', 0),
    ('winforms-modalny', 'ShowDialog(), w przeciwieństwie do Show(), blokuje okno nadrzędne do zamknięcia. Show() nie blokuje — kod '
     'wykonuje się dalej.', 1),
    ('wpf-u-dostepnosc-i-ux', 'klawiatura czytnik kontrast test wymaganie', 0),
    ('wpf-u-dostepnosc-i-ux', 'Dodaj AutomationProperties.Name każdej kontrolce. W procesie: testy z Narratorem przy każdym wydaniu.', .5),
    ('ef-migracje', 'add-migration database update snapshot konflikt gałęzi', .5),
    ('ef-migracje', 'Konflikt powstaje, bo obie gałęzie modyfikują ModelSnapshot. Trzeba po scaleniu usunąć swoją migrację i wygenerować ją ponownie.', .5),
    ('ef-migracje', 'Polecenia: dotnet ef migrations add X i dotnet ef database update. Konflikt: obie gałęzie zmieniają ModelSnapshot. Rozwiązanie: dodaj snapshot do .gitignore.', .75),
    ('webforms-cykl-zycia', 'preinit init load postback prerender event', 0),
    ('webforms-cykl-zycia', 'Kolejność: Load, Init, PreRender, Render, Unload. Wartości z formularza są dostępne w Load.', .5),
    ('webforms-cykl-zycia', 'PreInit → Init → Load → PreRender → Render → Unload. Wartości z formularza są odczytywane w Init.', .5),
    ('orm-u-warstwy-a-model', 'oddziel model dziedzinowy dto koszt zależność', 0),
    ('orm-u-warstwy-a-model', 'Rozdziel encje bazy od DTO dla UI i od modelu dziedziny, mapując na granicach.', 1 / 3),
    ('mvvm-u-walidacja-async', 'walidacja async canexecute oczekiwanie flaga', 0),
    ('mvvm-u-walidacja-async', 'Po odpowiedzi serwera wywołaj RaiseCanExecuteChanged. Serwer musi i tak sprawdzić nazwę przy zapisie.', .25),
    ('mvvm-u-walidacja-async', 'Nie pozwalaj zapisać, dopóki sprawdzanie nazwy nie zakończy się wynikiem „dostępna”; przy zmianie nazwy anuluj poprzednie zapytanie (AbortController).', .75),
    ('winforms-u-forma-blokuje', 'wątek interfejsu blokuje backgroundworker task async postęp', 0),
    ('winforms-u-forma-blokuje', 'Operacja blokuje wątek UI i pętlę komunikatów.', .5),
    ('wpf-h-tryb-wiazania', 'inotifypropertychanged tryb kierunku kontrolka datacontext', 0),
    ('wpf-h-tryb-wiazania', 'UpdateSourceTrigger dotyczy tylko kierunku od kontrolki do źródła.', .5),
    ('ef-v-executeupdate-i-tracker', 'śledzone executeupdate odśwież asnotracking kontekst nie wystarcza', .25),
    ('ef-v-executeupdate-i-tracker', 'ExecuteUpdate omija change tracker, więc śledzone encje w kontekście zachowują stare wartości.', .5),
    ('ef-v-executeupdate-i-tracker', 'ExecuteUpdate omija change tracker, więc śledzone encje mają stare wartości. Poprawki: AsNoTracking przy odczycie i Reload encji. Można też wykonać ExecuteUpdate w osobnym kontekście.', .75),
    ('ef-v-executeupdate-i-tracker', 'ExecuteUpdate omija change tracker, więc śledzone encje mają stare wartości. Sam osobny kontekst dla ExecuteUpdate nie wystarczy — poprawki to AsNoTracking przy odczycie i Reload encji.', 1),
    ('webforms-u-sesja-a-postać', 'postback prg przycisk wstecz znacznik przetworzenia', 0),
    ('webforms-u-sesja-a-postać', 'Każdy formularz dostaje jednorazowy token; serwer odrzuca drugie przesłanie z tym samym tokenem.', .5),
    ('webforms-u-sesja-a-postać', 'Zamiast przekierowania użyj Server.Transfer na stronę wyniku, a serwer niech sprawdza jednorazowy token.', .5),
    ('mvvm-v-komunikacja-okien', 'klasa widoku jednostkowe usługa zdarzenie', 0),
    ('mvvm-v-komunikacja-okien', 'Model widoku tworzy okno, więc zależy od widoku i wymaga ekranu w testach.', 1 / 3),
    ('winforms-u-doevents', 'doevents reentrancy async progress cancel zawieszenie', 0),
    ('winforms-u-doevents', 'Użyj async/await z Task.Run i raportuj postęp przez IProgress.', .5),
    ('wpf-binding', 'inotifypropertychanged binding twoway mode', 0),
    ('wpf-binding', 'ViewModel musi implementować INotifyPropertyChanged.', .5),
    ('wpf-binding', '<TextBox Text="{Binding Nazwa}" /> — dla TextBox.Text tryb domyślnie jest TwoWay. ViewModel implementuje INotifyPropertyChanged.', 1),
    ('wpf-binding', '<TextBox Text="{Binding Nazwa}" />. ViewModel implementuje INotifyPropertyChanged.', .5),
    ('ef-podstawy', 'dbcontext dbset tracking odczyt pamięć AsNoTracking', .25),
    ('ef-podstawy', 'AsNoTracking() wyłącza śledzenie.', .25),
    ('ef-podstawy', 'DbContext to jednostka pracy, która śledzi zmiany encji i zapisuje je przez SaveChanges. Domyślnie zapytania są śledzone przez change tracker; wyłączenie śledzenia sprawia, że zmian nie da się zapisać. Metoda: UseQueryTrackingBehavior(QueryTrackingBehavior.TrackAll). Przy raporcie tylko do odczytu oszczędza to pamięć, bo nie ma wpisów w trackerze.', .5),
    ('webforms-u-wydajnosc-strony', 'pomiar zapytań stronicowanie cache postback', 0),
    ('webforms-u-wydajnosc-strony', 'Monitoruj query logs i analizuj powolne zapytania SQL. Dodaj indeksy na kolumnach filtrowanych, stronicuj wyniki i buforuj powtórzenia.', .5),
    ('mvvm-u-dwukierunkowe-wiazanie', 'tryb wiązania fokus utrata zatwierdź walidacja', 0),
    ('mvvm-u-dwukierunkowe-wiazanie', 'Ustaw UpdateSourceTrigger=PropertyChanged.', .5),
    ('mvvm-u-dwukierunkowe-wiazanie', 'Domyślnie wartość trafia do modelu przy LostFocus. Żeby nie przepadała, ustaw Mode=OneWay.', .5),
    ('winforms-u-layout-dpi', 'autoscalemode anchor location permonitor skalowanie przycinanie', 0),
    ('winforms-u-layout-dpi', 'Użyj TableLayoutPanel i Anchor zamiast współrzędnych oraz AutoScaleMode = Dpi.', .5),
    ('winforms-h-errorprovider', 'errorprovider seterror ikona tooltip pusty napis', .25),
    ('winforms-h-errorprovider', 'Użyj ErrorProvider; błąd usuwasz przez SetError(txt, "").', .75),
)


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


@pytest.mark.parametrize(('key', 'answer', 'expected'), EXTRA)
def test_keyword_lists_and_contradictions(key, answer, expected):
    if key in EXECUTED:
        require_host_isolation()
    score, details = evaluate_response_b(get_task(key), answer)
    assert score == pytest.approx(expected), details
