# localbench — benchmark lokalnych modeli językowych

localbench porównuje modele dostępne przez `llama-server` (llama.cpp) lub LM Studio. Możesz uruchomić jedną warstwę albo połączyć pomiar wydajności z oceną odpowiedzi:

| Warstwa | Co mierzy |
|---|---|
| `speed` | Szybkość przetwarzania promptu (prefill), generowania (decode) i czas do pierwszego tokenu (TTFT). Jeśli uda się rozpoznać lokalny proces, także CPU i pamięć. |
| `quality` | Automatyczna ocena odpowiedzi z wiedzy, rozumowania, matematyki, języków, programowania i pracy z narzędziami. Część zadań wymaga wykonania kodu. |
| `swe` | Agent naprawia błąd w małym repozytorium. Poprawkę oceniają ukryte testy pytest. |

Wyniki jakości służą do porównań opisowych. Ewaluator automatyczny może nagrodzić słowa kluczowe mimo błędnej odpowiedzi; różnica punktów nie wystarcza do ogłoszenia przewagi modelu.

## Instalacja

Wymagany jest Python 3.13 lub nowszy; CI używa 3.13. Polecenia uruchamiaj w katalogu głównym repozytorium.

Jeśli nie masz jeszcze kopii repozytorium:

```bash
git clone https://github.com/r2r2r2o/ejaj_bench.git
cd ejaj_bench
```

Linux:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

