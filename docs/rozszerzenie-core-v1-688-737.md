# Rozszerzenie `core-v1`: karty 688–737

Kontynuacja [kart 638–687](rozszerzenie-core-v1-638-687.md). **Postęp: 50/50 kart sprawdzonych; 0 przyjęć do rdzenia.**

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula obejmuje 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu żądania i efektywnym poleceniem zgodnym z rejestrem. Po wyłączeniu 61 kluczy pilotażu i 687 kluczy z poprzednich partii pozostało 265 kluczy przed pominięciem bliskich duplikatów. Dobór rozpoczęto na `ac3f23a`.

## Reguła doboru

Bez zmian: [reguła 6](rozszerzenie-core-v1-638-687.md#reguła-doboru-6) z piątym poziomem dziedzin `DZIEDZINY_REGULY_6`. Selektor (`--nastepna 10`) wyczerpuje kolejne poziomy `DZIEDZINY_REGULY_2` … `DZIEDZINY_REGULY_6`; w obrębie poziomu bierze po jednej karcie z dostępnych dziedzin w rotacji, a w dziedzinie rozstrzyga rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Kolejka rotuje grupy: Liczby, Logika, Język, Struktury, Wykonanie. Wpis w `PARTIE`: `("rozszerzenie-core-v1-688-737.md", 10, 6)`.

## Pominięcia i zastępstwa

Wykonanie nadal nie ma kwalifikujących się zadań, a Językowi zabrakło kluczy, więc ich miejsca przeszły na pozostałe grupy w kolejności grup. Użytkownik zatwierdził te kwoty. Rzeczywiste kwoty:

- **Liczby: 12 z 10.** 7 kart narzędzi, 3 MSBuild i 2 NuGet.
- **Logika: 15 z 10.** 4 karty Androida, po 3 karty Android SDK, VB.NET i C++, 2 karty WinDbg.
- **Język: 5 z 10.** 3 karty Basha i 2 PowerShella. Po tej partii Język nie ma już kwalifikujących się kluczy w żadnym poziomie; kolejna partia wymaga decyzji użytkownika o nowym poziomie dziedzin albo krótszej grupie.
- **Struktury: 18 z 10.** Po 2 karty MVVM, WinForms, WPF, Entity Framework, WebForms, ORM, NHibernate, WCF i SQLite.
- **Wykonanie: 0 z 10.** W puli nie ma kwalifikujących się zadań `code`; C, C++, C# i TypeScript wciąż wymagają kompilatorów spoza izolowanego środowiska prób.

Użytkownik zatwierdził piętnaście wyłączeń zapisanych w `BLISKIE_DUPLIKATY` (porównano wyłącznie polecenia, bez odpowiedzi i ocen):

- `ps-u-blad-a-terminacja` → `ps-blad-terminating` (karta 680): błąd kończący a niekończący i wymuszenie zatrzymania.
- `tool-tar-archiwum` → `linux-tar` (karta 486): spakowanie katalogu do `.tar.gz` i rozpakowanie.
- `tool-systemd-unit` → `linux-systemd` (karta 474): minimalny unit z restartem po błędzie i startem przy rozruchu.
- `tool-h-docker-warstwy` → `docker-h-warstwy-cache` (karta 603): kopiowanie kodu przed instalacją zależności unieważnia cache warstw.
- `wcf-u-diagnostyka-rozproszona` → `soap-u-korelacja-i-diagnostyka` (karta 431): korelacja jednego wywołania przez kilka usług.
- `nhibernate-u-sesja-a-watki` → `ef-u-dlugo-zyjacy-kontekst` (karta 677): jedna sesja lub kontekst ORM współdzielony przez wszystkie żądania.
- `mvvm-u-cykl-zycia-modelu` → `wzorce-v-obserwator-ktory-nie-odsubskrybowuje` (karta 298): wyciek pamięci przez niezwolnione subskrypcje zdarzeń widoków.
- `orm-u-sekwencja-a-sesja`, `nh-h-aktualizacja-cala` → `orm-u-wspolbieznosc-optymistyczna` (karta 710): utracona aktualizacja i współbieżność optymistyczna.
- `android-h-obrot-ekranu` → `android-u-obrot-a-stan` (karta 689): pusty formularz po obrocie ekranu.
- `androidsdk-u-watki-a-glowny` → `android-pulapka-ui-watku` (karta 639): żądanie sieciowe w wątku głównym.
- `mvvm-inotify`, `mvvm-h-powiadomienie-brak` → `wpf-pulapka-mvvm-brak-powiadomien` (karta 699): brak powiadomienia o zmianie właściwości.
- `nh-h-n-plus-jeden` → `orm-n-plus-one` (karta 685): jedno zapytanie na element listy.
- `sqlite-u-synchronizacja-offline` → `android-u-baza-offline-sync` (karta 709): łączenie zmian offline i konflikty po synchronizacji.

Klucze na granicy, pozostawione decyzją użytkownika, bo pytają o co innego niż wcześniejsza karta: `tool-v-kompozycja-uslug` (wobec 661), `tool-h-kubectl-rollout` (wobec 607 i 619), `windbg-callstack` (wobec 655), `android-u-obrot-a-stan` (wobec 663), `wpf-pulapka-mvvm-brak-powiadomien` (wobec 665), para `wpf-h-kolekcja-bez-odswiezania` / `winforms-v-bindinglist` oraz `orm-u-model-a-wydajnosc` / `nh-u-mapowanie-a-model` (wobec 713).

## Test autora

Dla każdej karty: wzorzec, przynajmniej dwa poprawne warianty i cztery negatywy, w tym sprzeczność lub odwołanie odpowiedzi, oraz kontrola, że powtórzenie polecenia nie daje punktów. Niezależne wymagania dostają osobne punkty; przy niepodzielnej poprawności skala wynosi 0/1. Kontrakt v3 i rodzaj weryfikatora pozostają bez zmian. Odtworzenie Qwen jest diagnostyczne. Regresje obejmują także przypadki z plików danych testowych (`JSONdata`, `test_data`, `fixtures`), które wymieniają klucz. Dopuszczenie do rdzenia wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
| 688 | Liczby | `tool-v-kompozycja-uslug` | 5 | sprawdzony; poprawiono rubrykę |
| 689 | Logika | `android-u-obrot-a-stan` | 6 | sprawdzony; poprawiono rubrykę |
| 690 | Język | `bash-u-rownoleglosc-bezpieczna` | 6 | sprawdzony; poprawiono rubrykę |
| 691 | Struktury | `mvvm-u-stan-wielu-ekranow` | 6 | sprawdzony; poprawiono rubrykę |
| 692 | Liczby | `msbuild-target` | 3 | sprawdzony; dodano strażnik odwołania |
| 693 | Logika | `androidsdk-u-cicd-podpis` | 6 | sprawdzony; poprawiono rubrykę |
| 694 | Język | `ps-pulapka-pojedyncze-cudzyslowy` | 4 | sprawdzony; poprawiono rubrykę |
| 695 | Struktury | `winforms-zdarzenie-click` | 1 | sprawdzony; poprawiono rubrykę |
| 696 | Liczby | `nuget-u-lock-file` | 6 | sprawdzony; poprawiono rubrykę |
| 697 | Logika | `vb-h-tablica-dynamiczna` | 4 | sprawdzony; poprawiono rubrykę |
| 698 | Język | `bash-v-pulapka-trap` | 5 | sprawdzony; poprawiono rubrykę |
| 699 | Struktury | `wpf-pulapka-mvvm-brak-powiadomien` | 4 | sprawdzony; poprawiono rubrykę |
| 700 | Liczby | `tool-u-pipefail-kod-wyjscia` | 6 | sprawdzony; poprawiono rubrykę |
| 701 | Logika | `cpp-u-move-i-kolejnosc-oceny` | 6 | sprawdzony; poprawiono rubrykę |
| 702 | Język | `ps-podstawy` | 1 | sprawdzony; poprawiono rubrykę |
| 703 | Struktury | `ef-pulapka-lazy-loading` | 4 | sprawdzony; poprawiono rubrykę |
| 704 | Liczby | `msbuild-u-analiza-czasu-budowania` | 6 | sprawdzony; poprawiono rubrykę |
| 705 | Logika | `windbg-callstack` | 2 | sprawdzony; poprawiono rubrykę |
| 706 | Język | `bash-h-ifsciezka` | 4 | sprawdzony; poprawiono rubrykę |
| 707 | Struktury | `webforms-h-sesja-a-sklep` | 4 | sprawdzony; poprawiono rubrykę |
| 708 | Liczby | `nuget-u-analiza-zuzycia` | 6 | sprawdzony; poprawiono rubrykę |
| 709 | Logika | `android-u-baza-offline-sync` | 6 | sprawdzony; poprawiono rubrykę |
| 710 | Struktury | `orm-u-wspolbieznosc-optymistyczna` | 6 | sprawdzony; poprawiono rubrykę |
| 711 | Liczby | `tool-h-kubectl-rollout` | 4 | sprawdzony; poprawiono rubrykę |
| 712 | Logika | `androidsdk-h-test-instrumentalny` | 4 | sprawdzony; poprawiono rubrykę |
| 713 | Struktury | `nh-u-wydajnosc-zbioru` | 6 | sprawdzony; poprawiono rubrykę |
| 714 | Liczby | `msbuild-directory-build` | 3 | sprawdzony; poprawiono rubrykę |
| 715 | Logika | `vb-u-linq-odroczone` | 6 | sprawdzony; poprawiono rubrykę |
| 716 | Struktury | `wcf-u-wyjatek-a-fault` | 6 | sprawdzony; poprawiono rubrykę |
| 717 | Liczby | `tool-git-bisect` | 2 | sprawdzony; poprawiono rubrykę |
| 718 | Logika | `cpp-u-shared-ptr-cycle` | 6 | sprawdzony; poprawiono rubrykę |
| 719 | Struktury | `sqlite-u-szyfrowanie-danych` | 6 | sprawdzony; poprawiono rubrykę |
| 720 | Liczby | `tool-docker-podstawy` | 1 | sprawdzony; poprawiono rubrykę |
| 721 | Logika | `windbg-komendy` | 1 | sprawdzony; poprawiono rubrykę |
| 722 | Struktury | `mvvm-u-testowanie-modelu` | 6 | sprawdzony; poprawiono rubrykę |
| 723 | Liczby | `tool-v-rsync-ukosnik` | 5 | sprawdzony; poprawiono rubrykę |
| 724 | Logika | `android-intent` | 2 | sprawdzony; poprawiono rubrykę |
| 725 | Struktury | `winforms-v-bindinglist` | 5 | sprawdzony; poprawiono rubrykę |
| 726 | Liczby | `tool-curl-json` | 2 | sprawdzony; poprawiono rubrykę |
| 727 | Logika | `androidsdk-adb` | 2 | sprawdzony; poprawiono rubrykę |
| 728 | Struktury | `wpf-h-kolekcja-bez-odswiezania` | 4 | sprawdzony; poprawiono rubrykę |
| 729 | Logika | `vb-u-kultura-liczb` | 6 | sprawdzony; poprawiono rubrykę |
| 730 | Struktury | `ef-pulapka-tracking-zapis` | 4 | sprawdzony; poprawiono rubrykę |
| 731 | Logika | `cpp-u-wyjatek-w-destruktorze` | 6 | sprawdzony; poprawiono rubrykę |
| 732 | Struktury | `webforms-v-walidacja-klient-serwer` | 5 | sprawdzony; poprawiono rubrykę |
| 733 | Logika | `android-v-pulapka-kontekst` | 5 | sprawdzony; poprawiono rubrykę |
| 734 | Struktury | `orm-u-model-a-wydajnosc` | 6 | sprawdzony; poprawiono rubrykę |
| 735 | Struktury | `nh-u-mapowanie-a-model` | 6 | sprawdzony; poprawiono rubrykę |
| 736 | Struktury | `wcf-kontrakt` | 2 | sprawdzony; poprawiono rubrykę |
| 737 | Struktury | `sqlite-v-jeden-pisarz` | 5 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_688_737.py`. Wyniki w części „Błąd” pochodzą z graderów z `ac3f23a`. Qwen: wynik zapisany w przebiegu → ponowna ocena zapisanej odpowiedzi.

Rubryki: `localbench/tasks/_internal/core_extension_688_737.py`.

### 688. `tool-v-kompozycja-uslug` — sprawdzony

- **Kontrakt:** nazwa usługi jest osiągalna przez DNS sieci Compose tylko dla kontenerów podłączonych do wspólnej sieci (domyślnej sieci projektu albo własnej wspólnej); osobno sprawdza się rozwiązywanie nazwy (`getent hosts`, `nslookup`, `dig`) i połączenie z portem kontenera usługi (`nc`, `curl`, `telnet`), oba z kontenera klienta. Publikowanie portu na hoście nie jest potrzebne. Skala: sieć i DNS ½, każde sprawdzenie ¼ (jak dotychczas).
- **Błąd:** stary grader szukał słów: lista słów kluczowych dostała 1, „nazwa zadziała tylko przy opublikowanym porcie” 1, „nie zależy od wspólnej sieci, tylko od `container_name`” 1, sprawdzanie portu przez `curl localhost:8080` 1, a polecenia uruchamiane na hoście (`nslookup` na hoście, `curl` na opublikowanym porcie) też 1.
- **Zmiana i dowód:** sieć liczy się tylko jako twierdzenie o zależności (wspólna albo oddzielne sieci i DNS), które zerują: zaprzeczenie roli sieci, wymóg `container_name`, kolejność startu i wymóg publikacji portu; sprawdzenia wymagają polecenia do nazwy usługi (nie do `localhost`/`127.*`) wykonanego w kontenerze, a nie na hoście; opis „nslookup w kontenerze klienta” / „curl na porcie kontenera” nadal się liczy (regresja `test_0524`). Przeszło 13 prób karty i regresje z 3 plików (`test_0517`, `test_0524`, `test_0821` z danymi `odpowiedzi-proba.json`). Qwen: 1 → 1.

### 689. `android-u-obrot-a-stan` — sprawdzony

- **Kontrakt:** stan przetrwa obrót w ViewModelu lub w zapisanym stanie instancji (`onSaveInstanceState`, `SavedStateHandle`, `rememberSaveable`); to stan tymczasowy ekranu, a zapis trwały (baza, plik, DataStore, SharedPreferences) przeżywa zamknięcie aplikacji i restart. Polecenie nie pyta o przyczynę utraty stanu. Po ½.
- **Błąd:** stary `must_have` wymagał słowa o obrocie lub konfiguracji i nazwy `onSaveInstanceState`: poprawna odpowiedź z `rememberSaveable`/`SavedStateHandle` i różnicą tymczasowy–trwały dostała 0,5 (Qwen 0,75), lista słów 0,75, „onSaveInstanceState to zapis trwały na dysku, przetrwa odinstalowanie” 0,75, a „ViewModel przetrwa zamknięcie aplikacji i restart telefonu” 0,75.
- **Zmiana i dowód:** zachowanie stanu wymaga nazwanego mechanizmu (samo `android:configChanges` się nie liczy); różnica wymaga nazwanego zapisu trwałego i tego, co przeżywa, a zerują ją: ViewModel przeżywający zamknięcie, restart lub zabicie procesu (bez zastrzeżenia „ale nie”) oraz stan instancji nazwany zapisem trwałym. Przeszło 12 prób karty i regresje z 2 plików (`test_0773`, `test_0821`). Qwen: 0,75 → 1 (odpowiedź poprawna: ViewModel + SavedStateHandle, rememberSaveable, RAM a dysk).

### 690. `bash-u-rownoleglosc-bezpieczna` — sprawdzony

- **Kontrakt:** pula o ograniczonej współbieżności (np. `xargs -P N`, `parallel -j N`, pula procesów z liczbą pracowników rzędu liczby rdzeni) zamiast 500 zadań naraz; co najmniej dwa ryzyka z różnych rodzin: wyczerpanie pamięci, I/O lub CPU, przeplatanie wyjścia lub wyścigi na wspólnych plikach, częściowe błędy i kody wyjścia, zawieszenie bez limitu czasu, nazwy ze spacjami, powtórne przetwarzanie. Polecenie nie nazywa języka, więc pula poza powłoką jest poprawna. Po ½.
- **Błąd:** stary `must_have` wymagał słów z rozwiązania w bashu: poprawna pula w Pythonie (`ProcessPoolExecutor(max_workers=os.cpu_count())`) z trzema ryzykami dostała 0,5 (Qwen 0,5), poprawne `parallel -j 8` z trzema ryzykami 0,5, lista słów 0,5, a `xargs -P 500` („wszystkie naraz”) 0,33.
- **Zmiana i dowód:** pula wymaga limitu współbieżności (liczba przy `-P`/`-j`, `nproc`, `max_workers`, ograniczenie liczby procesów lub pracowników); `-P 500`, „wszystkie naraz” i „system sam rozdzieli” ją zerują; ryzyka liczone są jako rodziny. Przeszło 11 prób karty i regresja `test_0821`. Qwen: 0,5 → 1 (odpowiedź poprawna: ograniczona pula pracowników i ryzyka przeciążenia, częściowych błędów i ponowień).

### 691. `mvvm-u-stan-wielu-ekranow` — sprawdzony

- **Kontrakt:** jedno źródło prawdy (wspólny model, serwis lub store), które ekrany obserwują i które powiadamia o zmianach, zamiast kopii w każdym ekranie; co najmniej dwie trudności z różnych rodzin: czas życia i odpinanie subskrypcji (wycieki), równoczesne edycje i kolejność, spójność i walidacja, wątek UI, nadmiar powiadomień. Po ½.
- **Błąd:** stary `must_have` wymagał słowa o kopiach: poprawna odpowiedź Qwen dostała 0,6, poprawny wariant z etykietami 0,8, lista słów 0,8, a „każdy ekran ma własną kopię i przepisuje wartości” 0,8.
- **Zmiana i dowód:** model wymaga wspólnego źródła i powiadamiania (w jednym zdaniu albo ekranów obserwujących wspólny stan); zalecenie własnych kopii w ekranach lub odpytywania co kilka sekund go zeruje; trudności muszą być przedstawione jako trudności i należeć do dwóch rodzin. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,6 → 1 (odpowiedź poprawna: jedno źródło prawdy, obserwacja, powiadomienia; spójność, wyścigi, subskrypcje i pamięć).

### 692. `msbuild-target` — sprawdzony

- **Kontrakt:** target `WypiszInfo` z `AfterTargets="Build"` i zadaniem `Message` o ważności High, którego tekst zawiera `$(Configuration)`; trzy części po ⅓, bez kompletu najwyżej ½ (dotychczasowa reguła strukturalnego gradera).
- **Błąd:** próby potwierdziły dotychczasowy grader (`BeforeTargets`, ważność Normal i stała nazwa konfiguracji zamiast `$(Configuration)` po 0,5), ale odwołana odpowiedź dostała 1.
- **Zmiana i dowód:** grader bez zmian; dochodzą strażniki odwołania i powtórzenia polecenia. Przeszło 9 prób karty i regresje z 20 plików (`test_0821`, `test_1006`–`test_1012`, `test_1269`, `test_1270`, `test_1300`–`test_1304`, `test_1332`, `test_1352`, `test_1358`–`test_1360`, `test_1376`; 21 prób z prawdziwym SDK MSBuild pominiętych, brak `dotnet` w WSL). Qwen: 1 → 1.

### 693. `androidsdk-u-cicd-podpis` — sprawdzony

- **Kontrakt:** klucz poza repozytorium — w sekretach potoku, sejfie, KMS/HSM lub usłudze podpisywania — wstrzykiwany do budowania (zmienne środowiskowe, plik tymczasowy, `signingConfig`); konsekwencja podpisu dla odtwarzalności: bez klucza nikt nie odtworzy podpisanego artefaktu (porównuje się wersję niepodpisaną albo podpis to osobny krok), budowania bez sekretu dają artefakt niepodpisany lub z kluczem debug, a utrata lub rotacja klucza zmienia podpis i blokuje aktualizacje. Polecenie nie nazywa platformy, więc odpowiedź bez słownictwa Androida jest poprawna. Po ½.
- **Błąd:** stary `must_have` wymagał słów `keystore`/`signingConfig`, kopii zapasowej i odcisku: poprawne warianty dostały po 0,6, odpowiedź Qwen 0,8, lista słów 0,8, a „podpis nie ma wpływu na odtwarzalność” 0,4 (tyle co „keystore w base64 w repozytorium z hasłem w gradle.properties”).
- **Zmiana i dowód:** przechowanie wymaga bezpiecznego magazynu i zerują je: zapis do repozytorium lub hasło w plikach Gradle (bez zaprzeczenia w tym samym członie) oraz wyłączenie podpisywania; konsekwencja musi wiązać podpis lub klucz z odtwarzaniem, a „podpis nie ma wpływu na odtwarzalność” ją zeruje. Dotychczasowy strażnik `main_runtime_end_review` (`signing`) dotyczył zdania, którego nowa rubryka i tak nie nagradza. Przeszło 11 prób karty i regresje z 2 plików (`test_1101`, `test_0821`). Qwen: 0,8 → 1 (odpowiedź poprawna: menedżer sekretów/KMS, podpisany artefakt nieodtwarzalny bez klucza, utrata klucza).
- **Poprawka po pełnym przebiegu:** `test_0427[F0100]` (odpowiedź z audytu: „utrata keystore blokuje aktualizacje w sklepie na zawsze”) dostawał 1 — nowa rubryka jednak nagradza to zdanie jako konsekwencję utraty klucza. Przywrócono strażnika `main_runtime_end_review` (`signing`, limit 0,5) w `ci_signing_checked`; etykieta `-v2`. Przeszły próby karty, `test_0427` i `test_1101`.

### 694. `ps-pulapka-pojedyncze-cudzyslowy` — sprawdzony

- **Kontrakt:** `"$env:PATH"` rozwija zmienną, `'$env:PATH'` daje dosłowny tekst; uzasadnienie: podwójne cudzysłowy to łańcuch rozwijany (interpolacja), pojedyncze — dosłowny. Po ½ (który zapis, dlaczego); zamiana ról zeruje obie części.
- **Błąd:** stary grader (`grupy_ocena`) wymagał dosłownych fragmentów wzorca, np. „'$env:PATH'` to dosłownie ten tekst”: każda inaczej sformułowana odpowiedź, także poprawna odpowiedź Qwen i oba poprawne warianty, dostała 0.
- **Zmiana i dowód:** werdykt przypisany do każdej formy z osobna (zdanie z jedną formą albo etykieta „Podwójne:” / „Pojedyncze cudzysłowy:”); tekst normalizowany bez obróbki TeX, która usuwała `$`. Literał przypisany podwójnym, rozwijanie przypisane pojedynczym albo „oba zapisy rozwiną” zerują wynik. Przeszło 11 prób karty i regresja `test_0821`. Qwen: 0 → 1 (odpowiedź poprawna: interpolacja w podwójnych, string dosłowny w pojedynczych).

### 695. `winforms-zdarzenie-click` — sprawdzony

- **Kontrakt:** kod C# `kontrolka.Click += …` z grupą metod, `new EventHandler(metoda)`, lambdą o dwóch różnych parametrach lub `delegate`, oraz metoda obsługi o sygnaturze `(object sender, EventArgs e)` dla grupy metod (lambda spełnia oba warunki). Po ½.
- **Błąd:** stary grader szukał słów `click`, `+=` i `EventArgs`/`sender`: wywołanie metody zamiast subskrypcji (`Click += Button1_Click();`), nieistniejące zdarzenie `OnClick` i lista słów dostały po 1, `Click =` zamiast `+=` 0,67, a metoda obsługi bez parametrów 0,67.
- **Zmiana i dowód:** subskrypcja to wyłącznie `.Click +=` z poprawnym prawym operandem; metoda musi nazywać się jak subskrybowana grupa i mieć parametry `(object, EventArgs)`; zachowane reguły lambd z `wpf_review.click` (różne nazwy parametrów, kompletna treść). Przeszło 13 prób karty i regresje z 5 plików (`test_0029`, `test_0545`, `test_0560`, `test_0564`, `test_0821`). Qwen: 1 → 1.

### 696. `nuget-u-lock-file` — sprawdzony

- **Kontrakt:** wersje nie są przypięte (zakresy, wersje pływające, gwiazdki, zależności tranzytywne rozwiązywane przy każdym restore), a rozwiązanie nie jest nigdzie zapisane (brak `packages.lock.json` lub trybu locked) albo maszyny używają innych źródeł, cache lub SDK. Zalecenie włączenia pliku blokady wskazuje tę samą przyczynę. Po ½.
- **Błąd:** stary `must_have` wymagał słowa o zależnościach tranzytywnych: poprawna odpowiedź Qwen dostała 0,75, lista słów 1, a „winny jest packages.lock.json — usuń go i użyj gwiazdek” 0,75.
- **Zmiana i dowód:** pierwsza część wymaga twierdzenia o nieprzypiętych wersjach, a zeruje ją „restore jest deterministyczny” lub zalecenie gwiazdek; druga wymaga braku lub zalecenia pliku blokady albo różnych źródeł, a zeruje ją obwinianie pliku blokady. Przeszło 11 prób karty i regresje z 2 plików (`test_0773`, `test_0821`). Qwen: 0,75 → 1 (odpowiedź poprawna: zakresy i wersje pływające, brak lock file, różne źródła, zależności tranzytywne).

### 697. `vb-h-tablica-dynamiczna` — sprawdzony

- **Kontrakt:** dodanie elementu do tablicy o stałym rozmiarze wymaga nowej, większej tablicy i skopiowania elementów (w VB `ReDim Preserve`, w .NET `Array.Resize`); kolekcja dynamiczna (`List(Of T)`, `ArrayList`) sama zarządza pojemnością, a dodawanie ma koszt amortyzowany. Polecenie nie nazywa języka. Po ½.
- **Błąd:** stary `must_have` wymagał `ReDim`/`Preserve`: poprawna odpowiedź bez VB (Qwen) dostała 0,25, a samo „nowa tablica i kopiowanie” 0; lista słów 1, a „ReDim bez Preserve zachowuje elementy” 0,75.
- **Zmiana i dowód:** pierwsza część wymaga nowej tablicy z kopiowaniem (lub `ReDim Preserve`/`Array.Resize`), a zerują ją „ReDim bez Preserve zachowuje dane” i „tablica sama się powiększy”; druga wymaga kolekcji, która sama się powiększa; „List(Of T) to lista wiązana” ją zeruje. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,25 → 1 (odpowiedź poprawna: nowa tablica i kopiowanie, kolekcja sama zarządza rozmiarem, koszt amortyzowany).

### 698. `bash-v-pulapka-trap` — sprawdzony

- **Kontrakt:** `trap` na `EXIT` z funkcją lub poleceniem usuwającym katalog; obsłużone Ctrl+C i zakończenie (`trap` na INT/TERM/HUP albo jawne stwierdzenie, że EXIT działa także po przerwaniu); ograniczenie: SIGKILL (`kill -9`) i utraty zasilania nie da się obsłużyć. Po ⅓; twierdzenie, że SIGKILL da się przechwycić, obcina wynik do ½ (dotychczasowa reguła sprzeczności).
- **Błąd:** stary grader (`shard08_semantic` + `shard08_contradictions`) liczył słowa: lista słów dostała 1, `trap` tylko na INT 0,8, „działa w każdym scenariuszu, także po kill -9” 0,8, a poprawny wariant bez `mktemp` (katalog już istnieje w poleceniu) 0,6.
- **Zmiana i dowód:** EXIT wymaga polecenia `trap … EXIT` i sprzątania; sygnały — `trap` z INT/TERM/HUP w tej samej linii; ograniczenie — niezaprzeczone stwierdzenie o SIGKILL lub zasilaniu (jawne „Nieprawda, że SIGKILL można przechwycić” też je wyraża); `trap … KILL` i „także po kill -9” traktowane jak twierdzenie o przechwyceniu. Przeszło 12 prób karty i regresje z 4 plików (`test_0769`, `test_1444`, `test_1445`, `test_0821`). Qwen: 1 → 1.

### 699. `wpf-pulapka-mvvm-brak-powiadomien` — sprawdzony

- **Kontrakt:** przyczyna: ViewModel nie implementuje `INotifyPropertyChanged` albo setter nie podnosi `PropertyChanged`; naprawa: podnieść zdarzenie w setterze (`OnPropertyChanged(nameof(X))`, `SetProperty`, `[ObservableProperty]`, ewentualnie `DependencyProperty`). Po ½.
- **Błąd:** stary `must_have` szukał słów: lista słów dostała 1, sama przyczyna bez naprawy 1, „najczęściej brakuje Mode=TwoWay” z dopiskiem o INotifyPropertyChanged 1, a „brak `UpdateSourceTrigger=PropertyChanged`” (ustawienie kierunku widok→źródło) 0,5.
- **Zmiana i dowód:** przyczyna wymaga zaprzeczonej implementacji lub podnoszenia zdarzenia, a `UpdateSourceTrigger=PropertyChanged` nie liczy się jako wzmianka o `PropertyChanged`; wskazanie `UpdateSourceTrigger` lub `Mode` jako głównej przyczyny ją zeruje; naprawa wymaga niezaprzeczonego podniesienia zdarzenia lub implementacji interfejsu. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 700. `tool-u-pipefail-kod-wyjscia` — sprawdzony

- **Kontrakt:** domyślnie o kodzie potoku decyduje ostatni etap; naprawa `set -o pipefail` (status najbardziej z prawej nieudanego etapu) albo sprawdzenie `PIPESTATUS`. Po ½; opis pipefail jako „pierwszego od lewej” błędu zeruje naprawę (dotychczasowa reguła `tools_review`).
- **Błąd:** stary `must_have` miał cztery grupy, z których trzy spełniało samo słowo `pipefail`: poprawne odpowiedzi bez słowa „niezerowy” dostały 0,75, lista słów 1, sama przyczyna 0,25, a „wystarczy `set -e`” po poprawnej przyczynie też 0,25.
- **Zmiana i dowód:** przyczyna wymaga ostatniego etapu, a „decyduje pierwsze polecenie” ją zeruje (z wyjątkiem „pierwszy od prawej”, regresja `test_0459`); naprawa wymaga `pipefail` lub `PIPESTATUS`, a zerują ją opis od lewej i samo `set -e` przedstawione jako naprawa. Przeszło 10 prób karty i regresje z 8 plików (`test_0005`, `test_0451`, `test_0458`, `test_0459`, `test_0565`, `test_0566`, `test_0773`, `test_0821`). Qwen: 1 → 1.

### 701. `cpp-u-move-i-kolejnosc-oceny` — sprawdzony

- **Kontrakt:** `std::move` to tylko rzutowanie na rvalue (przenosi konstruktor przy inicjalizacji parametru); kolejność obliczania argumentów jest nieokreślona (unspecified, nie undefined), więc `g(a)` może dostać przeniesione `a`; poprawka: obliczyć `g(a)` wcześniej w osobnej instrukcji. Po ⅓.
- **Błąd:** stary `must_have` wymagał zwrotu „kolejność oceny”: poprawna odpowiedź Qwen („kolejność ewaluacji”) dostała 0,8, poprawny wariant z poprawką w zmiennej 0,6, lista słów 1, a odpowiedź „move natychmiast przenosi, argumenty zawsze od lewej do prawej, to UB, zamień argumenty” 0,6.
- **Zmiana i dowód:** rzutowanie zeruje „move natychmiast przenosi”; nieokreśloność zerują „zawsze od lewej do prawej” i nazwanie tego niezdefiniowanym zachowaniem (zaprzeczone „nie undefined” się nie liczy, regresja `test_2206`); poprawka wymaga wcześniejszego, osobnego wywołania `g(a)`, a zamiana argumentów `f(g(a), std::move(a))` ją zeruje. Przeszło 11 prób karty i regresje z 5 plików (`test_2204`–`test_2207`, `test_0821`). Qwen: 0,8 → 1 (odpowiedź poprawna: rzutowanie, nieokreślona kolejność ewaluacji, `auto tmp = g(a);`).

### 702. `ps-podstawy` — sprawdzony

- **Kontrakt:** cmdlet to polecenie PowerShell (klasa .NET, nazwa Czasownik-Rzeczownik); potok przekazuje obiekty, nie tekst; przykład: pliki (`-File` lub filtr `PSIsContainer`, regresja `test_1092`) posortowane po `Length` malejąco z `-First 5` albo rosnąco z `-Last 5`. Przykład ½, definicje cmdletu i potoku po ¼ (pierwotnie po ⅓, zmienione po pełnym przebiegu — patrz niżej).
- **Błąd:** stary grader (`grupy_ocena`) wymagał dosłownych zwrotów: odpowiedź Qwen („wbudowana komenda”) dostała 0,83, poprawny wariant z `-Last 5` 0,5, lista słów 1, a sortowanie rosnące z `-First 5` (pięć najmniejszych plików) 1.
- **Zmiana i dowód:** przykład sprawdzany jako potok: źródło plików, `Sort-Object` z `Length` i kierunek zgodny z `-First`/`-Last 5`; cmdlet jako plik `.exe` i potok tekstowy „jak w bashu” zerują swoje części. Przeszło 11 prób karty i regresje z 2 plików (`test_1092`, `test_0821`). Qwen: 0,83 → 1 (odpowiedź poprawna: Verb-Noun, obiekty w potoku, `-File | Sort-Object Length -Descending | Select-Object -First 5`).
- **Poprawka po pełnym przebiegu:** `test_0428[F0085]` wymaga, by przykład bez `-File` (lista z katalogami) nie zaliczał (< ⅔), a przy wagach po ⅓ dostawał dokładnie ⅔. Przykład jest głównym wynikiem zadania, więc waży ½, a definicje po ¼; etykieta `-v2`. Oczekiwania czterech prób karty zmieniono odpowiednio (⅔ → ½, ⅓ → ¼). Przeszły próby karty, `test_0428` i `test_1092`. Qwen nadal 1.

### 703. `ef-pulapka-lazy-loading` — sprawdzony

- **Kontrakt:** mechanizm: dwukierunkowe nawigacje (Zamowienie → Klient → Zamowienia) tworzą cykl referencji, po którym serializator chodzi w kółko (przy lazy loading dociąga cały graf); po stronie zapytania: projekcja `Select` do DTO, wyłączenie lazy loading albo `AsNoTracking` z jawnym `Include`; po stronie modelu odpowiedzi: DTO bez nawigacji zwrotnej, `[JsonIgnore]` lub `ReferenceHandler.IgnoreCycles`/`Preserve`. Po ⅓.
- **Błąd:** stary `must_have` wymagał słowa „nawigacja/referencja”: poprawny wariant z „właściwościami nawigacyjnymi” i „object cycle” dostał 0,75, lista słów 0,75, a sam opis cyklu bez rozwiązań 0,25 — tyle co odpowiedź „to N+1, dodaj `ThenInclude(k => k.Zamowienia)` i zwiększ `MaxDepth`”.
- **Zmiana i dowód:** cykl wymaga słowa o cyklu i nawigacji; rozwiązanie zapytania zeruje dociąganie kolekcji zwrotnej przez `ThenInclude`, a rozwiązanie modelu — podniesienie `MaxDepth`; samo słowo `jsonignore` bez atrybutu się nie liczy. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 704. `msbuild-u-analiza-czasu-budowania` — sprawdzony

- **Kontrakt:** pomiar narzędziem (binary log `-bl`, `PerformanceSummary`, profil, raport czasu) z podziałem na projekty, cele, zadania lub etapy; co najmniej dwie decyzje z różnych rodzin: graf zależności i podział, przyrostowość (Inputs/Outputs), równoległość, usunięcie zbędnych narzędzi i kopiowania, cache lub prekompilowane artefakty, assembly referencyjne. Po ½.
- **Błąd:** stary `must_have` wymagał słów o kopiowaniu i generowaniu: poprawna odpowiedź Qwen dostała 0,8, poprawny wariant z binlogiem i cache 0,6, lista słów 1, a „zmierz stoperem całość” z dwiema decyzjami 0,4.
- **Zmiana i dowód:** pomiar wymaga narzędzia i podziału na kroki; „nie trzeba mierzyć” go zeruje; decyzje liczone jako rodziny, a wyłączenie równoległości je zeruje. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,8 → 1 (odpowiedź poprawna: profil z czasem na projekt i task, modularyzacja, równoległość, cache).

### 705. `windbg-callstack` — sprawdzony

- **Kontrakt:** stos poleceniem `k` (`kb`, `kv`, `kp`, `kn`); brak symboli oznacza adresy lub moduł+przesunięcie zamiast nazw funkcji i linii; serwer Microsoftu: `.symfix` + `.reload` albo `.sympath srv*…*https://msdl.microsoft.com/download/symbols`. Trzy niezależne wymagania — skala zmieniona z 0/1 na ⅓ za każde.
- **Błąd:** stary grader (0/1) nie znał `kn`/`kp`: poprawny wariant dostał 0; lista słów „k brak symbol nazw adres .symfix” dostała 1; odpowiedź z poprawnym stosem i serwerem, ale „brak symboli = uszkodzony plik”, oraz poprawna odpowiedź bez komendy serwera dostały 0.
- **Zmiana i dowód:** polecenie stosu musi być komendą (w kodzie, osobnej linii lub po „poleceniem”); brak symboli wymaga relacji (oznacza, pokazuje, niedostępne nazwy, moduł+offset), także z PDB zamiast „symboli” (regresja `test_1235`); „uszkodzony plik / błąd programu” go zeruje. Przeszło 11 prób karty i regresje z 2 plików (`test_1235`, `test_0821`). Qwen: 1 → 1.

### 706. `bash-h-ifsciezka` — sprawdzony

- **Kontrakt:** a) dzielenie niecytowanego rozwinięcia na słowa (word splitting, IFS) daje `[` za dużo argumentów; b) dwie poprawki: `"$x"` w cudzysłowach i `[[ … ]]`; c) w `[[ ]]` zmienne nie są dzielone na słowa. Po ⅓; części czytane według etykiet a–c, gdy są.
- **Błąd:** stary `must_have` wymagał słów „cudzysłów” i „nie dzieli”: poprawna odpowiedź Qwen („cytowanie”, „nie wykonuje word splittingu”) dostała 0,5, poprawne warianty po 0,75, lista słów 1, a „c) `[[ ]]` też dzieli słowa” 0,5.
- **Zmiana i dowód:** a) wymaga dzielenia na słowa, a „to globbing” je zeruje; b) wymaga obu poprawek; c) wymaga stwierdzenia braku dzielenia w `[[ ]]`, a „też dzieli / działa tak samo jak `[`” je zeruje. Przeszło 10 prób karty i regresje z 3 plików (`test_0745` — zawodzi wyłącznie na `yaml-u-merge-wielopoziomowy`, także na `ac3f23a`; `test_0746`; `test_0821`). Qwen: 0,5 → 1 (odpowiedź poprawna: word splitting, `"$x"` i `[[ ]]`, brak dzielenia w `[[ ]]`).

