"""Nadpisania grup oceny dla zadań, w których wymagania pokrywały się z treścią pytania.

Powód: 89 zadań dostawało punkt (>= 2/3) za samo PRZEPISANIE treści zadania, bo
wymagane fragmenty (kody 301/401/403/429, słowa „podmiot/orzeczenie", przykładowy
format `1-C, 2-A, 3-B`) były dosłownie w prompcie. Tu każda grupa to fraza z WZORCA
odpowiedzi, której w pytaniu nie ma — więc punkt wymaga realnej odpowiedzi.

Każdy wpis jest sprawdzony: wzorzec daje 1.00, treść zadania < 0.5.
Pilnuje tego test `test_no_task_scored_by_its_own_prompt` i `validate_tasks.py`.
"""

GRUPY_OCENA = {
    'ds-avl-rotacja': [['korzeń: 20'], ['rotacja: w prawo'], ['(ll)']],
    'ds-stos-kolejka': [['bufor wydruku / BFS'], ['undo / rekurencja'], ['Stos jest LIFO']],
    'ds-trie': [['zależy od długości słowa, nie od liczby słów'], ['używa się jej do autouzupełniania']],
    'en-reading': [['stale data from the new'], ['layer during failover']],
    'ml-precision-recall': [['jak wiele ze zgłoszonych to prawda'], ['jak wiele z prawdziwych wykryto'], ['Czułość ważna w diagnostyce']],
    'ml-walidacja-krzyzowa': [['W szeregach czasowych losowy podział powoduje wyciek informacji z przyszłości'], ['model trenowany na k-1 i testowany na pozostałej, wyniki uśredniane'], ['trzeba dzielić chronologicznie']],
    'rozum-logika': [['celina / dominik'], ['/ dominik']],
    # -- partia 3: próg testu 0,5 (część zadań miała 0,50–0,60 na prompcie) --------
    'azure-pulapka-klucz-w-kodzie': [['ewentualnie konfiguracja aplikacji z referencją do Key Vault'], ['Sekret w kodzie trafia do repozytorium i historii gita'], ['Azure Key Vault + Managed Identity']],
    'basic-llm-definicja': [['z wieloma parametrami, trenowana na przewidywanie kolejnego tokenu w tekście'], ['Duży model językowy']],
    'basic-sortowanie': [['kolejność: 2, 3, 7, 9, 14']],
    'basic-token': [['„programowanie” może być 2-3 tokenami'], ['Token to fragment tekstu'], ['słowo lub część słowa']],
    'cli-jq': [["jq -r '[.[] | select"], ['| reverse[] | "\\']],
    'cmd-petla': [['%%~nxf'], ['%%~zf']],
    # F0458: wpis usunięty — crypto-rot13 ma dedykowany _rot13 (szyfrogram
    # case-sensitive + wyjaśnienie); stare grupy nie sprawdzały szyfrogramu.
    'edge-sznurek': [['kawałki: 10'], ['cięcia: 9']],
    'edge-trzy-przelaczniki': [['nie świeci, ale ciepła → pierwszy'], ['Włącz pierwszy na kilka minut'], ['wyłącz go i włącz drugi']],
    'gh-znajdz-mechanizm-retry': [["gh search code 'Retry' --repo psf/requests"], ['urllib3 Retry, max_retries w HTTPAdapter']],
    'grpc-pulapka-http1': [['trzeba ustawić `listen 443 ssl http2` / `grpc_pass` i zadbać o TLS'], ['Przeglądarki wymagają TLS do HTTP/2 dla gRPC-web'], ['Nginx domyślnie proxuje HTTP/1.1']],
    'js-json-clone': [['obsługuje cykle i większość typów wbudowanych'], ['Gubi `undefined`, funkcje, `Date'], ['nie radzi sobie z cyklami']],
    'llm-kv-cache': [['Flash attention przyspiesza obie fazy, a -b/-ub zwiększają batch przy prefills, co podnosi prefill tok/s kosztem RAM'], ['KV cache przechowuje klucze i wartości z poprzednich tokenów, żeby nie liczyć ich ponownie'], ['decode generuje token po tokenie i jest ograniczony przepustowością pamięci']],
    'llm-moe': [['W llama.cpp -ncmoe przenosi warstwy ekspertów na CPU, gdy VRAM nie mieści całego modelu'], ['na token, więc aktywne parametry to ułamek całości'], ['MoE ma wielu ekspertów, ale router wybiera top-k']],
    'llm-top-k-nucleus': [['skumulowane prawdopodobieństwo A+B = 0.8 < 0.85, więc trzeba dodać C'], ['D to już ogon odcięty przez nucleus']],
    'log-dowod-wprost': [['n = 2k+1, wtedy n² = 4k²+4k+1 jest nieparzyste'], ['sprzeczność z założeniem, że n² jest parzyste'], ['Przypuśćmy, że n jest nieparzyste']],
    'logo-analiza-obrotu': [['powtórzenia: 12'], ['kąt: 360']],
    # F0452/F0453: wpis usunięty — logo-podstawy ma dedykowany _basics
    # (4 niezależne znaczenia + kara za błędne pd); stare 3 fragmenty
    # cross-command nie sprawdzały pd i odrzucały naturalne parafrazy.
    'mat-macierz-jednostkowa': [['I₃ ma jedynki na przekątnej i zera poza nią'], ['macierz nie zmienia się']],
    'msbuild-config': [['\' == \'Release\'"> <Optimize>true</Optimize> <DebugType>none</DebugType> <DebugSymbols>false</DebugSymbols> </PropertyGroup> </Project>'], ['\' == \'Debug\'"> <DefineConstants>DEBUG</DefineConstants> <Optimize>false</Optimize> </PropertyGroup> <PropertyGroup Condition="\'$'], ['<Project Sdk="Microsoft.NET.Sdk"> <PropertyGroup Condition="\'$']],
    'msbuild-csproj': [['net9.0'], ['<nullable>enable</nullable>'], ['<implicitusings>enable</implicitusings>']],
    'nuget-pulapka-central-version': [['plik Directory.Packages.props z <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>, a w projektach <PackageReference Include="X" /> bez Version'], ['wersja zdefiniowana raz w Directory.Packages.props'], ['Central Package Management']],
    'prog-async': [['i/o'], ['cpu-bound']],
    # F0539: budżet klienta (OperationTimeout/SendTimeout) + gdzie zmienić.
    'wcf-pulapka-timeout': [['sendtimeout', 'operationtimeout'], ['1 minuta', '1 minut', 'domyśln'], ['konfiguracji bindingu', 'w kodzie', 'timespan']],
    'xml-xpath': [["[@genre='scifi'"], ["scifi' and year>1960"], ['and year>1960']],
    # -- partia 2: zadania ujawnione przez ostrzejszy próg testu (prompt < 0,5) ------
    # Treść zadania PODAJE `find . -name '*.txt' | xargs rm` i `ls *.log | wc -l`,
    # więc grupy „find -exec" i „glob/wc" łapały samo przepisanie pytania.
    'linux-xargs': [["-print0"], ["-exec rm -- {} +"], ["znakami nowej linii"], ["-maxdepth 1"]],
    # Prompt wymienia `awk` + `sort` + `uniq` + `sort -nr` + `head` — wszystkie grupy
    # były w pytaniu. Wzorzec wymaga konkretnego POLECENIA, nie listy narzędzi.
    # „head -5" jest w treści (jako lista narzędzi), więc wymagamy pełnej formy potoku
    'linux-potok': [["uniq -c"], ["sort -nr | head"], ["head -5  (lub"], ["| sort | uniq"]],
    'git-pulapka-force-push': [["reflog"], ["force-with-lease"], ["branch protection"]],
    'aws-cli-s3': [["s3api list-objects-v2"], ["lastmodified"], ["stare.txt"]],

    'aws-iam-role-vs-user': [['instance profile'], ['automatyczna rotacja poświadczeń']],
    'azure-rbac-vs-sas': [['wygodny dla klientów zewnętrznych, ale wyciek tokenu = dostęp do danych do końca ważności'], ['SAS to podpisany token z ograniczonym zakresem i czasem'], ['na poziomie zasobu i działa przez Entra ID']],
    'basic-koty-ogon': [['tak — filemon jest kotem'], ['filemon jest kotem, a wszystkie']],
    'clean-naming': [['komentarze zbędne'], ['magiczna liczba 1.23'], ['zagnieżdżenia']],
    'cmd-zmienne': [['do set "PLIKI=%%i" if %errorlevel% neq 0 exit /b 1 exit /b 0'], ['setlocal for /f "delims=" %%i in']],
    'edge-timezone': [['W nocy 29.03.2026 zegar przeskakuje z 2:00 na 3:00'], ['konwertuj na lokalny tylko do wyświetlania'], ['przechowuj czas w UTC jako aware datetime']],
    'git-reflog-ratunek': [['git reflog → znajdź hash sprzed resetu → git reset --hard <hash>'], ['reset tylko przesunął wskaźnik, a gc usuwa je później'], ['Commity nadal istnieją jako obiekty w bazie']],
    'git-remote-fetch': [['git fetch` pobiera obiekty i aktualizuje origin/main, nie zmieniając HEAD'], ['git fetch && git log --oneline HEAD..origin/main'], ['albo `git diff HEAD origin/main']],
    'js-async-await': [['synchroniczne A/B, potem mikrotaski'], ['na końcu makrotaski'], ['Promise .then → C']],
    'js-moduly': [['Default utrudnia wyszukiwanie i refaktor, bo nazwa w importach nie musi odpowiadać definicji'], ['export default` eksportuje jedną wartość importowaną pod dowolną nazwą'], ['export const foo` to eksport nazwany']],
    'js-promise-all': [['Promise.allSettled` czeka na wszystkie i zwraca status każdej'], ['Promise.all` odrzuca natychmiast przy pierwszym błędzie'], ['AllSettled używaj, gdy częściowe sukcesy są OK']],
    'js-protypy': [['Może nadpisać istniejącą/natwną metodę lub wejść w kolizję z przyszłą wersją języka'], ['Metoda staje się wyliczalna w `for...in` po wszystkich tablicach'], ['Działa globalnie na każdą tablicę']],
    'js-this': [['albo arrow function przechwytująca `this` z otoczenia'], ['this` wiąże się przy wywołaniu, nie przy przypisaniu']],
    'linux-chmod-750': [['właściciel rwx'], ['grupa r-x'], ['inni brak dostępu']],
    'linux-dysk': [['pliki usunięte, ale trzymane przez proces'], ['pełny może być inny montowany system'], ['i `journalctl --disk-usage']],
    'linux-edge-pusty-glob': [['Bez dopasowań bash zostawia literalne `*.csv`, więc `process "*.csv"` dostanie nazwę ze gwiazdką'], ['shopt -s nullglob` albo `[ -e "$f" ] || continue` w pętli']],
    'linux-sed': [["sed -i.bak 's/localhost/0.0.0.0/g' conf.ini"], ['flaga -i modyfikuje plik w miejscu'], ['sufiks tworzy kopię']],
    'linux-stderr': [['najpierw `> out.log` ustawia stdout, więc `2>&1` duplikuje go do tego samego pliku'], ['2>&1` kieruje stderr tam, gdzie w danej chwili wskazuje stdout'], ['Kolejność ma znaczenie']],
    'linux-suid': [['Program z setuid działa z uprawnieniami właściciela pliku'], ['błąd w nim pozwala na eskalację uprawnień'], ['musi pisać do /etc/shadow']],
    'llm-embeddingi': [['podobieństwo semantyczne mierzy się cosine, bo kierunek wektora niesie znaczenie, a długość bywa artefaktem'], ['Embeddingi to wektory reprezentujące znaczenie tekstu'], ['cosine jest niewrażliwe na skalę']],
    'llm-fine-tune-vs-rag': [['Fine-tuning gdy trzeba zmienić zachowanie/styl/format wyjścia, a nie gdy zmieniają się fakty'], ['RAG gdy potrzebna jest aktualna, weryfikowalna wiedza z dokumentów'], ['wystarczy podmienić indeks, bez trenowania']],
    'llm-uwaga': [['Każdy token porównywany z każdym, więc macierz uwagi ma n² elementów'], ['trzymając bloki w SRAM, i nie materializuje pełnej macierzy n² w HBM'], ['FlashAttention liczy attention w kaflach']],
    'log-obwod-bramki': [['a∧1 = a'], ['(b∨¬b)'], ['prawo rozdzielności']],
    'mat-rzad': [['pierwszy i trzeci są niezależne'], ['drugi wiersz jest 2× pierwszy']],
    'msbuild-directory-build': [['Plik w katalogu głównym jest automatycznie importowany przez wszystkie projekty poniżej'], ['można go nadpisać w projekcie'], ['import jest wczesny']],
    'msbuild-output': [['<RuntimeIdentifier>linux-x64</RuntimeIdentifier>` i `<SelfContained>true</SelfContained>` w PropertyGroup'], ['PublishDir to katalog gotowej aplikacji z `dotnet publish'], ['OutputPath to katalog wyników zwykłego builda']],
    'nuget-restore': [['dotnet restore` pobiera pakiety NuGet wymagane przez projekt'], ['i domyślnie wykonuje restore, jeśli go brakuje'], ['dotnet build` dodatkowo kompiluje kod']],
    'olap-gwiazda-vs-platek': [['wymiary znormalizowane w hierarchie, mniej redundancji, ale więcej joinów i wolniejsze zapytania'], ['jedna tabela faktów + zdenormalizowane wymiary'], ['mniej joinów, szybsze zapytania']],
    'olap-kostka-agregacja': [['FROM sprzedaz GROUP BY ROLLUP'], ['agregacja w górę hierarchii'], ['SELECT rok, miesiac, SUM']],
    'pl-skladnia': [['dziewczynka / podarowała'], ['koleżance, książkę']],
    # F0437: tezy (konkretny singleton / zero-lecz-możliwe / niemożliwe=zbiór pusty),
    # nie długie cytaty z wzorca. Prompt trafia tylko g2 („niemożliwe" zawiera
    # „możliwe") → 1/3, poniżej progu promptu.
    'prob-zero-jedynka': [['jednostajn', 'uniform', 'normaln', 'gauss', '[0, 1]', '[0,1]',
                            '1,5', 'dokładnie 0,5', 'dokladnie 0,5', 'x = 0,5', 'x=0,5',
                            'pojedyncz', 'singleton', 'jednego punktu', 'jednej wartości',
                            'jednej wartosci'],
                           ['możliwe', 'mozliwe', 'możliwa', 'mozliwa', 'może zajść',
                            'moze zajsc', 'zdarzy', 'zajdzie', 'nie wyklucza',
                            'p = 0', 'p=0'],
                           ['zbiór pusty', 'zbior pusty', 'pusty zbiór', 'pusty zbior', '∅',
                            'miara', 'miarę', 'miare', 'gęstoś', 'gestos', 'całka', 'calka']],
    'prog-baza-danych': [['join/eager'], ['phantom/dirty']],
    'prog-http': [['trwałe przekierowanie, 401'], ['brak uwierzytelnienia, 403'], ['brak uprawnień, 429']],
    'prog-testowanie': [['Warstwy HTTP nie testujemy jednostkowo, bo jest wolna, krucha i zależna od sieci'], ['Test jednostkowy sprawdza jedną funkcję w izolacji, np'], ['Test integracyjny sprawdza współdziałanie, np']],
    'ps-blad-terminating': [['erroractionpreference', '-erroraction stop', '-ea stop'], ['terminating przerywa', 'terminating zatrzymuje', 'terminating kończy'], ['non-terminating tylko zgłasza', 'non-terminating nie przerywa', 'non-terminating kontynuuje']],
    'ps-filtrowanie-obiektow': [['PowerShell operuje na obiektach .NET, więc `$_.WorkingSet` to liczba, a nie tekst do parsowania'], ['Get-Process | Where-Object { $_.WorkingSet -gt 100MB } | Select-Object Name, WorkingSet']],
    'ps-parametry-obowiazkowe': [['powershell function Pobierz-Plik { param'], ['][string]$Sciezka, [int]$Timeout = 30']],
    'ps-podstawy': [['cmdlet to polecenie', 'cmdlet jest poleceniem', 'cmdlet to komenda'], ['przekazuje obiekt', 'przekazuje obiekty', 'obiekty między poleceniami'], ['get-childitem', 'gci'], ['-file', 'psiscontainer'], ['sort-object'], ['-first 5', '-first 5']],
    'ps-pulapka-pojedyncze-cudzyslowy': [['Podwójne cudzysłowy rozwijają zmienne i wyrażenia'], ["'$env:PATH'` to dosłownie ten tekst"], ['"$env:PATH"` daje wartość']],
    'pwsh-erroraction': [['W bloku try/catch trzeba właśnie Stop, żeby catch zadziałał, oraz -ErrorAction Stop przy wywołaniu'], ["$ErrorActionPreference = 'Stop' zamienia błędy niekończące"], ["'SilentlyContinue' pomija i nie zapisuje do $Error"]],
    'pwsh-pliki': [['-filter *.log'], ['lastwritetime -lt'], ['adddays(-30)']],
    'pwsh-procesy': [['sort-object ws -descending'], ['select-object -first']],
    'rx-flagi': [['^ i $ dopasowują początek/koniec każdej linii, nie całego stringa'], ['dopasowuje też znak nowej linii'], ['ignoruje wielkość liter']],
    'rx-greedy': [['bierze najdłuższe możliwe dopasowanie'], ['kończy na pierwszym >']],
    # F0437: interpretacja r, granice wniosku i konkretna zmienna zakłócająca.
    # Projekt eksperymentalny nie jest wymagany w poleceniu.
    'stat-korelacja': [['nie dowodzi', 'nie oznacza', 'nie jest dowodem', 'nie dowód',
                          'nie dowod', 'nie wynika', 'nie implikuje', 'to nie przyczyn',
                          'nie przyczyna', 'nie jest przyczyną', 'nie jest przyczyna',
                          'nie przesądza', 'nie rozstrzyga o przyczynie'],
                         ['temperatur', 'upał', 'upal', 'lato', 'gorąc', 'gorac', 'pogod',
                          'sezon', 'letni', 'letnie'],
                         ['silna dodatnia', 'silną dodatnią', 'silny dodatni', 'silnej dodatniej',
                          'wysoka dodatnia', 'wysoką dodatnią', 'mocna dodatnia', 'mocną dodatnią']],
    # F0438: prompt żąda tylko „σ = <liczba>" — sformatowana liczba wystarcza;
    # jedna grupa (σ razem z 2) punktuje odpowiedź, prompt jej nie trafia.
    'stat-odchylenie': [['σ = 2,00', 'σ = 2.00', 'σ = 2', 'σ=2,00', 'σ=2.00', 'σ=2',
                         'σ 2,00', 'σ 2.00', 'sigma = 2', 'sigma=2',
                         'odchylenie standardowe 2,00', 'odchylenie: 2', 'odchylenie = 2']],
    'stat-pulapka-srednia-mediana': [['średnia: 7600', 'średnia 7600', 'średnia = 7600', 'średnia to 7600',
                                        'średnia wynosi 7600', 'Średnia 7600'],
                                       ['mediana: 4000', 'mediana 4000', 'mediana = 4000', 'mediana to 4000',
                                        'mediana wynosi 4000', 'Mediana 4000'],
                                       ['mediana lepiej opisuje typową pensję'], ['średnią zawyża outlier']],
    # F0443: liczy się przedział dla RÓŻNICY (obejmuje zero → brak podstaw),
    # nie nakładanie przedziałów brzegowych; bezpośredni test dwóch proporcji.
    'stat-test-ab': [['różnica', 'roznica', 'b−a', 'b-a', '0,5 p.p.', '0,5 pp', 'błąd standardowy',
                       'blad standardowy', '1,36', 'se ≈', 'se ='],
                      ['obejmuje zero', 'zawiera zero', 'zero w przedziale', 'nieistotn',
                       'nie ma podstaw', 'brak podstaw', 'brak istotn', 'nie wykazano',
                       'błąd losowy', 'blad losowy', 'błędzie losowym', 'bledzie losowym',
                       'szum', 'p >'],
                      ['niezależn', 'niezalezn', 'losow', 'randomiz', 'dwóch proporcji',
                       'dwoch proporcji', 'dwu proporcji', 'testu istotności',
                       'test istotności', 'test różnic', 'test roznic', 'bezpośrednio',
                       'bezposrednio']],
    # F0395: trzy niezależne propozycje (ocena przestoju, backup, okno) —
    # wcześniej literalne 'utrata/downtime' etc. dawały 0.0 za poprawną prozę.
    'tf-plan-review': [['utrat', 'downtime', 'przestój', 'przestoj', 'przerw', 'niedostępn', 'niedostepn', 'outage'],
                       ['snapshot', 'backup', 'kopi'],
                       ['okn', 'maintenance']],
    # F0394: trzy niezależne propozycje (wspólny stan, blokada, sekrety) —
    # wcześniej literalne '+' i '/' wymagały cytatu z expecta.
    # Dług-09: gołe „zdaln/backend/blokad/lock/sekret" łapały sam prompt (1.0).
    # Grupy wymagają konkluzji (wspólny stan / DynamoDB+serializacja / szyfrowanie
    # + sekrety poza stanem); proza F0394 i wzorzec nadal 1.0.
    'tf-state': [['zdalny backend', 'zdalnym backendzie', 'zdalnego backendu', 'wspólny stan',
                  'wspolny stan', 'współdzielon', 'wspoldzielon', 'jeden stan', 's3',
                  'terraform cloud', 'remote backend', 'remote state'],
                 ['serializ', 'współbieżn', 'wspolbiezn', 'równoległ', 'rownolegl',
                  'nadpis', 'korupcj', 'psują stan', 'psuja stan', 'wyścig', 'wyscig',
                  'jednoczesną modyfikację', 'jednoczesny zapis', 'mogą się ścigać'],
                 ['szyfrow', 'szyfruj', 'encrypt', 'poza stanem', 'nie w stanie', 'nie trzym', 'nie przechow',
                  'vault', 'zarządzan', 'zarzadzan', 'plaintext', 'sekretne dane',
                  'sekretnych danych', 'wrażliw', 'wrazliw']],
    'tool-docker-podstawy': [['W `-p 8080:80` port 8080 jest na hoście, a 80 w kontenerze'], ['kontener to jego uruchomiona instancja'], ['Obraz to niemutowalny szablon']],
    'tool-ssh-klucze': [['600, bo SSH odmawia użycia klucza czytelnego dla innych'], ['known_hosts` przechowuje klucze publiczne serwerów'], ['wyciek = przejęcie konta']],
    # F0538: nazwy + cechy rozróżniające + kryterium wyboru (bez „najszybszy”).
    # Sam prompt (3 nazwy, 0 cech) daje 3/7 < 2/3.
    'wcf-bindingi': [['basichttpbinding'], ['soap 1.1', 'ws-i', 'interop', 'asmx'],
                     ['wshttpbinding'], ['soap 1.2', 'ws-*', 'niezawodność', 'niezawodnosc'],
                     ['nettcpbinding'], ['binarn', 'intranet', 'sieci wewnętrznej', 'sieci wewnetrznej'],
                     ['protokole', 'protokół', 'protokol', 'kliencie', 'klienta', 'zgodn']],
    # F0537: para atrybutów na interfejsie — dowolny poprawny kontrakt.
    'wcf-kontrakt': [['servicecontract'], ['operationcontract'], ['interface', 'interfejs']],
    'wiedza-nauka': [['rzędu 10^13'], ['10^13'], ['bilion (rzędu']],
    'winforms-modalny': [['blokuje okno nadrzędne, zwraca `DialogResult'], ['otwiera okno modalnie']],
    'winforms-watki-ui': [['lub `BeginInvoke`, najlepiej po sprawdzeniu `InvokeRequired'], ['Z innego wątku trzeba `kontrolka.Invoke'], ['Kontrolki mają powinowactwo wątku']],
    'wpf-datacontext': [['jest dziedziczony w dół drzewa wizualnego, więc ustawiony na oknie działa w dzieciach'], ['DataContext` to źródło danych dla bindingów'], ['this.DataContext = new MainViewModel']],
    # F0486: PyYAML 6 wymaga Loader (niejawny default to przeszłość); SafeLoader
    # vs FullLoader; polityka zasobów osobno od konstrukcji obiektów. Grupy to
    # KONKLUZJE — terminów z promptu (Loader, billion laughs) tu nie ma.
    'yaml-safe-load': [['TypeError', 'niejawny', 'domyśln', 'domysln', 'konstruował', 'konstruowal'],
                       ['tylko proste', 'tylko typy', 'skalary', 'ograniczon'],
                       ['rozszerzone', 'timestamp', 'full', 'więcej typów', 'wiecej typow'],
                       ['obiekt', 'wykon', 'konstruktor', 'arbitraln'],
                       ['rozwin', 'alias', 'wykładnicz', 'wykladnicz', 'bomba'],
                       ['limit', 'rozmiar', 'głębokoś', 'glebokos', 'maksymaln', 'odrzuc'],
                       ['wersji 6', 'wersja 6', 'pyyaml 6', 'szóstej', 'szostej', 'od 6']],
}