Windows (PowerShell):

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m localbench --help
```

Instalacja udostępnia też polecenie `localbench` w aktywnym środowisku. Przykłady z `python -m localbench` na Windows uruchamiaj tym samym interpreterem, którego użyto do instalacji. `Uruchom-Windows.bat` jest alternatywną otoczką CLI; bez argumentów sprawdza konfigurację LM Studio. Narzędzia z `tools/`, dane i manifesty wymagają checkoutu repozytorium, nie samego pakietu wheel.

## Szybki start

1. Uruchom serwer w osobnym terminalu. Podmień ścieżkę GGUF i dobierz kontekst oraz wątki do swojej maszyny:

   ```bash
   llama-server -m models/model.gguf --host 127.0.0.1 --port 8080 -c 2048 -t 4 -np 1
   ```

   Na CPU zacznij od modelu, który mieści się w RAM wraz z cache KV. Kwantyzacja Q4 lub Q5 może zmniejszyć zużycie pamięci. Sprawdź RSS po załadowaniu i pod obciążeniem. Jeśli serwer znika w trakcie testu, sprawdź jego logi, dostępny RAM, kontekst (`-c`) i liczbę slotów (`-np`). Więcej przykładów jest w [servers.example.sh](servers.example.sh).

2. Zapisz własny plik `models.local.yaml` w katalogu repozytorium. Dla kilku serwerów dodaj wpisy z unikatowymi nazwami i odpowiednimi adresami:

   ```yaml
   models:
     - name: model-a
       base_url: http://127.0.0.1:8080
       source: "Nazwa modelu, wariant kwantyzacji"
   ```

   `name` identyfikuje model w wynikach i we fladze `--only`. Jeśli serwer oczekuje innego identyfikatora, np. w trybie routera, podaj `model_id`. `source` to opis, nie weryfikacja modelu. Git nie ignoruje automatycznie `models.local.yaml`: jeśli to plik tylko dla Twojego stanowiska, dopisz go do `.git/info/exclude`. Nie dodawaj do Git plików z kluczami API.

3. Sprawdź serwer, wyświetl plan i uruchom krótki pomiar:

   ```bash
   python -m localbench doctor --models-file models.local.yaml
   python -m localbench list --models-file models.local.yaml --tasks
   python -m localbench run --models-file models.local.yaml --layers quality --task instr-json --dry-run
   python -m localbench run --models-file models.local.yaml --layers quality --task instr-json --output results/proba
   ```

   `--dry-run` nie wysyła zapytań do modelu. Usuń `--task`, aby wykonać cały zestaw jakości, lub użyj `--domain`, np. `--domain kod matematyka`. Bez `--layers` polecenie `run` wybiera wszystkie trzy warstwy. Składnię pokazuje `python -m localbench run --help`.

`--jobs` ustawia równoległość zadań jakościowych; do pomiaru szybkości używaj warstwy `speed`. Gdy `--jobs > 1`, harness pomija globalny reset kontekstu, by nie zakłócić innego zadania. To nie dowodzi niczego o stanie cache po stronie serwera. Do pomiaru referencyjnego ustaw `--jobs 1`.

Na Linuksie generowanie odpowiedzi i ocena tekstowa mogą działać w wielu wątkach. Izolowane wykonania są kolejkowane na UID, także przy kilku uruchomieniach benchmarku: ich procesy i wątki dzielą limit systemowy. Oczekiwanie na worker nie zużywa limitu wykonania odpowiedzi. Po przerwaniu harmonogram nie wysyła kolejnych zadań i zachowuje oceny już rozpoczętych zadań, które ukończą się podczas zamykania puli.

Bez własnego modelu możesz sprawdzić format raportu poleceniem `bash tools/demo_offline.sh --layers quality --task instr-json`. Demo używa atrap na portach loopback 18080–18082, zapisuje wynik w `results-demo/` i nadpisuje `models.demo.yaml`. Jeśli skrypt nie znajduje właściwego interpretera, wskaż go przez `PYTHON`. Wynik demo nie jest pomiarem modelu.

### Ustawienia przebiegu

`--settings-file settings.yaml` wczytuje plik ustawień jawnie; samo istnienie pliku w katalogu nie włącza go. Pierwszeństwo mają jawne flagi danej komendy, potem obsługiwane zmienne `BENCH_*`, następnie YAML i wartości domyślne. Wybrany plik, którego nie ma, powoduje ostrzeżenie w CLI, lecz nie zatrzymuje przebiegu. Nieznane klucze YAML mogą zostać pominięte. Używaj `true`/`false` bez cudzysłowów i sprawdź ustawienia zapisane w planie RunSpec.

`reasoning_effort` ustawia żądany poziom rozumowania dla całego przebiegu, także rozgrzewek i samooceny. `null` pozostawia poziom rozumowania po stronie serwera. Samoocena v3 ma wtedy domyślnie 180 tokenów na odpowiedź i 512 dodatkowych na rozumowanie, czyli wspólny `max_tokens=692`. Na wykrytym serwerze Strata/llama.cpp wysyła też `reasoning_budget_tokens=512`. Jawny poziom zastępuje domyślne 512 tokenów. `run --reasoning-effort` nadpisuje YAML. Jawny poziom używa `/v1/chat/completions`, także w LM Studio.

Dla jawnych poziomów benchmark dobiera budżet rozumowania: `none` → 0, `minimal` → 128, `low` → 512, `medium` → 1024, `high` → 2048, `xhigh` → 4096, `max` → 8192. Dodatni budżet wysyłamy jako `reasoning_budget_tokens` (rozszerzenie Strata/llama.cpp) i dodajemy do bazowego `max_tokens`. W jakości bazę nadal ograniczają budżet zadania, `max_tokens_quality` oraz `--max-tokens-cap`. Serwer może zakończyć wcześniej; wspólny sufit nie egzekwuje osobnego limitu dla samej widocznej treści. Poziom i dodatni budżet zapisujemy w `meta.settings` i RunSpecie. To wartości żądane: obsługa poziomu i rozszerzenia zależy od serwera i modelu.

`--max-tokens-cap` ogranicza liczbę generowanych tokenów odpowiedzi jakościowej; zbyt niski limit obcina również poprawne odpowiedzi. `--shuffle-seed` ustala kolejność planu, a `--no-shuffle` zachowuje kolejność rejestru. Przy równoległości kolejność zapisu wyniku nie jest kolejnością wysłania ani ukończenia żądań. `--swe-steps` ustala budżet kroków agenta na repozytorium (domyślnie 12).

Osobny pomiar wydajności lub pojedyncze repozytorium mini-SWE:

```bash
python -m localbench run --models-file models.local.yaml --layers speed --speed-runs 5
python -m localbench run --models-file models.local.yaml --layers swe --repos ledgerlite
```

### LM Studio

Uruchom lokalny serwer LM Studio, sprawdź `/v1/models` i wpisz do konfiguracji `base_url` danego serwera (np. `http://127.0.0.1:1234`) oraz zwrócony `model_id`. Przykład jest w [models.lmstudio.yaml](models.lmstudio.yaml). Użyj tego samego `doctor` i `run`, zmieniając `--models-file`.

### Automatyczne uruchamianie modeli GGUF

`autobench` przeszukuje katalog GGUF, planuje flagi i wykonuje przebieg dla każdego modelu. Zacznij od `--dry-run`, żeby ocenić listę i flagi serwerów:

```bash
python -m localbench autobench --models-dir /sciezka/do/modeli --layers speed quality --dry-run
python -m localbench autobench --models-dir /sciezka/do/modeli --layers speed quality --output results/seria --bench-args --jobs 1
```

Na Windows użyj bezwzględnej ścieżki Windows albo [autobench.bat](autobench.bat). `--output`, `--models-file` i `--layers` nie mogą trafić do `--bench-args`. Domyślnie autobench próbuje podłączyć już uruchomiony serwer, jeśli `/props` deklaruje dokładnie tę samą bezwzględną ścieżkę GGUF. Sama deklaracja nie uwierzytelnia modelu. `--restart-loaded` omija wyszukiwanie i uruchamia nowy serwer, ale nie zatrzymuje istniejących.

