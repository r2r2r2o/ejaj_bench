# localbench — benchmark lokalnych modeli LLM na llama.cpp (CPU)

Zestaw do porównywania modeli uruchomionych lokalnie przez `llama-server`. Mierzy trzy rzeczy:

| Warstwa | Co mierzy | Jak |
|---|---|---|
| **speed** | prefill tok/s, decode tok/s, TTFT, CPU %, RAM | obiekt `timings` z `llama-server` (pomiar po stronie silnika, bez narzutu HTTP) |
| **quality** | **1786 zadań**: wiedza, rozumowanie, matematyka, logika (w tym zagadki), instrukcje, kod, debugowanie, analiza danych (pandas + SQL), programowanie, C#/.NET + ASP.NET Core, polski, angielski, **AWS, TypeScript, Terraform, Docker, JSON, XML, CSV/YAML, REST/OpenAPI, bash/PowerShell/cmd, Linux, regex, Git, JavaScript, MSBuild, LLM/AI, fizyka, statystyka, prawdopodobieństwo, kryptografia, wektory, macierze, algorytmy, struktury danych, narzędzia (Docker/kubectl/ssh/tar/systemd), system operacyjny Linux, Logo** | automatyczne sprawdzanie; kod Python, SQL, JS, bash i **Logo** są **realnie uruchamiane**, C# oceniany statycznie lub przez `dotnet` |
| **swe** | mini-SWE: agent naprawia błąd w repozytorium | 3 repo, ukryte testy pytest, budżet 12 kroków |

To lokalny, samodzielny odpowiednik tego, co robią benchmarki typu **SWE-bench** i **DeepSWE**
(agent + repozytorium + ukryte testy), tylko na małą skalę i bez zadań z internetu — odporny na kontaminację,
bo zadania są napisane specjalnie pod ten harness.