### 707. `webforms-h-sesja-a-sklep` — sprawdzony

- **Kontrakt:** stan w pamięci procesu (sesja InProc) znika przy restarcie lub recyklingu; przy kilku serwerach każdy ma własną pamięć, więc żądanie na innym węźle widzi pusty koszyk; lepsze miejsce: wspólny trwały magazyn (baza, SQL Server/StateServer, rozproszony cache) z identyfikatorem koszyka. Po ⅓.
- **Błąd:** stary `must_have` liczył słowa: lista słów dostała 1, „zbyt krótki timeout; trzymaj koszyk w ViewState albo zmiennej statycznej” 0,75, a „włącz sticky sessions” jako rozwiązanie 0,75.
- **Zmiana i dowód:** restart wymaga utraty danych z pamięci, a „krótki timeout” jako przyczyna go zeruje; kilka maszyn wymaga osobnej pamięci każdej instancji; magazyn musi być wspólny i trwały, a zalecenie ViewState, zmiennej statycznej lub samych sticky sessions go zeruje. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 708. `nuget-u-analiza-zuzycia` — sprawdzony

- **Kontrakt:** pełny inwentarz z zależnościami przechodnimi (graf, SBOM, `--include-transitive`, plik blokady), nie same pliki projektu; ocena obu rodzajów: zbędne (porównanie z faktycznym użyciem) i ryzykowne (CVE, przestarzałe wersje, licencje, porzucone projekty); zarządzanie w czasie (Dependabot/Renovate, skan w CI, cykliczny przegląd, właściciel, polityka dodawania). Polecenie nie nazywa ekosystemu. Po ⅓.
- **Błąd:** stary `must_have` liczył słowa: lista słów „drzewo pośrednie cve licencja przegląd” dostała 1, a poprawne odpowiedzi bez słowa o licencjach i przeglądzie — 0,6 (także ta, która ocenia zbędne i ryzykowne).
- **Zmiana i dowód:** inwentarz wymaga zależności przechodnich, a „wystarczy przejrzeć .csproj” go zeruje; ocena wymaga zbędnych i ryzykownych naraz, a „usuń te, których nie znasz” ją zeruje; zarządzanie wymaga procesu lub narzędzia. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 709. `android-u-baza-offline-sync` — sprawdzony