Podprocesy zapisują wyniki do `przebiegi/podproces-*/` w wybranym katalogu. Po skopiowaniu wyników zapisane ścieżki do RunSpecu i checkpointu mogą nadal wskazywać pierwotne środowisko. Kod wyjścia 0 nie oznacza, że każdy model przeszedł pomiar: sprawdź `models[].errors`. Zbiorcze `meta.settings` opisuje rodzica; dla konkretnego modelu sprawdź wynik podprocesu i jego RunSpec. Flagi `server_args` przy podłączeniu do działającego serwera nie są odczytem jego faktycznej konfiguracji.

## Bezpieczeństwo i izolacja

```bash
python -m localbench sandbox --json
```

Przed pomiarem wykonawczym sprawdź **kod wyjścia 0 i `status.exec_mode` równy `isolated`**. Sonda może zwrócić 0 także w trybie `refused`, jeśli poprawnie sprawdziła odmowę. Na Linuksie lub w WSL2 worker potrzebuje działających przestrzeni nazw, montowania systemu plików i `setpriv` z obsługą Landlock i seccomp. Bez potwierdzonej izolacji zadania wymagające workera są pomijane jako `INFRASTRUKTURA`, nie zerowane. Nie używaj trybu `unsafe`, żeby zaliczyć pomiar lub bramkę CI: ten tryb wyłącza wymóg izolacji.

Kod Pythona jest uruchamiany osobno; grader RPC przekazuje dane, a asercje i werdykt należą do procesu rodzica. Inne zadania wykonawcze korzystają m.in. z Bash/Git, SQLite, PostgreSQL przez PGlite, Node lub kompilatorów. C# jest domyślnie oceniany statycznie; `--cs-compile` wymaga `dotnet`. Nie wszystkie zadania z domeny Logo są interpretowane. `execution_requirement: none` nie oznacza braku jakiejkolwiek interpretacji wejścia: część zadań Logo korzysta z interpretera w procesie harnessu. Limit instrukcji nie jest ogólnym limitem czasu ani pamięci.

Izolacja kodu nie jest gwarancją izolacji kontekstu serwera modelu. Przed B harness wysyła nową rozmowę i próbuje resetu, o ile pozwalają na to ustawienia `reset_context_per_task`, `--jobs` i API. W v3 próby resetu przy jednym zadaniu przed A oraz przy samoocenie są odrębne. `cache_prompt=false` trafia do ścieżki `/v1/chat/completions`, ale nie do natywnej `/api/v0/chat/completions` LM Studio. Ani wysłanie parametru, ani odpowiedź erase nie są niezależnym dowodem stanu KV.

### Windows i WSL2

Na natywnym Windows działają m.in. pomiary wydajności i ocena statyczna. Do zadań wymagających workera użyj Linuksa albo WSL2 z działającą izolacją. Instalacja kompilatorów na Windows sama jej nie zapewni.

Z checkoutu Windows dostępnego w WSL pod `/mnt` (użyj nazwy swojej dystrybucji):

```powershell
py -3.13 tools/uruchom_wsl.py --distro Ubuntu --prepare --include models.local.yaml -- run --models-file models.local.yaml --layers quality
```

Launcher kopiuje bieżącą zawartość plików z indeksu Git i wybrane zależności runtime do roboczego katalogu na linuksowym systemie plików. `--include` służy do jawnego dołączenia konfiguracji spoza indeksu; nie dodawaj sekretów do indeksu. Python w WSL też musi mieć co najmniej 3.13: `--prepare` tworzy brakujący venv, nie aktualizuje istniejącego; w razie potrzeby wskaż własny interpreter przez `--python`. Launcher sprawdza sondę przed startem i zapisuje `wsl-sandbox.json`.

Gdy serwer modelu działa na Windows, użyj adresu osiągalnego z WSL. Przy sieci NAT `127.0.0.1` w WSL wskazuje WSL, nie usługę Windows; adres bramy znajdziesz przez `ip route show default`. Jeśli zmieniasz adres nasłuchu serwera, ogranicz dostęp zaporą.

Launcher synchronizuje wyniki do `results/wsl/<run_id>/`. Względny `--output` podany po `--` zmienia katalog nadrzędny. Launcher nie tworzy kopii `latest*`. Po wymuszonym przerwaniu `--recover <run_id>` pozwala odzyskać zachowane pliki z WSL bez uruchamiania kolejnego pomiaru.

### Narzędzia systemowe

| Narzędzia | Do czego |
|---|---|
| `unshare`, `mount`, `setpriv` | Izolacja workera w Linuksie. |
| `bash`, `git`, `rg`, `jq` | Zadania powłoki, repozytoriów i narzędzi konsolowych. |
| Node.js i PGlite | JavaScript i PostgreSQL; przygotuj zależności poleceniem `(cd tools/pg && npm ci)`. |
| GCC/G++, JDK, Kotlin, .NET SDK | Zadania wymagające kompilacji lub uruchomienia danego języka. |

