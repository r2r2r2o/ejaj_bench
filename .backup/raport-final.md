# Benchmark lokalnych modeli LLM (llama.cpp / CPU)

**Data pomiaru:** ? → ?  
**Warstwy:** quality, speed  
**Harness:** localbench   

> Wyniki dotyczą **tej konkretnej maszyny, kwantyzacji i konfiguracji serwera**. Liczby tok/s nie są uniwersalne; jakość jest powtarzalna (temperature 0, stały seed).

## 1. Tabela zbiorcza

| # | Model | Jakość | mini-SWE | decode tok/s | prefill tok/s | TTFT | Czas całkowity | Start serwera | Status | Kod+debug+C# | PL+EN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **qwen2.5-1.5b-instruct-q4** | 49.3% | - | - | - | - | 21.1 min | - | ✅ | 51.3% | — (brak zadań) |

> **Punktacja:** próg 50% — zadanie z oceną jednostkową poniżej 50% liczy się jako **0 punktów**.
> Surowa suma (bez progu) dawała 51,6%; po progu **49,3%**. Różnica to 8 zadań
> w przedziale 1–49%, które wnosiły 2,65 pkt.

## 2. Werdykt

- **Najlepsza jakość ogólna:** `qwen2.5-1.5b-instruct-q4` — 49.3% (55.7/113 pkt)
- **Najlepszy w kompetencjach programistycznych** (kod, debug, dane, C#): `qwen2.5-1.5b-instruct-q4` — 51.3% z 90 zadań

## 3. Wydajność (pomiary serwera llama.cpp)

Wartości pochodzą z obiektu `timings` zwracanego przez `llama-server`, czyli są liczone po stronie silnika (bez narzutu HTTP). Każdy wariant to mediana z serii powtórzeń po rozgrzewce.

_Warstwa wydajności nie była uruchamiana._

## 4. Jakość (zadania z rejestru, ocena automatyczna)

Zakres: wiedza, rozumowanie, matematyka, logika (w tym zagadki), instrukcje, kod i debugowanie (testy uruchamiane realnie), analiza danych (pandas + SQL na sqlite), programowanie i clean code, C#/.NET + ASP.NET Core, polski, angielski, AWS, TypeScript, Terraform, Docker, JSON/XML/CSV/YAML, REST/OpenAPI, bash/Linux/regex, Git (polecenia wykonywane realnie), JavaScript (node), MSBuild, LLM/AI, fizyka, statystyka i prawdopodobieństwo, C/C++ i Java (kompilacja i uruchomienie), Python (wykonanie kodu), PowerShell, WinDbg, WinForms/WPF/WCF, Azure, GCP, gRPC, OLAP, hurtownie danych, ML, NuGet. Ocena częściowa jest możliwa (np. 0.5) przy zadaniach wieloczęściowych.

| Model | Razem | git | kryptografia | wektory | macierze | algorytmy | struktury_danych | narzedzia | logo |
|---|---|---|---|---|---|---|---|---|---|
| qwen2.5-1.5b-instruct-q4 | **49.3%** | ██████···· 57% | ████······ 39% | ████······ 36% | ████······ 37% | ██████···· 56% | ██████···· 55% | ████████·· 78% | █████····· 46% |

#### Ocena, wydajność i koszt według dziedzin

| Dziedzina | qwen2.5-1.5b-instruct-q4 | tok wej | tok wyj | śr. tok/s | czas |
|---|---|---|---|---|---|
| algorytmy | 55.5% (14) | 0 | 1 363 | — | 126 s |
| git | 56.7% (20) | 0 | 3 724 | — | 325 s |
| kryptografia | 39.0% (19) | 0 | 1 756 | — | 166 s |
| logo | 45.8% (12) | 0 | 753 | — | 76 s |
| macierze | 36.7% (15) | 0 | 1 581 | — | 144 s |
| narzedzia | 77.8% (9) | 0 | 1 199 | — | 133 s |
| struktury_danych | 55.1% (13) | 0 | 1 633 | — | 158 s |
| wektory | 36.4% (11) | 0 | 1 515 | — | 138 s |

#### Wyniki według poziomu trudności (B/E/M/H/V/U)

| Poziom | qwen2.5-1.5b-instruct-q4 |
|---|---|
| **B** — basic | 59.4% (16) |
| **E** — easy | 59.1% (55) |
| **M** — middle | 34.3% (35) |
| **H** — hard | 23.8% (7) |
| **V** — very hard | - |
| **U** — ultra hard | - |

#### Wyniki według dziedzin

| Dziedzina | qwen2.5-1.5b-instruct-q4 |
|---|---|
| algorytmy | ██████···· 56% (14) |
| git | ██████···· 57% (20) |
| kryptografia | ████······ 39% (19) |
| logo | █████····· 46% (12) |
| macierze | ████······ 37% (15) |
| narzedzia | ████████·· 78% (9) |
| struktury_danych | ██████···· 55% (13) |
| wektory | ████······ 36% (11) |

`stat.` — cała dziedzina oceniana przez analizę treści odpowiedzi (brak toolchaina). `stat. częściowo` — część zadań jest wykonywana (np. SQL w prawdziwym PostgreSQL), a zadania o mechanice działają na tekście. Reszta — realne wykonanie.

### 4.1. Kompetencje programistyczne vs języki

| Model | Kod+debug+dane+C# | PL+EN | B | E | M | H | V | U |
|---|---|---|---|---|---|---|---|---|
| qwen2.5-1.5b-instruct-q4 | █████····· 51% | - | ██████···· 59% | ██████···· 59% | ███······· 34% | ██········ 24% | - | - |

_Skala trudności: **B** basic, **E** easy, **M** middle, **H** hard, **V** very hard, **U** ultra hard. Pełne nazwy i liczebność: sekcja 6._

> **Izolacja kontekstu:** `qwen2.5-1.5b-instruct-q4` — **nieczysta** (0/113 zadań z potwierdzonym czyszczeniem). Powód: serwer nie udostępnia czyszczenia KV cache. Każde zadanie idzie jako nowa rozmowa bez historii, ale KV cache może pozostać — wyniki są porównywalne między modelami, tylko nie „sterylnie” izolowane.

### 4.2. Które zadania modelom nie wychodzą

| Model | Zadanie | Punkty | Szczegół |
|---|---|---|---|
| qwen2.5-1.5b-instruct-q4 | git-cherry-pick | 0.33 | 33% \| branch:main=ok \| file:fix.txt=NIE \| commit:fix: literówka=NIE ⏎ Already on 'main' ⏎ merge: feature/feature/feature |
| qwen2.5-1.5b-instruct-q4 | git-rebase-interactive | 0.00 | 0% \| commit:feat: a+b=NIE \| cmd:git log --oneline \| wc -l::2=NIE ⏎ fatal: invalid upstream 'feat:' ⏎  |
| qwen2.5-1.5b-instruct-q4 | git-bisect | 0.75 | start=ok \| good=ok \| bad=ok \| reset=NIE |
| qwen2.5-1.5b-instruct-q4 | git-blame-log | 0.50 | blame=NIE \| -l lub -L 1=NIE \| log -p/-S=ok \| hash+data=ok |
| qwen2.5-1.5b-instruct-q4 | git-tag | 0.33 | tag -a=NIE \| message=NIE \| push tag=ok |
| qwen2.5-1.5b-instruct-q4 | git-stash | 0.33 | stash -u=NIE \| checkout=ok \| pop/apply=NIE |
| qwen2.5-1.5b-instruct-q4 | git-merge-conflict | 0.75 | status/diff=ok \| edycja markerów=NIE \| add+commit=ok \| abort=ok |
| qwen2.5-1.5b-instruct-q4 | git-revert-reset | 0.67 | revert nowy commit=ok \| reset przepisuje=NIE \| bezpieczeństwo=ok |
| qwen2.5-1.5b-instruct-q4 | git-reflog-ratunek | 0.67 | reflog=ok \| reset/branch=ok \| dlaczego=NIE |
| qwen2.5-1.5b-instruct-q4 | git-real-przygotowanie-pr | 0.40 | 40% \| branch:feat/raport=ok \| file:r.txt=NIE \| file:t.txt=NIE \| commit:test: raport=NIE \| cmd:git log --oneline main \| w |
| qwen2.5-1.5b-instruct-q4 | git-pulapka-force-push | 0.50 | reflog/origin=ok \| ochrona brancha=NIE |
| qwen2.5-1.5b-instruct-q4 | git-submodule-vs-subtree | 0.33 | submodule wady=NIE \| subtree zalety=NIE \| wybór=ok |
| qwen2.5-1.5b-instruct-q4 | basic-git-status | 0.50 | status=ok \| log=NIE |
| qwen2.5-1.5b-instruct-q4 | crypto-cezar | 0.00 | szyfrogram=NIE |
| qwen2.5-1.5b-instruct-q4 | crypto-rot13 | 0.50 | ROT13=NIE \| brak klucza=ok |
| qwen2.5-1.5b-instruct-q4 | crypto-vigenere | 0.00 | szyfrogram=NIE |
| qwen2.5-1.5b-instruct-q4 | crypto-baza64 | 0.00 | Base64=NIE \| brak poufności=NIE |
| qwen2.5-1.5b-instruct-q4 | crypto-rsa-wykladniki | 0.75 | 3233=ok \| 3120=ok \| 2753=NIE \| n=ok |
| qwen2.5-1.5b-instruct-q4 | crypto-rsa-pulapka-phi | 0.67 | 120=ok \| 103=NIE \| phi=ok |
| qwen2.5-1.5b-instruct-q4 | crypto-dh | 0.25 | 8=NIE \| 19=NIE \| 2=NIE \| klucz=ok |
| qwen2.5-1.5b-instruct-q4 | crypto-mod-potegowanie | 0.00 | brak samodzielnej liczby 1 w odpowiedzi |
| qwen2.5-1.5b-instruct-q4 | crypto-mod-odwrotnosc | 0.00 | brak samodzielnej liczby 27 w odpowiedzi |
| qwen2.5-1.5b-instruct-q4 | crypto-hash-sol | 0.33 | sól=NIE \| tęczowe tablice=NIE \| wolna funkcja=ok |
| qwen2.5-1.5b-instruct-q4 | crypto-pulapka-szyfrowanie | 0.00 | SHA-256 podano jako szyfrowanie (to funkcja skrótu) \| szyfrowanie->AES=NIE \| hasło->BCrypt=ok \| kodowanie->Base64=ok |
| qwen2.5-1.5b-instruct-q4 | crypto-pulapka-sol-sila | 0.50 | sól nie dodaje entropii=ok \| potrzebny limit prób/długość=NIE |
| qwen2.5-1.5b-instruct-q4 | crypto-vigenere-kod | 0.00 | JRAEFDJOEFDV XWEXRIRENAVNU ⏎ Traceback (most recent call last): ⏎   File "/mnt/work/answer.py", line 30, in <module> ⏎   |
| qwen2.5-1.5b-instruct-q4 | crypto-sha256-hmac-kod | 0.00 | Traceback (most recent call last): ⏎   File "/mnt/work/answer.py", line 17, in <module> ⏎     _test() ⏎     ~~~~~^^ ⏎    |
| qwen2.5-1.5b-instruct-q4 | vec-dodawanie-iloczyn | 0.50 | suma=1.00 \| a·b=NIE |
| qwen2.5-1.5b-instruct-q4 | vec-dlugosc-normalizacja | 0.50 | \|v\|=ok \| v̂=0.00 |
| qwen2.5-1.5b-instruct-q4 | vec-iloczyn-wektorowy | 0.00 | nie rozpoznano poprawnych wartości (oczekiwano [[-3, 6, -3]]) |
| qwen2.5-1.5b-instruct-q4 | vec-rzut | 0.00 | nie rozpoznano poprawnych wartości (oczekiwano [[0.7777777777777778, 1.5555555555555556, 1.5555555555555556]]) |
| qwen2.5-1.5b-instruct-q4 | vec-prostopadlosc | 0.00 | brak samodzielnej liczby 0.5 w odpowiedzi |
| qwen2.5-1.5b-instruct-q4 | vec-iloczyn-mieszany | 0.00 | oczekiwano −3 |
| qwen2.5-1.5b-instruct-q4 | vec-pole-trojkata | 0.00 | brak samodzielnej liczby 5 w odpowiedzi |
| qwen2.5-1.5b-instruct-q4 | vec-kat-cos | 0.00 | oczekiwano cos = 4/9 ≈ 0,4444 |
| qwen2.5-1.5b-instruct-q4 | mat-mnozenie | 0.00 | pierwsza macierz w odpowiedzi jest błędna (oczekiwano [[19, 22], [43, 50]]) |
| qwen2.5-1.5b-instruct-q4 | mat-mnozenie-nieprzemienne | 0.00 | błędne macierze: [[3.0, 2.0, 3.0, 2.0], [3.0, 2.0, 3.0, 2.0]] |
| qwen2.5-1.5b-instruct-q4 | mat-mnozenie-2x3 | 0.00 | pierwsza macierz w odpowiedzi jest błędna (oczekiwano [[58, 64], [139, 154]]) |
| qwen2.5-1.5b-instruct-q4 | mat-wyznacznik-2x2 | 0.00 | brak samodzielnej liczby -14 w odpowiedzi |
| qwen2.5-1.5b-instruct-q4 | mat-wyznacznik-3x3 | 0.00 | brak samodzielnej liczby -3 w odpowiedzi |
| qwen2.5-1.5b-instruct-q4 | mat-macierz-odwrotna | 0.00 | pierwsza macierz w odpowiedzi jest błędna (oczekiwano [[0.6, -0.7], [-0.2, 0.4]]) |
| qwen2.5-1.5b-instruct-q4 | mat-uklad-macierzowy | 0.00 | x=3 NIE \| y=1 NIE |
| qwen2.5-1.5b-instruct-q4 | mat-rzad | 0.00 | brak samodzielnej liczby 2 w odpowiedzi |
| qwen2.5-1.5b-instruct-q4 | mat-macierz-jednostkowa | 0.50 | jednostkowa=NIE \| wynik=ok |
| qwen2.5-1.5b-instruct-q4 | mat-det-kod | 0.00 | -2 ⏎ Traceback (most recent call last): ⏎   File "/mnt/work/answer.py", line 27, in <module> ⏎     _test() ⏎     ~~~~~^^ |
| qwen2.5-1.5b-instruct-q4 | alg-binary-search-porownania | 0.00 | brak samodzielnej liczby 10 w odpowiedzi |
| qwen2.5-1.5b-instruct-q4 | alg-notacja-o | 0.67 | bąbelkowe O(n²)=NIE \| scalanie O(n log n)=ok \| wyszukiwanie O(n)=ok |
| qwen2.5-1.5b-instruct-q4 | alg-master-theorem | 0.00 | oczekiwano O(n log n) |
| qwen2.5-1.5b-instruct-q4 | alg-onp | 0.50 | 1)->35 NIE \| 2)->6 ok |
| qwen2.5-1.5b-instruct-q4 | alg-plecak-has_num | 0.00 | wartość=9 NIE \| przedmioty NIE |
| qwen2.5-1.5b-instruct-q4 | alg-schody-kroki | 0.00 | brak samodzielnej liczby 89 w odpowiedzi |
| qwen2.5-1.5b-instruct-q4 | alg-greedy-kontrprzyklad | 0.00 | oczekiwano: zachłanny 3, optymalny 2 |
| qwen2.5-1.5b-instruct-q4 | alg-dijkstra-wynik | 0.60 | A=0 ok \| B=3 NIE \| C=1 NIE \| D=4 ok \| E=7 ok |
| qwen2.5-1.5b-instruct-q4 | ds-kopiec-min | 0.00 | zły układ tablicy: [5, 3, 8, 1] — kopiec musi mieć 1 w korzeniu i 3 pod nim |
| qwen2.5-1.5b-instruct-q4 | ds-hash-probing | 0.00 | brak samodzielnej liczby 6 w odpowiedzi |
| qwen2.5-1.5b-instruct-q4 | ds-zlozonosc-operacji | 0.67 | hash O(1)=ok \| kopiec O(log n)=NIE \| BST O(n)=ok |
| qwen2.5-1.5b-instruct-q4 | ds-avl-rotacja | 0.50 | korzeń=20 ok \| rotacja w prawo NIE |
| qwen2.5-1.5b-instruct-q4 | ds-kolejka-cykliczna | 0.00 | brak samodzielnej liczby 3 w odpowiedzi |
| qwen2.5-1.5b-instruct-q4 | ds-bst-kod | 0.00 | Traceback (most recent call last): ⏎   File "/mnt/work/answer.py", line 46, in <module> ⏎     _test() ⏎     ~~~~~^^ ⏎    |
| qwen2.5-1.5b-instruct-q4 | ds-lru-kod | 0.00 | 1 ⏎ -1 ⏎ -1 ⏎ 3 ⏎ 4 ⏎ Traceback (most recent call last): ⏎   File "/mnt/work/answer.py", line 50, in <module> ⏎     _tes |
| qwen2.5-1.5b-instruct-q4 | tool-kubectl | 0.50 | get pods=NIE \| namespace=ok \| logs=NIE \| exec=ok |
| qwen2.5-1.5b-instruct-q4 | tool-git-bisect | 0.75 | start=ok \| bad=ok \| good=ok \| reset=NIE |
| qwen2.5-1.5b-instruct-q4 | tool-systemd-unit | 0.75 | sekcje=ok \| sieć=NIE \| restart=ok \| install=ok |
| qwen2.5-1.5b-instruct-q4 | tool-umask | 0.33 | 644=NIE \| 755=NIE \| plik=ok |
| qwen2.5-1.5b-instruct-q4 | logo-trojkat | 0.00 | błąd wykonania Logo: nieznane polecenie 'r' |
| qwen2.5-1.5b-instruct-q4 | logo-gwiazda | 0.00 | błąd wykonania Logo: oczekiwano '[' |
| qwen2.5-1.5b-instruct-q4 | logo-kreski | 0.00 | program nie narysował żadnego odcinka |
| qwen2.5-1.5b-instruct-q4 | logo-procedura | 0.00 | błąd wykonania Logo: nieznane polecenie 'square' |
| qwen2.5-1.5b-instruct-q4 | logo-rekurencja | 0.00 | brak procedury z parametrem :n |
| qwen2.5-1.5b-instruct-q4 | logo-analiza-figury | 0.00 | figura=NIE \| obwód=300 NIE |
| qwen2.5-1.5b-instruct-q4 | logo-podstawy | 0.50 | fd=ok \| rt=ok \| pu=NIE \| pd=NIE |

