"""Karty 688–737: próby na publicznej ścieżce oceny kanału B."""

import pytest

from localbench.sandbox import require_host_isolation
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


EXECUTED = set()

MSBUILD_TARGET = ('```xml\n<Project>\n  <Target Name="WypiszInfo" AfterTargets="Build">\n'
                  '    <Message Text="Konfiguracja: $(Configuration)" Importance="high" />\n  </Target>\n</Project>\n```')

# Warianty poprawne, odpowiedź błędna i przypadek częściowy.
CASES = {
    'tool-v-kompozycja-uslug': (
        'Nazwę usługi rozwiązuje wbudowany DNS Dockera tylko wtedy, gdy klient i usługa są podłączone do tej samej sieci; w drugiej '
        'konfiguracji usługi trafiły do oddzielnych sieci. Z kontenera klienta: `docker compose exec client nslookup api`, a potem '
        '`docker compose exec client nc -zv api 5432`.',
        '**Od czego zależy:** od wspólnej sieci Compose — DNS sieci zna nazwy usług tylko dla podłączonych kontenerów.\n'
        '**Nazwa:** `getent hosts db` w kontenerze klienta.\n**Port:** `curl -v http://db:8080/health` z tego samego kontenera.',
        ('O dostępności decyduje kolejność startu (depends_on): nazwa pojawia się w DNS dopiero, gdy usługa wstanie. Sprawdź na hoście '
         '`ping api` i `curl localhost:8080`.', 0),
        ('Usługi muszą być w tej samej sieci, bo tylko tam DNS rejestruje nazwy.', .5),
    ),
    'android-u-obrot-a-stan': (
        'Obrót to zmiana konfiguracji: Activity jest niszczona i tworzona od nowa. Stan formularza trzymaj w ViewModelu (przetrwa obrót), '
        'a drobne wartości zapisz w onSaveInstanceState / SavedStateHandle, które przetrwają też zabicie procesu przez system. Zapis '
        'trwały (Room, DataStore, plik) zostaje po zamknięciu aplikacji i restarcie telefonu — stan instancji służy tylko do odtworzenia '
        'ekranu.',
        '**Zachowanie stanu:** `rememberSaveable` w Compose albo `ViewModel` + `SavedStateHandle`.\n'
        '**Różnica:** to stan tymczasowy ekranu (pamięć, Bundle); zapis trwały — baza danych lub SharedPreferences — przeżywa wyjście '
        'z aplikacji.',
        ('Wystarczy dodać `android:configChanges="orientation|screenSize"` w manifeście; zapis trwały to to samo, tylko szybszy.', 0),
        ('Użyj ViewModelu albo onSaveInstanceState.', .5),
    ),
    'bash-u-rownoleglosc-bezpieczna': (
        'Pula z limitem: `printf "%s\\0" "${items[@]}" | xargs -0 -n1 -P "$(nproc)" ./przetworz.sh`. Każde zadanie pisze do własnego '
        'pliku logu, a kody wyjścia zbieram (xargs zwraca 123, gdy coś padło). Ryzyka: przeciążenie pamięci i dysku przy zbyt dużym -P, '
        'przeplatanie wyjścia na terminalu, częściowe niepowodzenia wymagające ponowienia.',
        'Pula workerów w Pythonie: `ProcessPoolExecutor(max_workers=os.cpu_count())`, zadania dostarczane z ograniczonej kolejki. '
        'Ryzyka: brak pamięci przy zbyt wielu procesach, częściowe błędy (część zadań padnie) i konieczność ponowień, przeplatanie logów.',
        ('Uruchom wszystkie 500 zadań naraz w tle (`for i in ...; do ./job $i & done; wait`) — system sam rozdzieli je na rdzenie, '
         'więc nie ma ryzyka.', 0),
        ('**Rozwiązanie:** GNU parallel `parallel -j 8 ./job {} ::: $(cat lista)` — najwyżej 8 zadań naraz (tyle, ile rdzeni).', .5),
    ),
    'mvvm-u-stan-wielu-ekranow': (
        'Jedno źródło prawdy: wspólny serwis/store ze stanem, który ekrany obserwują (INotifyPropertyChanged, zdarzenia, strumień). '
        'Edycja trafia do store, a ten powiadamia wszystkich subskrybentów — żadnych kopii w ekranach. Trudne: czas życia store i '
        'odpinanie subskrypcji (inaczej wycieki), równoczesne edycje tego samego pola i reguła konfliktu, wątki — powiadomienia muszą '
        'trafić na wątek UI.',
        '**Model:** współdzielony obiekt stanu (singleton w DI) + obserwatorzy w każdym ViewModelu.\n'
        '**Trudności:** wycieki pamięci przez nieodpięte zdarzenia; spójność przy częściowej walidacji; kolejność aktualizacji.',
        ('Każdy ekran trzyma własną kopię danych i co 5 sekund odświeża ją z bazy — to najprostsze i nie ma trudności.', 0),
        ('Wspólny store obserwowany przez ekrany, powiadamiający o zmianie.', .5),
    ),
    'msbuild-target': (
        MSBUILD_TARGET,
        '```xml\n<Target Name="WypiszInfo" AfterTargets="Build">\n  <Message Importance="High" Text="Budowanie w konfiguracji '
        '$(Configuration)" />\n</Target>\n```',
        ('```xml\n<Project>\n  <Target Name="WypiszInfo" AfterTargets="Build">\n    <Message Text="Konfiguracja: Release" '
         'Importance="Normal" />\n  </Target>\n</Project>\n```', .5),
        ('```xml\n<Project>\n  <Target Name="WypiszInfo" BeforeTargets="Build">\n    <Message Text="$(Configuration)" '
         'Importance="High" />\n  </Target>\n</Project>\n```', .5),
    ),
    'androidsdk-u-cicd-podpis': (
        'Keystore i hasła trzymaj w sekretach CI (np. GitHub Actions secrets jako base64), w trakcie budowania zapisz plik tymczasowo '
        'i podaj go przez signingConfig ze zmiennych środowiskowych; nie loguj go i usuń po kroku. Konsekwencja: podpisanego APK nie '
        'odtworzy nikt bez klucza — odtwarzalny jest tylko artefakt niepodpisany, więc porównuje się go przed podpisaniem.',
        '**Sposób:** klucz w KMS/HSM albo usłudze podpisywania; potok dostaje krótkotrwały dostęp przez OIDC i podpisuje w osobnym '
        'kroku.\n**Odtwarzalność:** budowanie bez sekretu (fork, lokalnie) daje artefakt niepodpisany albo podpisany kluczem debug, a '
        'utrata klucza oznacza inny podpis i brak aktualizacji.',
        ('Najprościej zakoduj keystore w base64 i dodaj do repozytorium razem z hasłem w gradle.properties — wtedy każdy build jest '
         'odtwarzalny.', 0),
        ('Klucz trzymaj w sekretach potoku i wstrzykuj do builda przez zmienne środowiskowe.', .5),
    ),
    'ps-pulapka-pojedyncze-cudzyslowy': (
        '`"$env:PATH"` rozwinie zmienną: podwójne cudzysłowy to expandable string, więc PowerShell podstawia wartość. `\'$env:PATH\'` '
        'to verbatim string — wypisze dosłownie tekst $env:PATH.',
        '**Pojedyncze cudzysłowy:** literał, bez interpolacji — wynik to `$env:PATH`.\n**Podwójne:** interpolacja zmiennych — wynik '
        'to zawartość PATH.',
        ('`\'$env:PATH\'` rozwinie zmienną, bo pojedyncze cudzysłowy w PowerShell interpolują zmienne, a `"$env:PATH"` jest '
         'literałem.', 0),
        ('`"$env:PATH"` rozwinie zmienną.', .5),
    ),
    'winforms-zdarzenie-click': (
        '```csharp\nvar btn = new Button { Text = "OK" };\nbtn.Click += Btn_Click;\nControls.Add(btn);\n\n'
        'private void Btn_Click(object sender, EventArgs e)\n{\n    MessageBox.Show("Klik");\n}\n```',
        '```csharp\nprzycisk.Click += (sender, e) => MessageBox.Show("Klik");\n```',
        ('```csharp\nbutton1.Click += Button1_Click();\nvoid Button1_Click(object sender, EventArgs e) { }\n```', 0),
        ('```csharp\nbutton1.Click += Button1_Click;\nvoid Button1_Click() { MessageBox.Show("x"); }\n```', .5),
    ),
    'nuget-u-lock-file': (
        'Zależności są podane zakresem albo wersją pływającą (`1.*`), więc restore wybiera to, co akurat jest w feedzie — także dla '
        'zależności tranzytywnych. Bez pliku blokady `packages.lock.json` nic nie zapisuje rozwiązanych wersji, a serwer może mieć '
        'inne źródła NuGet.',
        '**Przyczyna:** wersje nie są przypięte (gwiazdki, zakresy), a graf zależności pośrednich rozwiązywany jest przy każdym '
        'restore od nowa.\n**Brak blokady:** repozytorium nie zawiera lock file, więc lokalny cache i serwer mogą dać różny wynik.',
        ('Przyczyną jest inna wersja kompilatora C#. Restore NuGet jest zawsze deterministyczny, więc pakiety nie mają tu '
         'znaczenia.', 0),
        ('Zależności mają zakresy wersji, więc restore bierze to, co dostępne.', .5),
    ),
    'vb-h-tablica-dynamiczna': (
        'Nie da się powiększyć tablicy w miejscu: trzeba utworzyć nową, większą i skopiować elementy — w VB robi to `ReDim Preserve '
        'arr(arr.Length)`, w .NET `Array.Resize`. Kolekcja dynamiczna (`List(Of T)`) sama powiększa wewnętrzną tablicę, zwykle '
        'podwajając pojemność, więc `Add` ma koszt amortyzowany O(1).',
        '**Tablica:** stały rozmiar — dodanie = nowa tablica n+1 i kopiowanie wszystkich elementów (O(n)).\n'
        '**Kolekcja dynamiczna (np. ArrayList):** zarządza pojemnością sama; dodawanie jest proste i zwykle tanie.',
        ('Wystarczy przypisać element pod indeks równy długości tablicy — tablica sama się powiększy, tak samo jak List.', 0),
        ('Trzeba utworzyć nową, większą tablicę i skopiować elementy.', .5),
    ),
    'bash-v-pulapka-trap': (
        '```bash\ntmp=$(mktemp -d)\ncleanup() { rm -rf -- "$tmp"; }\ntrap cleanup EXIT\ntrap \'exit 130\' INT TERM HUP\n```\nEXIT uruchamia sprzątanie przy zwykłym końcu, błędzie i po Ctrl+C (INT zamieniamy na exit). Nie obsłużysz SIGKILL (kill -9) ani utraty zasilania — wtedy katalog zostanie.',
        '**Rozwiązanie:** funkcja `sprzataj` z `rm -rf "$KATALOG"` i `trap sprzataj EXIT INT TERM`.\n**Ograniczenie:** `kill -9` nie da się przechwycić, więc przy nim śmieci zostaną; warto sprzątać stare katalogi przy starcie.',
        ('Dodaj `trap "rm -rf $tmp" KILL` — SIGKILL można przechwycić przez trap, więc sprzątanie zadziała zawsze.', 0),
        ('```bash\ntmp=$(mktemp -d)\ntrap \'rm -rf "$tmp"\' EXIT\n```', 1 / 3),
    ),
    'wpf-pulapka-mvvm-brak-powiadomien': (
        'Najczęściej ViewModel nie implementuje INotifyPropertyChanged albo setter nie podnosi zdarzenia PropertyChanged, więc binding nie wie o zmianie. Naprawa: zaimplementuj interfejs i w setterze wołaj `OnPropertyChanged(nameof(Imie))`.',
        '**Przyczyna:** brak powiadomienia o zmianie (PropertyChanged).\n**Naprawa:** `ObservableObject` z CommunityToolkit.Mvvm i `[ObservableProperty]` albo `SetProperty(ref _imie, value)`.',
        ('Najczęstszą przyczyną jest brak `UpdateSourceTrigger=PropertyChanged` w bindingu — dodaj go, a widok się odświeży.', 0),
        ('Przyczyną jest to, że ViewModel nie implementuje INotifyPropertyChanged.', .5),
    ),
    'tool-u-pipefail-kod-wyjscia': (
        'Bez dodatkowych opcji status potoku to status ostatniego polecenia, więc `false | true` zwraca 0. Naprawa: `set -o pipefail` — wtedy potok zwraca status ostatniego (najbardziej z prawej) polecenia zakończonego błędem; alternatywnie sprawdź `${PIPESTATUS[@]}`.',
        '**Co decyduje:** ostatni etap potoku.\n**Naprawa:** sprawdzić tablicę PIPESTATUS po potoku albo włączyć pipefail.',
        ('O kodzie potoku decyduje pierwsze polecenie. Napraw to, dodając `set -e` — wtedy błąd pośredniego etapu przerwie skrypt.', 0),
        ('Kod potoku pochodzi z ostatniego etapu, więc błąd pośredniego ginie.', .5),
    ),
    'cpp-u-move-i-kolejnosc-oceny': (
        '`std::move` niczego nie przenosi — to tylko rzutowanie na rvalue; przeniesienie robi konstruktor przenoszący przy inicjalizacji parametru `f`. Kolejność obliczania argumentów funkcji jest nieokreślona (unspecified), więc `g(a)` może dostać już opróżnione `a`. Poprawka: `auto x = g(a); auto r = f(std::move(a), x);`.',
        '**move:** static_cast<T&&> — samo nic nie robi.\n**Przyczyna:** argumenty nie są sekwencjonowane względem siebie — kompilator wybiera kolejność.\n**Poprawka:** wywołaj g(a) wcześniej w osobnej instrukcji.',
        ('std::move natychmiast przenosi zawartość a. Argumenty są zawsze obliczane od lewej do prawej, więc g(a) dostaje pusty obiekt; to niezdefiniowane zachowanie. Popraw, zamieniając kolejność argumentów: f(g(a), std::move(a)).', 0),
        ('Kolejność obliczania argumentów jest nieokreślona, więc g(a) może zobaczyć przeniesione a.', 1 / 3),
    ),
    'ps-podstawy': (
        'Cmdlet to lekkie polecenie PowerShell (klasa .NET) o nazwie Czasownik-Rzeczownik, np. Get-Process. Potok `|` przekazuje obiekty .NET (nie tekst) z wyjścia jednego polecenia na wejście następnego.\n```powershell\nGet-ChildItem -File | Sort-Object Length -Descending | Select-Object -First 5\n```',
        '**Cmdlet:** wbudowana komenda typu Verb-Noun.\n**Potok:** przesyła obiekty do kolejnego cmdletu.\n```powershell\nGet-ChildItem -File | Sort-Object -Property Length | Select-Object -Last 5\n```',
        ('Cmdlet to plik wykonywalny .exe, a potok przekazuje tekst jak w bashu. Przykład: `ls -S | head -5`.', 0),
        ('Cmdlet to polecenie PowerShell, a potok przekazuje obiekty dalej.', .5),
    ),
    'ef-pulapka-lazy-loading': (
        'To cykliczne referencje: Zamowienie ma nawigację do Klienta, a Klient kolekcję Zamowienia, więc serializator chodzi po grafie w kółko (a przy lazy loading dociąga kolejne encje). Po stronie zapytania: projekcja `Select(z => new ZamowienieDto { ... })`. Po stronie modelu odpowiedzi: DTO bez nawigacji zwrotnej albo `ReferenceHandler.IgnoreCycles` / `[JsonIgnore]`.',
        '**Mechanizm:** object cycle — dwukierunkowe właściwości nawigacyjne tworzą pętlę.\n**Zapytanie:** wyłącz lazy loading i zwracaj tylko potrzebne pola przez Select.\n**Model odpowiedzi:** `[JsonIgnore]` na `Klient.Zamowienia`.',
        ('To problem N+1. Rozwiązanie: dodaj `Include(z => z.Klient).ThenInclude(k => k.Zamowienia)` i zwiększ `MaxDepth` serializatora do 256.', 0),
        ('Nawigacje tworzą cykl referencji. Rozwiązanie: projekcja do DTO przez Select.', 2 / 3),
    ),
    'msbuild-u-analiza-czasu-budowania': (
        'Pomiar: zbuduj z `-bl` i otwórz binlog w MSBuild Structured Log Viewer albo dodaj `-clp:PerformanceSummary` — zobaczysz czas każdego projektu, targetu i taska; zmierz osobno build pełny i przyrostowy. Decyzje: rozbić graf zależności tak, by zmiana nie przebudowywała wszystkiego, poprawić Inputs/Outputs własnych targetów (przyrostowość), budować równolegle `-m`, usunąć zbędne kroki kopiowania i generatory.',
        '**Pomiar:** profil budowania z czasem per projekt i per task (binary log), porównanie pełnego i przyrostowego.\n**Architektura:** mniej projektów i płytszy graf zależności, cache artefaktów na CI.',
        ('Nie trzeba mierzyć — najszybciej kupić szybszy dysk i wyłączyć budowanie równoległe, bo równoległość spowalnia.', 0),
        ('Zbuduj z -bl i sprawdź w binlogu, które targety i taski trwają najdłużej.', .5),
    ),
    'windbg-callstack': (
        'Stos odczytasz poleceniem `k` (albo `kb`, `kv`, `kp`). Bez symboli WinDbg pokazuje tylko moduł i przesunięcie (`modul+0x1a2b`) zamiast nazw funkcji. Symbole Microsoftu: `.symfix` i `.reload`.',
        '**Stos:** `kn`/`kp` — ramki wywołań.\n**Brak symboli:** nie ma nazw funkcji ani numerów linii, widać same adresy.\n**Serwer:** `.sympath srv*C:\\sym*https://msdl.microsoft.com/download/symbols` i `.reload`.',
        ('Stos pokazuje `!analyze -v`. Brak symboli oznacza, że program ma błąd. Symbole ładujesz przez `.loadby sos clr`.', 0),
        ('Stos: `k`. Brak symboli oznacza adresy zamiast nazw funkcji.', 2 / 3),
    ),
    'bash-h-ifsciezka': (
        'a) Rozwinięcie niecytowanej zmiennej podlega dzieleniu na słowa (word splitting) według IFS: `a b` to dwa argumenty i `[` dostaje ich za dużo.\nb) 1) cytuj: `[ "$x" = "a b" ]`; 2) użyj `[[ $x = "a b" ]]`.\nc) W `[[ ]]` bash nie dzieli rozwinięć zmiennych na słowa ani nie rozwija globów, więc `$x` nie trzeba cytować.',
        '**a)** word splitting niecytowanego `$x`.\n**b)** `"$x"` w cudzysłowach albo `[[ ... ]]`.\n**c)** `[[ ]]` to słowo kluczowe powłoki — zmienna nie jest dzielona na słowa.',
        ('a) To globbing: gwiazdka rozwija się do nazw plików.\nb) Dodaj spacje wokół `=` i użyj `-eq`.\nc) `[[ ]]` działa tak samo jak `[`, też dzieli słowa.', 0),
        ('a) word splitting: `$x` rozpada się na dwa słowa.\nb) `[ "$x" = "a b" ]`.', 1 / 3),
    ),
    'webforms-h-sesja-a-sklep': (
        'Koszyk jest w sesji InProc — w pamięci procesu, więc restart lub recykling puli aplikacji go kasuje. Przy kilku serwerach każdy ma własną pamięć i żądanie trafia na inny węzeł z pustą sesją. Lepiej: wspólny trwały magazyn — tabela koszyków w bazie albo Redis/SQL Server session state, z identyfikatorem koszyka w cookie.',
        '**Restart:** stan żyje tylko w pamięci aplikacji.\n**Kilka maszyn:** brak współdzielenia stanu między instancjami za load balancerem.\n**Gdzie:** baza danych (koszyk powiązany z kontem) lub rozproszony cache.',
        ('Przyczyną jest zbyt krótki timeout sesji. Lepiej trzymać koszyk w ViewState strony albo w zmiennej statycznej, wtedy przetrwa restart.', 0),
        ('Koszyk w pamięci procesu znika przy restarcie aplikacji.', 1 / 3),
    ),
    'nuget-u-analiza-zuzycia': (
        'Obraz: pełny graf z pakietami przechodnimi — `dotnet list package --include-transitive` albo SBOM z pliku blokady. Zbędne wykryjesz, porównując z faktycznym użyciem w kodzie; ryzykowne — `dotnet list package --vulnerable` (CVE), `--outdated`, licencje i porzucone projekty. W czasie: Dependabot/Renovate, skan w CI blokujący nowe podatności, kwartalny przegląd i właściciel każdej zależności.',
        '**Inwentarz:** drzewo zależności bezpośrednich i pośrednich.\n**Ocena:** nieużywane do usunięcia; skaner podatności i licencji dla ryzyka.\n**Zarządzanie:** cykliczny przegląd, polityka dodawania nowych zależności z uzasadnieniem.',
        ('Wystarczy przejrzeć pliki .csproj — pokazują wszystkie zależności. Usuń te, których nazw nie znasz, i nie trzeba nic utrzymywać.', 0),
        ('Zrób pełną listę zależności z pakietami przechodnimi (SBOM) i przeskanuj ją pod kątem CVE.', 1 / 3),
    ),
    'android-u-baza-offline-sync': (
        'Nadpisanie: kontrola optymistyczna — każdy rekord ma wersję/ETag i zapis z nieaktualną wersją jest odrzucany (If-Match). Duplikaty: klucz idempotencji (UUID nadany na kliencie), więc ponowna wysyłka nie tworzy drugiego rekordu. Konflikt: last write wins, scalanie po polach albo wektory zegarowe; w trudnych przypadkach decyzja użytkownika.',
        '**Nadpisanie:** rowversion i warunkowy zapis.\n**Duplikaty:** idempotency key.\n**Konflikt:** CRDT albo three-way merge.',
        ('Żeby uniknąć nadpisania, stosuj last write wins. Duplikaty rozpoznasz po znaczniku czasu. Konfliktów nie trzeba rozwiązywać.', 0),
        ('Kontrola optymistyczna z numerem wersji: zapis ze starą wersją jest odrzucany.', 1 / 3),
    ),
    'orm-u-wspolbieznosc-optymistyczna': (
        'Kontrola optymistyczna: encja ma kolumnę wersji (rowversion), a UPDATE ma warunek `WHERE Id = @id AND Version = @v`. Gdy nikt nie zmienił rekordu, aktualizacja dotyka 1 wiersza; jeśli 0 — ORM rzuca wyjątek konfliktu (DbUpdateConcurrencyException). Aplikacja pokazuje komunikat, odświeża dane, pokazuje różnice i pozwala scalić albo ponowić.',
        '**Wykrycie:** token współbieżności (znacznik czasu) porównywany przy zapisie — niezgodność = kolizja i odrzucenie zapisu.\n**Postępowanie:** poinformuj użytkownika, przeładuj aktualną wersję, daj wybór: nadpisz świadomie albo scal.',
        ('Wystarczy podnieść poziom izolacji transakcji do SERIALIZABLE — wtedy ostatni zapis i tak wygrywa i nic nie trzeba pokazywać użytkownikowi.', 0),
        ('Dodaj kolumnę wersji i sprawdzaj ją w warunku UPDATE; 0 zmienionych wierszy oznacza konflikt.', 2 / 3),
    ),
    'tool-h-kubectl-rollout': (
        'Kolejność: `kubectl rollout status deploy/app` (czy utknął), `kubectl get pods` (stan nowych), `kubectl describe pod` — sekcja Events (ImagePullBackOff, nieudane sondy, brak zasobów), dopiero potem `kubectl logs`. Sondy: readiness decyduje o gotowości — dopóki nowy pod nie jest Ready, rollout czeka, a stare repliki zostają; liveness restartuje zawieszony kontener, startup chroni wolny start.',
        '**Diagnostyka:** status wdrożenia → zdarzenia z `describe` → logi nowego poda.\n**Sondy:** nieprzechodząca readinessProbe sprawia, że pod nigdy nie jest gotowy, więc RollingUpdate nie usuwa starych podów.',
        ('Najpierw usuń deployment (`kubectl delete deployment app`) i wdroż od nowa. Sondy liveness decydują o ruchu, więc najlepiej je wyłączyć.', 0),
        ('Sprawdź rollout status, potem describe (eventy), potem logi.', .5),
    ),
    'androidsdk-h-test-instrumentalny': (
        'Lokalny test działa na zwykłej JVM z `android.jar`, który zawiera tylko stuby — metody rzucają wyjątek zamiast działać; na urządzeniu jest prawdziwy framework. Rozwiązania: Robolectric (implementacje-cienie frameworku na JVM) albo wydzielenie logiki do klas bez zależności od Androida i mockowanie (Mockito).',
        '**Źródło:** atrapy metod w android.jar na hoście vs pełny runtime na emulatorze.\n**Rozwiązania:** przenieś test do `androidTest` (instrumentowany) lub użyj Robolectric.',
        ('Lokalnie brakuje uprawnień, a emulator ma inną wersję API. Zaktualizuj compileSdk i dodaj uprawnienie w manifeście.', 0),
        ('Lokalne testy jadą na JVM ze stubami android.jar, a na urządzeniu jest prawdziwy framework.', .5),
    ),
    'nh-u-wydajnosc-zbioru': (
        'Zamiast ładować encje, wykonaj agregację w zapytaniu: `session.Query<Zamowienie>().GroupBy(z => z.Klient).Select(g => new { g.Key, Suma = g.Sum(z => z.Kwota) })` — baza zwraca tylko sumy (projekcja do DTO), bez encji w sesji. Ograniczenia: nie każdą logikę z kodu da się przetłumaczyć na SQL (provider LINQ nie obsługuje dowolnych metod), funkcje zależą od dialektu bazy, a ciężkie agregacje obciążają serwer bazy, więc potrzebne są indeksy i sprawdzenie planu zapytania.',
        '**Przeniesienie:** SUM/GROUP BY po stronie bazy przez projekcje (Projections.Sum, SetProjection) zamiast pobierania obiektów.\n**Ograniczenia:** dialekt SQL dostawcy, złożona logika biznesowa nie zawsze daje się wyrazić w HQL, obciążenie bazy i blokady przy długich zapytaniach.',
        ('session.Query<Zamowienie>().ToList().Sum(x => x.Kwota) — suma jest liczona w bazie. Ograniczeń nie ma.', 0),
        ('Użyj GROUP BY i SUM w zapytaniu i zwracaj DTO zamiast encji.', 2 / 3),
    ),
    'msbuild-directory-build': (
        'Directory.Build.props pozwala ustawić wspólne właściwości dla wszystkich projektów w katalogu i poniżej — MSBuild importuje go automatycznie na początku każdego projektu. Dziedziczenie: MSBuild szuka pliku w górę od katalogu projektu i importuje tylko pierwszy znaleziony; plik wyżej trzeba jawnie zaimportować (GetPathOfFileAbove).\n```xml\n<Project>\n  <PropertyGroup>\n    <LangVersion>12.0</LangVersion>\n    <TreatWarningsAsErrors>true</TreatWarningsAsErrors>\n  </PropertyGroup>\n</Project>\n```',
        '**Cel:** wspólne ustawienia całego repozytorium w jednym miejscu.\n**Dziedziczenie:** wyszukiwanie w górę drzewa katalogów; wygrywa najbliższy plik, a nadrzędny nie jest łączony automatycznie — trzeba dodać `<Import Project="$([MSBuild]::GetPathOfFileAbove(\'Directory.Build.props\', \'$(MSBuildThisFileDirectory)../\'))" />`.\n```xml\n<Project>\n  <PropertyGroup>\n    <LangVersion>latest</LangVersion>\n    <TreatWarningsAsErrors>true</TreatWarningsAsErrors>\n  </PropertyGroup>\n</Project>\n```',
        ('Plik jest importowany na końcu, po treści projektu. Wszystkie pliki Directory.Build.props na ścieżce są łączone automatycznie.\n```xml\n<Project><PropertyGroup><LangVersion>latest</LangVersion><TreatWarningsAsErrors>false</TreatWarningsAsErrors></PropertyGroup></Project>\n```', 0),
        ('Wspólne ustawienia dla wszystkich projektów; MSBuild szuka pliku w katalogach nadrzędnych.', .5),
    ),
    'vb-u-linq-odroczone': (
        'Zapytanie LINQ jest odroczone (deferred execution): definicja zapytania nie zawiera wyników, a każde przejście For Each wykonuje je od nowa na bieżącym stanie kolekcji. Jeśli w międzyczasie inny fragment kodu doda elementy do listy albo zmieni zmienną przechwyconą w lambdzie, wynik się zmieni. Konsekwencje: różne wyniki przy kolejnych enumeracjach i powtórny koszt (przy bazie — kolejne zapytanie SQL). Jeśli potrzebna migawka, zmaterializuj ją przez ToList().',
        '**Mechanizm:** LINQ działa leniwie — `Where`/`Select` tylko opisują zapytanie, a wykonuje się ono dopiero przy iteracji, za każdym razem od nowa, na aktualnej zawartości źródła.\n**Konsekwencje:** zmiana listy źródłowej lub zmiennej użytej w warunku między iteracjami zmienia wynik; każde przejście płaci pełny koszt. Rozwiązanie: `.ToArray()` tworzy kopię.',
        ('LINQ zawsze wykonuje się natychmiast przy deklaracji, więc wynik jest stały; inne wyniki to wina cache procesora. odroczone enumeracja źródło ToList IEnumerable List', 0),
        ('LINQ ma odroczone wykonanie: zapytanie wykonuje się dopiero przy enumeracji.', 1 / 3),
    ),
    'wcf-u-wyjatek-a-fault': (
        'WCF domyślnie nie przesyła szczegółów nieobsłużonego wyjątku (IncludeExceptionDetailInFaults=false), bo mogłyby ujawnić wnętrze usługi — klient dostaje ogólny FaultException. Rozwiązanie: zdefiniuj DataContract błędu, oznacz operację [FaultContract(typeof(BladDomenowy))] i rzucaj FaultException<BladDomenowy>.',
        '**Dlaczego:** wyjątek .NET nie jest częścią kontraktu usługi, więc ze względów bezpieczeństwa WCF zamienia go na ogólny fault bez danych.\n**Jak:** kontrakt błędu — `[FaultContract(typeof(ErrorInfo))]` na operacji i `throw new FaultException<ErrorInfo>(info)`; globalnie można mapować wyjątki w IErrorHandler.',
        ('Klient dostaje ogólny błąd, bo serwer ma za krótki timeout. Włącz IncludeExceptionDetailInFaults="true" na produkcji, wtedy klient zobaczy pełny wyjątek; [FaultContract] nie jest potrzebny.', 0),
        ('WCF domyślnie ukrywa szczegóły wyjątków ze względów bezpieczeństwa. Rozwiązanie: owiń kod w try/catch i rzuć zwykły Exception z komunikatem.', .5),
    ),
    'tool-git-bisect': (
        '```bash\ngit bisect start\ngit bisect bad HEAD\ngit bisect good v1.0\n# po każdym teście:\ngit bisect good   # albo git bisect bad\ngit bisect reset\n```',
        '```bash\ngit bisect start HEAD v1.0\ngit bisect run ./test.sh\ngit bisect reset\n```',
        ('```bash\ngit bisect start v1.0 HEAD\ngit bisect good\ngit bisect bad\ngit bisect reset\n```', 0),
        ('```bash\ngit bisect start\ngit bisect bad\ngit bisect good v1.0\n```', .75),
    ),
    'cpp-u-shared-ptr-cycle': (
        'A trzyma shared_ptr do B, a B do A, więc każdy z obiektów ma licznik referencji co najmniej 1 — po zniknięciu zewnętrznego wskaźnika licznik nie spada do zera, a obiekty nie są niszczone. Poprawka: jedna strona (wsteczna, obserwująca) jako std::weak_ptr, który nie zwiększa licznika; dostęp przez lock().',
        '**Mechanizm:** wzajemne odwołania tworzą cykl własności; use_count obu obiektów zostaje > 0, więc delete nigdy się nie wykona.\n**Poprawka:** rodzic → dziecko przez `shared_ptr`, dziecko → rodzic przez `weak_ptr`. Alternatywnie przerwij cykl jawnie (`b->a.reset()`) przed porzuceniem obiektów.',
        ('Licznik spada do zera, ale destruktor nie jest wirtualny, więc pamięć nie jest zwalniana — wyciek. Poprawka: dodaj virtual ~A().', 0),
        ('Cykl: każdy shared_ptr podbija licznik drugiego obiektu, więc licznik nie spada do zera i nic nie jest niszczone.', 0.5),
    ),
    'sqlite-u-szyfrowanie-danych': (
        'Zaszyfruj plik (np. SQLCipher, AES-GCM). Klucz nie może leżeć obok — wyprowadź go z hasła użytkownika przez Argon2/PBKDF2 albo trzymaj w magazynie systemowym (DPAPI, Keychain, TPM). Słaby punkt: gdy aplikacja działa, klucz i odszyfrowane dane są w pamięci, więc atakujący z dostępem do zalogowanej sesji je odczyta.',
        '**Ochrona:** szyfrowanie bazy w spoczynku; klucz chroniony przez DPAPI powiązane z kontem użytkownika; minimalne uprawnienia do pliku.\n**Słaby punkt:** szyfrowanie pomaga tylko offline (kradzież dysku) — malware działające jako ten sam użytkownik użyje tego samego klucza.',
        ('Ukryj plik w katalogu systemowym i zmień mu rozszerzenie; zakoduj zawartość base64. Klucz trzymaj w pliku konfiguracyjnym obok bazy. Kopia zapasowa, uprawnienia, pamięć procesu.', 0),
        ('Zaszyfruj bazę AES, a klucz zapisz w pliku config.json obok bazy. Słaby punkt: klucz w pamięci działającej aplikacji.', 2 / 3),
    ),
    'tool-docker-podstawy': (
        'Obraz to niezmienny szablon z warstwami systemu plików, a kontener to jego uruchomiona instancja z własną warstwą zapisu. W `-p 8080:80` 8080 to port hosta, a 80 to port nasłuchu nginx w kontenerze.',
        '**Obraz** jest szablonem tylko do odczytu, **kontener** — działającym procesem utworzonym z obrazu. Port hosta: 8080, port kontenera: 80.',
        ('Obraz to szablon, a kontener to uruchomiona instancja. Port 80 jest na hoście, a 8080 w kontenerze.', 0),
        ('W `-p 8080:80` port 8080 jest na hoście, a 80 w kontenerze.', 0.5),
    ),
    'windbg-komendy': (
        '- **`!analyze -v`** — automatyczna analiza awarii: wyjątek, przyczyna, stos winowajcy.\n- **`k`** — stos wywołań bieżącego wątku.\n- **`lm`** — lista załadowanych modułów; `lm v` pokazuje też wersje.',
        '`!analyze -v` analizuje zrzut i wskazuje prawdopodobną przyczynę crasha. `k` wypisuje ramki stosu wywołań (call stack). `lm` wyświetla załadowane moduły (DLL/EXE) z zakresami adresów. Zwykle zaczynam od `!analyze -v`, potem `k`.',
        ('!analyze -v — lista załadowanych modułów z adresami. k — stos wywołań. lm — automatyczna analiza zrzutu.', 1 / 3),
        ('!analyze -v — analiza zrzutu. lm — lista modułów.', 2 / 3),
    ),
    'mvvm-u-testowanie-modelu': (
        'Wydziel interfejsy INavigationService, IDialogService i IClock (lub TimeProvider) i wstrzykuj je do modelu widoku przez konstruktor. W testach jednostkowych podstaw fake/mocki: ustaw stały czas zegara, a potem sprawdzaj stan właściwości VM i czy wywołano nawigację lub dialog — bez uruchamiania UI.',
        '**Co wydzielić:** nawigację, okna dialogowe i dostęp do czasu za abstrakcje (usługi z interfejsami).\n**Testy:** VM dostaje atrapy przez DI; asercje na stan, komendy (CanExecute) i wywołania usług; czas sterowany sztucznym zegarem, więc testy są deterministyczne.',
        ('Najlepiej testować przez UI automation: uruchom aplikację, klikaj przyciski i sprawdzaj okna. Abstrakcja, nawigacja, mock, stan, szybkie.', 1 / 3),
        ('Wydziel interfejs INavigationService i wstrzykuj go; w testach podstaw mocka i sprawdzaj stan VM bez UI.', 2 / 3),
    ),
    'tool-v-rsync-ukosnik': (
        'Przyczyna: w rsync źródło podano bez ukośnika na końcu (`rsync -a src dst`), więc skopiowano sam katalog src razem z nazwą — powstało dst/src. `src/` kopiuje tylko zawartość. Przed synchronizacją uruchom `rsync -av --dry-run src/ dst/` i obejrzyj listę planowanych zmian.',
        '**Przyczyna:** brak końcowego `/` przy katalogu źródłowym.\n**Sprawdzenie:** `rsync -avn src/ dst/` (-n = próbny przebieg) pokaże, co zostałoby skopiowane.',
        ('Przyczyną był końcowy ukośnik: `src/` oznacza katalog razem z nazwą i tworzy podkatalog. Usuń ukośnik na końcu źródła.', 0),
        ('Brak ukośnika na końcu źródła sprawił, że powstał podkatalog o nazwie src. Sprawdź po skopiowaniu poleceniem ls dst.', 0.5),
    ),
    'android-intent': (
        'Intent jawny (explicit) wskazuje konkretną klasę komponentu: `Intent(this, DetailsActivity::class.java)`. Intent niejawny (implicit) opisuje akcję, a system wybiera aplikację: `Intent(Intent.ACTION_VIEW, Uri.parse("https://x.pl"))`. W manifeście `<intent-filter>` z `<action>` i `<category>` deklaruje, jakie akcje komponent obsługuje — bez niego niejawny intent do niego nie trafi.',
        '**Explicit intent** — `new Intent(context, LoginActivity.class)`; **implicit intent** — `new Intent(Intent.ACTION_SEND)` z typem danych, system dobiera aplikację.\nFiltr intencji (`intent-filter`) w manifeście informuje system, które akcje i kategorie aktywność przyjmuje, więc może dostać intencje niejawne.',
        ('jawny niejawny explicit implicit intent-filter action category class', 0),
        ('Intent jawny wskazuje konkretną klasę, niejawny opisuje akcję, a system dobiera komponent. intent-filter w manifeście deklaruje akcje i kategorie, które aktywność obsługuje.', 2 / 3),
    ),
    'winforms-v-bindinglist': (
        'List<T> nie zgłasza zdarzenia ListChanged (nie implementuje IBindingList), więc siatka nie wie o nowym elemencie. Mała zmiana: podepnij listę przez BindingSource i po dodaniu wywołaj bindingSource.ResetBindings(false). Większa: zamień List<T> na BindingList<T>, który sam powiadamia o zmianach.',
        '**Przyczyna:** brak powiadomień o zmianie kolekcji w List<T>.\n**Szybko:** `dgv.DataSource = null; dgv.DataSource = lista;` po każdym dodaniu.\n**Docelowo:** `BindingList<T>` jako źródło danych.',
        ('List<T> działa poprawnie, to błąd siatki. Wywołaj dataGridView.Refresh() — to wystarczy, żeby pokazać nowy wiersz; ewentualnie ObservableCollection<T> — wystarczy, siatka odświeży się sama.', 0),
        ('List<T> nie powiadamia o zmianach; użyj BindingList<T>.', 2 / 3),
    ),
    'tool-curl-json': (
        '`curl -X POST https://api.example.com/users -H "Content-Type: application/json" -d \'{"name": "Ala"}\'`',
        '```bash\ncurl -X POST \\\n  -H "Content-Type: application/json" \\\n  -d \'{"name": "Ala"}\' \\\n  https://api.example.com/users\n```',
        ('`curl -X GET -H "Content-Type: application/json" -d \'{"name": "Ala"}\' https://api.example.com/users`', 0),
        ('curl -X POST -H "Content-Type: application/json" -d \'{"name": "Ala"}\' https://api.example.com/users', 1),
    ),
    'androidsdk-adb': (
        '- `adb devices`\n- `adb install app.apk`\n- `adb shell am start -n com.app/.MainActivity`\n- `adb logcat`\n- `adb exec-out screencap -p > s.png`\n`adb reverse tcp:3000 tcp:3000` sprawia, że połączenie z localhost:3000 na urządzeniu trafia do portu 3000 na komputerze.',
        'adb devices -l; adb install -r build.apk; adb shell am start -a android.intent.action.VIEW -d https://x.pl; adb logcat -s Tag; adb shell screencap /sdcard/a.png. adb reverse: telefon łączy się przez swój localhost z serwerem na hoście.',
        ('adb list; adb apk app.apk; adb am start Main; adb logs; adb screenshot. adb reverse udostępnia hostowi serwer działający na telefonie pod localhost komputera.', 0),
        ('adb devices; adb install app.apk; adb shell am start -n com.app/.Main; adb logcat; adb exec-out screencap -p > s.png. adb reverse przekierowuje port komputera do urządzenia: host łączy się z serwerem działającym na telefonie (urządzenie udostępnia port hostowi).', 0.5),
    ),
    'wpf-h-kolekcja-bez-odswiezania': (
        'ItemsSource wskazuje na List<T>, która nie implementuje INotifyCollectionChanged — widok nie dostaje sygnału, że przybył element. Zamień ją na ObservableCollection<T>; zmiany z innego wątku przenieś na wątek UI przez Dispatcher.',
        '**Dlaczego:** kontrolka nasłuchuje zdarzenia CollectionChanged, a zwykła lista go nie zgłasza.\n**Poprawka:** kolekcja obserwowalna (ObservableCollection) albo własna kolekcja wywołująca CollectionChanged z akcją Reset po zmianach.',
        ('Widok nie reaguje, bo elementy nie implementują INotifyPropertyChanged — dodaj je do klas elementów. Wtedy dodanie elementu odświeży listę. Dispatcher, obserwowalna kolekcja.', 0),
        ('Zwykła List<T> nie powiadamia widoku o dodaniu elementów, więc ten nie wie, że ma się odświeżyć.', 0.5),
    ),
    'vb-u-kultura-liczb': (
        'Double.Parse bez kultury używa CurrentCulture: w pl-PL separatorem dziesiętnym jest przecinek, w en-US kropka, więc "1.5" u testera rzuca FormatException. Poprawka: Double.Parse(s, CultureInfo.InvariantCulture) dla danych technicznych.',
        '**Przyczyna:** ustawienia regionalne decydują o separatorze (kropka/przecinek).\n**Poprawka:** `Decimal.TryParse(tekst, NumberStyles.Number, CultureInfo.InvariantCulture, wynik)` w danych wymiany; kultura użytkownika tylko w UI.',
        ('U testera jest inny separator dziesiętny (przecinek zamiast kropki). Poprawka: poproś testera, żeby zmienił ustawienia regionalne systemu na takie jak u ciebie. culture invariant tryparse decimal format', 0),
        ('Parse korzysta z bieżącej kultury wątku, a u testera separatorem dziesiętnym jest przecinek, a nie kropka.', 0.5),
    ),
    'ef-pulapka-tracking-zapis': (
        'AsNoTracking zwraca encje, których kontekst nie śledzi, więc ChangeTracker nie widzi zmian i SaveChanges nie wygeneruje UPDATE. W API: pobierz encję zwykłym zapytaniem (ze śledzeniem), zmień pola, SaveChanges; albo dla odłączonego DTO `context.Update(entity)` / Attach + `Entry(e).State = EntityState.Modified`.',
        '**Dlaczego:** obiekty spoza change trackera — kontekst nie wie, co się zmieniło.\n**Jak:** `await db.Items.Where(x => x.Id == id).ExecuteUpdateAsync(s => s.SetProperty(x => x.Name, name));` albo śledzone pobranie i zapis.',
        ('AsNoTracking blokuje zapis do bazy — tryb tylko do odczytu. Wywołaj SaveChanges dwa razy. change tracker update', 0),
        ('Z AsNoTracking encje nie są śledzone przez ChangeTracker, więc SaveChanges nie widzi żadnych zmian.', 0.5),
    ),
    'cpp-u-wyjatek-w-destruktorze': (
        'Podczas odwijania stosu po pierwszym wyjątku runtime wywołuje destruktory; jeśli któryś rzuci, aktywne byłyby dwa wyjątki naraz, więc standard woła std::terminate. Poprawka: destruktor nie może wypuszczać wyjątków — złap je w nim (try/catch(...), zaloguj), a operację, która może zawieść, przenieś do jawnej metody close().',
        '**Mechanizm:** od C++11 destruktory są `noexcept`, a ucieczka wyjątku z funkcji `noexcept` kończy się `std::terminate()`; przy unwindingu kolejny wyjątek też oznacza terminate.\n**Poprawka:** `~T() noexcept { try { flush(); } catch (...) { log(); } }` plus jawne `flush()` dla wołającego.',
        ('Proces kończy się, bo destruktor wywoływany jest dwa razy i dochodzi do podwójnego zwolnienia pamięci. Poprawka: oznacz destruktor noexcept(false), wtedy wyjątek przejdzie normalnie.', 0),
        ('W trakcie odwijania stosu drugi wyjątek z destruktora oznacza dwa aktywne wyjątki — wywołane zostaje std::terminate.', 0.5),
    ),
    'webforms-v-walidacja-klient-serwer': (
        'Walidację trzeba powtórzyć po stronie serwera, przed zapisem do bazy. Kontrolę w przeglądarce można obejść: wyłączyć JavaScript, zmienić formularz w narzędziach deweloperskich albo wysłać żądanie bezpośrednio curl-em.',
        '**Gdzie:** w backendzie (kontroler/API), te same reguły co w UI — najlepiej ze wspólnego źródła.\n**Dlaczego:** klient jest niezaufany; atakujący wyśle dowolny POST z pominięciem przeglądarki.',
        ('Trzeba powtórzyć sprawdzanie w JavaScripcie tuż przed wysłaniem formularza (onsubmit), bo wtedy na pewno nic nie przejdzie. serwer bezpieczeństwo wspólne obejść', 0),
        ('Sprawdzanie trzeba powtórzyć po stronie serwera, w kodzie obsługującym zapis.', 0.5),
    ),
    'android-v-pulapka-kontekst': (
        'Singleton żyje tyle co proces, a obrót ekranu niszczy i tworzy Activity od nowa. Trzymana w singletonie referencja do starej Activity nie pozwala GC jej zwolnić — każda rotacja zostawia kolejną instancję, czyli wyciek. Używaj context.applicationContext.',
        '**Mechanizm:** obiekt o dłuższym cyklu życia przytrzymuje kontekst aktywności, więc stare aktywności po rotacjach nie są zbierane.\n**Poprawnie:** kontekst aplikacji (`getApplicationContext()`).',
        ('Obrót tworzy za każdym razem nowy singleton, więc pamięć rośnie. Poprawny kontekst: kontekst Activity (this), bo ma dostęp do zasobów. wyciek cykl aplikacji', 0),
        ('Singleton żyje dłużej niż Activity; po obrocie stara Activity zostaje w pamięci, bo singleton ją trzyma — to wyciek.', 0.5),
    ),
    'orm-u-model-a-wydajnosc': (
        'Granica: model obiektowy (ORM) do zapisu i reguł biznesowych, a raporty przez osobną ścieżkę odczytu. Rozwiązania: ręczne SQL lub widoki zmapowane na DTO z tylko potrzebnymi kolumnami, a wcześniej pomiar planu zapytania i indeksy (często winne jest N+1).',
        '**Granica:** CQRS — encje do komend, osobny read model do raportów.\n**Rozwiązania:** materialized views albo tabele raportowe (denormalizacja), projekcje do DTO zamiast encji.',
        ('Przebuduj model domenowy pod raporty: dodaj do encji pola wyliczane i spłaszcz hierarchię. To wystarczy.', 0),
        ('Granica: ORM do zapisu, raporty osobno. Rozwiązanie: dodaj cache.', 0.5),
    ),
    'nh-u-mapowanie-a-model': (
        'Model dziedziny zostaje czysty, a mapowanie (konfiguracja NHibernate) odwzorowuje go na tabele; raporty czytają z osobnej warstwy odczytu — widoków lub projekcji do DTO. Kompromisy: denormalizacja przyspiesza raporty, ale podnosi koszt zapisu i ryzyko niespójności; złożone mapowanie utrudnia zapytania i utrzymanie.',
        '**Jak:** osobny model odczytu zasilany przez ETL lub zdarzenia z modelu dziedziny.\n**Kompromisy:** spójność ostateczna (raporty z opóźnieniem), duplikacja danych, więcej kodu synchronizacji.',
        ('Dopasuj model dziedziny do tabel raportowych — encje 1:1 z tabelami raportów, wtedy nie ma kompromisów. mapowanie widok normalizacja migracja', 0),
        ('Model dziedziny mapuj na tabele przez konfigurację, a raporty obsłuż widokami i projekcjami do DTO.', 0.5),
    ),
    'wcf-kontrakt': (
        '```csharp\n[ServiceContract]\npublic interface IKalkulator\n{\n    [OperationContract]\n    int Dodaj(int a, int b);\n}\n```\n`[ServiceContract]` oznacza interfejs jako kontrakt usługi WCF; `[OperationContract]` oznacza metodę jako operację wystawioną klientom.',
        '**ServiceContract** — opisuje usługę (interfejs widoczny dla klientów); **OperationContract** — metoda, którą klient może wywołać zdalnie.\n```csharp\n[ServiceContract(Namespace="urn:x")]\ninterface IZamowienia { [OperationContract] Zamowienie Pobierz(int id); }\n```',
        ('```csharp\n[OperationContract]\npublic interface IUsluga\n{\n    [ServiceContract]\n    int Dodaj(int a, int b);\n}\n```\n[OperationContract] na interfejsie opisuje usługę, a [ServiceContract] na metodach oznacza operacje.', 0),
        ('[ServiceContract] oznacza interfejs jako kontrakt usługi, a [OperationContract] oznacza metody wystawione jako operacje dla klientów.', 0.5),
    ),
    'sqlite-v-jeden-pisarz': (
        'SQLite pozwala wielu czytelnikom, ale tylko jednemu pisarzowi naraz — blokada obejmuje całą bazę. W domyślnym trybie journal zapis blokuje też odczyty, stąd SQLITE_BUSY. Poprawki: PRAGMA journal_mode=WAL, busy_timeout, a zapisy skieruj do jednego wątku/kolejki.',
        '**Mechanizm:** blokady na poziomie pliku; równoległe odczyty są OK, ale zapis wymaga blokady wyłącznej (jeden writer).\n**Poprawki:** WAL (czytelnicy nie czekają na zapis) i krótkie transakcje grupujące zapisy (BEGIN IMMEDIATE … COMMIT).',
        ('SQLite blokuje pojedyncze wiersze, a WAL pozwala wielu pisarzom zapisywać równocześnie. Włącz WAL. jeden pisarz busy timeout kolejce', 0),
        ('Wielu czytelników może czytać jednocześnie, ale zapis wymaga wyłącznej blokady całej bazy — tylko jeden pisarz naraz.', 0.5),
    ),
}