Brak potrzebnego narzędzia to pominięcie infrastrukturalne. Procedura instalacji jest w [docs/CI.md](docs/CI.md). `tools/sprawdz_toolchainy.sh` może zmienić uprawnienia narzędzi lub uruchomić instalację; sam kod wyjścia 0 nie potwierdza gotowości.

## Wyniki i raporty

`bench-*.json` zawiera dane przebiegu, `raport-*.md` podsumowanie, a `szczegoly-*.md` i `szczegoly-*.csv` odpowiedzi, wzorce i werdykty. Zapis odpowiedzi może być skrócony. Zachowaj też `runspec-*.json` (plan) i `checkpoint-*.json` (stany i wyniki częściowe). Poza launcherem WSL kopie `latest*` mogą nadpisywać wynik poprzedniego przebiegu; można je wyłączyć przez `LOCALBENCH_NO_LATEST=1`.

```bash
python -m localbench report results/bench.json --out results/raport.md
python -m localbench answers results/bench.json --only-wrong --max-answer 4000 --out results/bledne.md --csv results/szczegoly.csv
python -m localbench answers results/bench.json --errors-only
```

W przykładach zastąp `bench.json` nazwą istniejącego pliku. `--only-wrong` filtruje Markdown, nie CSV. `--errors-only` wypisuje w terminalu zadania z zapisanym błędem infrastruktury, nie wszystkie brakujące w planie; nie zapisuje raportu. Przed użyciem wygenerowanego polecenia sprawdź model, ustawienia i plan.

`report` i `answers` nie rozstrzygają, czy źródło jest kompletne lub wiarygodne. Szczegóły wyliczają werdykt z zapisanego rekordu, ale wzorzec pobierają z bieżącego rejestru. Do analizy starszego wyniku użyj odpowiadającej mu wersji zadań. Brak `score` może wyglądać jak zero; w CSV sprawdzaj też `verdict` i oryginalny JSON.

### Wydajność

Preferuj natywne `timings` llama.cpp. Klient LM Studio może korzystać ze statystyk natywnego API; prefill oblicza wtedy z liczby tokenów wejścia i TTFT. Gdy dostępny jest tylko pomiar z zegara, nie traktuj go jak pomiaru silnika. Źródła metryk (`throughput_metric_sources`) mogą się różnić między prefill i decode. TTFT z zegara może obejmować opóźnienie obsługi żądania. CPU i RAM dotyczą próbki lokalnych procesów rozpoznanych po nazwie, nie zdalnego serwera ani sumy pamięci wszystkich jego procesów.

Przy `--layers quality` brak metryk z warstwy `speed` może zostać uzupełniony średnią z zadań (oznaczenie `≈` w konsoli, `*` w Markdown), nie medianą powtórzeń. `decode p90` to górny percentyl przepustowości, nie najgorszy czas generacji. Przy małej liczbie prób nie przeceniaj percentyli. W postępie `tok/s` opisuje bieżące zadanie, `~` przed liczbą tokenów oznacza szacunek, a `—` brak danych.

### Punktacja i pokrycie

Ocena `score` zadania mieści się w zakresie 0–1. Punkty to ocena pomnożona przez pierwiastek z wagi poziomu (`B=1`, `E=1,5`, `M=2`, `H=3`, `V=3,5`, `U=4`). `pct` to 100 razy iloraz sumy punktów i sumy czynników wagowych zadań ocenionych. Dostępny jest też wynik nieważony (`pct_unweighted`). Próg `2/3` rozróżnia zaliczenia w statystykach i postępie, ale częściowe punkty poniżej progu nadal się liczą.

Czytaj `answered_tasks`, `expected_tasks`, `coverage_pct`, `model_errors` i `infra_skips` razem. Błędy serwera i pominięcia infrastrukturalne nie wchodzą do mianownika punktacji. Wysoki odsetek przy niskim pokryciu nie świadczy o jakości na pełnym planie. `by_domain` i `by_level` pozwalają zajrzeć w wyniki poszczególnych dziedzin i poziomów. `stat.` oznacza ocenę statyczną wszystkich ocenionych zadań w dziedzinie, `stat. częściowo` tryb mieszany. Nie myl trybu oceniania z dostępnością narzędzi.

`coverage_basis` nazywa mianownik procentu: `plan` (deklaracja planu, np. z RunSpecu lub `--task`), `zapisane` (tylko tyle, ile zapisano w rekordach) albo `nieznana` (plik starszy niż to pole). `coverage_state` ma trzy wartości — `pelne`, `niepelne` (poniżej progu 90%), `nieznane`. Ten trzeci stan nie jest ozdobnikiem: bez deklaracji planu `coverage_pct == 100,00` znaczy tylko „każda znana odpowiedź ma ocenę”, a nie „każde zaplanowane zadanie wysłano”. Raport i CLI podpisują oba stany jawnie i w tabeli pokazują parę ocenione/zaplanowane; `pelne` jest bez etykiety. Definicja progu i stanów jest jedna, w `localbench/pokrycie.py`.