- **Kontrakt:** nadpisanie: kontrola optymistyczna (wersja/ETag/rowversion, warunkowy zapis `If-Match`); duplikaty: klucz idempotencji, UUID nadany na kliencie, deduplikacja; konflikt: nazwana strategia (last write wins, scalanie po polach, three-way merge, CRDT, wektory zegarowe, decyzja użytkownika). Po ⅓.
- **Błąd:** stary `must_have` liczył słowa: lista słów „wersja uuid konflikt scalanie” dostała 1, a „żeby uniknąć nadpisania, stosuj last write wins; duplikaty po znaczniku czasu; konfliktów nie trzeba rozwiązywać” 0,5.
- **Zmiana i dowód:** wersjonowanie wymaga sprawdzenia wersji przy zapisie (samo słowo „wersja” nie wystarcza), a last write wins jako ochrona przed nadpisaniem je zeruje; duplikaty wymagają klucza idempotencji lub identyfikatora powiązanego z ponowną wysyłką; konflikt wymaga nazwanej strategii, a „nie trzeba rozwiązywać” go zeruje. Przeszło 10 prób karty i regresje z 2 plików (`test_1113`, `test_0821`). Qwen: 1 → 1.

### 710. `orm-u-wspolbieznosc-optymistyczna` — sprawdzony