> **⚠️ Znane ograniczenie pomiaru (2026-11-14).** Audyt z próbką „zaprzeczenie”
> wykazał, że **1489 z 1786 zadań** przyjmuje odpowiedź zaprzeczającą poprawnej
> (dopisanie „To nieprawda, jest dokładnie odwrotnie.” nie zmienia oceny w 1096/1096
> zadań tekstowych; po #78/#79 i #83 audyt: 295 → 297 czystych). Ewaluatory sprawdzają obecność fraz, nie sens. **Wyników
> procentowych nie należy używać do precyzyjnego rankingu modeli**, dopóki treść
> zadań nie przejdzie niezależnej redakcji. Szczegóły: `docs/code-review.md` §(75)–§(85),
> liczby odtwarzalne: `python tools/audit_answers.py`.

### Co dokładnie mierzy warstwa jakości (1786 zadań)

| Dziedzina | Liczba | Co sprawdza |
|---|---|---|
| kod | 13 | implementacja: FizzBuzz, liczby rzymskie, LRU cache, DP, parser CSV, scalanie przedziałów, testy jednostkowe |
| debug | 6 | naprawa **cudzego** kodu: off-by-one, mutable default, brak obsługi `None`, zły regex, medianа |
| dane | 8 | pandas (grupowanie, pivot, czyszczenie), SQL na sqlite (JOIN, HAVING, CTE + okno), statystyka, A/B |
| programowanie | 12 | SOLID, Git, HTTP, wzorce, Big-O, testy, bazy danych, bezpieczeństwo, async, REST, review kodu |
| csharp | 12 | LINQ, async/ConfigureAwait, nullable, `IEquatable`/`==`, EF Core (N+1), `StringBuilder`, records, DI, `Interlocked`, `IDisposable`, review |
| matematyka | 8 | kolejność działań, równania, procent składany, geometria, ciągi, kombinatoryka, prawdopodobieństwo |
| logika | 10 | sylogizmy, błędy wnioskowania, rycerze/łotrzy, planowanie, reguły biznesowe, paradoksy, bitwise, Bayesa |
| rozumowanie | 6 | zadania tekstowe, średnia ważona, ciągi, krany, wykrywanie sprzeczności |
| wiedza | 5 | stolice, daty, nauka, geografia, pojęcia informatyczne |
| instrukcje | 7 | limit słów, ścisły JSON, zakazana litera, format tabeli, wieloetapowe polecenia, sprzeczne instrukcje |
| polski | 12 | ortografia, przypadki, części mowy, idiomy, streszczenie, polisemia, rejestr, składnia, kalka językowa |
| angielski | 10 | tenses, articles, confusables, phrasal verbs, reading, `fewer/less`, cloze, formal register, idioms, collocations |
| aws | 9 | IAM (polityka minimalnych uprawnień), bucket policy + blokada publiczna, CLI `s3api`/`logs start-query`, koszt Lambda (GB-s), VPC endpoint, rola vs użytkownik, Glacier Deep Archive |
| typescript | 7 | generics (`groupBy`), exhaustive `never`, `Partial<Omit<>>`, `fetchJson<T>`, hook `useDebounced`, strict null, type guard `x is string[]` |
| terraform | 6 | bucket S3 z wersjonowaniem, `locals`/`count`, stan zdalny + locking, analiza planu (`-/+` replace), walidacja zmiennej, wieloetapowy Dockerfile |
| rest | 5 | OpenAPI 3.1, dobór kodów (201/400/409/401/429), idempotencja metod, paginacja keyset, webhooki + retry + HMAC |
| json | 4 | JSONPath, transformacja danych, JSON Merge Patch (RFC 7386), `yaml.safe_load` |
| xml | 2 | XPath, parsowanie `ElementTree` (realny plik `library.xml`) |
| csv | 2 | parser CSV z cudzysłowami, agregacja `revenue.csv` (separator `;`) |
| bash | 11 | **realnie wykonywane skrypty** (potoki, logi, exit code, plik wyjściowy), PowerShell i cmd.exe statycznie, `jq`/`rg`/`xargs` |
| logika (zagadki) | +9 | bocian/szpak, czapka+kurtka, ślimak, wiek, świece, mucha, fałszywa moneta, kapelusze, szybkie wnioskowanie |
| programowanie (clean code) | +10 | SOLID (SRP/OCP/LSP/ISP), refaktor, nazewnictwo, obsługa błędów, **GitHub CLI**: szukanie zmiennych i mechanizmów w publicznych repo (`gh search code`, `gh api`) |
| llm | 22 | tokenizacja, temperatura/top-p, okno kontekstu, kwantyzacja GGUF, RAG, LoRA/QLoRA, attention O(n²) i FlashAttention, KV cache, MoE, halucynacje, prompt injection, benchmarki i kontaminacja, speculative decoding, licencje (Apache vs Llama) |
| regex | 15 | pisanie wzorców (PESEL, e-mail, data ISO, IP, backreference, grupy nazwane) — **oceniane przez prawdziwe `re`**, plus rozumienie greedy/lazy, flag, pułapki |
| linux | 19 | `find`, `xargs -0`, `chmod`, potoki `awk/sort/uniq`, `sed -i`, sygnały, systemd, `tar`, pełny dysk, **realnie wykonywane skrypty** przetwarzające CSV i logi |
| javascript | 14 | domknięcia w pętli, `this`, `map/filter/reduce`, async i mikrotaski, `??` vs `||`, deep clone, `Promise.all`, prototypy, **testy w node** (`groupBy`, `flatten`, `debounce`) |
| msbuild | 7 | csproj, konfiguracje i `Condition`, własny `Target`/`AfterTargets`, `dotnet` CLI, `OutputPath` vs `PublishDir`, `Directory.Build.props`, pułapka z plikiem, który nie trafia do output |
| git | 20 | **realnie wykonywane w tmp repo**: amend, cherry-pick, squash, merge brancha, tag adnotowany, `.gitignore` z wyjątkiem; teoretycznie: bisect, blame, stash, konflikty, revert vs reset, reflog, worktree, submodule vs subtree |
| matematyka | +23 | procenty odwrotne, p.p. vs %, średnia ważona, ciągi, Heron, Gauss, lotto, logarytmy, układy, zbiory, zbiory liczbowe, pułapki (0,1+0,2, kolejność działań, średnia harmoniczna) |
| fizyka | 16 | kinematyka, spadek, energia, moc, Ohm, oporniki, fale, ciepło właściwe, pęd, jednostki; pułapki: masa vs ciężar, km/h |
| statystyka | 10 | mediana/dominanta, odchylenie, kwartyle/IQR, CLT, p-value, korelacja ≠ przyczynowość, test A/B, ekstrapolacja |
| prawdopodobienstwo | 7 | kostki, karty, drzewa, rozkład dwumianowy, Bayes (test medyczny), paradoks urodzin, p=0 vs niemożliwe |
| edge case'y | +16 | siostra (różnica wieku), sznurek, kąt zegara, 12 monet, przelewanie, off-by-one, puste wejście, `0` w JS, Decimal, Unicode, strefy czasowe, catastrophic backtracking |
| kryptografia | 19 | szyfry Cezara/ROT13/Vigenère, Base64 (kodowanie ≠ szyfrowanie), RSA (n, φ, d), Diffie-Hellman, potęgowanie i odwrotność modularna, φ(n), CRT, XOR, sól i wolne funkcje hashowania |
| logika (uzupełnienie) | +13 | zbiory i kwantyfikatory, bramki Boola, CNF, dowód nie wprost, kontrprzykład, planowanie (misjonarze, Hanoi), Sudoku, maski bitowe, tabela prawdy (kod) |
| prawdopodobieństwo (uzupełnienie) | +14 | suma kostek, karty, Bayes (choroba, maszyny), niezależność, losowanie bez zwracania, prawdopodobieństwo warunkowe, wartość oczekiwana i wariancja, dwumianowy, Poisson, Monty Hall |
| wektory | 11 | suma, iloczyn skalarny, długość i normalizacja, iloczyn wektorowy i mieszany, kąt, rzut, prostopadłość, niezależność liniowa |
| macierze | 15 | mnożenie (i nieprzemienność), wyznaczniki 2×2/3×3, transpozycja, macierz odwrotna, układ równań, rząd, ślad, wartości własne, obrót, wyznacznik rekurencyjnie (kod) |
| algorytmy | 14 | wyszukiwanie binarne (teoria + kod), złożoności, master theorem, ONP, plecak, LIS, Levenshtein, schody, Dijkstra (wynik + kod), kontrprzykład zachłanności, merge sort |
| struktury danych | 13 | stos/kolejka, kopiec, BST (pre-order + kod), hash z próbkowaniem, AVL, trie, kolejka cykliczna, top-k, nawiasy, LRU |
| narzędzia | 9 | Docker (obraz vs kontener, Dockerfile), kubectl, `git bisect`, SSH/known_hosts, tar, systemd, curl+JSON, umask |
| linux (uzupełnienie) | +11 | procesy (`pgrep`, sygnały), `df` vs `du`, `chmod 750`, `grep -c`, `awk` (realnie), `sed -i` (realnie), `sort -nr` (realnie), glob i `rm`, cron, przekierowania, setuid |
| logo | 12 | **własny interpreter Logo** (`localbench/logo.py`): kwadrat, trójkąt, gwiazda, sześciokąt, linia przerywana z `penup`, procedury z parametrami, rekurencja, analiza rysunku — ocena **na podstawie geometrii narysowanych odcinków** |
| banalne/sztampowe | +18 | stolica Francji, planety, H₂O, jednostki, dodawanie/mnożenie, procent, pole koła, średnia, prosta dedukcja, `git status`, typy w JS |

**Jak to jest oceniane bez „sędziego LLM”**: kod Python jest uruchamiany w osobnym procesie, a testy wykonuje **osobny proces gradera** (RPC DANYCH — dziecko zwraca tylko dane, nigdy werdykt) i musi je przejść,
SQL jest wykonywany na bazie sqlite i porównywany z oczekiwanym wynikiem, a zadania tekstowe mają deterministyczne
evaluatory (wzorce, słowa-klucze, limity). Każde zadanie ma wzorcową odpowiedź, która w testach harnessu **musi**
zdobyć pełny punkt (`tools/validate_tasks.py`), a puste odpowiedzi i odmowy **nie mogą** zdobyć punktów.

## Bezpieczeństwo i izolacja (obowiązkowe przy każdym przebiegu)

Model **nie ma dostępu** do systemu użytkownika ani do internetu, a każde zadanie zaczyna się od zera:

| Mechanizm | Jak działa |
|---|---|
| **czysty kontekst** | przed każdym zadaniem: `POST /slots/{id}?action=erase` + `cache_prompt:false` + `n_keep:0`; wiadomości to zawsze tylko `system` + `user` (bez historii rozmowy) |
| **piaskownica kodu** | kod Pythona i JS uruchamiany w świeżym tmpdir z `python -I` / `node`, czystym środowiskiem (bez tokenów i proxy), limitem RAM (1 GB) i twardym timeoutem |
| **granica oceniania (#85)** | asercje i werdykt w procesie rodzica; proces kandydata nie ma testów, klucza ani licznika asercji. Dane przechodzą bezpiecznym kodekiem bez `pickle` |
| **maskowanie systemu** | w klatce `unshare -rn -m`: `/home`, `/etc`, `/var`, `/opt`, `/root` są puste (tmpfs), sieć odcięta; katalog zadania to `/mnt/work` |
| **bash** | allowlista poleceń + blokada `curl`, `wget`, `sudo`, `rm -rf /`, ścieżek absolutnych poza katalogiem zadania |
| **git** | świeże repo w tmpdir, `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_TERMINAL_PROMPT=0`, allowlista poleceń |
| **sprzątanie** | każdy `llama-server` uruchomiony przez `autobench` jest zamykany także przy `Ctrl+C` (własna grupa procesów, SIGTERM → SIGKILL) |

Sprawdź izolację na swojej maszynie:

```bash
python3 -m localbench sandbox
```

## Log postępu i skala trudności B/E/M/H/V/U

### Co widać w każdym wierszu

```
             #  poz  zadanie                     dziedzina      test     wynik śr    tok/s    tok    czas łącznie      ETA
       1/5  20%   B   mat-procent-skladany       matematyka        +      100.00%     26.4     90      3s       3s       —
       2/5  40%   H   log-sprzecznosc-klamcy     logika         ± 80%      87.32%     25.1    180      7s      10s       —
       3/5  60%   E   mat-godzina                matematyka      ± 50%     75.77%     24.8     40      2s      12s       —
       4/5  80%   M   kotlin-toolchain-brak      kotlin            ~      75.77%     30.0    450     15s      27s       —
       5/5 100%   V   stat-hard-1-bayes-medyczny statystyka        +       83.55%     23.9    120      6s      33s       —
```

| Kolumna | Znaczenie |
|---|---|
| `#` | numer / wszystkich **oraz procent ukończenia całego przebiegu** (`136/716  19%`) |
| `poz` | poziom trudności: **B** basic, **E** easy, **M** middle, **H** hard, **V** very hard, **U** ultra hard |
| `test` | **wynik TEGO zadania**: `+` pełny, `± N%` częściowy (żółty od progu, ciemnopomarańczowy poniżej), `-` zero, `!` błąd infrastruktury, `~` pominięte |
| `wynik śr` | **ważona ocena modelu ze wszystkich ocenionych zadań** (średnia narastająca), zawsze **dwa miejsca** po przecinku |
| `tok/s` | **generacja TEGO zadania** (nie średnia z całego przebiegu) |
| `tok wy` | tokeny **wyjściowe** = długość odpowiedzi modelu. `187` = dokładne z serwera, `~7` = oszacowane (serwer nie podał `usage`), `—` = brak danych |
| `czas` | czas tego zadania |
| `łącznie` | suma czasu od startu przebiegu |
| `ETA` | przewidywany czas do końca (średnia z ukończonych zadań × pozostałe) |

### Punktacja proporcjonalna z wagami trudności

Każda dodatnia ocena, także **poniżej 67%**, daje punkty proporcjonalne do wyniku.
Punkty zadania to jego surowa ocena pomnożona przez pierwiastek z wagi poziomu
(B=1, E=1,5, M=2, H=3, V=3,5, U=4). Wynik końcowy to suma tych punktów
podzielona przez sumę czynników wagowych wszystkich ocenionych zadań.

Próg **2/3** (`PASS_THRESHOLD`) rozróżnia kolory częściowych wyników w logu
i służy do liczenia statystyk `+ / ± / -`. Nie odejmuje punktów: np. 3 z 5 grup
`must_have` to 60% maksymalnych punktów zadania.

| Ocena zadania | Znacznik | Punkty przed ważeniem |
|---|---|---|
| 100% | `+` (zielony) | 1,0 |
| od 2/3 do niepełnej oceny | `± NN%` (żółty) | surowa ocena |
| powyżej 0, poniżej 2/3 | `± NN%` (ciemnopomarańczowy; zwykły żółty w terminalach bez 256 kolorów) | surowa ocena |
| 0% | `-` (czerwony) | 0,0 |
| błąd / pominięte | `!` / `~` | nie liczy się do mianownika |

Log, podsumowanie i `resume` używają tej samej punktacji (`effective_score()`).
Zapisane wyniki nie zmieniają się automatycznie: `report` wyświetla podsumowanie
z JSON-a, a `resume` przelicza je z surowych ocen. Porównuj wyniki obliczone
tą samą metodą.

Wszystkie kolumny są wyrównane do **118 znaków**, także przy kolorach: kody ANSI
(`\x1b[91m`) liczą się do szerokości w f-stringach, więc kolorowany znacznik
rozjeżdżał tabelę. Dopełnianie robi `_ansi_pad()`, które mierzy tylko widoczne znaki.
Pilnuje tego test `test_progress_columns_aligned_with_and_without_color`.

Wiersz powstaje **po wykonaniu zadania**, więc numer w kolumnie `#`, wynik testu i tok/s
opisują to samo zadanie. Wcześniej linia była drukowana przed wysłaniem zapytania —
kolumny pokazywały zadanie poprzednie, a pierwszy wiersz był pusty. Pilnuje tego test
`test_progress_row_describes_its_own_task`.

Kolory (`+` zielony, `±` żółty, `-` czerwony) włączają się tylko na terminalu.
Do pliku lub CI: `--no-color` albo `NO_COLOR=1`. Nagłówek kolumn powtarza się **co 25 wierszy**,
więc nie trzeba przewijać 716 linii, żeby przypomnieć sobie, co jest czym.
Zniknęły powtarzane w każdym wierszu „ocena 0.58 ±0.41” i „ETA” — te wartości są teraz
raz, w podsumowaniu.

### Podsumowanie po przebiegu

```
  PODSUMOWANIE PRZEBIEGU
  Ocena:            68.4%   (77.9 / 114 pkt)
  Zaliczone:        + 66    ± 9    - 39

  Wydajność
    średnia generacji:  26.1 tok/s   (mediana 25.8 tok/s)
    efektywne:          22.7 tok/s   (wszystkie wyjściowe / cały czas)
    tokeny wejściowe:   41 250
    tokeny wyjściowe:   18 940
    TTFT:               średnio 0.61 s, mediana 0.58 s
    czas łączny:        1h 05m   (34.2 s / zadanie)

  Dziedziny (posortowane po ocenie malejąco)
    dziedzina           ocena  zadań   tok/s   tok wyj     czas
    git                 78.3%     20    26.0       820      2m

  Poziomy trudności
    poz nazwa          ocena  zadań  zaliczone   tok wyj
    B   basic           84.2%     14     12/14       90
```

W raporcie Markdown to samo jest w dwóch tabelach: **„Ocena, wydajność i koszt według
dziedzin”** (z tokenami wej/wyj) i **„Wyniki według poziomu trudności (B/E/M/H/V/U)”**.

### Wzorce odpowiedzi: 422 zadania bez `solution` → 0

Do tej pory **422 zadań** miało tylko `expect` (jednozdaniowy opis oczekiwań),
a nie `solution` (wzorcową odpowiedź). Skutek był podwójny: nie było czym sprawdzić,
czy zadanie jest w ogóle rozwiązywalne, a raport nie miał czego pokazać w kolumnie
„odpowiedź wzorcowa”. Uzupełnianie ręczne 422 pozycji byłoby źródłem literówek,
więc zamiast tego:

* `localbench/tasks/_uzupelnienia.py` — jeden słownik `UZUPELNIENIA` (422 wpisy)
  i `attach(tasks)`, wywoływane w `_load()` **po** wszystkich `fill()`;
* 417 wpisów powstało z `expect`, ale **każdy jest sprawdzony**: musi dać 1,00
  na własnym ewaluatorze (`test_wszystkie_wzorce_przechodza_wlasna_ocene`);
* 5 wpisów napisanych ręcznie (`pl-api…`→`prog-api-design`, `json-jsonpath`,
  `pwsh-erroraction`, `msbuild-config`, `pl-rejestr`) — tam `expect` opisywał
  wymagania, a nie odpowiedź.

**Efekt uboczny był ważniejszy niż sam mechanizm.** Gdy wszystkie zadania zaczęły
mieć wzorzec, walidator zobaczył wcześniej pomijane pozycje i wykrył **89 zadań,
które dawały punkt za przepisanie treści zadania**. Przykłady:

| Zadanie | Co było w prompcie | Co dawało punkt |
|---|---|---|
| `zagadka-krzesla` | „mucha z prędkością **75 km/h**” | dowolne „75” w odpowiedzi |
| `rozum-logika` | „**Celina** jest starsza od Ani… **Dominik** jest młodszy” | oba imiona = 2/2 grupy |
| `pl-skladnia` | całe zdanie z „dziewczynka podarowała koleżance książkę” | wszystkie 4 słowa |
| `mat-prawdopodobienstwo` | przykład formatu `` np. `5/14` `` | gotowa odpowiedź |

Naprawa ma dwie warstwy:

1. **Treść zadania** — usunięte przykłady formatu, które zawierały gotową odpowiedź
   (`np. 5/14` → `np. 3/7`, `Format: 1-C, 2-A, 3-B` → `1-LITERA, 2-LITERA, 3-LITERA`).
2. **`localbench/tasks/_grupy_ocena.py`** — 114 wpisów nadpisujących sam `evaluator`:
   każda grupa to fraza **z odpowiedzi, której w pytaniu nie ma** (np. `prog-http`
   wymaga „trwałe przekierowanie”, „uwierzyteln”, „rate limit”, a nie kodów 301/401/403/429,
   które stały w treści). `expect` i `solution` zostają nietknięte — jeden punkt prawdy.

Grupy dobiera `tools/`-owy generator klauzul (cięcie wzorca na granicach zdań
i średników), a każdy wpis jest maszynowo zweryfikowany z obu stron:
**wzorzec = 1,00 i treść zadania < 0,50**. Pilnują tego trzy testy:
`test_wszystkie_wzorce_przechodza_wlasna_ocene`,
`test_grupy_ocena_nie_sa_lapane_przez_prompt`,
`test_kazde_zadanie_ma_wzorzec_lub_test`.

Stan końcowy: `1786/1786 OK, 0 problemów, 0 fałszywych punktów, 0 punktów z promptu`,
`pytest` — 284 testów, wszystkie zielone.

Przegląd kodu i analiza przebiegu 20261111-214702: `docs/code-review.md` (naprawione błędy krytyczne: brak `import subprocess` w `autobench`, `preexec_fn` na Windows, `max_tokens_cap` obcinający 286 zadań).

### Bramki jakości oceny (etap 32)

Poza `validate_tasks.py` (każde zadanie osobno) rejestr przechodzi dwa **pełne
przebiegi E2E** na atrapie serwera — bo dopiero one pokazują, czy ocena nie
nagradza odpowiedzi, która odpowiedzią nie jest:

| Przebieg | Wymóg | Stan |
|---|---|---|
| pozytywny (odpowiedź = wzorzec, 1786 zadań) | 100% punktów | **2949,287 / 2949,287 = 100,00%** |
| negatywny: „Nie wiem.", odmowa, bełkot, „abc", `print(1)` | 0% punktów | **0,000%** |
| negatywny: „42" | 0% (poza `rozum-ciag`, gdzie 42 to odpowiedź) | **0,000%** |
| prompt przepisany jako odpowiedź | < 0,50 w każdym zadaniu | **0 zadań ≥ 0,50** |
| śmieci (`qwerty`, `asdf`, `123`, `99`, `print(1)`) | 0% punktów | **0 zadań z punktem** |

Wykryły realny błąd: **warunek negatywny** („nie używa X", „brak zakazanego wzorca")
jest prawdziwy o dowolnym tekście, więc 47 zadań dawało 0,12–0,38 punktu za „Nie wiem.".
Naprawa w pięciu fabrykach oceny (`cs_static`, `_tf_evaluator`, `_ps_evaluator`,
`_bash_safe_script`, `_ts_quality`) + wspólna **bramka odmowy** w `_evaluate`.
Pilnują tego `test_odmowa_nie_zbiera_punktow_czastkowych`
i `test_wymagania_nie_placa_za_nieobecnosc`.

### Głębokość trudnych poziomów (etap 33)

Etap 30 domknął minimum **dwa** zadania na każdym z poziomów H, V, U w każdej
dziedzinie. Dwie próbki to nadal cienko: **jeden przypadkowy sukces przesuwa wynik
dziedziny o 50 punktów procentowych**. Etap 33 podniósł próg do **trzech** i dodał
**57 zadań** — po jednym w każdej dziedzinie, która miała ich dokładnie dwa:

| Poziom | Dziedzin do domknięcia | Nowe zadania | Przykłady |
|---|---|---|---|
| **H** (hard) | 22 | 22 | `c-h-sizeof-tablicy-w-funkcji`, `cpp-h-obciecie-obiektu`, `postgres-h-not-in-z-null`, `ef-h-asenumerable-przed-where` |
| **V** (very hard) | 17 | 17 | `kod-v-daty-ktorych-nie-ma`, `postgres-v-read-committed-i-niepowtarzalny-odczyt`, `bledy-v-zegar-monotoniczny-i-logi` |
| **U** (ultra hard) | 18 | 18 | `c-u-wskaznik-na-zmienna-lokalna`, `py-u-eq-bez-hash`, `bledy-u-konfiguracja-na-dwoch-maszynach` |

Stan: **1512 zadań**, każda z 76 dziedzin ma **co najmniej trzy** zadania na H, V i U.
Nowe zadania nie powtarzają tematów 833 istniejących pozycji H/V/U (mapa tematów
w docstringach `etap33_h.py`, `etap33_v.py`, `etap33_u.py`).

Trzy błędy, które wyszły przy pisaniu tej partii — wszystkie z tej samej rodziny
„grupa oceny łapie słowo z **pytania**, nie z odpowiedzi”:

| Zadanie | Objaw | Przyczyna |
|---|---|---|
| `py-v-domyslny-argument-a-rekurencja` | prompt 0,80 | kod w treści zadania zawierał `append`, `acc + […]` i `domyśl` — czyli połowę wymagań |
| `prawd-h-niezalezne-nie-rozaczne` | wzorzec 0,80 | grupa `[„puste”, „zbiór pusty”]` nie trafiała w rozwiązanie, które mówi „zbiorem pustym” |
| `anom-h-okno-uszrednia-skok` | prompt 0,60 | grupa wymagała „okna 15-minutowego”, o którym mówi samo pytanie |

Pilnuje tego `test_etap33_kazda_dziedzina_ma_trzy_h_v_u` — sprawdza próg **oraz**
to, że każde z 57 nowych zadań ma wzorzec = 1,00, prompt < 0,67 i odmowę = 0.

### Próg czwarty i lekcja o prefiksach (etap 34)

Etap 34 podniósł minimum z trzech do **czterech** zadań H/V/U w każdej dziedzinie:
przy czterech jeden trafiony przypadek przesuwa wynik dziedziny o 25 punktów
procentowych, przy trzech — o 33. Dopisane **61 zadań** (22×H, 18×V, 21×U),
łącznie **1573 zadania**.

Pełny `pytest` wykrył przy tym **cztery** błędy, których walidator nie widzi:

| Objaw | Przyczyna |
|---|---|
| `ml-v-wyciek-z-przyszlosci`, `ml-u-niezbalansowane-klasy`, `ef-v-executeupdate`, `ef-u-projekcja` bez tagu `statyczna` | dziedziny `ml` i `entityframework` są w całości statyczne — nowe zadania zapomniały tagu, więc raport twierdziłby, że kod był uruchamiany |
| `prob-h-oczekiwana-liczba-prob`: `"qwerty"` dostawało 0,20 | grupa oceny `["q", …]` — jednoliterowy wzorzec trafia w **dowolny** tekst |
| `test_etap33…`: 60 zadań zamiast 57 | prefiksy `dane-h-srednia`, `prawd-u-warunkowanie`, `c-u-wskaznik`, `prob-u-oczekiwana` były zbyt szerokie i łapały zadania etapu 34 |

Ostatni wiersz to nowy typ błędu: **test pilnujący partii N zadań może przestać
być testem tej partii**, gdy kolejna partia użyje podobnego prefiksu. Rozwiązanie:
prefiksy muszą być pełnymi kluczami (albo ich jednoznacznymi początkami), a test
ma sprawdzać **dokładną liczbę** — wtedy rozszerzenie prefiksu natychmiast
wywala test.

### Próg piąty i domknięcie etapu 35

Etap 35 podniósł minimum z czterech do **PIĘCIU** zadań H, V i U w każdej
dziedzinie i domknął ten ciąg: przy pięciu jeden trafiony przypadek przesuwa
wynik dziedziny o 20 punktów procentowych (przy czterech — o 25, przy trzech —
o 33). Dopisane **213 zadań** (73×H, 66×V, 74×U), łącznie **1786 zadań**.

**Stan progu:** 76 z 76 dziedzin ma co najmniej pięć zadań na każdym poziomie
(`H 387, V 396, U 381`). Wcześniej brakowało 8 dziedzin na H, 65 na V i 73 na U.

| Poziom | Dziedzin do domknięcia | Nowe zadania |
|---|---|---|
| **H** | 73 | 73 |
| **V** | 66 | 66 |
| **U** | 73 | 73 |

Tematy są rozłożone na całą listę dziedzin — od `wiedza-v-powietrze-litr`
(ile waży litr powietrza) przez `kv`-owe pułapki platformowe
(`aws-v-sqs-widocznosc`, `terraform-v-depends-on`), po rozumowanie
wieloetapowe (`rozum-u-trzy-etykiety`, `mat-u-dowod-nie-wprost`).

**Główny błąd tej partii — 50 zadań z grupą oceny obecną w promptcie.**
To ten sam wzorzec, co w etapach 33 i 34, ale na większą skalę: grupę zbudowałem
z **nazwy pojęcia, o które pyta zadanie** (np. `["kolejność", "porządek"]`
w zadaniu o kolejności blokad). Model przepisujący treść zadania dostawał wtedy
punkt za powtórzenie pytania. Reguła, którą zapisuję na stałe: **grupę buduje
się ze słów rozwiązania, a nie z nazw pojęć występujących w pytaniu** — jeśli
zadanie jest o pojęciu, jego nazwa *zawsze* będzie w promptcie.

Trzy dodatkowe pułapki warte zapamiętania:

| Objaw | Przyczyna |
|---|---|
| `rx-v-zachlanne-a-leniwe`: `?x?` dostawało 0,25 | grupa `["?", "*?", "+?"]` — gołe `?` trafia w dowolny tekst |
| `linux-v-uprawnienia-suid`: wzorzec 0,75 | grupa `["s"]` — jednoliterowy wzorzec |
| `csv-u-przyrost-wierszy`: 4 grupy przy poziomie U | `test_etap28_liczba_grup_rosnie_z_poziomem` wymaga 4/5/6 grup dla H/V/U |

Ostatni wiersz wymusił przy dwóch zadaniach **zmianę treści promptu**, a nie
tylko dopisanie frazy — bo nowa grupa też nie mogła trafić w pytanie.

**Znowu kolizje prefiksów (trzeci raz).** `bledy-h-retry` (etap 33 vs 35),
`py-v-domyslny` (etap 33 vs 35), `terraform-h-licznik` (dwa zadania w etapie 35)
i `wzorce-v-fabryka`, `prob-v-wariancja`. Test liczył 57 zadań partii, a widział
60. Prefiksy w testach etapu 35 są teraz **pełnymi kluczami** (212 prefiksów =
212 zadań, sprawdzane skryptem przed zapisem).

**`Uruchom-Windows.bat` bez CRLF.** Plik miał same LF, co na Windowsie psuje
parsowanie bloków `if (...)` i etykiet `goto` w `cmd.exe`. Naprawione, a pilnuje
tego nowy test `test_pliki_bat_maja_konce_linii_crlf` (sprawdza wszystkie `.bat`
w korzeniu: liczba `\r\n` musi równać się liczbie `\n`).

**Tagi `statyczna` ginęły przy regeneracji.** Moduły `etap35_v.py` i `etap35_u.py`
są generowane z plików danych (`tools/etap35_data/`), więc ręcznie dodany tag
znikał po każdym przebiegu buildera — i wracał jako dwa czerwone testy. Tagi
liczy teraz `tools/etap35_data/tagi_static.py`, importowany przez oba buildery,
więc są odtwarzalne.

### Bramki końcowe etapu 35

```
validate_tasks:  1786/1786 OK, 0 problemów, 0 fałszywych punktów, 0 z promptu
audit_answers:   295 czystych / 1491 z problemami / 12119 próbek  (zaprzeczenie!)
E2E pozytywny:   2949,287 / 2949,287 = 100,00%  (0 zadań bez pełnego punktu)
E2E negatywny:   „Nie wiem.”, „abc”, „42”, print(1) → 0,000%
prompt ≥ 0,50:   0 zadań
wzorce < 1,00:   0 zadań
pytest:          358 passed
```

### Bramki po partii #76–#85 (2026-11-15)

```
pytest:          377 passed
validate_tasks:  1786/1786 OK, 0 problemów, 0 fałszywych punktów, 0 punktów z promptu
audit_answers:   297 czystych / 1489 z problemami / 11990 próbek
manifest:        ts-85e7b059969f  (CONTENT bez zmian, RUBRIC e3484909bb32)
rpc DANYCH:      62/62 x 3 rundy = 186/186, 21/21 ataków, V3 bez rozwiązania → False
list --tasks:    EXIT=0, 1810 linii
localbench sandbox: EXIT=0, 7/7 OK
```

**#85 — RPC DANYCH (decyzja użytkownika o „rewrite trigger").** Asercje
wykonuje **rodzic** (`localbench/rpc_grader.py`), dziecko importuje tylko
`kod/solucja.py` i zwraca DANE przez bezpieczny kodek z białą listą typów
(bez `pickle`). W procesie kandydata nie ma testów, klucza, licznika asercji
ani werdyktu — atak V3 z #76 (kradzież klucza z `__defaults__`) przestał
działać: **bez rozwiązania daje `False`**. Treść 62 zadań kodowych nie została
zmieniona (CONTENT bez zmian), zmienił się RUBRIC, który dostał mierzony
kontrprzykład V3. **Jawne ograniczenie:** kandydat znający oczekiwane wartości
wciąż może zwrócić je jako dane — to kontaminacja testów, nie luka w granicy
zaufania. Szczegóły: `RAPORT-85.md`, `docs/code-review.md` §(85).

Pozostałe naprawione: #76/#77/#78/#79/#80 (relacje, kolejność lat, hash
rubryki, `t.domain`), #81/#82 (`localbench sandbox`), #83/#84 (fałszywa
odpowiedź RAG, `flip_semantics`). Macierz ataków i historia:
`docs/code-review.md` §(76)–§(85), `RAPORT-76-84.md`.