`finish_reason=length` wskazuje zakończenie przypisane przez serwer limitowi generacji, a flagi obcięcia zapisu dotyczą tego, co zapisano lub przekazano między kanałami. To różne zdarzenia. `channel_b_sse_error_event=true` ostrzega o sygnale błędu SSE, ale sam nie zmienia `error`, punktacji ani decyzji `resume` o wyborze rekordu. Przy pustych lub urwanych odpowiedziach sprawdź też logi serwera.

### mini-SWE

`swe.pct` to odsetek rozwiązanych repozytoriów wśród ocenionych, a `swe.tests_pct` to odsetek zaliczonych testów. Wyniki mogą się różnić, bo repozytoria mają różną liczbę testów. Sprawdź `infra_error_repos`: te repozytoria nie wchodzą do mianownika; `total=0` oznacza brak oceny. Liczniki planu są osobno: `planned_repos` to ile repozytoriów wybrano, `scored_repos` ile wróciło z oceną (`total` pozostaje mianownikiem wyniku, nie planu). `coverage_pct` tej warstwy liczy `scored_repos/planned_repos`, a przy zerowym wyborze jest `null`, nie `0,00` — brak pomiaru to nie pokrycie zerowe. W raporcie komórka mini-SWE dopisuje `· plan N · NIEPEŁNY`, gdy liczby się różnią.

### Ograniczenia ewaluatorów

- `must_have` dopasowuje grupy fraz, nie rozumowanie. Ewaluator `seq` może nagrodzić poprawną sekwencję z danych mimo błędnej końcowej odpowiedzi lub odrzucić poprawną końcową macierz po wcześniejszej błędnej próbie.
- `number_is` zwykle sprawdza ostatnią linię z liczbą oraz ewentualny krótki pierwszy wiersz; `use_last=True` rozszerza zakres na całą odpowiedź. Gdy znajduje etykietę z liczbą, używa liczb po ostatniej etykiecie z liczbą do końca jej wiersza. Dopasowanie nie potwierdza poprawnej konkluzji.
- Parsery liczb są różne. Zapis wykładniczy może dać fałszywy punkt w niektórych zadaniach, a `numbers` może odczytać `-0,125` jako −125. Także notacja wykładnicza w odpowiedzi B może zaburzyć spójność z A; osobna sonda numeryczna nie naprawia ani spójności, ani oceny B.

### Bezpieczna praca z plikami

Traktuj wyniki, checkpointy i logi jako potencjalne dane wrażliwe. Mogą zawierać odpowiedzi, prompty, adresy serwerów, nazwy modeli i wyjątki. Porównanie może ujawnić klucze lub komunikaty m.in. w `klucze_bez_zadania`, `przyklady_roznych_poziomow` i `bledy_lookupu_grup`. Skracanie tekstu nie jest redakcją. Nie przekazuj sekretów w argumentach powłoki. Otwieraj Markdown z sanityzacją HTML, a CSV w trybie, który nie wykonuje formuł; apostrof dodawany przy eksporcie nie daje pełnej ochrony.

Używaj osobnych katalogów przebiegów, kopii wejść i nowych ścieżek wyjściowych. `report`, zapisujące `answers` i `merge` odmawiają wykrytych kolizji ścieżek, ale inne istniejące pliki mogą zostać nadpisane. Powłoka otwiera przekierowanie wyjścia przed uruchomieniem programu: `>` na wejście, jego hardlink lub symlink może natychmiast obciąć dane. Sprawdzenie ścieżek nie chroni przed wyścigami ani podmianą po sprawdzeniu.

## Porównywanie przebiegów

Wybierz modele, plan i budżet **przed** obejrzeniem wyników. Utrzymaj tę samą maszynę, konfigurację serwera (m.in. kontekst, wątki, sloty, batch i Flash Attention), rodzaj kwantyzacji, szablon rozmowy, temperaturę, seed, limity i tryb izolacji. Porównanie różnych kwantyzacji ma sens, jeśli właśnie to chcesz zmierzyć. Stały seed i temperatura 0 pomagają odtwarzać pomiar, ale nie gwarantują powtarzalności. Wykonaj zaplanowane powtórki, jeśli interesuje Cię rozrzut.

Sprawdź `tasks_set_label`, `tasks_content_hash` i `tasks_rubric_hash` w `meta`, ale również wybrane zadania, protokół i RunSpec. Etykieta identyfikuje wersję **rejestru**, nie filtr przebiegu. Manifest opisuje treść oraz sygnaturę rubryk (częściowo z prób zachowania); równe hashe nie dowodzą równoważności oceny ani faktycznego wykonania.