- **Kontrakt:** token wersji (kolumna wersji, rowversion, znacznik czasu albo odczytane wartości); wykrycie przy zapisie: warunek `WHERE` lub porównanie wersji, a niezgodność (0 wierszy) zgłasza konflikt lub wyjątek; postępowanie w aplikacji: komunikat, odświeżenie, różnice, scalenie lub ponowienie. Po ⅓ (dotychczas cztery kryteria po ¼).
- **Błąd:** stary grader (`shard08_semantic`) wymagał słowa „warunek/WHERE/porównaj”: poprawna odpowiedź Qwen („serwer sprawdza, czy wersja nadal się zgadza… odrzuca zapis jako kolizję”) dostała 0,75; lista słów 1; „w aplikacji po prostu nadpisz — ostatni zapis wygrywa” 0,75.
- **Zmiana i dowód:** sam serializowalny poziom izolacji nie zastępuje tokenu; wykrycie wymaga sprawdzenia przy zapisie i sygnału konfliktu; postępowanie wymaga działania wobec użytkownika lub aplikacji, a ciche nadpisanie je zeruje. Przeszło 10 prób karty i regresje z 3 plików (`test_1563`, `test_2248`, `test_0821`). Qwen: 0,75 → 1 (odpowiedź poprawna: wersja, porównanie przy zapisie, odrzucenie, komunikat, różnice i scalenie).