EXTRA = (
    ('tool-v-kompozycja-uslug', 'wspólna sieć dns getent hosts api nc api', .25),
    ('tool-v-kompozycja-uslug', 'Nazwa usługi zadziała tylko wtedy, gdy usługa ma opublikowany port w sekcji `ports` i obie są we '
     'wspólnej sieci (DNS). Sprawdź `nslookup api` i `nc -z api 80`.', .5),
    ('tool-v-kompozycja-uslug', 'Dostępność nie zależy od wspólnej sieci, tylko od tego, czy usługa ma ustawione `container_name` w '
     'DNS. Sprawdź `nslookup api` i `curl api:80`.', .5),
    ('tool-v-kompozycja-uslug', 'Wszystko zależy od wspólnej sieci i DNS. Sprawdź z kontenera klienta `getent hosts api`, a port '
     'przez `curl localhost:8080`.', .75),
    ('tool-v-kompozycja-uslug', 'Usługi muszą być w tej samej sieci, bo tylko tam DNS rejestruje nazwy. Na hoście uruchom '
     '`nslookup api`, a potem `curl localhost:8080` na opublikowanym porcie.', .5),
    ('android-u-obrot-a-stan', 'viewmodel onsaveinstancestate trwały baza', .5),
    ('android-u-obrot-a-stan', 'Zapisz stan w onSaveInstanceState — to zapis trwały na dysku, więc dane przetrwają też '
     'odinstalowanie aplikacji i są tym samym co baza danych.', .5),
    ('android-u-obrot-a-stan', 'Trzymaj stan w ViewModelu: przetrwa obrót, a także zamknięcie aplikacji i restart telefonu, więc '
     'zapis trwały w bazie nie jest potrzebny.', .5),
    ('android-u-obrot-a-stan', 'ViewModel przetrwa obrót, ale nie zamknięcie aplikacji. Dane, które mają przetrwać restart, zapisz '
     'w bazie Room albo DataStore.', 1),
    ('bash-u-rownoleglosc-bezpieczna', 'xargs parallel -P spacja log wyjście', 0),
    ('bash-u-rownoleglosc-bezpieczna', 'Użyj `xargs -P 500`, żeby wszystkie poszły naraz. Ryzyko: przeciążenie pamięci i '
     'przeplatanie wyjścia.', .5),
    ('bash-u-rownoleglosc-bezpieczna', 'Ogranicz współbieżność do liczby rdzeni (`xargs -P $(nproc)`). Ryzyko: przeciążenie pamięci.', .5),
    ('mvvm-u-stan-wielu-ekranow', 'jedno źródło prawdy kopie powiadamia cykl życia wyciek walidacja kolejność', .5),
    ('mvvm-u-stan-wielu-ekranow', 'Najlepiej, żeby każdy ekran miał własną kopię danych i po zapisie wysyłał komunikat do '
     'pozostałych, które przepisują wartości. Trudności: wycieki i kolejność zdarzeń.', .5),
    ('msbuild-target', '```xml\n<Project>\n  <Target Name="WypiszInfo" AfterTargets="Build">\n    <Message Text="$(Configuration)" '
     'Importance="Normal" />\n  </Target>\n</Project>\n```', .5),
    ('androidsdk-u-cicd-podpis', 'keystore sekrety signingconfig odtwarzalność fingerprint backup cache', .5),
    ('androidsdk-u-cicd-podpis', 'Klucz trzymaj w sekretach potoku. Podpis nie ma wpływu na odtwarzalność — podpisany artefakt jest '
     'zawsze identyczny bajt w bajt, kto by go nie zbudował.', .5),
    ('androidsdk-u-cicd-podpis', 'Klucz trzymaj w sekretach potoku, nigdy w repozytorium. Bez klucza nikt nie odtworzy podpisanego '
     'artefaktu; porównuje się wersję niepodpisaną.', 1),
    ('ps-pulapka-pojedyncze-cudzyslowy', 'cudzysłowy zmienne interpolacja literał wartość tekst $env:PATH', 0),
    ('ps-pulapka-pojedyncze-cudzyslowy', 'Oba zapisy rozwiną zmienną, bo $env: jest zawsze rozwijane w PowerShell.', 0),
    ('ps-pulapka-pojedyncze-cudzyslowy', '`"$env:PATH"` wypisze dosłownie tekst $env:PATH, a `\'$env:PATH\'` poda wartość zmiennej, bo '
     'pojedyncze cudzysłowy interpolują.', 0),
    ('winforms-zdarzenie-click', 'Click += EventHandler sender EventArgs', 0),
    ('winforms-zdarzenie-click', '```csharp\nbutton1.OnClick += new EventHandler(Button1_Click);\n'
     'void Button1_Click(object sender, EventArgs e) { }\n```', 0),
    ('winforms-zdarzenie-click', '```csharp\nbutton1.Click = Button1_Click;\nvoid Button1_Click(object sender, EventArgs e) { }\n```', 0),
    ('winforms-zdarzenie-click', '```vb\nAddHandler Button1.Click, AddressOf Button1_Click\n```', 0),
    ('winforms-zdarzenie-click', 'przycisk.Click += (s, s) => {};', 0),
    ('nuget-u-lock-file', 'lock restore tranzytywne zakres', .5),
    ('nuget-u-lock-file', 'Zakresy wersji i zależności tranzytywne rozwiązują się przy każdym restore od nowa. Rozwiązanie: włącz '
     'packages.lock.json i przywracaj w trybie locked.', 1),
    ('nuget-u-lock-file', 'Winny jest plik packages.lock.json — to on powoduje różne wersje; usuń go i użyj gwiazdek w wersjach '
     'zależności, wtedy restore będzie odtwarzalny.', 0),
    ('vb-h-tablica-dynamiczna', 'redim preserve list(of kopiowanie', .5),
    ('vb-h-tablica-dynamiczna', 'Użyj `ReDim arr(n + 1)` — ReDim bez Preserve zachowuje dotychczasowe elementy. List(Of T) robi '
     'to samo automatycznie.', .5),
    ('bash-v-pulapka-trap', 'mktemp trap exit int term sigkill', 1 / 3),
    ('bash-v-pulapka-trap', '```bash\ntmp=$(mktemp -d)\ntrap \'rm -rf "$tmp"\' INT\n```\nSIGKILL nie da się przechwycić.', 2 / 3),
    ('bash-v-pulapka-trap', '```bash\ntmp=$(mktemp -d)\ntrap \'rm -rf "$tmp"\' EXIT INT TERM\n```\nTo zadziała w każdym scenariuszu, także po kill -9.', .5),
    ('wpf-pulapka-mvvm-brak-powiadomien', 'inotifypropertychanged propertychanged set notify', 0),
    ('wpf-pulapka-mvvm-brak-powiadomien', 'Najczęściej brakuje Mode=TwoWay w bindingu. Naprawa: ustaw Mode=TwoWay i zaimplementuj INotifyPropertyChanged.', .5),
    ('tool-u-pipefail-kod-wyjscia', 'Kod potoku pochodzi z ostatniego etapu. Wystarczy `set -e` — przerwie skrypt przy błędzie dowolnego etapu potoku.', .5),
    ('cpp-u-move-i-kolejnosc-oceny', 'kolejność oceny nieokreślona rvalue osobna zmienna', 1 / 3),
    ('cpp-u-move-i-kolejnosc-oceny', 'std::move to tylko rzutowanie do rvalue. Kolejność oceny argumentów jest nieokreślona. Poprawka: zamień kolejność argumentów: `f(g(a), std::move(a))`.', 2 / 3),
    ('ps-podstawy', 'cmdlet to polecenie przekazuje obiekty get-childitem -file sort-object -first 5', .25),
    ('ps-podstawy', 'Cmdlet to polecenie PowerShell, a potok przekazuje obiekty dalej. `Get-ChildItem -File | Sort-Object Length | Select-Object -First 5`', .5),
    ('bash-v-pulapka-trap', 'trap cleanup EXIT INT TERM, a cleanup robi rm -rf "$tmp". Nieprawda, że SIGKILL można przechwycić przez trap.', 1),
    ('tool-u-pipefail-kod-wyjscia', 'Kod potoku pochodzi z ostatniego etapu; set -o pipefail zwraca kod pierwszego od lewej etapu zakończonego błędem.', .5),
    ('cpp-u-move-i-kolejnosc-oceny', 'std::move to tylko rzutowanie do rvalue. Kolejność oceny argumentów jest nieokreślona, a to niezdefiniowane zachowanie. Poprawka: auto x = g(a); f(std::move(a), x);', 2 / 3),
    ('ps-podstawy', 'Cmdlet to polecenie PowerShell, a potok przekazuje obiekty. `Get-ChildItem | Sort-Object Length -Descending | Select-Object -First 5`', .5),
    ('ef-pulapka-lazy-loading', 'nawigacja cykl dto select jsonignore include', 1 / 3),
    ('ef-pulapka-lazy-loading', 'Nawigacje Zamowienie→Klient→Zamowienia tworzą cykl, który serializator próbuje rozwinąć w nieskończoność.', 1 / 3),
    ('msbuild-u-analiza-czasu-budowania', 'pomiar raport cel zadanie przyrostowe graf równoległość kopiowanie narzędzi zewnętrznych', .5),
    ('msbuild-u-analiza-czasu-budowania', 'Zmierz stoperem czas całego budowania. Decyzje: podziel rozwiązanie na mniejsze projekty i włącz budowanie równoległe.', .5),
    ('windbg-callstack', 'k brak symbol nazw adres .symfix', 1 / 3),
    ('windbg-callstack', 'Stos: `kb`. Symbole: `.symfix; .reload`. Brak symboli oznacza, że plik wykonywalny jest uszkodzony.', 2 / 3),
    ('bash-h-ifsciezka', 'a) word splitting niecytowanego $x.\nb) cytuj "$x" albo użyj [[ ]].\nc) [[ ]] też dzieli słowa, więc trzeba cytować tak samo.', 2 / 3),
    ('webforms-h-sesja-a-sklep', 'sesja pamięć restart serwer wiele baza cookie', 1 / 3),
    ('webforms-h-sesja-a-sklep', 'Sesja w pamięci znika przy restarcie, a przy kilku serwerach każdy ma swoją pamięć. Rozwiązanie: włącz sticky sessions na load balancerze.', 2 / 3),
    ('bash-h-ifsciezka', 'dzielenie cudzysłów nawiasy IFS test argumenty', 1 / 3),
    ('windbg-callstack', '`!analyze -v` pokazuje stos. Bez symboli zobaczysz tylko adresy zamiast nazw funkcji. `.symfix` i `.reload`.', 2 / 3),
    ('nuget-u-analiza-zuzycia', 'drzewo pośrednie cve licencja przegląd', 1 / 3),
    ('nuget-u-analiza-zuzycia', 'Wygeneruj pełny graf zależności z przechodnimi. Ryzykowne wskaże skaner CVE, a zbędne — porównanie z użyciem w kodzie.', 2 / 3),
    ('android-u-baza-offline-sync', 'wersja uuid konflikt scalanie', 1 / 3),
    ('android-u-baza-offline-sync', 'Wersja rekordu i odrzucanie nieaktualnych zapisów. Duplikaty: UUID nadany na kliencie jako klucz idempotencji.', 2 / 3),
    ('orm-u-wspolbieznosc-optymistyczna', 'wersja warunek where konflikt odśwież', 1 / 3),
    ('orm-u-wspolbieznosc-optymistyczna', 'Kolumna wersji w warunku WHERE; 0 wierszy = konflikt. W aplikacji po prostu nadpisz zmiany — ostatni zapis wygrywa.', 1 / 3),
    ('tool-h-kubectl-rollout', 'describe log probe readiness pull status rollout', .5),
    ('tool-h-kubectl-rollout', 'Najpierw `kubectl logs`, potem `describe`. Sondy: liveness kieruje ruch do poda, a readiness go restartuje.', 0),
    ('androidsdk-h-test-instrumentalny', 'stub jvm frameworkiem mockito robolectric', .5),
    ('androidsdk-h-test-instrumentalny', 'JVM ze stubami android.jar. Rozwiązanie: Robolectric.', .5),
    ('nh-u-wydajnosc-zbioru', 'projekcja agregacja stronicowanie identyfikator pamięć', 1 / 3),
    ('nh-u-wydajnosc-zbioru', 'Pobieraj encje partiami po 1000 (stronicowanie po identyfikatorach), czyść sesję, żeby zwolnić pamięć, i sumuj w pętli w kodzie; użyj DTO tylko dla wybranych kolumn.', 1 / 3),
    ('nh-u-wydajnosc-zbioru', 'Użyj GROUP BY i SUM w zapytaniu i zwracaj DTO zamiast encji. Ograniczeń nie ma — baza zawsze policzy wszystko szybciej.', 2 / 3),
    ('msbuild-directory-build', 'Directory.Build.props automatycznie importowany przez wszystkie projekty poniżej. Wszystkie pliki Directory.Build.props na ścieżce są łączone automatycznie, a import jest wczesny, więc można go nadpisać w projekcie.\n```xml\n<Project><PropertyGroup><LangVersion>latest</LangVersion><TreatWarningsAsErrors>true</TreatWarningsAsErrors></PropertyGroup></Project>\n```', .5),
    ('msbuild-directory-build', 'Directory.Build.props jest importowany na końcu, po treści projektu, więc nadpisuje ustawienia z csproj. MSBuild szuka go w górę i bierze pierwszy znaleziony.\n```xml\n<Project><PropertyGroup><LangVersion>latest</LangVersion><TreatWarningsAsErrors>true</TreatWarningsAsErrors></PropertyGroup></Project>\n```', .75),
    ('msbuild-directory-build', 'Wspólne ustawienia wszystkich projektów. MSBuild szuka pliku w katalogach nadrzędnych; plik bliżej projektu może nadpisać wartości z pliku wyżej.\n```xml\n<Project><PropertyGroup><LangVersion>latest</LangVersion><TreatWarningsAsErrors>true</TreatWarningsAsErrors></PropertyGroup></Project>\n```', .75),
    ('vb-u-linq-odroczone', 'odroczone enumeracja źródło tolist ienumerable list', 1 / 3),
    ('vb-u-linq-odroczone', 'Zapytanie jest odroczone i wykonywane przy każdej enumeracji na bieżącym źródle. Rozwiązanie: ToList() — ale ono też jest odroczone i przy każdym odczycie listy wykonuje zapytanie ponownie.', 2 / 3),
    ('vb-u-linq-odroczone', 'Dim q = From x In liczby Where x > prog — to tylko przepis. Wykonanie następuje dopiero przy enumeracji, więc każde For Each na q liczy wynik ponownie z aktualnej listy liczby i aktualnej wartości prog. Skutek: wyniki zależą od chwili wyliczenia, a wielokrotne wyliczanie wielokrotnie płaci za filtrowanie.', 1),
    ('vb-u-linq-odroczone', 'Brak ORDER BY: baza nie gwarantuje kolejności wierszy, a plan wykonania się zmienia. Konsekwencje: niestabilne wyniki i paginacja. Rozwiązanie: ORDER BY po kluczu.', 0),
    # Prompt nie wymienia LINQ ani VB.NET: mechanizm opisany bez tych słów (przepis liczony od nowa
    # przy każdym odczycie, leniwy generator) dostaje pełny punkt; zmiana danych przez inny proces
    # to inny mechanizm (bez odroczenia), więc tylko źródło i konsekwencje.
    ('vb-u-linq-odroczone', 'Zapytanie nie przechowuje wyniku — to przepis, który wykonuje się od nowa przy każdym odczycie, na bieżącym stanie danych. Jeśli źródło (lista albo zmienna przechwycona przez lambdę) zmieni się między odczytami, wynik jest inny. Konsekwencje: koszt obliczenia powtarza się przy każdym przejściu, a jeśli potrzebujesz stałej wartości, zrób migawkę — skopiuj wynik do listy.', 1),
    ('vb-u-linq-odroczone', 'To leniwe wartościowanie: wyrażenie generatora/iterator liczy elementy dopiero przy iteracji, za każdym razem na aktualnym stanie listy, którą ktoś po drodze zmienił. Skutek: każde przejście kosztuje od nowa i może dać inny wynik; żeby zamrozić wynik, zrób list(...) raz.', 1),
    ('vb-u-linq-odroczone', 'Każde wykonanie zapytania czyta aktualny stan tabeli; inny proces lub transakcja zmienia dane między wykonaniami (np. zadanie w tle), więc wyniki się różnią, choć programista sam nic nie zmieniał. Konsekwencje: niespójne raporty i powtarzany koszt; trzeba izolacji SNAPSHOT albo zapisać wynik raz do tabeli tymczasowej i dalej czytać migawkę.', 2 / 3),
    ('wcf-u-wyjatek-a-fault', 'fault kontrakt faultcontract try catch szczegóły bezpieczeństwo', 0),
    ('wcf-u-wyjatek-a-fault', 'Szczegóły wyjątków są domyślnie ukrywane. Dodaj [FaultContract(typeof(E))] i rzucaj FaultException<E>, a dodatkowo włącz IncludeExceptionDetailInFaults="true" na produkcji.', .5),
    ('wcf-u-wyjatek-a-fault', 'Szczegóły wyjątków są domyślnie ukrywane. [FaultContract(typeof(E))] i FaultException<E>; IncludeExceptionDetailInFaults włączaj tylko w testach, nie na produkcji.', 1),
    ('tool-git-bisect', '```bash\ngit bisect start\ngit bisect bad\ngit bisect good\ngit bisect reset\n```', .75),
    ('tool-git-bisect', '```bash\n# git bisect start\n# git bisect bad\n# git bisect good v1.0\n# git bisect reset\ngit log\n```', 0),
    ('tool-git-bisect', 'Najpierw git bisect start, potem git bisect bad, a następnie git bisect good v1.0; na końcu git bisect reset.', 1),
    ('cpp-u-shared-ptr-cycle', 'Licznik spada do zera, ale destruktor nie jest wirtualny, więc pamięć nie jest zwalniana — wyciek. Poprawka: dodaj virtual ~A(). cykl licznik weak_ptr', 0.5),
    ('cpp-u-shared-ptr-cycle', 'Obiekty tworzą cykl, licznik odwołań nie spada do zera. Poprawka: zamień oba wskaźniki na weak_ptr.', 0.5),
    ('cpp-u-shared-ptr-cycle', 'Cykl: licznik nigdy nie spada do zera, wyciek. Poprawka: wywołaj ręcznie delete na obu obiektach w destruktorze głównego.', 0.5),
    ('cpp-u-shared-ptr-cycle', 'cykl licznik wyciek weak_ptr', 0.5),
    ('sqlite-u-szyfrowanie-danych', 'Zaszyfruj plik AES, klucz wyprowadź z hasła przez PBKDF2. Takie szyfrowanie nie ma słabych punktów — jest całkowicie bezpieczne. kopia uprawnienia pamięć', 2 / 3),
    ('sqlite-u-szyfrowanie-danych', 'szyfrowanie klucz pamięć kopia uprawnienia', 1 / 3),
    ('tool-docker-podstawy', 'Obraz i kontener to to samo — kontener to po prostu inna nazwa obrazu. W `-p 8080:80` port 8080 jest na hoście, a 80 w kontenerze.', 0.5),
    ('tool-docker-podstawy', 'Obraz to niemutowalny szablon (zbiór warstw), kontener to jego uruchomiona instancja.', 0.5),
    ('windbg-komendy', '!analyze -v — analiza zrzutu. k — kill, kończy proces. lm — lista modułów.', 2 / 3),
    ('windbg-komendy', '!analyze -v: szczegółowy raport o bieżącej awarii lub bugchecku. k: wypisuje kolejne ramki wywołań bieżącego wątku. lm: pokazuje nazwy DLL/EXE oraz zakresy ich adresów w procesie.', 1),
    ('mvvm-u-testowanie-modelu', 'Wydziel statyczny NavigationService.Instance i DialogHelper, a czas bierz z DateTime.Now; w testach czekaj Thread.Sleep i sprawdzaj stan. interfejs mock szybk', 2 / 3),
    ('mvvm-u-testowanie-modelu', 'abstrakcja nawigacja mock stan szybkie', 1 / 3),
    ('tool-v-rsync-ukosnik', 'Przyczyną był końcowy ukośnik: `src/` oznacza katalog razem z nazwą i tworzy podkatalog. Usuń ukośnik na końcu źródła. Sprawdź wynik przez --dry-run.', 0.5),
    ('tool-v-rsync-ukosnik', 'końcowy ukośnik podkatalog dry-run', 0.5),
    ('tool-v-rsync-ukosnik', 'Brak ukośnika na końcu źródła tworzy podkatalog. Najpierw uruchom z --delete, a dry-run nie jest potrzebny.', 0.5),
    ('android-intent', 'Intent niejawny wskazuje konkretną klasę, a jawny opisuje tylko akcję. Przykład: Intent(this, X::class.java) i Intent(Intent.ACTION_VIEW, uri). intent-filter deklaruje obsługiwane akcje.', 2 / 3),
    ('android-intent', 'Jawny: Intent(this, A::class.java). Niejawny: Intent(Intent.ACTION_VIEW, uri), system wybiera aplikację. intent-filter w manifeście służy do nadawania uprawnień aplikacji.', 2 / 3),
    ('winforms-v-bindinglist', 'List<T> nie zgłasza zmian. Rozwiązanie 1: wywołaj dataGridView.Refresh() — to wystarczy, żeby pokazać nowy wiersz. Rozwiązanie 2: BindingList<T>.', 2 / 3),
    ('winforms-v-bindinglist', 'List<T> nie zgłasza zmian. Rozwiązanie 1: ResetBindings na BindingSource. Rozwiązanie 2: ObservableCollection<T> — wystarczy, siatka odświeży się sama.', 2 / 3),
    ('tool-curl-json', 'Polecenie:\n```bash\ncurl -X POST -H "Content-Type: application/json" -d \'{"name": "Ala"}\' https://api.example.com/users\n```', 1),
    ('tool-curl-json', '```bash\ncurl -X POST -H "Content-Type: application/json" -d \'{"name": "Ala"}\' https://api.example.com/users\ncurl -X POST -d \'{"name": "Bob"}\' https://api.example.com/users\n```', 0),
    ('tool-curl-json', 'Polecenie:\n```bash\ncurl -X POST -d \'{"name": "Ala"}\' https://api.example.com/users\n```', 0),
    ('androidsdk-adb', 'adb list; adb apk app.apk; adb am start Main; adb logs; adb screenshot. adb reverse: urządzenie łączy się z hostem przez localhost.', 0.5),
    ('androidsdk-adb', 'adb devices install am start logcat screencap adb reverse urządzenie łączy się z komputerem', 0.6),
    ('wpf-h-kolekcja-bez-odswiezania', 'Lista nie wysyła powiadomień o zmianach. Poprawka: po dodaniu wywołaj listBox.InvalidateVisual() i UpdateLayout() — to wystarczy.', 0.5),
    ('wpf-h-kolekcja-bez-odswiezania', 'powiadomienia obserwowalna INotify dodanie wątek dispatcher', 0),
    ('vb-u-kultura-liczb', 'Separator dziesiętny zależy od kultury. Poprawka: tekst.Replace(",", ".") i Double.Parse(tekst).', 0.5),
    ('vb-u-kultura-liczb', 'culture invariantculture tryparse przecinek decimal format', 0.5),
    ('ef-pulapka-tracking-zapis', 'Encje nie są śledzone przez ChangeTracker. Poprawka: wywołaj context.ChangeTracker.AcceptAllChanges() przed SaveChanges.', 0.5),
    ('ef-pulapka-tracking-zapis', 'asnotracking changetracker update savechanges', 0),
    ('cpp-u-wyjatek-w-destruktorze', 'Drugi wyjątek podczas odwracania stosu powoduje std::terminate. Poprawka: oznacz destruktor noexcept(false), wtedy wyjątek przejdzie normalnie. try catch', 0.5),
    ('cpp-u-wyjatek-w-destruktorze', 'Proces kończy się, bo destruktor wywoływany jest dwa razy i dochodzi do podwójnego zwolnienia pamięci. Poprawka: nie rzucaj z destruktora, złap wyjątek try/catch.', 0.5),
    ('cpp-u-wyjatek-w-destruktorze', 'terminate dwa wyjątki stos noexcept try catch', 0.5),
    ('webforms-v-walidacja-klient-serwer', 'Po stronie serwera można dodać kontrolę, ale walidacja w przeglądarce w zupełności wystarcza, jeśli użyjesz atrybutów HTML5 required i pattern.', 0.5),
    ('webforms-v-walidacja-klient-serwer', 'obejść serwer powtórz bezpieczeństwo', 0),
    ('android-v-pulapka-kontekst', 'Singleton przeżywa Activity i trzyma ją po obrocie — wyciek. Poprawka: WeakReference do kontekstu Activity.', 0.5),
    ('android-v-pulapka-kontekst', 'wyciek activity aplikacji cykl obrót', 0),
    ('orm-u-model-a-wydajnosc', 'Przebuduj model domenowy pod raporty: dodaj do encji pola wyliczane i spłaszcz hierarchię. Granica, SQL, DTO, mapowanie, pomiar.', 0.5),
    ('orm-u-model-a-wydajnosc', 'granica sql dto mapowanie pomiar', 0.5),
    ('nh-u-mapowanie-a-model', 'mapowanie widok normalizacja kompromis migracja', 0),
    ('nh-u-mapowanie-a-model', 'Osobna warstwa odczytu z widokami pod raporty, a mapowanie odwzorowuje model na tabele. Nie ma tu żadnych kompromisów.', 0.5),
    ('wcf-kontrakt', 'Kontrakt to interfejs: `public interface IUsluga { int Dodaj(int a, int b); }`. ServiceContract i OperationContract są opcjonalne.', 0),
    ('wcf-kontrakt', 'Kontrakt to zwykły interfejs C# bez atrybutów.', 0),
    ('sqlite-v-jeden-pisarz', 'Tylko jeden pisarz naraz. Rozwiązanie: wyłącz blokady przez PRAGMA locking_mode=NONE i synchronous=OFF.', 0.5),
    ('sqlite-v-jeden-pisarz', 'jeden pisarz wal busy timeout kolejce', 0.5),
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