`RunSpec` od `schema_version = 3` rozdziela te dwa zdania wprost: `scoring.plan_set_label` (`ps-…`) razem ze `scoring.planned_task_count` opisują zbiór zadań **użyty w planie** i wchodzą do `spec_id`, natomiast `registry.set_label` (`ts-…`) mówi, z jakiego katalogu te zadania pochodzą, i spod `spec_id` jest świadomie wyłączone. Zmiana zadania spoza planu nie przesuwa więc `spec_id` przebiegu; zmiana członkostwa, treści, rubryki, kolejności planu albo wersji gradera przesuwa. Raport markdown podaje obie wartości w osobnych liniach, a `verify_runspec_integrity` wymienia `registry` wśród pól niechronionych.

```bash
python tools/tasks_version.py --check results/bench.json
python tools/tasks_version.py --runs results/bench-a.json results/bench-b.json
python -m localbench report results/bench.json --compare-pair model-a model-b
```

`--check` drukuje zgodność z bieżącym rejestrem; czytaj komunikat, nie tylko kod wyjścia. `--runs` bierze tylko pierwszy model z wynikami jakości z każdego pliku i odmawia, gdy nazwy się różnią. Pokazuje wynik także na wspólnych kluczach; ten sam klucz nie gwarantuje identycznego promptu ani rubryki.

### Porównanie par

Kalibracja panelowa jest **wyłączona** (`uncalibrated`). Raport podaje różnicę w punktach procentowych (Δ), przedział z bootstrapu i przybliżony minimalny wykrywalny efekt (MDE). Bootstrap losuje pary pojedynczych zadań; zależność między zadaniami może zaniżyć niepewność. Jedna odpowiedź na zadanie nie mierzy zmienności dekodowania. MDE nie gwarantuje mocy testu. Raport ogranicza wnioski dla małych lub nieznanych grup i stosuje korektę między grupami, nie między parami modeli.

Przy więcej niż dwóch modelach wskaż `--compare-pair` w `report` albo `merge`. Nie ma automatycznego wyboru pierwszych dwóch modeli. Raport liczy kompletne pary; brakujące odpowiedzi mogą zniekształcić wynik. Granice dla braków w unii poprawnych rekordów nie są przedziałem ufności i nie obejmują zadań brakujących u obu modeli.

Jeśli rekord deklaruje `capability_group`, raport bierze grupę z niego, a bez deklaracji może użyć bieżącego rejestru. Nieznana deklaracja nie uruchamia fallbacku; sprzeczne grupy wykluczają parę z porównania grup, ale nie z ogółu. `statistical_gate_passed` oznacza wyłącznie spełnienie reguły liczbowej. `publishable=false` i `ranking_status=descriptive_only` obowiązują niezależnie od niej i od `merge_identity`.

### Status piaskownicy

`meta.sandbox_status` opisuje środowisko zapisane podczas pomiaru; `status_id` zależy m.in. od platformy, jądra i trybu izolacji. Odtworzenie raportu nie zastępuje statusu stanem bieżącej maszyny. Brak danych oznacza `unknown`, nie zgodność. `merge` odmawia połączenia różnych znanych statusów bez `--allow-mixed`. `resume` przy rozbieżności ostrzega i zachowuje status bazy, więc sprawdź obie strony przed użyciem wyniku.

## Przerwane przebiegi i scalanie

```bash
python -m localbench resume results/baza.json results/latka.json --out results/scalone.json --report results/scalone.md
python -m localbench merge results/bench-a.json results/bench-b.json --out results/porownanie.md --json-out results/porownanie.json
```

`resume` dołącza gotowe rekordy jakości do wyniku lub checkpointu. Nie odpytuje modelu. Baza i łatka muszą deklarować dla danego modelu ten sam `run_spec_id` i ten sam uporządkowany `planned_keys`. Przebieg z samym `--task` z listy błędów tworzy węższy plan; nie jest automatycznie zgodną łatką. Do ponownego pomiaru użyj tego samego planu i konfiguracji, w osobnym katalogu. Nie przepisuj ID, żeby wymusić scalenie. `--allow-legacy` nie znosi tych wymagań.

`merge` zestawia wyniki w jednym raporcie. Przy niezgodnych deklaracjach wymaga `--allow-mixed`, a gdy brakuje RunSpecu, wymaga `--allow-legacy`. Te flagi pozwalają zestawić pliki, ale nie przywracają porównywalności.