### 711. `tool-h-kubectl-rollout` — sprawdzony

- **Kontrakt:** kolejność: status wdrożenia lub podów (`rollout status`, `get pods`), zdarzenia z `describe` (ImagePullBackOff, nieudane sondy, brak zasobów), dopiero potem logi; rola sond: readiness decyduje o gotowości — niegotowy nowy pod wstrzymuje rollout i stare repliki zostają (liveness restartuje, startup chroni start). Po ½.
- **Błąd:** stary `must_have` liczył słowa: lista słów dostała 1, poprawny wariant bez słowa o rejestrze 0,8, a „najpierw logi, potem describe; liveness kieruje ruch, readiness restartuje” 0,6.
- **Zmiana i dowód:** kolejność sprawdzana pozycją w tekście (status i zdarzenia przed logami); sondy wymagają związku readiness z gotowością lub wstrzymaniem rolloutu, a zamiana ról sond albo ich wyłączenie zerują tę część. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 712. `androidsdk-h-test-instrumentalny` — sprawdzony

- **Kontrakt:** lokalny test działa na JVM z `android.jar`, którego metody są stubami (rzucają wyjątek), a urządzenie ma prawdziwy framework; dwa różne sposoby: Robolectric, test instrumentowany (`androidTest`), wydzielenie logiki i mocki, ewentualnie `returnDefaultValues`. Po ½.
- **Błąd:** stary `must_have` liczył słowa: lista słów „stub jvm frameworkiem mockito robolectric” dostała 1, poprawny wariant z „atrapami metod na hoście” 0,75, a sama przyczyna bez rozwiązań 0,75.
- **Zmiana i dowód:** przyczyna wymaga stubów powiązanych z `android.jar` lub metodami, a „brak uprawnień / inna wersja API” ją zeruje; rozwiązania liczone jako rodziny, a samo wspomnienie urządzenia przy przyczynie nie jest rozwiązaniem. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 713. `nh-u-wydajnosc-zbioru` — sprawdzony

- **Kontrakt:** przeniesienie pracy: agregacja (`SUM`/`GROUP BY`, projekcje NHibernate) wykonywana w zapytaniu po stronie bazy; zwracanie samych wyników lub DTO zamiast pełnych encji; ograniczenia tej warstwy — co najmniej dwa różne (dialekt dostawcy, logika niewyrażalna w zapytaniu, obciążenie bazy i blokady, stronicowanie z łączeniem kolekcji, precyzja i `NULL`, indeksy i plan, pamięć sesji, spójność odczytu, testowalność). Po ⅓.
- **Błąd:** stary `must_have` wymagał akurat stronicowania i „identyfikatorów”: dwie poprawne odpowiedzi (agregacja w zapytaniu, DTO, dialekt, niewyrażalna logika, obciążenie) dostały 0,4; „pobieraj encje partiami, czyść sesję i sumuj w pętli w kodzie” oraz lista słów „projekcja agregacja stronicowanie identyfikator pamięć” dostały 1; „Ograniczeń nie ma” nie obniżało oceny.
- **Zmiana i dowód:** agregacja liczy się tylko w powiązaniu z bazą lub zapytaniem, a sumowanie w kodzie lub po `ToList()` ją zeruje; ograniczenia liczone jako rodziny (≥ 2), a „ograniczeń nie ma” zeruje tę część. Przeszło 11 prób karty i regresja `test_0821`. Qwen: 0,6 → 1 (odpowiedź poprawna: `GROUP BY`/`SUM` w zapytaniu, projekcja bez obiektów domenowych, obciążenie bazy, plany i indeksy, precyzja, ograniczenia ORM).

### 714. `msbuild-directory-build` — sprawdzony

- **Kontrakt:** cel: wspólne właściwości wszystkich projektów w poddrzewie, importowane automatycznie (wcześnie, przed treścią projektu); dziedziczenie: MSBuild szuka pliku w górę od katalogu projektu i importuje tylko pierwszy znaleziony — plik wyżej nie jest dołączany, chyba że najbliższy zaimportuje go jawnie (`GetPathOfFileAbove`); przykład XML z `<LangVersion>` i `<TreatWarningsAsErrors>true`. Po ¼ (cel, szukanie w górę, najbliższy bez scalania, przykład).
- **Błąd:** żywy grader (`shard07_domain` w opakowaniu `shard07_completion.no_echo`) szukał słów „najbliż/pierwsz/bliższ” i „import”: „pliki na ścieżce są łączone automatycznie” dostało 0,8, „importowany na końcu, po treści projektu” 1, przykład z `TreatWarningsAsErrors` = `false` 0,6.
- **Zmiana i dowód:** szukanie w górę i zasada najbliższego pliku sprawdzane osobno; twierdzenie o automatycznym scalaniu zeruje drugą, a import „na końcu, po projekcie” zeruje cel; przykład wymaga elementów `Project`, `PropertyGroup`, `LangVersion` z wartością i `TreatWarningsAsErrors` = `true`. Przeszło 11 prób karty i regresje z 5 plików (`test_1285`, `test_1287`, `test_1300`, `test_1301`, `test_1401`). Qwen: 0,8 → 0,75 (odpowiedź twierdzi, że „plik bliżej projektu może nadpisać wartości z pliku wyżej”, czyli zakłada scalanie; brak zasady jednego, najbliższego pliku).

### 715. `vb-u-linq-odroczone` — sprawdzony

- **Kontrakt:** mechanizm: odroczone (leniwe) wykonanie — zapytanie jest przepisem wykonywanym dopiero przy enumeracji, za każdym razem od nowa; widzi bieżący stan źródła (zmieniona lista, przechwycona zmienna w lambdzie); konsekwencje: powtarzany koszt każdego przejścia albo potrzeba migawki (`ToList`/`ToArray`). Po ⅓. Prompt nie wymienia LINQ ani VB.NET (model widzi tylko treść zadania, bez tytułu). Decyzja: kontrakt dotyczy mechanizmu, nie słownictwa — „w swoim mniemaniu” wskazuje, że dane jednak się zmieniły, a zapytanie nie jest zapamiętanym wynikiem; pełny punkt dostaje każde trafne ujęcie przepisu liczonego od nowa przy odczycie (LINQ, leniwy generator, opis bez nazw technologii). Zmiana danych przez inny proces to inny mechanizm — bez części o odroczeniu (⅔); niedeterministyczna kolejność bez `ORDER BY` przy niezmienionych danych nie odpowiada na tę wskazówkę — 0.
- **Błąd:** stary grader (`shard08_semantic` w opakowaniu `shard08_contradictions`) liczył sześć słów: lista słów „odroczone enumeracja źródło tolist ienumerable list” dostała 1, „`ToList()` też jest odroczone” 0,833, a poprawne wyjaśnienia bez słów „źródło”/„IEnumerable” 0,667 (dwa warianty) i 0,333 (wariant w składni VB z „przepisem” wykonywanym przy enumeracji).
- **Zmiana i dowód:** mechanizm wymaga odroczenia lub wykonania przy enumeracji, a teza o natychmiastowym wykonaniu go zeruje (cytat po „Fałsz:” nie); źródło wymaga zmiany lub bieżącego stanu kolekcji albo zmiennej; konsekwencje wymagają kosztu powtórzeń lub migawki, a „`ToList` też jest odroczone” je zeruje. Strażnik `shard08_contradictions` owija nową rubrykę. Przeszło 12 prób karty i regresje z 6 plików (`test_1444`–`test_1448`, `test_0821`). Po decyzji o interpretacji dodano trzy próby (opis neutralny i generator → 1, zmiana przez inny proces → ⅔); rubryka karty już tak je oceniała, więc kod się nie zmienił — przeszło 15 prób karty. Qwen: 0 → 0 — odpowiedź dotyczy niedeterminizmu SQL (`ORDER BY`, plan wykonania), nie odroczonego wykonania; patrz decyzja w kontrakcie.

### 716. `wcf-u-wyjatek-a-fault` — sprawdzony

- **Kontrakt:** przyczyna: WCF domyślnie nie przesyła szczegółów nieobsłużonego wyjątku (bezpieczeństwo, `IncludeExceptionDetailInFaults=false`, wyjątek spoza kontraktu) i zamienia go na ogólny fault; sposób: kontrakt błędu — `[FaultContract]` na operacji i `FaultException<T>` (lub mapowanie w `IErrorHandler`). Po ½.
- **Błąd:** stary `must_have` wymagał słów „try/catch/fasada/opakuj”: poprawna odpowiedź z `FaultContract` i `FaultException<T>` dostała 0,75, a z `IErrorHandler` 0,5; „włącz `IncludeExceptionDetailInFaults` na produkcji” oraz lista słów dostały 1.
- **Zmiana i dowód:** przyczyna wymaga stwierdzenia, że szczegóły są ukrywane lub zamieniane na ogólny błąd, a przyczyna sieciowa (timeout) ją zeruje; sposób wymaga `FaultContract` i zgłoszenia faultu, a zalecenie szczegółów wyjątków na produkcji go zeruje (zastrzeżenie „tylko w testach, nie na produkcji” nie). Przeszło 11 prób karty i regresja `test_0773_etap35`. Qwen: 0,75 → 1 (odpowiedź poprawna: nieznany wyjątek zamieniany na ogólny błąd, `FaultContract` i `FaultException<MyError>`, szczegóły tylko w logach serwera).

### 717. `tool-git-bisect` — sprawdzony

- **Kontrakt:** `git bisect start`; oznaczenie `HEAD` jako złego (`bisect bad` / `bad HEAD` albo `start HEAD v1.0`); oznaczenie `v1.0` jako dobrego (`good v1.0` albo drugi argument `start`); `git bisect reset`. Po ¼; zamiana ról `v1.0`/`HEAD` daje 0.
- **Błąd:** stary grader (`kw` w opakowaniu `operand_review.bisect`) szukał podciągów: `good` bez `v1.0` dostało 1, `start v1.0 HEAD` (odwrócone role) 1, polecenia wyłącznie w komentarzach 1, a poprawne `start HEAD v1.0` + `bisect run` tylko 0,5.
- **Zmiana i dowód:** polecenia czytane bez komentarzy, z argumentami; `good` musi wskazywać `v1.0`, zła rola w `start` zeruje odpowiedź; dosłowne `\n` z odpowiedzi referencyjnej traktowane jak nowa linia. Przeszło 11 prób karty i regresje z 3 plików (`test_0022`, `test_0024`, `test_1339`). Qwen: 1 → 1.

### 718. `cpp-u-shared-ptr-cycle` — sprawdzony