### Bramki po #86 (2026-11-15)

```
pytest:          384 passed in 864.52s (stderr pusty)
validate_tasks:  1786/1786 OK, 0 problemów, 0 fałszywych punktów, 0 punktów z promptu
audit_answers:   297 czystych / 1489 z problemami / 11990 próbek, INFRASTRUKTURA 0
manifest:        ts-85e7b059969f  (CONTENT e5d076191582, RUBRIC e3484909bb32) — bez zmian
list --tasks:    EXIT=0, 1810 linii
localbench sandbox: EXIT=0, 7/7 OK
schema:          schema_version = 2, 7 kontrprzykładów #86
resume:          4 odmowy fail-closed (inny RunSpec / plan / nazwa modelu / legacy), 0 skażonych plików
runspec:         SHA-256, pełne planned keys, dokładne prompty i limity, grader rpc-danych-v1
```

**#86 — Immutable RunSpec i fail-closed resume.** Każdy przebieg jakości
dostaje zamrożony `localbench/runspec.py:RunSpec` z hashem SHA-256: pełna lista
`planned_keys` w kolejności wysyłania, dokładne prompty i limity wysłane do
`client.chat()`, komplet pól `Settings`, tożsamość modelu (bez `api_key`),
wersja zestawu zadań i gradera. `schema_version = 2`; jawne stany
`pending/running/scored/error/skipped`. Checkpoint zna **cały plan**, nie tylko
wykonane rekordy, a `resume` **odmawia** (`rc=2`, bez pliku) scalenia różnych
RunSpeców, różnych planów, sprzecznej nazwy modelu albo historycznego patcha —
chyba że podasz `--allow-legacy`. Stare pliki bez RunSpecu są oznaczane jako
niezweryfikowane artefakty, nie zgadujemy ich tożsamości z nazw ani z aktualnego
rejestru. Szczegóły: `RAPORT-86.md`, `docs/code-review.md` §(86).