`resume` odrzuca zduplikowane lub nieplanowane rekordy. `error`, jeśli podano, musi być wartością logiczną; rekord bez błędu musi mieć skończoną liczbę `score` w zakresie 0–1. Poprawna łatka może zastąpić rekord z `error: true`, nie nadpisuje poprawnego rekordu tylko dlatego, że ma wyższy wynik. Przy polityce `declared-plan-v1` pokrycie po scaleniu liczy się względem całego deklarowanego planu (2 z 6 to 33,33%), a scalony dokument dostaje `coverage_basis: plan` i `coverage_state` policzone z tego pokrycia. Zgodne deklaracje nie uwierzytelniają danych. Brak rekordu nie dowodzi, że zadania nie wysłano; `not_sent_tasks` pozostaje nieznane, a liczniki wcześniejszych przerwań mogą pozostać w metadanych. Pomocnicza kontrola: `python tools/audyt_resume_metadata.py wyniki.json`.

Przy szeregowym przebiegu bez `--continue-on-errors` po trzecim kolejnym błędzie modelu rekord wyzwalający przerwanie może nie trafić do checkpointu. Porównaj stan końcowy, log i ostatni zapis.

Plik wynikowy JSON nie jest zapisywany atomowo. JSON i Markdown nie tworzą jednej transakcji: `resume` zapisuje najpierw wynik, potem raport i może przerwać między zapisami. `resume` odmawia przed zapisem znanych kolizji `--report`, ale `--out` może nadal wskazać bazę lub łatkę. Stosuj osobne pliki i potwierdzaj kod wyjścia oraz zawartość obu wyjść.

Opcjonalna diagnostyka **dwóch jawnych plików RunSpec**: `python tools/audyt_para_runspec.py runspec-a.json runspec-b.json`. Automatyczna detekcja endpointu nie jest częścią `spec_id`; zgodność planów nie dowodzi, że oba przebiegi użyły tej samej ścieżki transportu. `audyt_runspec_integrity.py` sprawdza hash rdzenia, nie autorstwo ani stany przebiegu. `audyt_runspec_wynik.py` porównuje deklaracje wyniku z podanym planem.

Checkpoint i RunSpec są zapisywane przez plik tymczasowy i `os.replace`. To nie zabezpiecza przed równoległym nadpisaniem ani nie zapewnia trwałości po awarii. Po przerwaniu pliki tymczasowe mogą zawierać dane przebiegu; przed usunięciem upewnij się, że nie używa ich aktywny proces. Na POSIX `os.replace` nie zachowuje uprawnień zastępowanego pliku. Ustaw prywatny katalog i właściwy `umask`, uwzględnij ACL i sprawdź końcowe uprawnienia.

## Protokół jakości v3

Domyślnie przebieg wykonuje kanał B (swobodna odpowiedź podlegająca ocenie), kanał A (wynik i deklarowana pewność w JSON) oraz osobną samoocenę odpowiedzi, wzorca i kontroli. Model otrzymuje wzorzec dopiero na etapie samooceny. Samoocena ma zerową wagę w rankingu (`self_grade_weight_in_ranking=0.0`); dodatkowe żądania mogą jednak wpływać na późniejsze generacje na stanowym serwerze. `LOCALBENCH_V3=0` wybiera protokół jednokanałowy; nie mieszaj wyników obu protokołów w porównaniu.

W kanale A `pewnosc` ma należeć do zakresu 0–1. Wysyłany schemat JSON nie koduje
zakresu pewności ani niepustego stringa. Lokalna postwalidacja dodatkowo odrzuca wartości poza tym zakresem i puste lub białe ciągi `wynik`; zgodność ze schematem nie gwarantuje zgodności z całym protokołem. `channel_a_valid` dotyczy odpowiedzi przed skróceniem zapisu. A dostaje najwyżej 4000 pierwszych znaków B, ale heurystyka `channel_a_consistency` porównuje A z pełną odpowiedzią B, nie tylko z tekstem widocznym w żądaniu A. To wskaźnik dopasowania, nie walidacja semantyczna.

Etykiety ocenianych odpowiedzi są maskowane i permutowane deterministycznie (`masked-v2`). `seed=None` nie losuje ich ponownie; Python `random.shuffle` nie gwarantuje identycznego wyniku między wersjami środowiska. Zachowaj `self_grade_answer_order`, nie odtwarzaj kolejności tylko z ziarna. Maskowanie nie ukrywa treści, a kontrola jest heurystyczną mutacją, nie niezależnie potwierdzoną błędną odpowiedzią.

Samoocena przyjmuje trzy liczbowe oceny 0–100 (`ocena_1`–`ocena_3`). Jej błąd nie jest błędem oceny B. W raporcie `numeric_count` lub `self_grade_numeric_count` określa liczebność numerycznej średniej; brak deklaracji nie oznacza zera. `sam.waż.` to skumulowana samoocena ważona czynnikiem poziomu.

`manifest/task-spec-v3.json` zawiera deklaratywny kontrakt zadań. Sonda wycieków jest heurystyczna: przy ponownym utworzeniu speca zmiana promptu może usunąć deklarację liczbową. Podstawowe dopasowanie może nie rozróżnić znaku liczby, w tym ujemnej wartości od dodatniej. Status `czysty` nie dowodzi braku wycieku, a zbieżna liczba może być daną wejściową. Dodatkowe `zbieznosc_numeryczna` to osobny sygnał: nie dowodzi wycieku i nie zmienia `czysty`.