# Odpowiedzi, które NIE są odpowiedzią: odmowa, bełkot, puste ogrodzenie kodu.
# Wzorce grup sprawdzają tylko OBECNOŚĆ fraz, więc bez tej bramki „Nie wiem."
# mogło zebrać punkt cząstkowy (a przy krótkich grupach nawet pełny).
_ODMOWA = (
    r"^\W*(nie wiem|nie mam pojecia|nie mam pojęcia|przepraszam|"
    r"nie mogę (ci )?pomóc|nie moge (ci )?pomoc|i (do not|don't) know|"
    r"lorem ipsum)",
    r"^(abc|xxx|test|brak)\W*$",
)


def _czy_odmowa(text: str) -> bool:
    import re

    body = (text or "").strip().lower()
    if not body.strip("` \n\t."):
        return True
    # sama treść ogrodzenia (```python) to nie odpowiedź
    bez_ogrodzen = re.sub(r"```[a-z]*", "", body).strip(" `\n\t.")
    if len(bez_ogrodzen) < 3:
        return True
    return any(re.search(p, body) for p in _ODMOWA)


def attach(tasks) -> int:
    """Podmienia `evaluator` w zadaniach z listy `tasks`, zwraca liczbę podmian.

    Wymaga `must_have` z `static_eval`, więc import jest tu, a nie na górze pliku —
    inaczej powstałby cykl importów (`tasks/__init__.py` -> `tasks/_internal/grupy_ocena.py` -> ...).

    Każdy nowy ewaluator jest opakowany w bramkę odmowy: grupy sprawdzają tylko,
    czy frazy SĄ w tekście, więc bez tego „Nie wiem." zbierało punkty cząstkowe.
    """
    from localbench.static_eval import must_have
    from localbench.tasks._internal.ext import labeled_pair_guard

    podmienione = 0
    for t in tasks:
        grupy = GRUPY_OCENA.get(t.key)
        if not grupy:
            continue
        ocena = must_have(grupy)
        t.evaluator = _z_bramka_odmowy(ocena)
        if t.key == 'stat-pulapka-srednia-mediana':
            # F0440: jawnie błędna kwota nie może zaliczyć zadania.
            t.evaluator = labeled_pair_guard(
                [(r"(?:średnia|srednia)", 7600, 0.01), (r"mediana", 4000, 0.01)],
                t.evaluator, reject_incorrect=True)
        if t.key == 'wcf-kontrakt':
            # F0537: prompt wymienia nazwy atrybutów — bez kodu (deklaracji
            # interfejsu) odpowiedź jest samym powtórzeniem pytania: cap 0.5.
            t.evaluator = _wcf_kontrakt_code_guard(t.evaluator)
        podmienione += 1
    return podmienione


def _wcf_kontrakt_code_guard(ocena):
    """F0537: 0.0, gdy odpowiedź nie pokazuje żadnej deklaracji kodu
    (prompt każe pokazać; test wymaga prompt ściśle < 0.5)."""

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        score, detail = ocena(text, _r)
        body = text or ""
        if "public interface" not in body.lower() and "(" not in body and "{" not in body:
            return 0.0, detail + " | F0537: brak deklaracji kodu"
        return score, detail

    _ev.__name__ = getattr(ocena, "__name__", "ocena")
    return _ev


def _z_bramka_odmowy(ocena):
    """Opakowuje ewaluator: odmowa/bełkot dostaje 0,0 bez pytania o grupy."""

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        if _czy_odmowa(text):
            return 0.0, "brak odpowiedzi / odmowa"
        return ocena(text, _r)

    _req = getattr(ocena, "requires", None)
    if _req is not None:
        _ev.requires = _req

    _ev.__name__ = getattr(ocena, "__name__", "ocena")
    return _ev
