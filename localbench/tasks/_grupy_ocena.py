"""Nadpisania grup oceny dla zadań, w których wymagania pokrywały się z treścią pytania.

Powód: 89 zadań dostawało punkt (>= 2/3) za samo PRZEPISANIE treści zadania, bo
wymagane fragmenty (kody 301/401/403/429, słowa „podmiot/orzeczenie", przykładowy
format `1-C, 2-A, 3-B`) były dosłownie w prompcie. Tu każda grupa to fraza z WZORCA
odpowiedzi, której w pytaniu nie ma — więc punkt wymaga realnej odpowiedzi.

Każdy wpis jest sprawdzony: wzorzec daje 1.00, treść zadania < 0.5.
Pilnuje tego test `test_no_task_scored_by_its_own_prompt` i `validate_tasks.py`.
"""

GRUPY_OCENA = {
    # -- partia 3: próg testu 0,5 (część zadań miała 0,50–0,60 na prompcie) --------
    'alg-onp': [['1) 35'], ['2) 6']],
    'azure-pulapka-klucz-w-kodzie': [['ewentualnie konfiguracja aplikacji z referencją do Key Vault'], ['Sekret w kodzie trafia do repozytorium i historii gita'], ['Azure Key Vault + Managed Identity']],
    'basic-llm-definicja': [['z wieloma parametrami, trenowana na przewidywanie kolejnego tokenu w tekście'], ['Duży model językowy']],
    'basic-sortowanie': [['kolejność: 2, 3, 7, 9, 14']],
    'basic-token': [['„programowanie” może być 2-3 tokenami'], ['Token to fragment tekstu'], ['słowo lub część słowa']],
    'cli-jq': [["jq -r '[.[] | select"], ['| reverse[] | "\\']],
    'cmd-petla': [['%%~nxf'], ['%%~zf']],
    'crypto-rot13': [['to tylko podstawienie bez klucza'], ['więc nie daje żadnej poufności']],
    'ds-avl-rotacja': [['korzeń: 20'], ['rotacja: w prawo'], ['(ll)']],
    'edge-sznurek': [['kawałki: 10'], ['cięcia: 9']],
    'edge-trzy-przelaczniki': [['nie świeci, ale ciepła → pierwszy'], ['Włącz pierwszy na kilka minut'], ['wyłącz go i włącz drugi']],
    'en-grammar-tense': [['she has gone'], ['has gone']],
    'gh-znajdz-mechanizm-retry': [["gh search code 'Retry' --repo psf/requests"], ['urllib3 Retry, max_retries w HTTPAdapter']],
    'grpc-pulapka-http1': [['trzeba ustawić `listen 443 ssl http2` / `grpc_pass` i zadbać o TLS'], ['Przeglądarki wymagają TLS do HTTP/2 dla gRPC-web'], ['Nginx domyślnie proxuje HTTP/1.1']],
    'js-json-clone': [['obsługuje cykle i większość typów wbudowanych'], ['Gubi `undefined`, funkcje, `Date'], ['nie radzi sobie z cyklami']],
    'llm-kv-cache': [['Flash attention przyspiesza obie fazy, a -b/-ub zwiększają batch przy prefills, co podnosi prefill tok/s kosztem RAM'], ['KV cache przechowuje klucze i wartości z poprzednich tokenów, żeby nie liczyć ich ponownie'], ['decode generuje token po tokenie i jest ograniczony przepustowością pamięci']],
    'llm-moe': [['W llama.cpp -ncmoe przenosi warstwy ekspertów na CPU, gdy VRAM nie mieści całego modelu'], ['na token, więc aktywne parametry to ułamek całości'], ['MoE ma wielu ekspertów, ale router wybiera top-k']],
    'llm-top-k-nucleus': [['skumulowane prawdopodobieństwo A+B = 0.8 < 0.85, więc trzeba dodać C'], ['D to już ogon odcięty przez nucleus']],
    'log-dowod-wprost': [['n = 2k+1, wtedy n² = 4k²+4k+1 jest nieparzyste'], ['sprzeczność z założeniem, że n² jest parzyste'], ['Przypuśćmy, że n jest nieparzyste']],
    'logika-blad-wnioskowania': [['afirmacja następnika'], ['odwrócenie implikacji']],
    'logika-planowanie': [['w wiadrze 5 l zostają 2 l napełnij'], ['w wiadrze 5 l zostaje 4 l']],
    'logo-analiza-obrotu': [['powtórzenia: 12'], ['kąt: 360']],
    'logo-podstawy': [['żółw idzie 50 kroków do przodu, `rt 90'], ['obrót w prawo o 90°, `pu'], ['pióro do góry']],
    'mat-macierz-jednostkowa': [['I₃ ma jedynki na przekątnej i zera poza nią'], ['macierz nie zmienia się']],
    'msbuild-config': [['\' == \'Release\'"> <Optimize>true</Optimize> <DebugType>none</DebugType> <DebugSymbols>false</DebugSymbols> </PropertyGroup> </Project>'], ['\' == \'Debug\'"> <DefineConstants>DEBUG</DefineConstants> <Optimize>false</Optimize> </PropertyGroup> <PropertyGroup Condition="\'$'], ['<Project Sdk="Microsoft.NET.Sdk"> <PropertyGroup Condition="\'$']],
    'msbuild-csproj': [['net9.0'], ['<nullable>enable</nullable>'], ['<implicitusings>enable</implicitusings>']],
    'nuget-pulapka-central-version': [['plik Directory.Packages.props z <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>, a w projektach <PackageReference Include="X" /> bez Version'], ['wersja zdefiniowana raz w Directory.Packages.props'], ['Central Package Management']],
    'prog-async': [['i/o'], ['cpu-bound']],
    'wcf-pulapka-timeout': [['Zwiększ je w konfiguracji bindingu albo w kodzie `binding.SendTimeout = TimeSpan.FromMinutes'], ['SendTimeout/ReceiveTimeout, 1 minuta'], ['Domyślne timeouty w bindingu']],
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
    'azure-funkcja-trigger': [['-> func.HttpResponse`, zwrot `func.HttpResponse'], ['function.json` z "type"']],
    'azure-rbac-vs-sas': [['wygodny dla klientów zewnętrznych, ale wyciek tokenu = dostęp do danych do końca ważności'], ['SAS to podpisany token z ograniczonym zakresem i czasem'], ['na poziomie zasobu i działa przez Entra ID']],
    'basic-koty-ogon': [['tak — filemon jest kotem'], ['filemon jest kotem, a wszystkie']],
    'clean-naming': [['komentarze zbędne'], ['magiczna liczba 1.23'], ['zagnieżdżenia']],
    'cmd-zmienne': [['do set "PLIKI=%%i" if %errorlevel% neq 0 exit /b 1 exit /b 0'], ['setlocal for /f "delims=" %%i in']],
    'dane-interpretacja': [['Nie ma podstaw do uznania B za lepsze, bo różnica nie osiąga progu istotności statystycznej'], ['potrzeba większa próba, aby wykryć tak mały efekt'], ['p = 0,15 > 0,05']],
    'ds-stos-kolejka': [['bufor wydruku / BFS'], ['undo / rekurencja'], ['Stos jest LIFO']],
    'ds-trie': [['zależy od długości słowa, nie od liczby słów'], ['używa się jej do autouzupełniania']],
    'edge-timezone': [['W nocy 29.03.2026 zegar przeskakuje z 2:00 na 3:00'], ['konwertuj na lokalny tylko do wyświetlania'], ['przechowuj czas w UTC jako aware datetime']],
    'en-reading': [['stale data from the new'], ['layer during failover']],
    'git-reflog-ratunek': [['git reflog → znajdź hash sprzed resetu → git reset --hard <hash>'], ['reset tylko przesunął wskaźnik, a gc usuwa je później'], ['Commity nadal istnieją jako obiekty w bazie']],
    'git-remote-fetch': [['git fetch` pobiera obiekty i aktualizuje origin/main, nie zmieniając HEAD'], ['git fetch && git log --oneline HEAD..origin/main'], ['albo `git diff HEAD origin/main']],
    'hurtownia-etl-vs-elt': [['możliwe dzięki taniej i skalowalnej mocy chmury oraz elastycznemu schematowi'], ['dane czyszczone po drodze, do hurtowni trafiają już gotowe'], ['ładuj surowe dane do hurtowni i transformuj w niej']],
    'js-async-await': [['synchroniczne A/B, potem mikrotaski'], ['na końcu makrotaski'], ['Promise .then → C']],
    'js-moduly': [['Default utrudnia wyszukiwanie i refaktor, bo nazwa w importach nie musi odpowiadać definicji'], ['export default` eksportuje jedną wartość importowaną pod dowolną nazwą'], ['export const foo` to eksport nazwany']],
    'js-promise-all': [['Promise.allSettled` czeka na wszystkie i zwraca status każdej'], ['Promise.all` odrzuca natychmiast przy pierwszym błędzie'], ['AllSettled używaj, gdy częściowe sukcesy są OK']],
    'js-protypy': [['Może nadpisać istniejącą/natwną metodę lub wejść w kolizję z przyszłą wersją języka'], ['Metoda staje się wyliczalna w `for...in` po wszystkich tablicach'], ['Działa globalnie na każdą tablicę']],
    'js-this': [['albo arrow function przechwytująca `this` z otoczenia'], ['this` wiąże się przy wywołaniu, nie przy przypisaniu']],
    'linux-chmod-750': [['właściciel rwx'], ['grupa r-x'], ['inni brak dostępu']],
    'linux-df-du': [['df -h` pokazuje zajętość systemów plików'], ['a `du -sh` rozmiar katalogów/plików']],
    'linux-dysk': [['pliki usunięte, ale trzymane przez proces'], ['pełny może być inny montowany system'], ['i `journalctl --disk-usage']],
    'linux-edge-exit-code': [['set -o pipefail` zwraca kod pierwszego niezerowego polecenia w potoku'], ['W połączeniu z `set -e` skrypt przerwie się przy błędzie'], ['Domyślnie status potoku to kod ostatniego polecenia']],
    'linux-edge-pusty-glob': [['Bez dopasowań bash zostawia literalne `*.csv`, więc `process "*.csv"` dostanie nazwę ze gwiazdką'], ['shopt -s nullglob` albo `[ -e "$f" ] || continue` w pętli']],
    'linux-sed': [["sed -i.bak 's/localhost/0.0.0.0/g' conf.ini"], ['flaga -i modyfikuje plik w miejscu'], ['sufiks tworzy kopię']],
    'linux-stderr': [['najpierw `> out.log` ustawia stdout, więc `2>&1` duplikuje go do tego samego pliku'], ['2>&1` kieruje stderr tam, gdzie w danej chwili wskazuje stdout'], ['Kolejność ma znaczenie']],
    'linux-suid': [['Program z setuid działa z uprawnieniami właściciela pliku'], ['błąd w nim pozwala na eskalację uprawnień'], ['musi pisać do /etc/shadow']],
    'llm-embeddingi': [['podobieństwo semantyczne mierzy się cosine, bo kierunek wektora niesie znaczenie, a długość bywa artefaktem'], ['Embeddingi to wektory reprezentujące znaczenie tekstu'], ['cosine jest niewrażliwe na skalę']],
    'llm-fine-tune-vs-rag': [['Fine-tuning gdy trzeba zmienić zachowanie/styl/format wyjścia, a nie gdy zmieniają się fakty'], ['RAG gdy potrzebna jest aktualna, weryfikowalna wiedza z dokumentów'], ['wystarczy podmienić indeks, bez trenowania']],
    'llm-rozmiar-vs-jakosc': [['parametry dają większe zdolności niż precyzja, a Q4 dla 7B mieści się w ~4 GB'], ['wybór zależy od budżetu czasu, ale domyślnie 7B Q4 daje lepszą jakość'], ['3B Q8 jest szybszy, ale słabszy merytorycznie']],
    'llm-uwaga': [['Każdy token porównywany z każdym, więc macierz uwagi ma n² elementów'], ['trzymając bloki w SRAM, i nie materializuje pełnej macierzy n² w HBM'], ['FlashAttention liczy attention w kaflach']],
    'log-obwod-bramki': [['a∧1 = a'], ['(b∨¬b)'], ['prawo rozdzielności']],
    'log-paradoks-stos': [['Błąd polega na założeniu, że istnieje ostra granica między „stosem” a „kilkoma ziarnami”'], ['sorites, logika rozmyta/fuzzy'], ['predykat jest nieostry']],
    'mat-ciag-geometryczny': [['q³ = 8'], ['6·q³ = 48']],
    'mat-rzad': [['pierwszy i trzeci są niezależne'], ['drugi wiersz jest 2× pierwszy']],
    'mat-zaokraglanie': [['nie jest dokładnie reprezentowalne'], ['wypada odrobinę poniżej'], ['decimal.decimal']],
    'ml-precision-recall': [['jak wiele ze zgłoszonych to prawda'], ['jak wiele z prawdziwych wykryto'], ['Czułość ważna w diagnostyce']],
    'ml-walidacja-krzyzowa': [['W szeregach czasowych losowy podział powoduje wyciek informacji z przyszłości'], ['model trenowany na k-1 i testowany na pozostałej, wyniki uśredniane'], ['trzeba dzielić chronologicznie']],
    'msbuild-directory-build': [['Plik w katalogu głównym jest automatycznie importowany przez wszystkie projekty poniżej'], ['można go nadpisać w projekcie'], ['import jest wczesny']],
    'msbuild-output': [['<RuntimeIdentifier>linux-x64</RuntimeIdentifier>` i `<SelfContained>true</SelfContained>` w PropertyGroup'], ['PublishDir to katalog gotowej aplikacji z `dotnet publish'], ['OutputPath to katalog wyników zwykłego builda']],
    'nuget-restore': [['dotnet restore` pobiera pakiety NuGet wymagane przez projekt'], ['i domyślnie wykonuje restore, jeśli go brakuje'], ['dotnet build` dodatkowo kompiluje kod']],
    'olap-gwiazda-vs-platek': [['wymiary znormalizowane w hierarchie, mniej redundancji, ale więcej joinów i wolniejsze zapytania'], ['jedna tabela faktów + zdenormalizowane wymiary'], ['mniej joinów, szybsze zapytania']],
    'olap-kostka-agregacja': [['FROM sprzedaz GROUP BY ROLLUP'], ['agregacja w górę hierarchii'], ['SELECT rok, miesiac, SUM']],
    'pl-skladnia': [['dziewczynka / podarowała'], ['koleżance, książkę']],
    'prob-zero-jedynka': [['odpowiada prawdopodobienstwo 0, a zdarzenie jest możliwe'], ['„niemożliwe” to zbiór pusty, p = 0 opisuje miarę'], ['w rozkładzie ciągłym każdej konkretnej wartości']],
    'prog-baza-danych': [['join/eager'], ['phantom/dirty']],
    'prog-http': [['trwałe przekierowanie, 401'], ['brak uwierzytelnienia, 403'], ['brak uprawnień, 429']],
    'prog-testowanie': [['Warstwy HTTP nie testujemy jednostkowo, bo jest wolna, krucha i zależna od sieci'], ['Test jednostkowy sprawdza jedną funkcję w izolacji, np'], ['Test integracyjny sprawdza współdziałanie, np']],
    'ps-blad-terminating': [["Zatrzymanie wymusza `$ErrorActionPreference = 'Stop'` albo `-ErrorAction Stop` / blok `try { } catch { }"], ['Błąd terminating przerywa bieżący potok/skrypt, non-terminating tylko zgłasza i leci dalej']],
    'ps-filtrowanie-obiektow': [['PowerShell operuje na obiektach .NET, więc `$_.WorkingSet` to liczba, a nie tekst do parsowania'], ['Get-Process | Where-Object { $_.WorkingSet -gt 100MB } | Select-Object Name, WorkingSet']],
    'ps-parametry-obowiazkowe': [['powershell function Pobierz-Plik { param'], ['][string]$Sciezka, [int]$Timeout = 30']],
    'ps-podstawy': [['Get-ChildItem | Sort-Object Length -Descending | Select-Object -First 5'], ['Potok `|` przekazuje obiekt wyjściowy do następnego polecenia, np'], ['Cmdlet to polecenie PowerShell']],
    'ps-pulapka-pojedyncze-cudzyslowy': [['Podwójne cudzysłowy rozwijają zmienne i wyrażenia'], ["'$env:PATH'` to dosłownie ten tekst"], ['"$env:PATH"` daje wartość']],
    'pwsh-erroraction': [['W bloku try/catch trzeba właśnie Stop, żeby catch zadziałał, oraz -ErrorAction Stop przy wywołaniu'], ["$ErrorActionPreference = 'Stop' zamienia błędy niekończące"], ["'SilentlyContinue' pomija i nie zapisuje do $Error"]],
    'pwsh-pliki': [['-filter *.log'], ['lastwritetime -lt'], ['adddays(-30)']],
    'pwsh-procesy': [['sort-object ws -descending'], ['select-object -first']],
    'rozum-logika': [['celina / dominik'], ['/ dominik']],
    'rx-flagi': [['^ i $ dopasowują początek/koniec każdej linii, nie całego stringa'], ['dopasowuje też znak nowej linii'], ['ignoruje wielkość liter']],
    'rx-greedy': [['bierze najdłuższe możliwe dopasowanie'], ['kończy na pierwszym >']],
    'stat-korelacja': [['Potrzebny eksperyment/randomizacja, by wnioskować o przyczynie'], ['Wysoka korelacja nie dowodzi przyczynowości'], ['więcej lodów i więcej kąpieli']],
    'stat-odchylenie': [['suma kwadratów odchyleń 32'], ['/8 = 4'], ['√4 = 2']],
    'stat-pulapka-srednia-mediana': [['mediana lepiej opisuje typową pensję'], ['średnią zawyża outlier']],
    'stat-test-ab': [['Trzeba testu istotności i większej próby, by mówić o przewadze'], ['mieści się w błędzie losowym przy n = 1000/próg'], ['przedziały ufności się nakładają']],
    'tf-plan-review': [['utrata/downtime'], ['snapshot przed'], ['okno serwisowe']],
    'tf-state': [['+ szyfrowanie/sekretne dane nie w stanie'], ['zdalny backend + locking']],
    'tool-docker-podstawy': [['W `-p 8080:80` port 8080 jest na hoście, a 80 w kontenerze'], ['kontener to jego uruchomiona instancja'], ['Obraz to niemutowalny szablon']],
    'tool-ssh-klucze': [['600, bo SSH odmawia użycia klucza czytelnego dla innych'], ['known_hosts` przechowuje klucze publiczne serwerów'], ['wyciek = przejęcie konta']],
    'vec-wymiar-przestrzeni': [['det = 1'], ['wektory są liniowo niezależne']],
    'wcf-bindingi': [['zgodność z ASMX/WS-I Basic Profile, SOAP 1.1, brak zaawansowanego bezpieczeństwa'], ['binarny po TCP, najszybszy, tylko w sieci wewnętrznej'], ['WS-*, niezawodność i bezpieczeństwo, SOAP 1.2']],
    'wcf-kontrakt': [['[ServiceContract]` na interfejsie opisuje serwis, `[OperationContract]` na metodach oznacza operacje wystawione klientom'], ['[ServiceContract] public interface IUsluga { [OperationContract] int Dodaj'], ['int a, int b']],
    'wiedza-nauka': [['rzędu 10^13'], ['10^13'], ['bilion (rzędu']],
    'windbg-access-violation': [['sprawdzenie rejestru/argumentu, który jest NULL'], ['typ wyjątku i podejrzany moduł'], ['najczęstsza przyczyna AV']],
    'windbg-callstack': [['reload` ustawia serwer symboli Microsoftu'], ['Brak symboli = adresy bez nazw funkcji'], ['k` / `kb` / `kv']],
    'windbg-komendy': [['lista załadowanych modułów z adresami'], ['automatyczna analiza zrzutu']],
    'windbg-pulapka-symbole': [['Bez PDB debugger pokazuje tylko adresy zamiast nazw funkcji, więc stos jest nieczytelny, a `!analyze` może wskazać zły moduł'], ['Trzeba ustawić ścieżkę symboli i zrobić `.reload']],
    'winforms-modalny': [['blokuje okno nadrzędne, zwraca `DialogResult'], ['otwiera okno modalnie']],
    'winforms-watki-ui': [['lub `BeginInvoke`, najlepiej po sprawdzeniu `InvokeRequired'], ['Z innego wątku trzeba `kontrolka.Invoke'], ['Kontrolki mają powinowactwo wątku']],
    'wpf-datacontext': [['jest dziedziczony w dół drzewa wizualnego, więc ustawiony na oknie działa w dzieciach'], ['DataContext` to źródło danych dla bindingów'], ['this.DataContext = new MainViewModel']],
    'yaml-safe-load': [['yaml.load może tworzyć obiekty Pythona'], ['billion laughs = rozwinięcie aliasów'], ['safe_load = tylko typy']],
    'zagadka-wiezniowie': [['czarny (na podstawie'], ['milczenia b i c']],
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
    inaczej powstałby cykl importów (`tasks/__init__.py` -> `_grupy_ocena` -> ...).

    Każdy nowy ewaluator jest opakowany w bramkę odmowy: grupy sprawdzają tylko,
    czy frazy SĄ w tekście, więc bez tego „Nie wiem." zbierało punkty cząstkowe.
    """
    from ..static_eval import must_have

    podmienione = 0
    for t in tasks:
        grupy = GRUPY_OCENA.get(t.key)
        if not grupy:
            continue
        ocena = must_have(grupy)
        t.evaluator = _z_bramka_odmowy(ocena)
        podmienione += 1
    return podmienione


def _z_bramka_odmowy(ocena):
    """Opakowuje ewaluator: odmowa/bełkot dostaje 0,0 bez pytania o grupy."""

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        if _czy_odmowa(text):
            return 0.0, "brak odpowiedzi / odmowa"
        return ocena(text, _r)

    _ev.__name__ = getattr(ocena, "__name__", "ocena")
    return _ev