Bezpośredni `StructuredVerifier.verify` nie jest walidatorem schematu kanału A: brak referencji lub pusta normalizacja mogą dać mylący wynik. Ten verifier nie zastępuje oceny swobodnej odpowiedzi B.

## Rozwój i weryfikacja

| Ścieżka | Zawartość |
|---|---|
| `localbench/` | CLI, klient serwera, plan i runner, ewaluatory, piaskownica, punktacja i raporty. `localbench/v3/` zawiera protokół jakości i raport porównawczy. |
| `localbench/tasks/` | Definicje zadań według kategorii; `_internal/` zawiera współdzielone mechanizmy oceny. |
| `manifest/` | Wersjonowane manifesty zestawu i TaskSpec. Generuj je narzędziami, nie edytuj ręcznie. |
| `tests/`, `JSONdata/test_data/` | Testy i ich dane. Ścieżki współdzielone są w `tests/fixture_paths.py`; loader replay mapuje dawne ścieżki danych, nie zmieniając zapisanych hashy. Przy zmianie nazw testów sprawdź odwołania `test` i `runtime_test` w `replay63-index.json`. |
| `tools/`, `JSONdata/audit_data/` | Narzędzia repozytorium, audyty i ich dane wejściowe. |
| `results/` | Lokalne wyniki, poza Git. |

Dodając zadanie, utwórz moduł w odpowiednim `localbench/tasks/<kategoria>/` wzorowany na sąsiednim zadaniu. Podaj unikatowy klucz, dziedzinę, `level` (1–6), prompt, odpowiedź wzorcową i sposób oceny. Dopisz moduł do `MODULES` w `localbench/tasks/_modules.py`; rejestr nie skanuje katalogów automatycznie. Grupy `must_have` oprzyj na rozwiązaniu, nie na słowach już podanych w pytaniu. Dodaj regresję dla poprawnej alternatywy i wiarygodnej złej odpowiedzi, a nie tylko dla wzorca. Nowe zadanie mini-SWE dodaj w `localbench/mini_repos.py` wraz z plikami startowymi, opisem i ukrytymi testami sprawdzającymi poprawkę.

Po świadomej zmianie treści lub rubryk wygeneruj manifesty i przejrzyj ich diff:

```bash
python tools/tasks_version.py --out manifest/tasks-manifest.json
python tools/v3_migracja.py --manifest
python tools/v3_migracja.py --check
python tools/v3_audyt.py
```

```bash
python -m pytest tests -q
bash tools/gates.sh --quick
bash tools/gates.sh
```

Testy nie wymagają własnego modelu. Jawny marker `toolchain` oznacza testy z narzędziami zewnętrznymi, `slow` dłuższe przebiegi. `--quick` pomija testy `toolchain`, ale nie gwarantuje zaliczenia na hoście bez izolacji. Pełna bramka dodatkowo uruchamia `validate_tasks.py` i `audit_answers.py`; sprawdzenie własnego wzorca i automatyczne mutacje nie zastępują niezależnej oceny semantyki. Szczegóły, progi i przygotowanie stanowiska: [CI i bramki](docs/CI.md).

### Audyty opcjonalne

`python tools/v3_audyt.py --difficulty` sprawdza etykietę i pokrycie [wersjonowanych ocen trudności](JSONdata/audit_data/ocena_trudnosci.json), nie ich trafność. Tylko pierwsza linia stdout jest JSON-em: `ok` jest liczbą udanych kontroli, a `wszystkie_ok` werdyktem. W raporcie JSON zapisanym przez `--output` główne `ok` jest boolowskie. Kontrola jest powtarzana przed zapisem, ale nie zabezpiecza przed przekierowaniem stdout przez powłokę. W trybie `--notes` skrypt dodatkowo chroni nazwę kopii `ocena_trudnosci.csv`, ale nie waliduje zawartości CSV. Używaj osobnego wyjścia: inne istniejące pliki mogą zostać nadpisane.

`python tools/audyt_kolejnosci_selfgrade.py wyniki.json` zlicza `self_grade_answer_order`. Status `ograniczony` oznacza, że są poprawne wpisy bez zgłoszonych braków, `niepelny` braki lub niepoprawne wpisy, a `nieznany` nieczytelne lub nieobsługiwane wejście. Audyt nie dowodzi równowagi ani bezstronności.

Zakres audytów score, pokrycia i agregatów oraz interpretacja kodów wyjścia są w [diagnostykach jakości](docs/diagnostyki-jakosci-v3.md). [Mapa narzędzi](tools/README.md) prowadzi do pozostałych skryptów, a [testy E2E](tools/e2e/README.md) opisują przebiegi na atrapach.