- **Kontrakt:** mechanizm: obiekty trzymające się nawzajem przez `shared_ptr` mają licznik odwołań stale ≥ 1, więc po utracie zewnętrznego wskaźnika nic nie schodzi do zera i nie ma zniszczenia ani zwolnienia; poprawka: jedna (wsteczna, obserwująca) krawędź jako `weak_ptr` albo jawne przerwanie cyklu (`reset`). Po ½.
- **Błąd:** stary `must_have` wymagał słowa „cykl” i „wyciek/nie zwalnia”: poprawny opis bez tych słów dostał 0,5, a z `use_count > 0` i `weak_ptr` 0,75; „licznik spada do zera, ale destruktor nie jest wirtualny” oraz lista słów dostały 1; „zamień oba na `weak_ptr`” 0,75.
- **Zmiana i dowód:** mechanizm wymaga licznika, który nie spada do zera (słowo „cykl” niewymagane — podaje je prompt); „licznik spada do zera” i niewirtualny destruktor jako przyczyna go zerują; poprawka wymaga `weak_ptr` lub przerwania cyklu, a „oba na `weak_ptr`” i ręczne `delete` ją zerują. Przeszło 12 prób karty i regresje z 5 plików (`test_2216`–`test_2219`, `test_0773_etap35`). Qwen: 0,75 → 1 (odpowiedź poprawna: liczniki > 0 przez wzajemne odwołania, wsteczna krawędź jako `weak_ptr`).

### 719. `sqlite-u-szyfrowanie-danych` — sprawdzony

- **Kontrakt:** szyfrowanie pliku w spoczynku; klucz poza plikiem (z hasła przez KDF, magazyn sekretów systemu, TPM/DPAPI/Keychain), nie obok bazy ani w konfiguracji; słaby punkt: przy działającej aplikacji lub przejętej sesji klucz i odszyfrowane dane są w pamięci (szyfrowanie chroni głównie offline). Po ⅓.
- **Błąd:** stary `must_have` wymagał pięciu grup, w tym „kopia/urządzenie/utrata”: poprawne odpowiedzi dostały 0,8 i 0,6; „to szyfrowanie nie ma słabych punktów” oraz lista słów 1; „ukryj plik, base64, klucz w pliku obok bazy” 0,8.
- **Zmiana i dowód:** szyfrowanie wymaga realnego szyfru (kodowanie i ukrycie nie wystarczają); klucz wymaga KDF lub magazynu, a „klucz w pliku konfiguracyjnym obok bazy” go zeruje; słaby punkt wymaga klucza/danych w pamięci, przejętej sesji lub ochrony tylko offline, a „brak słabych punktów” go zeruje. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,8 → 1 (odpowiedź poprawna: szyfrowanie, klucz w TPM lub z hasła przez Argon2/PBKDF2, odczyt z pamięci przy przejętej sesji).

### 720. `tool-docker-podstawy` — sprawdzony

- **Kontrakt:** obraz to niezmienny szablon (warstwy, tylko do odczytu), kontener — uruchomiona instancja; w `-p 8080:80` port 8080 jest na hoście, 80 w kontenerze. Po ½; zamiana portów daje 0.
- **Błąd:** żywy grader (`grupy_ocena` w opakowaniu `command_bindings.docker_guard`) szukał dosłownych zdań wzorca: poprawne odpowiedzi innymi słowami dostały 0,33 i 0, „obraz i kontener to to samo” 0,33.
- **Zmiana i dowód:** obraz i kontener wiązane z opisem w tym samym zdaniu, a „to to samo” zeruje tę część; porty wiązane z hostem i kontenerem (także „port hosta: 8080”); zamiana portów nadal zeruje odpowiedź. Przeszło 10 prób karty i regresja `test_0030`. Qwen: 0 → 1 (odpowiedź poprawna: szablon i uruchomione wystąpienie, 8080 na hoście, 80 w kontenerze).

### 721. `windbg-komendy` — sprawdzony

- **Kontrakt:** `!analyze -v` — automatyczna analiza awarii/zrzutu; `k` — stos wywołań; `lm` — lista załadowanych modułów. Trzy niezależne pytania: po ⅓ (dotąd 0/1).
- **Błąd:** stary grader wymagał dokładnie jednej wzmianki każdej komendy: poprawne odpowiedzi, które drugi raz wspominają `lm v` albo „zaczynam od `!analyze -v`, potem `k`”, dostały 0; odpowiedź z dwiema poprawnymi komendami i błędną trzecią też 0.
- **Zmiana i dowód:** każda wzmianka komendy daje segment opisu; komenda zaliczona, gdy któryś segment ma jej pojęcia, a żaden nie opisuje innej komendy bez jej własnych pojęć (zamiana). Zmieniony kontrakt w `test_1232`: zamiana dwóch komend przy poprawnym `k` daje ⅓, dwie poprawne komendy bez `k` ⅔ (dotąd 0). Przeszło 10 prób karty i `test_1232`. Qwen: 1 → 1.

### 722. `mvvm-u-testowanie-modelu` — sprawdzony

- **Kontrakt:** wydzielić abstrakcje (interfejsy usług) dla nawigacji, okien dialogowych i czasu; wstrzykiwać je i podstawiać w testach atrapy (fake/mock, sztuczny zegar) zamiast statycznych wywołań i `DateTime.Now`; testy sprawdzają stan i zachowanie modelu widoku oraz wywołania usług, bez uruchamiania UI. Po ⅓.
- **Błąd:** stary `must_have` liczył słowa: lista słów, „testuj przez UI automation, klikaj przyciski” oraz „statyczny `NavigationService.Instance`, `DateTime.Now`, `Thread.Sleep`” dostały 1.
- **Zmiana i dowód:** abstrakcje wymagają wszystkich trzech zależności; atrapy zeruje statyczny dostęp, `DateTime.Now` lub `Thread.Sleep` (chyba że „zamiast”); testy wymagają sprawdzania stanu lub wywołań, a testowanie przez uruchomione UI je zeruje. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 723. `tool-v-rsync-ukosnik` — sprawdzony

- **Kontrakt:** przyczyna: źródło bez końcowego ukośnika (`rsync -a src dst`) kopiuje katalog razem z nazwą, a `src/` — samą zawartość (wariant `cp -r` do istniejącego celu też się liczy); sprawdzenie: próbny przebieg `--dry-run`/`-n` przed właściwą synchronizacją. Po ½.
- **Błąd:** stary `must_have` wymagał zwrotów „końcowy ukośnik / na końcu źródła” i „podkatalog”: dwie poprawne odpowiedzi („brak ukośnika na końcu”, „brak końcowego `/`”) dostały 0,33; odwrócone znaczenie ukośnika („`src/` oznacza katalog razem z nazwą, usuń ukośnik”), lista słów oraz „najpierw uruchom z `--delete`, dry-run nie jest potrzebny” dostały 1.
- **Zmiana i dowód:** przyczyna wymaga braku ukośnika lub związku ukośnika z zawartością, a odwrócone znaczenie albo zalecenie usunięcia ukośnika ją zeruje; sprawdzenie wymaga próbnego przebiegu, a „nie jest potrzebny” je zeruje. Przeszło 11 prób karty i regresja `test_0773_etap35`. Qwen: 0,33 → 1 (odpowiedź poprawna: brak ukośnika na końcu źródła, `rsync -av --dry-run`).

### 724. `android-intent` — sprawdzony

- **Kontrakt:** nazwy i różnica: intent jawny (explicit) wskazuje konkretną klasę/komponent, niejawny (implicit) opisuje akcję, a system dobiera komponent; przykłady obu (`Intent(this, X::class.java)` lub nazwana aktywność; `Intent(Intent.ACTION_VIEW, uri)` lub inna akcja); `intent-filter` w manifeście deklaruje obsługiwane akcje i kategorie, żeby niejawny intent mógł trafić do komponentu. Po ⅓.
- **Błąd:** stary `must_have` liczył słowa: lista słów, zamienione definicje (niejawny wskazuje klasę) i „`intent-filter` służy do nadawania uprawnień” dostały 1; odpowiedź bez przykładów też 1.
- **Zmiana i dowód:** definicje wiązane z nazwą wariantu, zamiana ról zeruje tę część; przykłady wymagają obu wariantów; filtr wymaga celu (dopasowanie, obsługa, dostarczenie), a „uprawnienia” go zerują. Przeszło 11 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 725. `winforms-v-bindinglist` — sprawdzony

- **Kontrakt:** przyczyna: `List<T>` nie zgłasza zmian (`ListChanged`, brak `IBindingList`); mała zmiana: `BindingSource.ResetBindings(false)`, `CurrencyManager.Refresh`, dodawanie przez `BindingSource` albo ponowne przypisanie `DataSource`; większa: `BindingList<T>`. Po ⅓.
- **Błąd:** żywy grader (`must_have` w opakowaniu `forms_review`) wymagał słowa `ResetBindings`/`CurrencyManager.Refresh`: poprawna odpowiedź z ponownym przypisaniem `DataSource` dostała 0,67; lista słów „List<T> BindingList ResetBindings” 1.
- **Zmiana i dowód:** mała zmiana obejmuje ponowne podpięcie źródła, a samo `DataGridView.Refresh()` jako poprawka ją zeruje; `ObservableCollection` podana jako rozwiązanie zeruje część o `BindingList`. Strażnik `forms_review` owija nową rubrykę. Przeszło 11 prób karty i regresje z 3 plików (`test_0002`, `test_0565`, `test_0566`). Qwen: 1 → 1.

### 726. `tool-curl-json` — sprawdzony