## 5. mini-SWE (agent kodujący, styl SWE-bench/DeepSWE)

Trzy mini-repozytoria z realnymi błędami (`slugify` — transliteracja PL, `password-policy` — reguły walidacji, `ledgerlite` — operacje na koncie z atomowością). Agent dostaje issue i budżet kroków; ocena = ukryte testy pytest dołożone do kopii katalogu po zakończeniu pracy.

_Warstwa mini-SWE nie była uruchamiana._

## 6. Metodyka i reprodukcja

- temperature = None, seed = None, max_tokens (jakość) = None
- budżet mini-SWE: None kroków, limit testów None s
- pomiary wydajności: mediana z serii po jednej rozgrzewce (pierwsze zapytanie ładuje model i KV cache)
- kod z odpowiedzi modelu jest realnie uruchamiany w osobnym procesie; wynik = przejście testów
- odpowiedzi modeli są zapisane w pliku JSON obok raportu (pełny audyt, także rozumowanie)

Reprodukcja:

```bash
./run_all.sh            # pełny przebieg: wydajność + jakość + mini-SWE
python -m localbench run --only nazwa-modelu --layers quality
```

## 7. Ograniczenia (czytaj przed wyciąganiem wniosków)

- 16 zadań jakościowych to **sygnał, nie wyrok** — wystarcza do rozróżnienia modeli, nie do precyzyjnego rankingu.
- mini-SWE to 3 małe repo (kilkadziesiąt linii kodu), a nie 113 zadań DeepSWE; trudność jest niższa, ale format (agent + ukryte testy) jest ten sam.
- Wyniki tok/s zależą od kwantyzacji, `--threads`, `-ngl`, `--ctx-size` i obciążenia maszyny.
- Modele z trybem rozumowania (thinking) zużywają tokeny na reasoning — porównuj je z włączonym i wyłączonym trybem osobno, bo inaczej wypadają nieuczciwie w pomiarach czasu.
- Pojedynczy przebieg może trafić na pechowy seed przy temperature 0 (szczególnie małe modele). Przy ważnych decyzjach powtórz `--layers quality` 2-3 razy.