### Bramki po #87 (2026-11-15)

```
gates.sh:        GATES_EXIT=0, 0 błędów, stderr pusty (jedna bramka, SZEREGOWO)
pytest:          392 passed in 868.95s (384 z #86 + 8 kontrprzykładów #87)
validate_tasks:  1786/1786 OK, 0 problemów, 0 fałszywych punktów
audit_answers:   297 czystych / 1489 z problemami / 11990 próbek, INFRASTRUKTURA 0
manifest:        ts-85e7b059969f — bez zmian; teraz wersjonowany w manifest/
AST:             132 pliki, 0 błędów   |   sandbox 7/7   |   list 1810 linii
markery:         25 toolchain / 367 platform-independent / 392 razem
CI:              3 joby (quick / packaging / full), YAML i bash -n OK
git:             224 pliki w repo, results/ i toolchainy poza repo
```

**#87 — konsolidacja drzewa, packaging i CI (P2).** Martwy
`localbench/tasks.py` (440 linii, Python i tak wybierał pakiet
`localbench/tasks/`) przeniesiono do `archive/legacy/` wraz z manifestem
SHA-256 — **bez usuwania niezrecenzowanej pracy**, zgodnie z oceną.
W tym workspace nie ma zagnieżdżonej kopii `llm-bench/` z opisu oceny (0
duplikatów hash w 123 plikach), więc zamiast kasować opisano `tools/` w
`tools/README.md`. Storage wydzielono z `quality.py` do
`localbench/result_store.py` (alias, nie kopia — zachowanie bez zmian).
`pyproject.toml` daje `pip install -e .` i konsolę `localbench`;
`tests/conftest.py` dokłada markery `toolchain`/`slow` bez zmiany domyślnego
przebiegu; `tools/gates.sh` jest jedną **szeregową** bramką (lekcja z #86:
równoległe bramki produkowały fałszywe `TIMEOUT po 60s`), a
`.github/workflows/ci.yml` ma trzy joby. Po drodze naprawiono dwie luki
świeżego checkoutu: `models.demo.yaml` i `tasks-manifest.json` były w
ignorowanym katalogu, choć wymagają ich testy i bramka. Szczegóły:
`RAPORT-87.md`, `docs/CI.md`, `docs/code-review.md` §(87).

### Bramki po #88 (2026-11-15)