- **Kontrakt:** jedno polecenie `curl` z metodą POST (jawną albo domyślną przy `-d`), nagłówkiem `Content-Type: application/json` (lub `--json`), treścią `{"name": "Ala"}` i adresem `https://api.example.com/users`; 0/1.
- **Błąd:** stary grader (`command_bindings.curl_evaluate`) wymagał, by cała odpowiedź była jednym wierszem polecenia: poprawne polecenie w `` `…` ``, z jednym zdaniem wstępu albo rozbite ukośnikami na kilka wierszy dostawało 0.
- **Zmiana i dowód:** z odpowiedzi wybierane są wiersze zaczynające się od `curl` (po zdjęciu `` ` `` i znaku zachęty), kontynuacje `\` są łączone; dokładnie jedno polecenie trafia do tego samego parsera co dotąd, dwa różne dają 0. Przeszło 11 prób karty i regresje z 3 plików (`test_0030`, `test_0032`, `test_0033`). Qwen: 0 → 1 (polecenie poprawne, w znacznikach kodu inline).

### 727. `androidsdk-adb` — sprawdzony

- **Kontrakt:** pięć poleceń z `adb`: `adb devices`, `adb install <plik>.apk`, `adb shell am start …`, `adb logcat`, `adb exec-out|shell screencap`; `adb reverse` przekierowuje port urządzenia na host (urządzenie łączy się przez swój `localhost` z serwerem na komputerze). Polecenia po 1/10, `reverse` ½.
- **Błąd:** stary grader dawał 1 za pomylenie `reverse` z `forward` („host łączy się z serwerem na telefonie”), jeśli w tekście był też zwrot „urządzenie … host”; szukał samego `am start`, `logcat`, `screencap` bez `adb`.
- **Zmiana i dowód:** polecenia wymagają prefiksu `adb` (i `shell` przy `am start`, pliku `.apk` przy instalacji); kierunek „host → urządzenie” zeruje `reverse`. Przeszło 11 prób karty i `test_1103`. Qwen: 1 → 1.

### 728. `wpf-h-kolekcja-bez-odswiezania` — sprawdzony

- **Kontrakt:** przyczyna: zwykła kolekcja (`List<T>`) nie zgłasza zmian (`INotifyCollectionChanged`/`CollectionChanged`), a widok reaguje tylko na powiadomienia; poprawka: `ObservableCollection<T>` albo własne zgłaszanie `CollectionChanged`. Po ½ (wątek UI i `Dispatcher` — mile widziane, niewymagane).
- **Błąd:** stary `must_have` liczył słowa: poprawna odpowiedź z `INotifyCollectionChanged` i `ObservableCollection` dostała 0,5 (brak słów „powiadomienie/dodanie”), druga poprawna 0,75; „przyczyną jest brak `INotifyPropertyChanged` w elementach” oraz lista słów dostały 1.
- **Zmiana i dowód:** przyczyna wymaga braku powiadomień kolekcji, a zrzucenie winy na `INotifyPropertyChanged` elementów ją zeruje; poprawka wymaga kolekcji obserwowalnej lub zgłaszania `CollectionChanged`, a `InvalidateVisual`/`UpdateLayout` jako „wystarczające” ją zerują. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 729. `vb-u-kultura-liczb` — sprawdzony

- **Kontrakt:** przyczyna: parsowanie bez kultury używa bieżącej kultury wątku, a ta ma inny separator dziesiętny (przecinek/kropka); poprawka: jawna kultura przy parsowaniu (`CultureInfo.InvariantCulture` dla danych technicznych, konkretna kultura lub `NumberFormatInfo`). Po ½.
- **Błąd:** stary `must_have` wymagał sześciu słów (m.in. „decimal/double”, „format/wyjątek”): poprawna odpowiedź bez słowa „błąd” dostała 0,83; „poproś testera o zmianę ustawień regionalnych” z dopisanymi słowami i sama lista słów dostały 1.
- **Zmiana i dowód:** przyczyna wymaga zdania łączącego kulturę z jej działaniem i wzmianki o różnym separatorze; poprawka wymaga jawnej kultury, a zmiana ustawień regionalnych albo `Replace(",", ".")` ją zerują. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 730. `ef-pulapka-tracking-zapis` — sprawdzony

- **Kontrakt:** przyczyna: `AsNoTracking()` zwraca encje nieśledzone, `ChangeTracker` nie widzi zmian i `SaveChanges` nic nie zapisuje; aktualizacja w API: zapytanie śledzone (bez `AsNoTracking`), `Update`/`Attach` + `EntityState.Modified` albo `ExecuteUpdate`. Po ½.
- **Błąd:** stary `must_have` liczył słowa: „`AsNoTracking` blokuje zapis, wywołaj `SaveChanges` dwa razy” i lista słów dostały 1; poprawna odpowiedź z `ExecuteUpdateAsync` bez słów „AsNoTracking/SaveChanges” 0,5.
- **Zmiana i dowód:** przyczyna wymaga nieśledzenia lub ślepoty `ChangeTracker` (także „po zmianie `ChangeTracker` wykryje zmiany”), a „blokuje zapis / tylko do odczytu” ją zeruje; aktualizacja wymaga jednej z dróg, a `AcceptAllChanges`, podwójne `SaveChanges` i `Detach` ją zerują. Przeszło 10 prób karty i regresje z 3 plików (`test_1661`–`test_1663`). Qwen: 1 → 1.

### 731. `cpp-u-wyjatek-w-destruktorze` — sprawdzony

- **Kontrakt:** mechanizm: wyjątek uciekający z destruktora podczas odwijania stosu daje dwa aktywne wyjątki, więc wołane jest `std::terminate` (od C++11 destruktory są też domyślnie `noexcept`); poprawka: destruktor nie wypuszcza wyjątków — łapie je i loguje, a operację mogącą zawieść przenosi do jawnej metody (`close()`/`commit()`). Po ½.
- **Błąd:** stary `must_have` wymagał zwrotów „dwa wyjątki/drugi wyjątek” i „odwracanie”: poprawna odpowiedź Qwen („dwóch jednocześnie propagowanych wyjątków”, „odwijanie”) dostała 0,8, a odpowiedź o `noexcept` 0,8; „oznacz destruktor `noexcept(false)`” i lista słów dostały 1.
- **Zmiana i dowód:** mechanizm wymaga `terminate` i wyzwalacza (odwijanie, drugi wyjątek, `noexcept`), a podwójne zwolnienie lub wyciek jako przyczyna go zerują; poprawka wymaga zakazu rzucania, `try`/`catch` w destruktorze lub jawnej metody, a `noexcept(false)` jako poprawka ją zeruje. Przeszło 11 prób karty i regresje z 5 plików (`test_2212`–`test_2215`, `test_0684`). Qwen: 0,8 → 1 (odpowiedź poprawna: dwa wyjątki przy odwijaniu, `terminate`, domyślne `noexcept`, łapanie w destruktorze i jawna metoda `close()`).

### 732. `webforms-v-walidacja-klient-serwer` — sprawdzony

- **Kontrakt:** gdzie: po stronie serwera (backend, kontroler, API, `Page.IsValid`) przed zapisem; dlaczego: kontrolę w przeglądarce można wyłączyć lub obejść i wysłać żądanie bezpośrednio — klient jest niezaufany. Po ½.
- **Błąd:** stary `must_have` wymagał słów o bezpieczeństwie („wstrzyknięcie/uprawnienia/spójność”) i „powtórz/wspólne”: poprawna odpowiedź Qwen dostała 0,5, inna poprawna 0,25; „powtórz sprawdzanie w JavaScripcie w `onsubmit`” z dopisanymi słowami i lista słów dostały 1.
- **Zmiana i dowód:** serwer wymaga lokalizacji po stronie serwera, a powtórzenie w JavaScripcie bez serwera jej nie daje; obejście wymaga możliwości wyłączenia/ominięcia, żądania bezpośredniego lub niezaufania klienta, a „walidacja w przeglądarce wystarcza” je zeruje. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,5 → 1 (odpowiedź poprawna: backend przed zapisem, wyłączenie JavaScriptu, żądanie przez `curl`).

### 733. `android-v-pulapka-kontekst` — sprawdzony

- **Kontrakt:** mechanizm: singleton żyje dłużej niż Activity, a obrót niszczy i tworzy Activity od nowa; trzymana referencja blokuje zwolnienie starej instancji — wyciek narastający z każdym obrotem; poprawny kontekst: kontekst aplikacji (`getApplicationContext()`/`applicationContext`). Po ½.
- **Błąd:** stary `must_have` wymagał zwrotów „aplikacj/application context” i „cykl/dłużej niż”: poprawna odpowiedź z `applicationContext` dostała 0,6, druga poprawna 0,4; „obrót tworzy nowy singleton, użyj kontekstu Activity” z dopisanymi słowami oraz lista słów dostały 1.
- **Zmiana i dowód:** mechanizm wymaga dłuższego życia singletonu i zatrzymania starej Activity, a „obrót tworzy nowy singleton” go zeruje; kontekst wymaga kontekstu aplikacji, a zalecenie kontekstu Activity go zeruje (`WeakReference` nie zastępuje odpowiedzi). Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,8 → 1 (odpowiedź poprawna: singleton dłuższy niż Activity, GC nie zwalnia starych instancji, `applicationContext`).

### 734. `orm-u-model-a-wydajnosc` — sprawdzony

- **Kontrakt:** granica: model obiektowy (ORM) dla zapisu i reguł, osobna ścieżka odczytu dla raportów (read model, CQRS); rozwiązania — co najmniej dwa różne: ręczne SQL/widoki/procedury, projekcje do DTO, pomiar planu i indeksy (N+1), denormalizacja/tabele raportowe/widoki zmaterializowane, cache. Po ½.
- **Błąd:** stary `must_have` liczył słowa: poprawna odpowiedź z CQRS, widokami zmaterializowanymi i projekcjami dostała 0,4; „przebuduj model domenowy pod raporty” z dopisanymi słowami oraz lista słów dostały 1.
- **Zmiana i dowód:** granica wymaga rozdzielenia zapisu i odczytu, a przebudowa modelu pod raporty ją zeruje; rozwiązania liczone jako rodziny (≥ 2). Przeszło 10 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 735. `nh-u-mapowanie-a-model` — sprawdzony

- **Kontrakt:** pogodzenie: mapowanie (konfiguracja, odwzorowanie) między modelem a schematem albo osobna warstwa odczytu (widoki, projekcje/DTO, ETL); kompromisy — co najmniej dwa nazwane: spójność ostateczna, duplikacja/denormalizacja z kosztem zapisu, złożoność mapowania i utrzymania, normalizacja kontra złączenia, czystość kontra wydajność. Po ½.
- **Błąd:** stary `must_have` wymagał słowa o migracjach i mapowaniu: poprawna odpowiedź Qwen dostała 0,8, inna poprawna 0,6; „dopasuj model do tabel raportowych 1:1, nie ma kompromisów” z dopisanymi słowami oraz lista słów dostały 1.
- **Zmiana i dowód:** pogodzenie wymaga mapowania lub warstwy odczytu powiązanej z modelem/schematem, a podporządkowanie modelu tabelom raportów je zeruje; kompromisy liczone jako rodziny (≥ 2), a „nie ma kompromisów” je zeruje. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,8 → 1 (odpowiedź poprawna: osobny model odczytowy przez projekcje/ETL, spójność ostateczna, duplikacja, złożoność).

### 736. `wcf-kontrakt` — sprawdzony

- **Kontrakt:** kod: interfejs oznaczony `[ServiceContract]` z metodą oznaczoną `[OperationContract]`; role: `ServiceContract` czyni interfejs kontraktem usługi, `OperationContract` wystawia metodę jako operację dla klientów. Po ½.
- **Błąd:** żywy grader (`grupy_ocena` z `_wcf_kontrakt_code_guard`) szukał trzech słów: kod z zamienionymi atrybutami (`[OperationContract]` na interfejsie, `[ServiceContract]` na metodzie) oraz interfejs bez atrybutów z „atrybuty są opcjonalne” dostały 1.
- **Zmiana i dowód:** kod wymaga `[ServiceContract]` bezpośrednio nad interfejsem i `[OperationContract]` nad sygnaturą metody; role wiązane z atrybutami (także przez nową linię w liście), a zamiana ról lub „opcjonalne” je zerują. Przeszło 10 prób karty i regresje z 4 plików (`test_2220`–`test_2223`). Qwen: 1 → 1.

### 737. `sqlite-v-jeden-pisarz` — sprawdzony

- **Kontrakt:** mechanizm: blokada na całą bazę — wielu czytelników, ale tylko jeden pisarz naraz (w trybie dziennika zapis blokuje też odczyty, stąd „baza zajęta”); poprawki — co najmniej dwie: WAL, `busy_timeout`/ponawianie, kolejka lub jeden wątek zapisu, krótkie/grupowane transakcje (`BEGIN IMMEDIATE`). Po ½.
- **Błąd:** stary `must_have` wymagał zwrotów „jeden pisarz” i „busy timeout / kolejce”: poprawna odpowiedź Qwen („tylko jeden writer naraz”, WAL, `busy_timeout`, kolejka zapisów) dostała 0,25, dwie inne poprawne też 0,25; „SQLite blokuje wiersze, WAL pozwala wielu pisarzom” z dopisanymi słowami oraz lista słów dostały 1.
- **Zmiana i dowód:** mechanizm wymaga jednego pisarza naraz lub wyłącznej blokady całej bazy, a blokada wierszy go zeruje (zaprzeczenie „nie wiersze” nie); poprawki liczone jako rodziny (≥ 2), a „WAL pozwala wielu pisarzom” lub wyłączenie blokad je zerują. Przeszło 10 prób karty i regresja `test_0773_etap35`. Qwen: 0,25 → 1 (odpowiedź poprawna: blokada pliku, jeden writer naraz także w WAL, `busy_timeout`, kolejka zapisów).

### Poprawka spoza partii: karta 676 (`bash-v-cytowanie-w-find-exec`)

`test_1444[bash-v-cytowanie-w-find-exec]` pada na czystym `ac3f23a`: rubryka karty 676 nie była owinięta strażnikiem `shard08_contradictions`, choć jej wpis to podaje, więc wzorcowa odpowiedź z dopisaną fałszywą tezą („`-exec {} +` wysyła zawsze wszystkie pliki w jednym procesie”) dostawała 1. Rubryka jest teraz owinięta (`find_exec_checked`), etykieta podbita do `shell:find-exec-per-file-vs-batches-and-safe-delete-v2`. Przeszły próby karty 676 (`tests/test_core_extension_638_687.py`) i `test_1444`–`test_1448`; Qwen bez zmian (1). W manifeście zmieni się więc także ten jeden klucz spoza partii.

## Sprawdzenia zbiorcze

Wykonane po sprawdzeniu wszystkich 50 kart, w WSL na drzewie roboczym (baza: `ac3f23a`).

- **Kontrakty v3:** wszystkie 50 kart i karta 676 zgodne z `results/runspec-9e0a390d7cb4.json`; odpowiedź referencyjna każdej z nich dostaje 1.
- **Manifest zadań** (`tools/tasks_version.py --out manifest/tasks-manifest.json`): zmieniło się dokładnie 51 wpisów — 50 kart partii i karta 676 (poprawka spoza partii, opisana wyżej); poza nimi tylko pola zbiorcze (`set_label` → `ts-238297e7ca6e`, `rubric_hash`, `set_hash`).
- **Migracja v3** (`tools/v3_migracja.py --manifest`, potem `--check`): `zgodny`, 1786 zadań; `manifest/task-spec-v3.json` bez zmian treści.
- **Audyt v3** (`tools/v3_audyt.py`): wynik identyczny jak na `ac3f23a` (te same rozjazdy `leakage_shape`/`verifier_kind` w pięciu starszych plikach, kod wyjścia 1 w obu przebiegach).
- **Lista rdzenia** (`tools/rdzen_lista.py --wpisz`, potem `--check`): 74 kandydatów, 0 przyjęć — bez zmian; w `manifest/core-v1.json` zmieniła się tylko etykieta zestawu.
- **Dobór** (`tools/dobor_rozszerzenia_rdzenia.py --sprawdz`): wszystkie 18 partii `zgodna`.
- **Zmieniony kontrakt starego testu:** `test_1232` (karta 721 — każda komenda WinDbg to osobna ⅓). W testach tej partii zmieniono oczekiwania karty 702 (nowe wagi).
- **Pełny przebieg** (`-m "not toolchain" -n 4 --dist loadscope`): 15 024 zaliczonych, 40 porażek, 249 pominiętych, 1 xfail (65 min; pierwsza próba przerwana przez środowisko przy ok. 52% z braku pamięci). Każdą porażkę powtórzono na czystym worktree `ac3f23a` (`~/ejaj-head`, natywny system plików WSL):
  - 24 porażki występują także na `ac3f23a` (wcześniejsze: m.in. `test_0419[F0038]`, `test_0441`, `test_0442`, `test_0485`, `test_0647`, `test_0697`, `test_0742`, `test_0745`, `test_0762`, `test_0961`, `test_korekta_wzorcow_docker_cpp`, `test_v3_audyt_trudnosci_bez_kolejki` (3), `test_v3_blok13_*` (7), `test_v3_integracja_przenosna`, `test_v3_warstwa` (2)).
  - 2 nowe, spowodowane partią: `test_0427[F0100]` (karta 693 — przywrócono strażnika `signing`) i `test_0428[F0085]` (karta 702 — przykład waży ½). Opis przy kartach; oba testy przechodzą.
  - 5 tylko w tej kopii roboczej z powodu końców CRLF w `run_all.sh` i `tools/demo_offline.sh` (`test_minimum_python_313` (3), `test_shell_python313_fallback` (2)) — znane z poprzednich partii.
  - 9 to przekroczenia limitów czasu podprocesów na `/mnt/c` (20 s, 30 s, 300 s): `test_v3_blok13_*` CLI (6), `test_0952`, `test_0970`, `test_resume_sprzeczne_ref`; powtórzone osobno w kopii roboczej znów kończą się `TimeoutExpired` (w `test_resume_sprzeczne_ref` padł inny parametr), a na worktree na natywnym systemie plików przechodzą.
- Po poprawkach 693 i 702 ponownie przeszły: próby karty, `test_0427`, `test_0428`, `test_1092`, `test_1101`, `test_0821`; manifesty odświeżone, migracja `zgodny`, kontrakty 51 kluczy zgodne z runspec, audyt bez zmian, dobór `zgodna`.

## Naprawa porażek odziedziczonych po `ac3f23a`

Na prośbę użytkownika naprawiono 24 porażki obecne już na czystym `ac3f23a`. Przyczyny ustalono bisekcją po commitach (worktree `~/ejaj-bis`: `9635491` — wszystkie 28 testów przechodzą; porażki weszły w `ef468bc`, `d4f61dc` i `18750d0`), a potem dla każdego testu osobno.

- **Kolumna pewności w postępie** (`test_0647`, `test_0697`, `test_v3_warstwa`): brak pomiaru pewności drukuje się pusto, jak brak samooceny (`localbench/progress.py`); w `test_v3_warstwa` oczekiwanie poprawiono na puste pole — świadoma zmiana kontraktu tego testu.
- **Rozmiar `quality.py`** (`test_0961`, limit 1000 wierszy): ocena bloków Pythona przeniesiona do `localbench/python_block.py`; `quality` reeksportuje `_checked_python` i `_ocen_blok_python`, a `_run_python` woła przez moduł `quality`, więc dotychczasowe podmiany w testach działają.
- **Dryf TaskSpec w 10 zadaniach** (`test_v3_blok13_*`, `test_v3_audyt_trudnosci_bez_kolejki`, `test_v3_integracja_przenosna`, `test_v3_warstwa`): `instr-u-kazde-zdanie-inne`, `rozum-pulapka-wiek` i `stat-pulapka-ekstrapolacja` usunięte z `_TEXT_RUBRIC_KEYS` (runspec ma dla nich `consistency`); kształt przecieku siedmiu zadań przypięty do runspec w `_KSZTALT_Z_KONTRAKTU` (`localbench/v3/classification.py`). Wszystkie 1786 zadań mają teraz `verifier_kind`, `leakage_shape`, `declaration_count` i `answer_schema` zgodne z `results/runspec-9e0a390d7cb4.json`; audyt v3 przechodzi bez błędów (`wszystkie_ok: true`), a `manifest/task-spec-v3.json` wrócił do wartości z runspec w tych 10 wpisach.
- **Brak grup `requires`** (`test_0742`): siedem graderów csv/xml (0293, 0294, 0302, 0303, 0313, 0319, 0333) dostało z powrotem atrybut `requires` z grupami rubryki sprzed przepisania; ocena się nie zmienia.
- **Brak rozwiązania wzorcowego** (`test_0745`): `yaml-u-merge-wielopoziomowy` ma `solution` i `expect` równe wzorcowi `_REFERENCE`.
- **Punkt za śmieć** (`test_0762`): w `instr-u-kazde-zdanie-inne` warunek „bez litery w” liczy się tylko przy kompletnej odpowiedzi z co najmniej dwoma inicjałami.
- **F0038** (`test_0419`): strażnik `main_cloud_end_review` opisany przy karcie 638 nie trafił do kodu w `ac3f23a`; dodano `private_connectivity_checked` (etykieta `-v2`).
- **F0259** (`test_0485`): w `rozum-pulapka-wiek` fałszywe uzasadnienie „5” (równanie, którego pierwiastek nie jest 5) obcina ocenę do 0,5.
- **Wzorzec C++** (`test_korekta_wzorcow_docker_cpp`): poprawka „chroniony niewirtualny destruktor” / „klasa bazowa potrzebuje wirtualnego destruktora” uznana w `virtual_destructor` (etykieta `-v2`).
- **F0160, F0162** (`test_0441`, `test_0442`): oczekiwane oceny w fixture'ach podniesione z 0 do 0,5 zgodnie z kontraktem z kart 5 i 10 core-v1-50 (świadoma zmiana; uzasadnienie w polu `note`).
- **Wyścig w `test_0727`**: test kompilował też `build/` i `dist/`, gdzie `test_0970` w tym samym przebiegu buduje pakiet (`pip install --target`); skrypt obserwacyjny pokazał 680 plików `build/bdist.linux-x86_64/wheel/**.py` znikających w trakcie skanu. Test pomija teraz te katalogi (są w `.gitignore`) i przechodzi przy równoległej budowie pakietu.

Wynik po naprawie:

- Kontrakty: 1786 zadań bez rozjazdów z runspec; `tools/v3_migracja.py --check` `zgodny`; `tools/v3_audyt.py` 5/5 bez błędów; `tools/rdzen_lista.py --check` 74 kandydatów, 0 przyjęć (etykieta zestawu `ts-c06f33b84353`); dobór — 18 partii `zgodna`.
- Pełny przebieg w kopii roboczej (`/mnt/c`): 15 049 zaliczonych, 15 porażek, 249 pominiętych, 1 xfail (63 min); 14 porażek to CRLF w `.sh` (5) i limity czasu na `/mnt/c` (9), piętnasta to opisany wyścig `test_0727`.
- Pełny przebieg na natywnym systemie plików WSL (`~/ejaj-wt` = `ac3f23a` + bieżące zmiany): **15 064 zaliczonych, 0 porażek**, 249 pominiętych, 1 xfail (34 min).

Kontynuacja: [karty 738–764](rozszerzenie-core-v1-738-764.md).