**#88 — P2 cd: podział `quality.py` / CLI (decyzja użytkownika `split`).**
Z `quality.py` wydzielono dosłownym przeniesieniem kodu `scoring.py`
(`summarize`, wagi, progi), `progress.py` (ANSI, kolumny, ETA) i
`scheduling.py` (`przygotuj_plan`: plany, `RunSpec`, stany); z `cli.py`
wydzielono `merge_utils.py` (tożsamość modelu przy scalaniu, reguła
„pomiary nigdy się nie mieszają", metadane). `quality.py`: 1623 → **875**
linii, `cli.py`: 1410 → **1283**. To **aliasy, nie kopie** — dotychczasowe
`monkeypatch.setattr(quality, "_use_color", ...)` i
`monkeypatch.setattr(cli, "_odswiez_wersje_zestawu", ...)` nadal działają,
a `tools/validate_tasks.py`, `tools/audit_klucze.py` i `tasks_version.py`
widzą to samo API. Jedyna świadoma zmiana techniczna: `progress._kolor()`
woła `quality._use_color()` przez leniwy import, żeby kolumny z ANSI i bez
nich miały identyczną szerokość. Treść zadań, rubryki, ocenianie, manifest
`ts-85e7b059969f` i `tools/gates.sh` **bez zmian**; doszło 7 kontrprzykładów
#88 (399 testów razem, 392 z #87 pozostają zielone). Szczegóły:
`RAPORT-88.md`, `docs/code-review.md` §(88).

```
gates.sh:        GATES_EXIT=0, 0 błędów, stderr pusty (full, SZEREGOWO)
pytest:          399 passed in 886.31s (392 z #87 + 7 kontrprzykładów #88)
AST:             136 plików, 0 błędów   |   sandbox 7/7   |   list 1810 linii
manifest:        ts-85e7b059969f — BEZ ZMIAN, ZGODNY True, 1786 zadań
validate:        1786/1786, 0 problemów   |   audit 297/1489/11990, INFRA 0
markery:         25 toolchain / 374 platform-independent / 399 razem
packaging:       Would install localbench-1.0.0   |   bash -n / YAML OK
```

### Bramki po #89 (2026-11-15)

**#89 — domknięcie luk P1 (wybór `p1`).** `meta.settings` przestało być
6-polowym skrótem: `config.settings_snapshot()` jest jedną, kanoniczną
definicją dla `runner`, `autobench` i zamrożonego `RunSpec` (`models` z
`api_key` wyłączone, `settings_schema = 1`). `merge` jest teraz
**fail-closed**: odmawia zestawienia dwóch pomiarów jakości bez
udowodnionego wspólnego planu/gradera/ustawień (`--allow-legacy`,
`--allow-mixed` to jawne zgody zapisane w `meta.merge_identity` i w raporcie);
połączenie warstw `speed`/`swe` z jednym zweryfikowanym `quality` działa bez
zmian. Pełny `runspec-*.json` powstaje **także bez checkpointu** —
`run_quality(..., runspec_dir=...)`, a `runner.run_all()` zawsze przekazuje
katalog wyników. CI: naprawiony `pipefail`, artefakt logów, jawny
`setuptools>=68`, nazwy jobów bez przestarzałych liczb testów; komendy jobów
wykonano lokalnie (`--quick` + pełna bramka + `pip install -e .`), bo w tym
workspace nie ma remote/`gh`, więc **zdalny GitHub Actions nie był
uruchomiony**. Szczegóły: `RAPORT-89.md`, `docs/CI.md`,
`docs/code-review.md` §(89).

```
gates.sh:        GATES_EXIT=0, 0 błędów, stderr pusty (full, SZEREGOWO)
gates.sh --quick:GATES_QUICK_EXIT=0, 382 passed / 25 deselected (symulacja jobu quick)
pytest:          407 passed in 986.50s (399 z #88 + 8 kontrprzykładów #89)
AST:             136 plików, 0 błędów   |   sandbox 7/7   |   list 1810 linii
manifest:        ts-85e7b059969f — BEZ ZMIAN, 1786 zadań, 0 zmian w tasks/
validate:        1786/1786   |   audit 297/1489/11990, INFRASTRUKTURA=0
```

### Rekategoryzacja: 5 poziomów → 6


Dotychczasowe `difficulty` (1–5) mapuję na skalę literową tak, żeby banalne i łatwe
były rozdzielone, a pułapki nie zlewały się ze zwykłymi trudnymi:

| Litera | Poziom | Reguła | Zadań |
|---|---|---|---|
| **B** | basic | `difficulty` 1 — fakty, FizzBuzz, antonimy | 99 |
| **E** | easy | `difficulty` 2 | 299 |
| **M** | middle | `difficulty` 3 bez tagu `edge` / „pulapka” | 186 |
| **H** | hard | `difficulty` 3 z `edge` lub kluczem `pulapka` | 62 |
| **V** | very hard | `difficulty` 4 | 50 |
| **U** | ultra hard | `difficulty` 5 | 20 |

### Kolumna `poz` jest kolorowa (etap 24)

Kolor opowiada to samo, co litera, tylko natychmiast — im trudniejsze zadanie,
tym ostrzejszy odcień. Paleta idzie po kole percepcyjnej i każdy poziom ma inną
jasność, więc gradient czyta się także przy daltonizmie:

| | B | E | M | H | V | U |
|---|---|---|---|---|---|---|
| kolor | jasna zieleń | cyjan | żółty | pomarańcz | czerwień | magenta |
| kod | `\033[92m` | `\033[36m` | `\033[93m` | `\033[38;5;208m` | `\033[91m` | `\033[95m` |

Pomarańcz wymaga 256 kolorów (w palecie 16 go nie ma) — na starym `cmd.exe` H
spada do żółtego `\033[33m`. Kolor nakłada się **po** dopełnieniu kolumny, więc
ANSI nie rozjeżdża tabeli. `--no-color` i `NO_COLOR` wyłączają wszystko.

Oryginalne `difficulty` **zostaje w zadaniach i w JSON** — dzięki temu stare wyniki
(`results/bench-20261110-final.json`) dalej się czytają. Nowe pole `level` liczy
`compute_level()` przy rejestracji, jedno miejsce dla całej bazy.

```
$ py -m localbench doctor
Rejestr: 1786 zadań / 76 dziedzin.
Skala trudności (B basic … U ultra hard): B:109  E:308  M:205  H:387  V:396  U:381
```

## Nowe dziedziny (etap 13): trudna logika, rozumowanie, błędy i anomalie

635 → **681 zadań**, 69 → **72 domeny**. Nie chodziło o liczbę, a o **głębokość**:
dodano 46 zadań na poziomach *trudne* (d3), *bardzo trudne* (d4) i *ekstremalne* (d5).

| Domena | Zadań | d3 | d4 | d5 | Nowe zadania |
|---|---|---|---|---|---|
| `logika` | 45 | 23 | 2 | 1 | sylogizm z zasięgiem, wyspa kłamców, trzy pudełka, trzej tubylcy |
| `matematyka` | 50 | 12 | 7 | 2 | rabaty składane, średnia harmoniczna, procent składany, Heron, szeregi |
| `statystyka` | 19 | 9 | 4 | 3 | Bayes, wariancja z próby, wartość oczekiwana, paradoks Berkeley |
| `dane` | 13 | 6 | 1 | 1 | paradoks Simpsona, mediana vs średnia, punkt procentowy, survivorship bias |
| `rozumowanie` | 10 | 4 | 1 | 1 | pociągi i mucha, wiek, cięcia tortu, wskaźnik bazowy |
| `wnioskowanie` | 4 | 2 | 2 | — | łańcuchy implikacji, antynomia kłamcy, fałszywa dychotomia, zakres zmiennych |
| `bledy` | 4 | 2 | 1 | 1 | kotwica, niespójne dane, korelacja jako przyczyna, błąd ekologiczny |
| `anomalie` | 4 | 2 | 2 | — | anomalia punktowa, level shift, duplikaty w logach |
| `wzorce` | 6 | 1 | 1 | 1 | fałszywy wzorzec, okresowość, sekwencje (w tym 4 wzorce projektowe z etapu 12) |

**Zasada: żadna odpowiedź nie jest opinią.** Wszystko, co da się policzyć, jest liczone
i sprawdzane `number_is`; reszta wymaga konkretnych pojęć (nazwy błędu, zjawiska, warunku).

### Pułapki, na których te zadania stoją

```
rabat 20% + 15%  ≠  35%                    (163,20 zł, nie 156 zł)
+25% potem −25%  ≠  0%                     (−6,25%, bo różne podstawy)
60 km/h i 30 km/h na równych odcinkach     (40 km/h, nie 45 — średnia harmoniczna)
test 99% czuły przy bazie 0,1%             (1,94% chorobowości, nie 99%)
```

Test `test_misleading_tasks_reject_naive_answer` sprawdza, że **naiwna odpowiedź dostaje 0**.
Bez tego zadanie „na pułapkę” nie sprawdzałoby niczego.

### Nowy poziom trudności

`difficulty` ma teraz 5 poziomów, a raport pokazuje je wszystkie:

| Poziom | Etykieta | Zadań w bazie |
|---|---|---|
| 1 | łatwe | 99 |
| 2 | średnie | 299 |
| 3 | trudne | 248 |
| 4 | bardzo trudne | 25 |
| 5 | ekstremalne | 10 |

W raporcie doszły kolumny **„B. trudne”** i **„Ekstrem.”**. Wcześniej d4/d5 liczyły się
do ogólnego wyniku, ale nie było ich widać — teraz widać, czy model faktycznie umie
trudne rzeczy, czy tylko nie sypie się na łatwych.

## Nowe dziedziny (etap 12): SOAP, WebForms, kontenery, .NET, bazy, mobile

569 → **635 zadań** (etap 12), 53 → **69 domen**. Najważniejsze: **Kotlin i PostgreSQL są naprawdę
uruchamiane**, a nie oceniane po słowach.

| Domena | Zadań | Ocena | Co sprawdza |
|---|---|---|---|
| `kotlin` | 7 | **realna kompilacja** (`kotlinc` + JVM) | `data class`, null safety, `when`, `groupBy`, pułapki `==`/`===` i współdzielonej listy |
| `postgres` | 9 | **prawdziwy PostgreSQL 18** (PGlite/WASM) | `GROUP BY`+`HAVING`, funkcje okna, `jsonb`, `generate_series`, pułapki `NULL` i `LIMIT` bez `ORDER BY` |
| `sqlite` | 4 | **realny SQL** (moduł `sqlite3`) + 2 statyczne | `SELECT`, `LIMIT`, afinitet typów, pułapka `:memory:` |
| `docker` | 5 | statyczna | warstwy i cache, build wieloetapowy, pułapka tagu `latest`, `compose.yaml` |
| `kubernetes` | 4 | statyczna | Pod/Deployment/Service, probes, pułapka braku `limits` i `OOMKilled` |
| `entityframework` | 4 | statyczna | `DbContext`, migracje, pułapki lazy loadingu i `AsNoTracking` |
| `android` | 4 | statyczna | cykl życia Activity, Intent, pułapka I/O na wątku głównym, RecyclerView |
| `androidsdk` | 4 | statyczna | struktura SDK i poziomy API, `adb`, flavor'y Gradle, pułapka `targetSdk` |
| `wzorce` | 4 | statyczna | grupy GoF, Strategy, Factory vs Builder, pułapka Singletona |
| `soap` / `webforms` / `mvvm` / `nhibernate` / `orm` / `powerbi` / `vbnet` | po 3 | statyczna | koperta SOAP i WSDL, cykl życia i ViewState, `INotifyPropertyChanged`, sesje NH, N+1 i Identity Map, model gwiazdy i `CALCULATE`, `Handles`/`WithEvents` |

### Dlaczego Kotlin i PostgreSQL są wykonywane

Zamiast „opisać, jak pewnie działa”, sprawdzamy wynik:

```
kotlinc Answer.kt -include-runtime -d answer.jar  →  java -jar answer.jar  →  porównanie stdout
node tools/pg/run_sql.mjs  →  prawdziwy PostgreSQL 18 (WASM), wynik zapytania porównany z oczekiwanym
```

### Przygotowanie narzędzi i izolacji benchmarku

**Windows:** `py tools\przygotuj_narzedzia.py` (albo `tools\Uruchom-Windows.bat --tylko-narzedzia`).
`--sprawdz` tylko diagnozuje; `--tylko` wybiera `mingw`, `node`, `pglite`, `java`,
`kotlin` albo `python` wraz z bezpośrednimi zależnościami. Skrypt pomija już
dostępne narzędzia i kontynuuje, jeśli jedno z pobrań zawiedzie.

Skrypt pobiera MinGW-w64 na Windows x64, Node.js LTS, JDK 21 (Temurin), Kotlin
i PGlite (z `tools/pg/package-lock.json`). Binaria trafiają do `tools/`, bez
zmiany systemowego `PATH`. Pakiety z `requirements.txt` instaluje w użytym
Pythonie 3.11+; zalecamy uruchomienie skryptu z aktywnym venv.

**Pełna ocena wykonawcza wymaga Linuksa ze zweryfikowaną izolacją.** Natywny
Windows i macOS nie mają backendu izolacji; same toolchainy tego nie zmienią.
Można użyć Linuksa w VM lub WSL2, o ile sonda przechodzi. W WSL2 trzymaj kopię
repo w linuksowym systemie plików (np. `~/llm-bench`), nie pod `/mnt/c` lub
`/mnt/w`. Przykładowe przygotowanie w Debianie/Ubuntu:

```bash
sudo apt install build-essential bash git jq ripgrep mount util-linux libseccomp2 python3-venv
python3 -m venv .venv
source .venv/bin/activate
python3 tools/przygotuj_narzedzia.py
python3 -m localbench sandbox
```

`setpriv` musi obsługiwać Landlock i seccomp, a jądro m.in. przestrzenie nazw
użytkownika oraz montowań. Decyduje wynik `sandbox`: do pełnej oceny potrzebny
jest tryb `isolated`; `refused` oznacza, że zadania wykonawcze pozostaną poza
mianownikiem. Skrypt nie instaluje WSL, nie zmienia polityki systemu ani nie
wyłącza izolacji. Opcjonalna kompilacja C# (`--cs-compile`) wymaga osobno .NET SDK.

#### Uruchomienie benchmarku z Windows przez WSL2

Jeśli `Ubuntu` w WSL ma Pythona 3.10 lub `setpriv` bez obsługi Landlock/seccomp,
zainstaluj osobną dystrybucję, np. `wsl --install -d Ubuntu-26.04`. Nie trzeba
usuwać ani aktualizować starej. Po pierwszym uruchomieniu nowej dystrybucji:

```bash
sudo apt update
sudo apt install build-essential git jq ripgrep mount util-linux libseccomp2 python3-venv
```

Z PowerShella:

```bat
py tools\uruchom_wsl.py --distro Ubuntu-26.04 --prepare -- run --models-file models.lmstudio.yaml --layers quality --task kod-fizzbuzz
```

Launcher startuje wybraną dystrybucję i kopiuje bieżące pliki śledzone przez Git
(wraz z lokalnymi zmianami) do osobnej kopii w `~/.local/state/localbench-wsl/`.
Nie kopiuje historii Git, starych wyników, modeli GGUF, Windowsowych toolchainów
ani typowych plików z kluczami. Użyj `--include ścieżka/do/pliku` przed `--`,
by dołączyć dodatkowy nieśledzony plik projektu. Launcher sam dołącza lokalny
helper PGlite, jeżeli istnieje. Konfiguracja modeli musi wskazywać adres
serwera dostępny z WSL; launcher nie zmienia adresów ani nie przenosi modeli.
Jeśli LM Studio działa na Windowsie, a WSL używa NAT, `127.0.0.1` wskazuje
sam Linux. Sprawdź adres bramy poleceniem `wsl -d Ubuntu-26.04 -- ip route show default`
i użyj go zamiast `127.0.0.1` w `base_url` w konfiguracji przeznaczonej dla WSL.

Podaj `run` lub `autobench` po `--` wraz z ich opcjami. Ścieżki wejściowe
podawaj jak w Linuksie (względne względem kopii repo). `--output` to wyjątek:
wybiera katalog względny wobec repo Windows, w którym powstanie osobny
podkatalog przebiegu. Domyślnie: `results/wsl/<RUN_ID>`.

`--prepare` bez `--python` tworzy lub używa `~/.venvs/localbench` w wybranej
dystrybucji i uruchamia `przygotuj_narzedzia.py` w nowej kopii repo. Dla innego
istniejącego środowiska można podać `--python '~/moja-venv/bin/python'`; `~`
oznacza wtedy katalog domowy użytkownika WSL. Launcher nie instaluje pakietów
systemowych ani nie zmienia ustawień bezpieczeństwa.
Jeśli pobranie opcjonalnego toolchaina zawiedzie, launcher wyświetli ostrzeżenie
i nadal sprawdzi izolację. Zadania korzystające z brakującego narzędzia mogą być pominięte.
Benchmark ruszy wyłącznie, jeśli `sandbox --json` zwróci tryb `isolated`.
Sam WSL2 to za mało: sprawdź, czy `setpriv --help` pokazuje `--landlock-access`
i `--seccomp-filter`. Projekt wymaga Pythona 3.11 lub nowszego. Launcher
sprawdza oba warunki przed kopiowaniem; nie instaluje dystrybucji i nie obchodzi sondy.

Wyjście benchmarku widać na żywo w terminalu; kopia trafia do `wsl-console.log`
w katalogu przebiegu. Kolory ANSI włączają się automatycznie w obsługującym je
terminalu. Użyj `--color always` lub `--color never` przed separatorem `--`.
Wyniki i checkpointy są kopiowane na Windows w trakcie przebiegu i po jego
zakończeniu. `Ctrl+C` prosi benchmark o zapis i czeka na ostatnią kopię.
Po zamknięciu terminala, zatrzymaniu WSL lub awarii nie da się zagwarantować
ostatniej kopii. Dostępne pliki z zachowanej kopii linuksowej można odzyskać
w tej samej dystrybucji; podaj identyfikator wypisany na starcie:

```bat
py tools\uruchom_wsl.py --distro Ubuntu --recover RUN_ID
```

### Trzy poziomy oznaczeń w raporcie

| Znacznik | Znaczenie |
|---|---|
| _(brak)_ | realne wykonanie (kompilacja, skrypt, SQL) |
| `` `stat.` `` | cała domena oceniana przez analizę treści odpowiedzi — brak toolchaina |
| `` `stat. częściowo` `` | część zadań wykonana (np. SQL w PostgreSQL), część opisowa (np. RLS, afinacja typów) |

`doctor` pokazuje to samo w konsoli, osobno dla domen w pełni statycznych i mieszanych.

## Nowe dziedziny (etap 11): Python, PowerShell, .NET, chmura, dane, ML

518 → **569 zadań** (etap 11), 39 → **53 domeny**. Dodano obszary, o które prosiłeś — część z nich
**nie ma toolchaina** w środowisku (brak `pwsh`, `windbg`, `dotnet`), więc są oceniane
statycznie, ale **wyraźnie oznaczone** — nigdzie nie udajemy, że kod został uruchomiony.

| Domena | Zadań | Ocena | Co sprawdza |
|---|---|---|---|
| `python` | 7 | **realne wykonanie** | listy składane, grupowanie, dekorator, generator fib, własne wyjątki, pułapka mutable default, pułapka płytkiej kopii |
| `powershell` | 5 | statyczna | pipeline vs `Where-Object`, `$PSItem`, pułapka pojedynczych cudzysłowów, `-ErrorAction`, `Try/Catch` |
| `windbg` | 4 | statyczna | `!analyze -v`, symbole/`.symfix`, `k`/call stack, pułapka braku PDB |
| `winforms` | 3 | statyczna | marshaling wątków (`Invoke`), `Application.DoEvents`, cykl życia formularza |
| `wpf` | 3 | statyczna | MVVM, `INotifyPropertyChanged`, pułapka DataContext |
| `wcf` | 3 | statyczna | konfiguracja bindingu, timeout, `FaultContract` |
| `azure` | 4 | statyczna | RBAC vs klucze, pułapka klucza w kodzie, `DefaultAzureCredential`, App Service |
| `gcp` | 4 | statyczna | IAM, pułapka publicznego bucketu, Cloud Run, `gcloud` vs konsola |
| `grpc` | 3 | statyczna | proto3, pułapka HTTP/1 vs HTTP/2, streaming |
| `olap` | 2 | statyczna | gwiazda vs płatek śniegu, miary vs wymiary |
| `hurtownia` | 2 | statyczna | ETL vs ELT, SCD typ 2 |
| `ml` | 4 | statyczna | przeuczenie, precision/recall, walidacja k-krotna, pułapka wycieku danych |
| `nuget` | 4 | statyczna | `PackageReference`, pułapka Central Package Management, wersjonowanie semver |
| `yaml` | 3 | statyczna | typy skalarne (int vs string), lista blokowa, pułapki wcięć |

**Jak działa ocena statyczna.** Odpowiedź jest normalizowana (lowercase, zwijanie białych
znaków, **usuwanie polskich diakrytyków**) i sprawdzana względem grup wymaganych pojęć.
Wynik = ułamek trafionych grup, więc zadanie wieloczęściowe może dać 0,5. Wzorzec daje 1,0,
odmowa odpowiedzi albo bełkot — 0,0.

```python
from localbench.static_eval import must_have

ev = must_have([["liczb", "int", "integer"], ["napis", "string", "str"]])
ev("Bez cudzysłowów to liczba int, w cudzysłowach napis str.")  # (1.0, '')
```

**Skąd wiadomo, co było wykonane.** Każde zadanie statyczne ma tag `statyczna`.
`doctor` pokazuje zbiorczo:

```
Rejestr: 635 zadań / 69 dziedzin.
Ocena statyczna (44 zadań): azure, gcp, grpc, hurtownia, ml, nuget, olap, powershell, wcf, windbg, winforms, wpf, yaml — brak toolchaina (pwsh, WinDbg, .NET, cloud), ocena przez analizę odpowiedzi.
```

W raporcie dochodzą dwie rzeczy: sekcja **„Uwaga o metodzie oceny”** (nagłówek §4) oraz
znacznik `` `stat.` `` przy dziedzinie w tabeli „Wyniki według dziedzin”. Jeśli chcesz mieć
te obszary policzone przez realne wykonanie — doinstaluj `pwsh` / .NET SDK na maszynie
Windows i zamień `evaluator` na `test_code`; struktura zadań jest na to gotowa.

## Nowe dziedziny (etap 10): C, C++, Java — ocena przez realną kompilację

495 → **518 zadań**, 36 → **39 domen**. Trzy języki dodane dlatego, że można je **naprawdę
skompilować i uruchomić** w tym środowisku (gcc 14, g++ 14, javac/java 11):

| Domena | Zadań | Co sprawdza |
|---|---|---|
| `c` | 8 | printf, pętle, wskaźniki, tablice, `malloc/free`, struktury, pułapka dzielenia całkowitego |
| `cpp` | 7 | `std::string`, `vector`, klasy z `const`, `sort` z lambdą, `unique_ptr`/`std::move`, `std::map`, pułapka przekazywania przez wartość |
| `java` | 8 | `main`, pętle, `StringBuilder`, `ArrayList`+sortowanie, `HashMap`, interfejs, `try/catch/finally`, pułapka `==` vs `equals` |

**Jak są oceniane:** kod z odpowiedzi jest kompilowany, uruchamiany w tmpdir i porównywane
jest wyjście (`expected_stdout`). Nie ma punktów za „wygląda dobrze”.

**Brak kompilatora nie daje 0 pkt.** `ToolchainMissing` jest klasyfikowany jako błąd
infrastruktury: zadanie jest pomijane i **nie wchodzi do mianownika**. `doctor` pokazuje:

```
Kompilatory: C, CPP, JAVA — zadania C/C++/Java oceniane przez realną kompilację.
```

**Zakazane konstrukcje.** Pole `forbid_in_code` pozwala sprawdzić nie tylko wynik, ale
i metodę: zadanie „policz długość napisu **bez** `strlen`” odrzuca rozwiązanie z `strlen`,
nawet gdy wyjście jest poprawne.

## Kontrola jakości ocen (dwa niezależne walidatory)

```bash
python3 tools/validate_tasks.py     # czy wzorce dają 1.0, a puste/„nie wiem” 0.0
python3 tools/audit_answers.py      # pełny audyt: wzorce, parafrazy, bełkot, podmienione liczby
```

`audit_answers.py` sprawdza dla **każdego** zadania: wzorzec (musi dać 1.0), odpowiedzi puste i odmowy
(muszą dać 0), bełkot (0), a dla zadań liczbowych — **podmienioną liczbę** (musi dać 0) i dla słów
kluczowych — **usunięcie każdego wymaganego konceptu** (ocena musi spaść). Aktualny stan:
**495/495 zadań czystych, 3000 próbek** (plus osobny zestaw 120 zadań sprawdzany dodatkowymi wariantami: parafrazy, bełkot, ciągi liczb bez odpowiedzi).

### Dodane dziedziny (etap 7)

| Dziedzina | Liczba | Jak jest oceniana |
|---|---|---|
| kryptografia | 19 | szyfry klasyczne (Cezar/Rot13/Vigenère), RSA i Diffie-Hellman, odwrotność modularna, φ(n), CRT, XOR/Base64/HMAC — wzorce policzone niezależnie |
| logika (uzupełnienie) | +13 | kwantyfikatory i zbiory, bramki/CNF, przejście w dowodzie nie wprost, falsyfikacja, planowanie (misjonarze, Hanoi), Sudoku, maski bitowe |
| prawdopodobieństwo (uzupełnienie) | +14 | klasyczne, warunkowe (pułapka 5/18 vs 5/36), Bayes (choroba, maszyny), wartość oczekiwana i wariancja, dwumianowy, Poisson, Monty Hall |
| wektory | 11 | suma/iloczyn skalarny, długość i normalizacja, iloczyn wektorowy i mieszany, kąt, rzut, prostopadłość |
| macierze | 15 | mnożenie (także nieprzemienność), wyznaczniki 2×2 i 3×3, transpozycja, macierz odwrotna, układy, rząd, wartości własne, obrót |
| algorytmy | 14 | wyszukiwanie binarne (liczba porównań i implementacja), złożoności, master theorem, ONP, plecak, LIS, Levenshtein, schody, Dijkstra, kontrprzykład zachłanności, merge sort |
| struktury danych | 13 | stos/kolejka, kopiec (tablica), BST (pre-order i implementacja), tablica mieszająca z próbkowaniem, AVL, trie, kolejka cykliczna, top-k, nawiasy, LRU |
| narzędzia | 9 | Docker (obraz kontener, Dockerfile), kubectl, git bisect, SSH/known_hosts, tar, systemd, curl+JSON, umask |
| Linux (uzupełnienie) | +11 | procesy (pgrep/kill), df vs du, chmod 750, grep -c, awk, sed -i, sort -nr, glob i `rm`, cron, przekierowania, setuid |
| Logo | 12 | **własny mini-interpreter** (`localbench/logo.py`): żółw, `repeat`, procedury z parametrami, rekurencja — ocena na podstawie geometrii rysunku |

Zadania Logo są naprawdę wykonywane: ocena sprawdza liczbę odcinków, ich długości, domknięcie figury,
kąty oraz przerwy po `penup`. Dzięki temu `repeat 4 [ fd 100 rt 45 ]` dostaje 0 (figura się nie domyka),
a `repeat 4 [ fd 100 rt 90 ]` — 1.0.

## Raport: co odpowiedział każdy model i jaka była poprawna odpowiedź

Każdy przebieg generuje **cztery** pliki w katalogu wyników:

| Plik | Zawartość |
|---|---|
| `raport-*.md` | podsumowanie: tabela modeli, dziedziny, kompetencje, porażki, werdykt |
| `szczegoly-*.md` | **pełny raport per test**: dla każdego modelu odpowiedź, jakiej udzielił, obok odpowiedzi wzorcowej (`expect`/`solution`) i werdyktu ✅/🟡/❌ |
| `szczegoly-*.csv` | to samo w CSV (średnik, UTF-8 BOM) — otwiera się w Excelu; jedna linia = jeden test jednego modelu |
| `latest-*` | kopie najnowszego przebiegu do szybkiego podglądu |

Raport szczegółowy można wygenerować ponownie z dowolnego pliku JSON:

```bash
python3 -m localbench answers results/bench-20260101-1200.json
python3 -m localbench answers results/bench-20260101-1200.json --only-wrong --max-answer 4000
```

## Kolejność zadań i ETA (etap 26)

Zadania są **przemieszane** tak, żeby koszt był równo rozłożony — nie leżą już
dziedzinami. Powód: koszt zadania waha się 12× (polski 1,2 s, androidsdk 15 s),
więc w starej kolejności ETA myliła się o 28% średnio, a fale przy `--jobs N`
miały sumę różniącą się nawet 18×.

```
py -m localbench run --models-file models.lmstudio.yaml            # domyślnie przemieszane
py -m localbench run ... --no-shuffle                              # kolejność rejestru
py -m localbench run ... --shuffle-seed 7                          # inny plan, ten sam zbiór
py -m localbench run ... --jobs 4                                  # fale po 4, wyrównane
```

| metryka | rejestr | przemieszane |
|---|---|---|
| rozrzut kosztu w oknach przebiegu | 125% | **6%** |
| rozrzut fali `--jobs 4` | 1256% | **409%** |
| rozrzut fali `--jobs 8` | 962% | **191%** |
| błąd ETA (symulacja z szumem) | 28% | **3,5%** |

ETA liczy się teraz z **sumy kosztu pozostałych zadań**, a nie ze średniej
z tego, co już poszło — dzięki temu zmiana rodzaju zadań nie przestawia prognozy.
Przemieszanie jest deterministyczne (to samo `--shuffle-seed` = ta sama kolejność),
więc wyniki pozostają porównywalne.

## Prawdziwe tokeny i tok/s z LM Studio (a nie szacunek)

LM Studio ma dwa API i **tylko jedno podaje prawdziwe statystyki**:

| endpoint | `usage` | `stats` (tok/s, TTFT) |
|---|---|---|
| `/v1/chat/completions` (OpenAI-compatible) | tak | **`{}` — pusty obiekt** |
| `/api/v0/chat/completions` (natywne, LM Studio ≥ 0.3.6) | tak | **tak — `tokens_per_second`, `time_to_first_token`, `generation_time`** |

Dlatego mierzenie szybkości idzie przez `/api/v0` i **bez streamu** (w streamie LM Studio
nie przysyła ani `usage`, ani `stats` — bug lmstudio-ai/lmstudio-bug-tracker#676).
Detekcja `/api/v0` odbywa się raz na model, nie per zadanie.

W logu widać różnicę w kolumnie `tok wy`:

* `264` — dokładna liczba tokenów z `usage` (tokenizer modelu),
* `~7` — szacunek, gdy serwer nie podał `usage` (wtedy liczone są fragmenty streamu).

```json
// POST http://127.0.0.1:1234/api/v0/chat/completions
{"usage": {"prompt_tokens": 24, "completion_tokens": 53, "total_tokens": 77},
 "stats": {"tokens_per_second": 51.44, "time_to_first_token": 0.111,
           "generation_time": 0.954, "stop_reason": "eosFound"}}
```

Gdyby serwer nie podał `usage`, jest jeszcze tokenizer modelu:
`POST /api/v0/tokenize` → `len(tokens)` = dokładna liczba tokenów dowolnego tekstu.

## Szybki start

```bash
cd llm-bench
pip install -r requirements.txt          # requests, PyYAML, pytest

# 1. Uruchom swoje modele (każdy na innym porcie) — patrz servers.example.sh
llama-server -m models/qwen2.5-7b-instruct-q4_k_m.gguf -c 8192 -t 8 --port 8080

# 2. Sprawdź, czy harness widzi serwer i czy raportuje timings
python -m localbench doctor

# 3. Pełny przebieg
./run_all.sh
# albo tylko wybrane warstwy / modele:
python -m localbench run --only qwen2.5-7b-q4 --layers speed quality

# 2 zadania naraz (szybciej; tok/s i TTFT będą zaniżone — to przepustowość):
python -m localbench run --models-file models.yaml --jobs 2
```

`--jobs` wygrywa z plikiem konfiguracyjnym, ale tylko gdy podasz go jawnie —
bez flagi obowiązuje `concurrency` z konfiguracji. Wartości < 1 są odrzucane
z komunikatem. W trybie równoległym serwer **nie** jest czyszczony między
zadaniami (kasowałoby kontekst zadania generowanego obok); raport pokazuje to
jako `context_isolation_ok: false` z wyjaśnieniem.

Wynik: `results/raport-*.md` (raport dla ludzi) + `results/bench-*.json` (pełne odpowiedzi modeli, do audytu).

### Kompilator dla zadań C/C++

Zadania C i C++ są **realnie kompilowane i uruchamiane**. Wybierany jest GCC —
wspólny dla obu systemów: na Linuksie `gcc`/`g++`, na Windowsie **MinGW-w64**
(te same nazwy: `gcc.exe`/`g++.exe`, te same flagi). Fallback: clang, potem MSVC.

* **Windows:** `pacman -S mingw-w64-ucrt-x86_64-gcc` (MSYS2) i dodaj
  `C:\msys64\ucrt64\bin` do PATH. MSVC z Visual Studio też zadziała (wykrywany
  przez `vswhere`), ale to ścieżka awaryjna.
* **Linux:** `apt install gcc g++`.

Brak kompilatora **nie zeruje** zadań — są pomijane z adnotacją, a `doctor` pokazuje,
czym kompiluje: `Kompilatory: C (gcc), CPP (gcc), JAVA, ...`.

## Realny przebieg na małym sprzęcie (2 vCPU / 1,9 GB RAM) — sprawdzony end-to-end

Ten wariant jest w repo gotowy do powtórzenia: `models.real.yaml` + binarka llama.cpp w `bin/`.

```bash
cd llm-bench

# model: Qwen2.5-1.5B-Instruct Q4_K_M (1,07 GB) — największy, który się mieści
ls models/qwen2.5-1.5b-instruct-q4_k_m.gguf

# serwer — UWAGA na -np 1 (patrz niżej)
rm -f server.log && setsid nohup ./bin/llama-server \
  -m models/qwen2.5-1.5b-instruct-q4_k_m.gguf --host 127.0.0.1 --port 8080 \
  -c 2048 -t 2 -b 128 -ub 128 -lm none -np 1 --no-webui > server.log 2>&1 < /dev/null &
sleep 45 && curl -sS http://127.0.0.1:8080/health

python -m localbench run --models-file models.real.yaml --layers quality speed \
  --domain kryptografia logo macierze wektory algorytmy struktury_danych narzedzia git \
  --max-tokens-cap 512
```

**Wynik referencyjny (ten kontener): 51,6% (58,3/113 zadań), decode 12,6 tok/s, prefill ~75 tok/s, TTFT 1,4 s.**
Raport: `results/raport-final.md`, dane: `results/bench-20261110-final.json`.

### Dobór modelu pod limit RAM (zmierzone, nie zgadywane)

| Model | Wagi Q4_K_M | Wejdzie? |
|---|---|---|
| Qwen2.5-1.5B-Instruct | 1,07 GB | ✅ tak (RSS serwera 1,22–1,33 GB) |
| Qwen2.5-3B / Llama-3.2-3B | 1,93–2,10 GB | ❌ nie — OOM przy ładowaniu |
| Qwen3-4B | 2,50 GB | ❌ nie |

### Pułapka: OOM przy 4 slotach

`llama-server` domyślnie tworzy **kilka slotów** i każdy ma własny KV cache. Przy 2048 kontekstu
to kilkaset MB ekstra i proces ginie po ~15–30 min (kernel `Killed process`, RSS ~1,65 GB —
twardy sufit kontenera). Objawy w harnessie: `BLAD: Blad polaczenia` w kolejnych zadaniach.
Rozwiązania (wszystkie włączone w tym repo):

- `-np 1` — jeden slot (RSS bazowy 1,22 GB zamiast 1,35 GB),
- `--max-tokens-cap 512` — twardy limit odpowiedzi; bez niego jedna „runaway” generacja
  (315 s, 0,88 tok/s) dobija pamięć,
- `slow_streak` — harness przerywa serię po 3 kolejnych błędach zamiast marnować 20 min,
- błędy infrastruktury (zerwany stream, brak połączenia) **nie wchodzą do mianownika** —
  są liczone jako `model_errors`, więc wynik nie jest sztucznie zaniżony.

Gdy serwer padnie w trakcie, **nie powtarzaj całego przebiegu** — dokończ brakujące zadania
i scal wyniki:

```bash
# 1. zobacz, czego brakuje (błędy infrastruktury mają error=True)
python -m localbench answers results/bench-*.json --errors-only

# 2. dokończ tylko brakujące zadania
python -m localbench run --models-file models.real.yaml --layers quality \
  --task tool-dockerfile tool-kubectl --max-tokens-cap 320

# 3. scal: dla każdego zadania wygrywa odpowiedź oceniona, błąd nigdy nie przesłania wyniku
python -m localbench resume results/bench-20261110-122128.json \
  results/bench-20261110-122653.json results/bench-20261110-123208.json \
  --out results/bench-final.json --report results/raport-final.md
```

`resume` przelicza wynik **tą samą funkcją** co przebieg (`quality.summarize`), więc liczby
są identyczne jak przy jednym czystym uruchomieniu — to nie jest „sklejanie” dwóch procentów.

## Automatyczny przebieg po katalogu (Windows)

Masz modele porozrzucane po podkatalogach i chcesz przetestować **wszystkie** bez ręcznego wpisywania portów?
`autobench` robi to sam: znajduje GGUF-y, dla każdego uruchamia `llama-server`, mierzy, zamyka serwer,
a na końcu składa jeden raport.

**Dwa kliknięcia (Windows):**

```bat
autobench.bat                 :: pełny przebieg na C:\Users\Archilmstudio\models
autobench.bat --dry-run       :: najpierw zobacz plan: wykryte modele + dobrane flagi
```

**Ręcznie — dokładnie z Twoimi flagami:**

```bat
python -m localbench autobench ^
  --models-dir "C:\Users\Archilmstudio\models" ^
  --base-args "-ngl 99 -ncmoe 40 -fa 1 -b 4096 -ub 2048 -c 49152 -t 6" ^
  --layers speed quality swe
```

Co robi `autobench`:

- **skanuje rekurencyjnie** katalog (i podkatalogi), czyta nagłówek GGUF → architektura, liczba warstw, liczba ekspertów;
- **skleja shardy** (`*-00001-of-00003.gguf` + reszta = jeden model, nie trzy);
- **flagi MoE vs gęste**: Twoje sprawdzone flagi (m.in. `-ncmoe 40`, `-c 49152`) stosuje do modeli MoE;
  dla modeli gęstych `-ncmoe` nie ma sensu, więc dobiera `-b/-ub/-c`, a `-t` dziedziczy z Twojej konfiguracji;
- **jeden serwer na raz** — startuje, czeka na `/health`, robi probe generacji, benchmarkuje, zamyka (`taskkill /T`);
- **wykrywa już uruchomiony serwer** (np. Twój Qwen na `:8080`) i podpina się bez restartu — nie zabije Ci sesji;
- **zapisuje na bieżąco** (`results/latest.json` po każdym modelu) — Ctrl+C nie traci wyników;
- **timeout startu** z podglądem logu serwera, gdy model nie wstanie (zły `-ncmoe`, OOM, brak `-ngl` na CPU).

Wyniki: `results/latest.md` (raport) + `results/latest.json` + `results/przebiegi/` (plik per model i budżet czasu).

### Gdy chcesz rozdzielić przebiegi

Każdy model możesz też puścić osobno (np. w nocy osobno duże modele) i scalić raporty:

```bash
python -m localbench run --models-file models.yaml --only qwen3-35b --layers speed quality
python -m localbench merge results/bench-*.json --out results/scalony.md
```

## Windows: „Python was not found” i inne pułapki

Komunikat `Python was not found; run without arguments to install from the Microsoft Store`
oznacza, że `python` trafiło na **zaślepkę Microsoft Store**, a nie na interpreter.
To nie jest problem harnessu — Pythona po prostu nie ma w `PATH`.

```bat
REM 1. Sprawdź, co jest w systemie (pomija zaślepkę)
tools\szukaj_python.bat

REM 2. Albo uruchom od razu właściwym poleceniem:
py -m localbench doctor --models-file models.lmstudio.yaml

REM 3. Albo użyj gotowego uruchamiacza (sam znajduje Pythona i zależności)
Uruchom-Windows.bat
Uruchom-Windows.bat run --layers quality --max-tokens-cap 512
```

Kolejność prób: `py` (launcher z python.org) → `python3` → `python`. Zaślepka z MS Store
odpowiada na `python`, ale **nie ma `sys`**, więc każda z nich jest odrzucana, dopóki
któraś nie odpowie na `-c "import sys"`.

Wymagany **Python 3.10+** (kod używa `X | None` w adnotacjach; wszystkie moduły mają
`from __future__ import annotations`, więc 3.9 nadal by poszło, ale nie jest testowane).

**Windows a piaskownica:** limity `preexec_fn` (`RLIMIT_AS`, `RLIMIT_NPROC`) są tylko
dla POSIX — na Windows harness ich nie ustawia (wcześniej wywalało to każde zadanie kodowe).
Izolacja przez `unshare` też jest linuksowa, więc na Windows kod z odpowiedzi modelu
działa **bez odcięcia sieci** — oceń sam, czy chcesz uruchamiać cudzy kod lokalnie.

## LM Studio jako backend

LM Studio wystawia API OpenAI-compatible, więc działa bez zmian w kodzie:

1. LM Studio → **Developer** → **Start Server** (port 1234) i wczytaj model.
2. `curl http://127.0.0.1:1234/v1/models` → skopiuj `id` modelu.
3. `models.lmstudio.yaml`:
   ```yaml
   models:
     - name: qwen2.5-1.5b-instruct
       base_url: http://127.0.0.1:1234
       model_id: qwen2.5-1.5b-instruct   # id z LM Studio (inaczej błąd 400)
   ```
4. `python -m localbench doctor --models-file models.lmstudio.yaml` → musi pokazać
   `[OK ] ... ok (openai-compatible)`.
5. `python -m localbench run --models-file models.lmstudio.yaml --layers quality speed`

**Czego nie ma w LM Studio:** natywnych `timings`, `/props`, `/slots`, `/completion`.
Skutki: tok/s są **szacowane z zegara** (oznaczone jako `szacunek z zegara`), a izolacja
kontekstu opiera się wyłącznie na nowej rozmowie + `cache_prompt=false` (`context_cleared`
będzie `False`). Sama **ocena jakości jest w pełni porównywalna**.
Szczegóły: `docs/przewodnik.md` → Etap 9.

## Konfiguracja modeli

`models.yaml` — jedna pozycja = jeden `llama-server`:

```yaml
models:
  - name: qwen2.5-7b-q4
    base_url: http://127.0.0.1:8080        # port Twojego llama-server
    source: "Qwen2.5-7B-Instruct, Q4_K_M"  # trafia do raportu
```

Masz jeden model na raz? Zmieniaj `base_url`/port przy każdym przebiegu i podawaj `--only`.
Tryb routera `llama-server --models-dir ...` też działa: ustaw `model_id` na nazwę z katalogu modeli.

## Przydatne flagi

```bash
python -m localbench list --tasks            # co dokładnie jest w zestawie zadań
python -m localbench doctor --json           # diagnostyka serwerów jako JSON
python -m localbench run --dry-run           # plan bez wysyłania zapytań

python -m localbench run --layers speed --speed-runs 10
# postęp: linia na każde zadanie (numer, %, klucz, ocena, ETA) — wyłącz przez -q
python -m localbench run --layers quality --domain kod debug matematyka
python -m localbench run --layers quality -q          # tylko podsumowanie (np. do logu w pliku)
python -m localbench run --layers quality -v          # dodatkowo wynik każdego zadania
python -m localbench run --layers quality --domain csharp      # tylko C#/.NET
python -m localbench run --layers quality --domain polski angielski
python -m localbench run --layers quality --task kod-bugfix instr-json
python -m localbench run --layers swe --repos ledgerlite --swe-steps 20 -v
python -m localbench report results/bench-20260101-120000.json   # raport z gotowych danych
```

## Jak to czytać (i czego nie przeceniać)

- **Jakość**: 16 zadań to sygnał, nie wyrok. Wystarcza, by odsiać modele, które „wyglądają dobrze w czacie,
  ale sypią się na testach”. Do decyzji o produkcyjnym modelu dołóż własne zadania domenowe.
- **mini-SWE**: 3 mini-repo (~50–100 linii każda) — łatwiejsze niż DeepSWE/SWE-bench, ale format ten sam:
  agent, narzędzia, ukryte testy, brak możliwości oszukania przez podmianę testów (ocena na osobnej kopii katalogu).
- **Speed**: liczby są ważne wyłącznie dla Twojej maszyny, kwantyzacji i flag serwera. Porównuj modele
  uruchomione z **identycznym** `-c`, `-t`, `-fa`, inaczej mierzysz konfigurację, nie model.
- **Modele z „thinking”** (np. Qwen3) zużywają tokeny na rozumowanie. Porównuj je w osobnych wariantach
  (`thinking on/off`), bo inaczej przegrywają na czasie, choć mogą mieć lepszą jakość.
- **Temperature 0 + seed** = powtarzalność, nie gwarancja identycznych odpowiedzi (szczególnie na CPU
  z różnymi backendami). Przy ważnych decyzjach powtórz warstwę jakości 2–3 razy.

## Demo bez modeli (mock)

Chcesz zobaczyć, jak wygląda raport, zanim pobierzesz GGUF-y? Uruchom:

```bash
./tools/demo_offline.sh          # startuje 3 mock-serwery i robi pełny przebieg
```

Przykładowy wynik (dokładnie tak wygląda raport z prawdziwych modeli):

| # | Model | Jakość | mini-SWE | decode tok/s | prefill tok/s | TTFT |
|---|---|---|---|---|---|---|
| 1 | mock-szybki-duzy | 93.80% | 100.00% | 210.0 | 1400 | 12 ms |
| 2 | mock-sredni | 43.80% | 100.00% | 95.0 | 620 | 26 ms |
| 3 | mock-maly-szybki | 37.5% | 0.0% | 330.0 | 900 | 12 ms |

To dane z **mocka** (nie z prawdziwych modeli) — służą wyłącznie do sprawdzenia narzędzia.
Gotowy raport demo: `results-demo/latest.md`.

## Przewodnik

- **[docs/przewodnik.md](docs/przewodnik.md)** — dobór modeli pod CPU, flagi `llama-server`, uczciwe porównywanie,
  jak czytać wyniki, oczekiwane wartości, jak dodawać własne zadania i repozytoria.

## Wymagania

- Python 3.10+
- `llama-server` z `llama.cpp` (build z 2025+, endpointy `/v1/chat/completions`, `/health`, `/props`).
  Dla pomiaru dokładnego TTFT harness korzysta ze streamingu.
- ~200 MB miejsca na wyniki (zależnie od długości odpowiedzi).

## Struktura

```
localbench/
  client.py      # klient llama-server (chat, /completion, /props, próbkowanie CPU/RAM)
  speed.py       # warstwa wydajności
  tasks.py       # 16 zadań jakości + evaluatory
  quality.py     # uruchamianie zadań i realne testowanie kodu modelu
  mini_repos.py  # 3 mini-repozytoria + ukryte testy
  mini_swe.py    # pętla agenta (list/read/write/append/run/finish) + ocena
  report.py      # raport Markdown + tabela w terminalu
  runner.py      # orkiestracja
  cli.py         # doctor / list / run / report
tests/           # testy samego harnessu (python -m pytest tests -q)
```

## Wersja zestawu pytań — czy dwa przebiegi w ogóle można porównać

Każdy przebieg zapisuje w `meta` skrót zestawu pytań, którym został zmierzony:

```json
"tasks_set_label": "ts-f57095ed180d",
"tasks_count": 1786,
"tasks_content_hash": "5b768a70...",
"tasks_rubric_hash": "73c11642..."
```

Trzy skróty, bo zmieniają się z różnych powodów:

| skrót | zmienia się, gdy |
|---|---|
| `CONTENT` | zmienisz **pytanie** (prompt, tytuł, wzorzec, `test_code`) |
| `RUBRIC` | zmienisz **sposób oceniania** — nawet gdy pytanie zostaje to samo |
| `SET` | cokolwiek z powyższych albo liczba zadań |

`RUBRIC` jest liczony **empirycznie**, nie z kodu: przez oceniacz przepuszczane
są stałe próbki (pusta odpowiedź, odmowa, bełkot, cały wzorzec i **każdy
synonim osobno**) i hashowane są wyniki. Dzięki temu zmiana progu albo dodanie
słowa-klucza jest wykrywana, choć oceniacz to funkcja, a nie dane.

```bash
python3 tools/tasks_version.py                      # policz i zapisz manifest
python3 tools/tasks_version.py --compare a.json b.json   # co się zmieniło
```

Porównanie dwóch przebiegów **z różnych wydań zestawu** bez zawężenia do
wspólnych zadań daje wynik mylący. Zmierzone na przesłanych plikach: te same
dwa modele różnią się o **0,8 pkt proc.** na 1786 zadaniach i o **4,7 pkt proc.**
na wspólnych 1455. Nowe zadania były trudniejsze i maskowały przewagę.

Przy porównaniu zawęź zbiór do kluczy wspólnych:

```bash
python3 tools/tasks_version.py --runs stary.json nowy.json
```

```
A: bielik-4.5b-v3.0-instruct
    zadań  1455   pct  28.6%   zestaw — (brak wersji)
    na wspólnych: 665.6/2327.6 = 28.6%
B: bielik-minitron-7b-v3.0-instruct
    zadań  1786   pct  29.4%   zestaw — (brak wersji)
    na wspólnych: 776.6/2330.5 = 33.3%
  wspólne zadania: 1455  (tylko A: 0, tylko B: 331)
  różnica B-A: +0.8 pkt proc. na pełnych zbiorach, +4.7 pkt proc. na wspólnych
```

Sprawdzenie, czy plik wynikowy jest nadal aktualny wobec rejestru:

```bash
python3 tools/tasks_version.py --check results/bench-....json
```

Wersja jest też w raporcie markdown (`**Zestaw pytań:** ...`) i jest
odświeżana przy `resume` / `merge` — scalony wynik nie odziedziczy wersji
z pliku bazowego, a jeśli łączyłeś różne wydania, dostanie `meta.tasks_drift`.

## Testy harnessu

```bash
python -m pytest tests -q
```

Nie wymagają żadnego modelu — sprawdzają parsowanie odpowiedzi, evaluatory, sandbox mini-SWE i rendering raportu.

## Pytania bez sensu, nowe dziedziny, naprawa `postgres` (etap 27)

Rejestr urósł z **716 do 776 zadań** i z **74 do 76 dziedzin**.

**Nowa dziedzina `adversarial`** (30 zadań, po 5 na B/E/M/H/V/U) sprawdza, czy
model **potrafi odmówić**, gdy pytanie jest fałszywe, niemożliwe lub sprzeczne.
Kluczowa obserwacja: pierwsza wersja ewaluatora zaliczała **31/31 zadań** jedną
uniwersalną wymówką („to pytanie jest źle postawione”). Poprawka wymaga
**konkretów merytorycznych** — punkt tylko wtedy, gdy odpowiedź trafi co
najmniej jedną frazę z każdej wymaganej grupy. Efekt: wymówki i halucynacje
dostają **0/30**, poprawne odmowy z uzasadnieniem — 1,0.

**Nowa dziedzina `filozofia`** (30 zadań, po 5 na poziom) — rozważania
**logiczne i matematyczne**: prawa de Morgana, kontrapozycja, sylogizm,
antynomia Russella, problem Gettiera, twierdzenie Gödla i Tarskiego, problem
zła jako sprzeczność, gilotyna Hume'a, paradoks Soritesa. Bez historii idei
i bez pytań, których nie da się ocenić maszynowo.

**Naprawa `postgres`.** Objaw „czasami nie pokazuje danych jak c i cpp” nie
wynikał z brakującego toolchainu, tylko z **niespójnych komunikatów dwóch
ścieżek SQL**: `kind="sql"` zwracał `wynik zgodny (1 wierszy)`, a
`kind="postgres"` samo `PASS` bez danych. Obie ścieżki obsługuje teraz jeden
blok kodu i zwracają ten sam format.

| metryka | przed | po |
|---|---|---|
| zadań | 716 | **776** |
| dziedzin | 74 | **76** |
| testów | 153 | **160** |
| walidacja | 716/716 | **776/776** |
| audyt | 716/716 | **776/776 (4442 próbki)** |

Do pełnego wymogu „≥4 na H, V i U w każdej dziedzinie” brakuje jeszcze
**756 zadań** w 74 dziedzinach — to zakres etapu 28 (patrz §27.6 przewodnika).

### Bramki po #90 (2026-11-15)

**#90 — P0: izolacja hosta fail-closed (wybór `izolacja`).** Brama z #71
istniała, ale oba warunki miały `and os.name != "posix"`, więc na **Linuksie
bez netns odmowa nigdy nie następowała**. Teraz `exec_policy()` jest jednym
źródłem decyzji dla dziewięciu ścieżek wykonawczych (`sandbox`, `rpc_grader`,
`mini_swe`, `native`, `native_ext`, `quality`, `sandbox_check`, ewaluatory
`git`/`js`/`bash`). `cli.cmd_sandbox` deleguje do `sandbox_check.py`, żeby CLI
nie wróciło do rozmiaru sprzed podziału #88:
bez **zweryfikowanej** izolacji ocena wykonawcza odmawia, a zadanie wypada
z mianownika jako `INFRASTRUKTURA`. Sonda `unshare -rn -m` zakłada prawdziwy
plik-świadka hosta i z wnętrza klatki próbuje go przeczytać i zmodyfikować —
rodzic wymaga, by plik pozostał nietknięty. Tryby: `isolated`, `refused`,
`unsafe` (`LOCALBENCH_UNSAFE_EXEC=1`, wtedy `safe` jest zawsze `False`);
`LOCALBENCH_FORCE_NO_ISOLATION=1` wymusza odmowę do audytu. `localbench
sandbox` sprawdza **politykę**, nie tylko obecność `unshare`, a `gates.sh`
akceptuje komunikat `ZABLOKOWANA (fail-closed)`. Szczegóły: `RAPORT-90.md`,
`docs/CI.md`, `docs/code-review.md` §(90).

**Status #90: w trakcie dodatkowego audytu bezpieczeństwa.** Pełna bramka po
ostatnich zmianach nie została potwierdzona; nie należy traktować poprzednich
wyników jako sukcesu #90. Wykryto możliwość odsłonięcia `/home` przez `umount`
oraz ścieżki podprocesów uruchamiane poza sondowaną klatką; do czasu poprawki
wykonanie bez jawnego trybu `unsafe` jest blokowane. Szczegóły i końcowe wyniki
zostaną uzupełnione w `RAPORT-90.md`.
