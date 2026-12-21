# Rozszerzenie `core-v1`: karty 738–764

Kontynuacja [kart 688–737](rozszerzenie-core-v1-688-737.md). **Postęp: 27/27 kart sprawdzonych; 0 przyjęć do rdzenia.**

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula obejmuje 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu żądania i efektywnym poleceniem zgodnym z rejestrem. Po wyłączeniu 61 kluczy pilotażu i 737 kluczy z poprzednich partii pozostało 215 kluczy przed pominięciem bliskich duplikatów. Dobór rozpoczęto na `06387f2`.

To ostatnia partia z tej puli: po niej zostaje 28 kluczy, których żadna grupa nie może wziąć — 26 zadań kodu (8 C#, 7 C, 6 TypeScript, 5 C++), które wymagają kompilatorów spoza izolowanego środowiska prób, oraz po jednym zadaniu Terraform (`tf`) i AWS (`json`) bez pasującej grupy. Kolejna partia wymaga nowego przebiegu albo dodania kompilatorów do izolacji.

## Reguła doboru

Bez zmian: [reguła 6](rozszerzenie-core-v1-638-687.md#reguła-doboru-6) z piątym poziomem dziedzin `DZIEDZINY_REGULY_6`. Selektor (`--nastepna 10`) wyczerpuje kolejne poziomy `DZIEDZINY_REGULY_2` … `DZIEDZINY_REGULY_6`; w obrębie poziomu bierze po jednej karcie z dostępnych dziedzin w rotacji, a w dziedzinie rozstrzyga rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Kolejka rotuje grupy: Liczby, Logika, Język, Struktury, Wykonanie. Wpis w `PARTIE`: `("rozszerzenie-core-v1-738-764.md", 10, 6)`.

## Pominięcia i zastępstwa

Liczby, Logika i Język nie mają już kwalifikujących się kluczy w żadnym poziomie, a Wykonanie nadal nie ma zadań `code` do uruchomienia. Ich miejsca przeszły na Struktury, które też wyczerpały się w tej partii. Użytkownik zatwierdził krótszą partię zamiast 50 kart. Rzeczywiste kwoty:

- **Liczby: 0 z 10**, **Logika: 0 z 10**, **Język: 0 z 10** — wyczerpane.
- **Struktury: 27 z 10.** 6 kart WinForms, po 5 MVVM, WPF, Entity Framework i WebForms, 2 ORM, po 1 NHibernate i WCF. To wszystkie pozostałe klucze tych dziedzin.
- **Wykonanie: 0 z 10.** C, C++, C# i TypeScript wymagają kompilatorów spoza izolowanego środowiska prób.

Użytkownik zatwierdził dziewięć wyłączeń zapisanych w `BLISKIE_DUPLIKATY` (porównano wyłącznie polecenia, bez odpowiedzi i ocen). Wobec wcześniejszych kart:

- `orm-h-zapytanie-w-petli` → `orm-n-plus-one` (karta 685): tyle zapytań, ile wierszy plus jedno, dwa sposoby naprawy.
- `wpf-v-inotifypropertychanged` → `wpf-pulapka-mvvm-brak-powiadomien` (karta 699): widok nie odświeża się po zmianie właściwości w kodzie.
- `wpf-u-kolekcja-a-widok`, `mvvm-h-kolekcja-nowa` → `wpf-h-kolekcja-bez-odswiezania` (karta 728): lista nie pokazuje dodanych elementów.
- `wpf-u-testowanie-modeli-widoku` → `mvvm-u-testowanie-modelu` (karta 722): testowanie logiki prezentacji bez uruchamiania interfejsu.
- `ef-u-konflikt-wspolbieznosci` → `orm-u-wspolbieznosc-optymistyczna` (karta 710): utracona aktualizacja; tak samo wyłączono wcześniej `nh-h-aktualizacja-cala`.

W obrębie partii (zostaje klucz wybrany wcześniej):

- `winforms-h-cross-thread`, `winforms-h-invoke-a-async` → `winforms-watki-ui` (karta 739): aktualizacja kontrolki z wątku roboczego i `Invoke`.
- `webforms-pulapka-isenpostback` → `webforms-h-viewstate-wielokrotnosc` (karta 742): wartość ustawiana w `Page_Load` przy każdym żądaniu nadpisuje dane użytkownika.

Klucze na granicy, pozostawione decyzją użytkownika, bo pytają o co innego niż wcześniejsza karta: `wpf-h-tryb-wiazania` (tryb wiązania, wobec 699), para `winforms-u-forma-blokuje` / `winforms-u-doevents`, `ef-podstawy` (wobec 730), `mvvm-v-komunikacja-okien` (wobec 722) i `mvvm-pulapka-logika-w-codebehind`.

## Test autora

Dla każdej karty: wzorzec, przynajmniej dwa poprawne warianty i cztery negatywy, w tym sprzeczność lub odwołanie odpowiedzi, oraz kontrola, że powtórzenie polecenia nie daje punktów. Niezależne wymagania dostają osobne punkty; przy niepodzielnej poprawności skala wynosi 0/1. Kontrakt v3 i rodzaj weryfikatora pozostają bez zmian. Odtworzenie Qwen jest diagnostyczne. Regresje obejmują także przypadki z plików danych testowych (`JSONdata`, `test_data`, `fixtures`), które wymieniają klucz. Dopuszczenie do rdzenia wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 738 | Struktury | `mvvm-pulapka-logika-w-codebehind` | 4 | sprawdzony; poprawiono rubrykę |
| 739 | Struktury | `winforms-watki-ui` | 3 | sprawdzony; poprawiono rubrykę |
| 740 | Struktury | `wpf-datacontext` | 2 | sprawdzony; poprawiono rubrykę |
| 741 | Struktury | `ef-h-kolumna-not-null-w-migracji` | 4 | sprawdzony; poprawiono rubrykę |
| 742 | Struktury | `webforms-h-viewstate-wielokrotnosc` | 4 | sprawdzony; poprawiono rubrykę |
| 743 | Struktury | `orm-podstawy` | 1 | sprawdzony; poprawiono rubrykę |
| 744 | Struktury | `nh-pulapka-session-lifecycle` | 4 | sprawdzony; poprawiono rubrykę |
| 745 | Struktury | `wcf-h-kontrakt-wiadomosci` | 4 | sprawdzony; poprawiono rubrykę |
| 746 | Struktury | `mvvm-h-komenda-a-stan` | 4 | sprawdzony; poprawiono rubrykę |
| 747 | Struktury | `winforms-modalny` | 2 | sprawdzony; poprawiono rubrykę |
| 748 | Struktury | `wpf-u-dostepnosc-i-ux` | 6 | sprawdzony; poprawiono rubrykę |
| 749 | Struktury | `ef-migracje` | 2 | sprawdzony; poprawiono rubrykę |
| 750 | Struktury | `webforms-cykl-zycia` | 2 | sprawdzony; poprawiono rubrykę |
| 751 | Struktury | `orm-u-warstwy-a-model` | 6 | sprawdzony; poprawiono rubrykę |
| 752 | Struktury | `mvvm-u-walidacja-async` | 6 | sprawdzony; poprawiono rubrykę |
| 753 | Struktury | `winforms-u-forma-blokuje` | 6 | sprawdzony; poprawiono rubrykę |
| 754 | Struktury | `wpf-h-tryb-wiazania` | 4 | sprawdzony; poprawiono rubrykę |
| 755 | Struktury | `ef-v-executeupdate-i-tracker` | 5 | sprawdzony; poprawiono rubrykę |
| 756 | Struktury | `webforms-u-sesja-a-postać` | 6 | sprawdzony; poprawiono rubrykę |
| 757 | Struktury | `mvvm-v-komunikacja-okien` | 5 | sprawdzony; poprawiono rubrykę |
| 758 | Struktury | `winforms-u-doevents` | 6 | sprawdzony; poprawiono rubrykę |
| 759 | Struktury | `wpf-binding` | 2 | sprawdzony; poprawiono rubrykę |
| 760 | Struktury | `ef-podstawy` | 1 | sprawdzony; poprawiono rubrykę |
| 761 | Struktury | `webforms-u-wydajnosc-strony` | 6 | sprawdzony; poprawiono rubrykę |
| 762 | Struktury | `mvvm-u-dwukierunkowe-wiazanie` | 6 | sprawdzony; poprawiono rubrykę |
| 763 | Struktury | `winforms-u-layout-dpi` | 6 | sprawdzony; poprawiono rubrykę |
| 764 | Struktury | `winforms-h-errorprovider` | 4 | sprawdzony; poprawiono rubrykę |

## Karty i dowody

Próby: `tests/test_core_extension_738_764.py`. Wyniki w części „Błąd” pochodzą z graderów z `06387f2`. Qwen: wynik zapisany w przebiegu → ponowna ocena zapisanej odpowiedzi.

Rubryki: `localbench/tasks/_internal/core_extension_738_764.py`.

### 738. `mvvm-pulapka-logika-w-codebehind` — sprawdzony

- **Kontrakt:** trzy niezależne części po ⅓: dlaczego zapis do bazy w widoku łamie MVVM (logika i dostęp do danych sprzężone z widokiem, który ma tylko prezentować), przeniesienie do modelu widoku z nazwanym mechanizmem komend (`ICommand`/`RelayCommand`, wiązanie `Command`) oraz konkretny zysk w testach (model widoku testowany bez okna, z atrapą repozytorium).
- **Błąd:** stary `must_have` wymagał słów „code-behind” i „viewmodel/separacja”: dwie poprawne odpowiedzi (z „obsługą kliknięcia” i „modelem widoku” zamiast tych słów) dostały 0,5 i 0,75; odpowiedź „Click w code-behind jest w porządku, testy nic nie zyskują” dostała 0,5, lista słów „code-behind command test viewmodel” 1, a odpowiedź z dopiskiem „to nieprawda — zostaw Click” 1.
- **Zmiana i dowód:** każda część wymaga zdania łączącego jej pojęcia (widok + logika + naruszenie; model widoku + komenda + czynność przeniesienia; test + zysk bez UI/z atrapą); twierdzenie, że kod w widoku jest zgodny z MVVM, zeruje uzasadnienie, a „testy nic nie zyskują” zeruje zysk. Przeszło 12 prób karty i regresja `test_0821` (plik `odpowiedzi-proba.json`). Qwen: 1 → 1.

### 739. `winforms-watki-ui` — sprawdzony

- **Kontrakt:** dwie części po ½: przyczyna (powinowactwo wątku — kontrolką zarządza tylko wątek UI, który ją utworzył; WinForms nie jest bezpieczny wątkowo) i poprawka przez `Invoke`/`BeginInvoke` (przeniesienie wywołania na wątek UI). Wyłączenie `CheckForIllegalCrossThreadCalls` albo zgoda na zmiany z dowolnego wątku zeruje odpowiedź.
- **Błąd:** stary `finding_fixes.forms_ui_thread` (0/1) szukał słów „powinowactwo / należy / właściciel / naruszenie”: poprawna odpowiedź „WinForms nie jest bezpieczny wątkowo; kontrolką może zarządzać tylko wątek, który ją stworzył” + `this.Invoke(...)` dostała 0, tak samo poprawna odpowiedź Qwen („thread affinity”, `InvokeRequired` + `BeginInvoke`).
- **Zmiana i dowód:** przyczyna rozpoznawana także po „wątek, który ją utworzył”, „nie jest bezpieczny wątkowo”, „thread affinity” (rdzeń `wąt(ek|k…)`), ale nie przy przyczynie typu garbage collector; poprawka wymaga wywołania `Invoke`/`BeginInvoke`; `CheckForIllegalCrossThreadCalls = false` zeruje odpowiedź, chyba że to samo zdanie go odradza. Skala zmieniła się z 0/1 na ½ + ½. Przeszło 11 prób karty i regresje `test_0504` (plik `f0203_original_answers.json`) oraz `test_0821`. Qwen: 0 → 1 (odpowiedź poprawna).

### 740. `wpf-datacontext` — sprawdzony

- **Kontrakt:** trzy części po ⅓: `DataContext` jako źródło danych dla wiązań, dziedziczenie w dół drzewa (dzieci korzystają z kontekstu rodzica), ustawienie na oknie (C# `DataContext = new …;` albo `<Window.DataContext>` w XAML). Zaprzeczenie dziedziczenia ogranicza wynik do ⅓, jak dotąd.
- **Błąd:** stary `finding_fixes.datacontext` wymagał formy „wiązani…”: poprawna odpowiedź „domyślne źródło danych dla wiązań” dostała ⅔; lista słów „datacontext dziedziczy drzewo this window” dostała ⅓ za samo „dziedziczy … drzewo”.
- **Zmiana i dowód:** źródło rozpoznaje „wiązań/wiązania/binding”, a definicja typu „styl / kolor tła / szablon” je zeruje; dziedziczenie wymaga relacji z drzewem, rodzicem lub potomkami (przyimek albo „dzieci … dziedziczą”), nie gołego zestawienia słów. Przeszło 11 prób karty i regresje `test_0502`, `test_0503`, `test_0530`, `test_0821`. Qwen: 1 → 1.

### 741. `ef-h-kolumna-not-null-w-migracji` — sprawdzony

- **Kontrakt:** dwie części po ½: przyczyna (produkcyjna tabela ma już wiersze, które nie mają wartości dla nowej kolumny NOT NULL; pusta baza nie ma wierszy) i lepsze rozwiązanie niż stałe `Nullable = true` (wartość domyślna w migracji albo etapy: kolumna dopuszczająca NULL → uzupełnienie danych → zmiana na NOT NULL). `Nullable = true` jako rozwiązanie końcowe zeruje drugą część; jako jawny krok przejściowy nie.
- **Błąd:** stary `must_have` z pięcioma grupami słów: poprawna odpowiedź z `defaultValue` dostała 0,8, poprawna z etapami bez słowa „backfill/trzy etapy” 0,6; błędna („migracja nie została zastosowana”, „Nullable = true na stałe”) 0,6, lista słów 1, „ustaw Nullable = true, to wystarczy” przy dobrej przyczynie 0,4.
- **Zmiana i dowód:** przyczyna wymaga istniejących wierszy i braku wartości/NULL, a błędna przyczyna (indeks, wersja EF) ją zeruje; wartość domyślna musi być podana jako działanie (`defaultValue:`, „podaj/użyj wartości domyślnej”), etapy wymagają uzupełnienia danych i późniejszej zmiany na NOT NULL. Przeszło 11 prób karty i regresja `test_0821`. Qwen: 0,8 → 1 (odpowiedź poprawna: istniejące rekordy, nullable → backfill → NOT NULL).

### 742. `webforms-h-viewstate-wielokrotnosc` — sprawdzony

- **Kontrakt:** jedno pytanie o etap, skala 0/1: `Page_Load` wykonuje się przy każdym żądaniu zwrotnym, już po odtworzeniu ViewState i danych z formularza (LoadViewState/LoadPostData), więc bezwarunkowe przypisanie nadpisuje wpis. Wskazanie innego etapu (Render, PreRender, SaveViewState, Init) jako przyczyny albo twierdzenie, że wartość „wraca ze ViewState”, zeruje odpowiedź.
- **Błąd:** stary `must_have` w otoczce `shard06_end_review`: lista słów „viewstate postback w page_load ispostback” dostała 1; poprawna odpowiedź „Page_Load wykonuje się przy każdym żądaniu, także zwrotnym, po załadowaniu danych z posta” 0,75, poprawna odpowiedź Qwen 0,25; błędna („przyczyną jest etap Render”) 0,25.
- **Zmiana i dowód:** wymaga `Page_Load` i relacji czasowej (każde żądanie/postback albo „po odtworzeniu/wczytaniu …”, „najpierw … potem Page_Load”); błędny etap i sprzeczność z `shard06_end_review` zerują wynik. Przeszło 11 prób karty i regresje `test_0773_etap35`, `test_0491`, `test_0493`, `test_0821` (pliki `f0272_f0286_original.json`, `odpowiedzi-proba.json`). Qwen: 0,25 → 1 (odpowiedź poprawna: Page_Load po wczytaniu danych z postbacku).

### 743. `orm-podstawy` — sprawdzony

- **Kontrakt:** trzy części po ⅓: czym jest ORM (mapowanie obiektów/klas na tabele i wiersze), dwie korzyści i dwa przypadki surowego SQL; w dwóch ostatnich każda trafna pozycja daje połowę części. Korzyści liczone jako rodziny (mniej kodu, typowanie/LINQ, parametryzacja, przenośność, migracje, śledzenie zmian, nawigacja po relacjach), przypadki SQL także (raporty/agregacje, operacje masowe, wydajność/plan zapytania, funkcje specyficzne dla bazy, złożone zapytania).
- **Błąd:** stary `must_have` wymagał słowa z grupy „wydajn/koszt/N+1”: poprawna odpowiedź z raportami i operacjami masowymi dostała 0,75; lista słów „mapowanie obiekt tabela sql wydajność raport bulk” 1; odpowiedź bez żadnego przypadku surowego SQL 0,5, a z jedną korzyścią i jednym przypadkiem 0,75.
- **Zmiana i dowód:** definicja wymaga ORM i relacji mapowania w jednym zdaniu, a błędna definicja („system kontroli wersji”, „serwer bazy”) ją zeruje; przypadki surowego SQL liczone dopiero po zwrocie typu „surowy SQL / lepiej napisać”, a „surowy SQL nigdy nie jest lepszy” je zeruje. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 744. `nh-pulapka-session-lifecycle` — sprawdzony

- **Kontrakt:** trzy części po ⅓: mechanizm (leniwe proxy dociąga kolekcję przez sesję, która po jednostce pracy jest już zamknięta), rozwiązanie przez zasięg sesji (sesja na żądanie / Open Session in View, dostęp przed zamknięciem) i przez wcześniejsze pobranie (Fetch/JoinFetch, `NHibernateUtil.Initialize`, projekcja do DTO). Jedna statyczna sesja na całą aplikację nie jest poprawnym zasięgiem.
- **Błąd:** stary `must_have`: lista słów „leniwe zamknięta dto fetch request scope” dostała 1; poprawna odpowiedź Qwen z „Open Session in View” 0,75 (brak słów „request/scope”); sam mechanizm 0,5, mechanizm z Fetch 0,75.
- **Zmiana i dowód:** każda część wymaga zdania łączącego pojęcia (leniwość + zamknięta sesja; sesja + zasięg; pobranie z wyprzedzeniem + zapytanie/moment przed zamknięciem); błędna przyczyna (indeks, timeout) zeruje mechanizm, sesja statyczna lub singleton zeruje zasięg. Przeszło 11 prób karty i regresja `test_0821`. Qwen: 0,75 → 1 (odpowiedź poprawna: proxy, zamknięta sesja, Open Session in View, `JOIN FETCH`; nazewnictwo z Hibernate).

### 745. `wcf-h-kontrakt-wiadomosci` — sprawdzony

- **Kontrakt:** jedno pytanie o mechanizm, skala 0/1: decyduje serializacja kontraktu danych (`DataContractSerializer`) — serializowane są tylko składowe z `[DataMember]` w typie z `[DataContract]`, a bez atrybutów tylko publiczne pola i właściwości; prywatne pole bez `[DataMember]` nie trafia do komunikatu. Twierdzenie, że decyduje binding/transport albo że prywatnego pola nie da się serializować nawet z `[DataMember]`, zeruje odpowiedź.
- **Błąd:** stary `must_have`: lista słów „datacontract publiczne serializacja atrybut” dostała 1; poprawna odpowiedź oparta na `[DataMember]` 0,75 (brak słowa „publiczne/właściwość”); błędna „nawet z [DataMember] się nie da; decyduje modyfikator” 0,5; „To kwestia serializacji.” 0,25.
- **Zmiana i dowód:** wymaga nazwy serializatora lub kontraktu danych i reguły składowych (tylko `[DataMember]` / bez `[DataMember]` pominięte / tylko publiczne składowe / prywatne pole nie jest serializowane). Przeszło 10 prób karty i regresje `test_0773_etap35`, `test_0821`. Qwen: 1 → 1.

### 746. `mvvm-h-komenda-a-stan` — sprawdzony

- **Kontrakt:** dwie części po ½: brakujący `CanExecute` oparty na stanie (właściwości modelu widoku, walidacja; teraz zawsze `true`) oraz powiadomienie o zmianie dostępności po zmianie stanu (`RaiseCanExecuteChanged`, zdarzenie `CanExecuteChanged`, `CommandManager.InvalidateRequerySuggested`). Twierdzenie, że dostępność odświeża się sama, zeruje drugą część.
- **Błąd:** stary `must_have` wymagał słów „viewmodel” i „właściwość/stan”: poprawne odpowiedzi dostały 0,75 i 0,5, poprawna odpowiedź Qwen 0,75; lista słów „canexecute raisecanexecutechanged właściwości viewmodel” 1; błędna („IsEnabled w code-behind, CanExecuteChanged odświeża się samo”) 0,5.
- **Zmiana i dowód:** `CanExecute` musi być w zdaniu ze stanem/danymi i czasownikiem (sprawdza, zwraca, opiera się) albo w kodzie z warunkiem (`canExecute: () => !string.IsNullOrWhiteSpace(...)`); powiadomienie wymaga wywołania lub zgłoszenia zdarzenia. Przeszło 11 prób karty i regresje `test_0773_etap35`, `test_0821`. Qwen: 0,75 → 1 (odpowiedź poprawna: `canExecute` z warunkiem na danych, `InvalidateRequerySuggested` / `RaiseCanExecuteChanged` po zmianie).

### 747. `winforms-modalny` — sprawdzony

- **Kontrakt:** różnica jest jedna i niepodzielna, skala 0/1 jak dotąd: `ShowDialog()` otwiera okno modalnie (blokuje okno nadrzędne, kod czeka do zamknięcia, zwraca `DialogResult`), `Show()` niemodalnie (wraca od razu, można pracować w innych oknach). Odwrócenie albo „Show() też blokuje” zeruje odpowiedź.
- **Błąd:** stary `finding_fixes.forms_modal` szukał tylko słów „modalny / blokuje okno” i „niemodalny / nie blokuje” przy wywołaniu z nawiasami: poprawna tabela („wstrzymuje wykonanie kodu do zamknięcia”, „wraca natychmiast”) dostała 0, poprawna odpowiedź Qwen („bez blokowania, kod wykonuje się dalej, modeless”) też 0.
- **Zmiana i dowód:** opis przypisany do metody, za którą stoi (także w tabeli i bez nawiasów); wzmianka porównawcza („w przeciwieństwie do Show()”) nie otwiera nowego fragmentu; tryb modalny rozpoznawany po blokowaniu, wstrzymaniu, czekaniu do zamknięcia lub `DialogResult`, niemodalny po „wraca od razu”, „kod dalej”, „bez blokowania”, „modeless”. Przeszło 11 prób karty i regresje `test_0502`, `test_0503`, `test_v3_warstwa`, `test_0821`. Qwen: 0 → 1 (odpowiedź poprawna).

### 748. `wpf-u-dostepnosc-i-ux` — sprawdzony

- **Kontrakt:** trzy części po ⅓, każda odpowiada na jeden objaw lub pytanie: obsługa klawiaturą (kolejność tabulacji, widoczny fokus, skróty / klawisze dostępu), opis dla czytnika ekranu (nazwy i role UI Automation, `AutomationProperties.Name`, etykiety powiązane z polami) oraz włączenie do procesu — dwie rodziny z: wymaganie / kryterium akceptacji, testy (czytnik, narzędzia, automatyczne w CI), przegląd / checklista, standard / szkolenie (jedna rodzina daje połowę części). Kontrast i skalowanie są dodatkiem, nie warunkiem — polecenie o nie nie pyta. Twierdzenie, że dostępności nie da się poprawić, zeruje odpowiedź.
- **Błąd:** stary `must_have` wymagał grupy „kontrast / kolor / czcionka”: dwie poprawne odpowiedzi bez niej dostały 0,8, poprawna odpowiedź Qwen też 0,8; lista słów „klawiatura czytnik kontrast test wymaganie” dostała 1, a błędna „WPF nie wspiera czytników ekranu” 0,4.
- **Zmiana i dowód:** klawiatura wymaga konkretu (Tab, fokus, skrót, `TabIndex`), samo słowo „klawiatura” nie wystarcza; czytnik wymaga nazwy, etykiety lub roli, nie słowa „czytnik”; proces liczony rodzinami, „wymaganie” tylko jako kryterium lub wymaganie dostępności. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,8 → 1 (odpowiedź poprawna, w terminologii webowej — polecenie nie wymienia WPF).

### 749. `ef-migracje` — sprawdzony

- **Kontrakt:** cztery części po ¼: polecenie tworzenia (`dotnet ef migrations add` / `Add-Migration`), polecenie zastosowania (`dotnet ef database update` / `Update-Database`), przyczyna zderzenia (obie gałęzie generują migracje od tego samego stanu i zmieniają `ModelSnapshot`, albo kolejność ze znaczników czasu) i zaradzenie (usunąć i przegenerować migrację po scaleniu, pusta migracja scalająca, częste scalanie, jedna migracja na PR, koordynacja). Wyłączenie snapshotu z repozytorium lub jego usunięcie zeruje zaradzenie.
- **Błąd:** stary `must_have` wymagał frazy „database update”: poprawna odpowiedź z `Update-Database` dostała 0,75; błędne polecenia (`dotnet ef migrate`, `apply`) z radą „dodaj snapshot do .gitignore” 0,5; lista słów „add-migration database update snapshot konflikt gałęzi” 1.
- **Zmiana i dowód:** przyczyna wymaga zdania łączącego snapshot (lub kolejność) z obiema gałęziami i czynnością; zaradzenie wymaga konkretnego działania. Lista nazw poleceń nadal dostaje ½, bo nazwy poleceń są tu treścią odpowiedzi. Przeszło 11 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 750. `webforms-cykl-zycia` — sprawdzony

- **Kontrakt:** dwie części po ½: etapy w poprawnej kolejności (co najmniej Init, Load, PreRender, Render, Unload; PreInit i PreLoad, jeśli są, na swoim miejscu) i moment odczytu wartości formularza (LoadPostData / ProcessPostData — po Init, przed Load; dostępne w Load). Wskazanie PreInit, Init, PreRender, Render lub Unload jako etapu odczytu zeruje drugą część.
- **Błąd:** stary `must_have` w otoczce `shard06_end_review` (która sprawdzała kolejność tylko, gdy padły wszystkie siedem nazw): odpowiedź „Init → Load → Render → PreRender → Unload, wartości czytane w PreInit” dostała 1, lista słów „preinit init load postback prerender event” 1, sama lista etapów bez odczytu formularza 1; poprawna odpowiedź Qwen bez PreInit 0,8.
- **Zmiana i dowód:** kolejność sprawdzana na pierwszych wystąpieniach etapów, przy wymaganych pięciu głównych; odczyt wymaga zdania o formularzu / danych / wartościach z nazwą LoadPostData (także LoadPostbackData) albo relacją „przed Load / dostępne w Load”. Przeszło 11 prób karty i regresje `test_0491`, `test_0493` (plik `f0272_f0286_original.json`), `test_0821`. Qwen: 0,8 → 1 (odpowiedź poprawna: Init … Unload w kolejności, odczyt w LoadPostbackData, dostępne w `Page_Load`).

### 751. `orm-u-warstwy-a-model` — sprawdzony

- **Kontrakt:** trzy części po ⅓: podział (encje trwałości oddzielone od modelu dziedziny i/lub DTO / modeli widoku, mapowanie na granicach), izolacja (zmiana schematu dotyka tylko warstwy trwałości i mapowania; UI, logika i testy nie zależą od tabel; kierunek zależności) i koszty — dwie rodziny z: mapowanie, duplikacja, więcej klas / złożoność, rozjazd modeli, czas, wydajność (jedna daje połowę części). „Używaj encji wszędzie” zeruje podział, „podział nie ma kosztów” zeruje koszty.
- **Błąd:** stary `must_have` z pięcioma grupami słów: lista słów „oddziel model dziedzinowy dto koszt zależność” dostała 1; poprawna odpowiedź Qwen 0,8 (bez słów z grupy „zależność / izolacja”, choć pisze, że zmiana bazy nie wymusza zmian w UI); odpowiedź z podziałem, izolacją i kosztem mapowania 0,6.
- **Zmiana i dowód:** podział wymaga encji i drugiego modelu w jednym zdaniu z granicą lub mapowaniem (albo encji trwałości, drugiego modelu i mapera w tekście); koszty liczone dopiero po zwrocie „koszt / wada / narzut / ryzyko”. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,8 → 1 (odpowiedź poprawna).

### 752. `mvvm-u-walidacja-async` — sprawdzony

- **Kontrakt:** stan pośredni „sprawdzanie w toku” blokuje zapis, dopóki nie ma wyniku pozytywnego (½); obsługa nieaktualnych odpowiedzi — anulowanie, debounce lub ignorowanie starszych (¼); ponowna walidacja na serwerze przy zapisie (¼). Synchroniczne czekanie (`.Result`, `.Wait()`) zeruje pierwszą część, „walidacja na serwerze zbędna” — ostatnią. Odświeżenie `CanExecute` nie jest osobną częścią: polecenie nie wymienia MVVM.
- **Błąd:** stary `must_have` wymagał słów „async/await” i „w toku / flaga / oczekiwanie”: poprawne odpowiedzi dostały 0,5 i 0,75, poprawna odpowiedź Qwen 0,75; lista słów „walidacja async canexecute oczekiwanie flaga” 1; błędna z `.Result` 0,5.
- **Zmiana i dowód:** blokada wymaga zdania łączącego stan w toku (albo „dopóki … nie zakończy się”) z wyłączonym przyciskiem / `CanExecute` = false / zapisem dopiero po wyniku, albo kodu `CanExecute => !IsValidating`; serwer liczy się tylko z „ponownie / i tak / przy zapisie”, nie samo zapytanie o dostępność. Przeszło 11 prób karty i regresje `test_0773_etap35`, `test_0821`. Qwen: 0,75 → 1 (odpowiedź poprawna, w React: stan `checking` wyłącza przycisk, `AbortController`, ponowna walidacja na serwerze).

### 753. `winforms-u-forma-blokuje` — sprawdzony

- **Kontrakt:** przyczyna (½): długa operacja wykonuje się w wątku UI i zajmuje pętlę komunikatów, więc okno nie odrysowuje się ani nie reaguje; dwa sposoby naprawy (po ¼) z rodzin: async/await, BackgroundWorker, wątek roboczy / `Task.Run`. Przyczyna typu „za mało pamięci” zeruje pierwszą część; `Application.DoEvents` nie jest liczony jako naprawa.
- **Błąd:** stary `must_have` wymagał słów „blokuje/zajęty” i „postęp”: poprawna odpowiedź z „pętla komunikatów stoi” dostała 0,75, poprawna z „głównym wątku” i dwiema naprawami 0,5, poprawna odpowiedź Qwen 0,75; lista słów „wątek interfejsu blokuje backgroundworker task async postęp” 1.
- **Zmiana i dowód:** przyczyna wymaga zdania łączącego pracę (operacja, handler, kod) z wątkiem UI lub pętlą komunikatów i jej zajęciem; sposób naprawy liczy się w zdaniu z czynnością (przenieś, użyj, `await`, `Task.Run(...)`). Przeszło 10 prób karty i regresje `test_0773_etap35`, `test_0821`. Qwen: 0,75 → 1 (odpowiedź poprawna: wątek UI i pętla komunikatów, `Task.Run`/`BackgroundWorker`, asynchroniczne API).

### 754. `wpf-h-tryb-wiazania` — sprawdzony

- **Kontrakt:** dwie części po ½: `UpdateSourceTrigger` dotyczy tylko kierunku kontrolka → źródło, oraz przyczyna — źródło nie powiadamia o zmianie (`INotifyPropertyChanged` / `PropertyChanged`, ewentualnie tryb `OneTime`/`OneWayToSource`). Wskazanie `UpdateSourceTrigger` jako przyczyny albo rada „ustaw LostFocus / OneWayToSource” zeruje odpowiedź; teza, że podmiana `DataContext` wymaga powiadomienia, ogranicza wynik do ½ (strażnik F0234 z `wpf_review`, zachowany).
- **Błąd:** stary `must_have` w otoczce `wpf_review.contradiction`: dwie poprawne odpowiedzi dostały 0,5 (bez słów „tryb” i „kierunku kontrolka”), poprawna odpowiedź Qwen 0,5; lista słów „inotifypropertychanged tryb kierunku kontrolka datacontext” 1.
- **Zmiana i dowód:** kierunek wymaga zdania z `UpdateSourceTrigger` i relacji „tylko … kontrolka → źródło / kiedy wartość trafia do źródła / nie wpływa na kierunek odwrotny”; przyczyna — powiadomienia w zdaniu o jego braku lub konieczności. Przeszło 10 prób karty i regresje `test_0001_staged` (plik `przed_integracja_wzorce.json`), `test_0483` (plik `f0213_f0239_original.json`), `test_0565`, `test_0773_etap35`, `test_0821`. Qwen: 0,5 → 1 (odpowiedź poprawna).

### 755. `ef-v-executeupdate-i-tracker` — sprawdzony

- **Kontrakt:** mechanizm (½): `ExecuteUpdate` omija change tracker, a śledzone encje zachowują stare wartości (zapytanie zwraca tę samą instancję); dwie poprawki po stronie odczytu (po ¼) z rodzin: `AsNoTracking`, nowy kontekst odczytu, `Reload`, `ChangeTracker.Clear()`/odłączenie, `ExecuteUpdate` przed wczytaniem encji. Rada „wykonaj ExecuteUpdate w osobnym kontekście” odejmuje ¼ — kontekst pisarza nie odświeża encji czytelnika (F0409); „EF gubi zmiany, wywołaj SaveChanges” zeruje mechanizm.
- **Błąd:** stary `must_have` z sześcioma grupami słów: poprawna odpowiedź z `AsNoTracking`, `Reload` i `ChangeTracker.Clear()` dostała 0,83, poprawna z kolejnością i `Clear()` 0,5, poprawna odpowiedź Qwen 0,67; lista słów 1.
- **Zmiana i dowód:** mechanizm wymaga zdania o ominięciu trackera i drugiego o starej, śledzonej instancji; rada o osobnym kontekście pisarza nie odejmuje punktów, gdy to samo zdanie mówi, że nie wystarczy. Przeszło 12 prób karty i regresje `test_1680`, `test_1681`, `test_1682`, `test_0821`. **Zmiana kontraktu:** `test_1682` sprawdzał dokładny wynik starej rubryki dla dawnego wzorca (0,83); nowa skala daje 0,75 (mechanizm ½ + dwie poprawki ½ − ¼ za kontekst pisarza), więc oczekiwanie zaktualizowano z komentarzem. Qwen: 0,67 → 1 (odpowiedź poprawna: tracker nie jest aktualizowany, `AsNoTracking`, `ChangeTracker.Clear()` / nowy kontekst).

### 756. `webforms-u-sesja-a-postać` — sprawdzony

- **Kontrakt:** dwie części po ½: wzorzec Post/Redirect/Get (po udanym POST przekierowanie, wynik pobierany GET-em) i ochrona przed ponownym wykonaniem (jednorazowy token, klucz idempotencji, znacznik przetworzenia, sprawdzenie, czy operacja już się wykonała). `Server.Transfer` zamiast przekierowania nie jest PRG.
- **Błąd:** stary `must_have` wymagał słów „przycisk wstecz/odświeżenie” i „znacznik przetworzenia”: dwie poprawne odpowiedzi dostały 0,5, poprawna odpowiedź Qwen 0,5; błędna (`history.forward()`, `Server.Transfer`) też 0,5; lista słów 1.
- **Zmiana i dowód:** PRG wymaga nazwy wzorca lub przekierowania w zdaniu z czynnością (zrób, zastosuj, zwróć, „→”); ochrona — tokenu, idempotencji lub sprawdzenia w zdaniu z czynnością (sprawdza, odrzuca, zapisuje). Przeszło 11 prób karty i regresje `test_0773_etap35`, `test_0821`. Qwen: 0,5 → 1 (odpowiedź poprawna: PRG z 302/303, token idempotencji).

### 757. `mvvm-v-komunikacja-okien` — sprawdzony

- **Kontrakt:** trzy części po ⅓: złamanie wzorca (model widoku / warstwa prezentacji zależy od typów widoku, tworzy okno, więc testy wymagają ekranu), komunikacja przez abstrakcję (wstrzykiwana usługa okien/nawigacji, interfejs widoku, messenger lub zdarzenie obsługiwane przez widok) i test bez ekranu (atrapa usługi, sprawdzenie, że model poprosił o okno). Twierdzenie, że tworzenie okien w modelu widoku nie łamie wzorca, zeruje odpowiedź.
- **Błąd:** stary `must_have` wymagał zwrotów typu „klasa widoku / okno dialogowe” i „zdarzenie / komunikat”: poprawne odpowiedzi dostały 0,5 i 0,25, poprawna odpowiedź Qwen (MVP z `IView`) 0,5; lista słów „klasa widoku jednostkowe usługa zdarzenie” 1.
- **Zmiana i dowód:** złamanie wymaga zdania z modelem widoku i zależnością od widoku/okna (rdzenie „okien”, „teście”); abstrakcja — mechanizmu w zdaniu z czynnością (wstrzykuje, komunikuje się, subskrybuje, wysyła). Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,5 → 1 (odpowiedź poprawna: `IView` wstrzykiwany przez konstruktor, atrapa w testach).

### 758. `winforms-u-doevents` — sprawdzony

- **Kontrakt:** dwie części po ½: dlaczego pętla z przetwarzaniem komunikatów jest zła — ponowne wejście (drugie kliknięcie, zamknięcie formularza, zagnieżdżone handlery w trakcie operacji) albo to, że praca nadal idzie w wątku UI i problem jest tylko maskowany; właściwe podejście — praca poza wątkiem UI (async/await, `Task.Run`, BackgroundWorker). Twierdzenie, że `DoEvents` jest dobre lub nie ma skutków ubocznych, zeruje pierwszą część.
- **Błąd:** stary `must_have` z sześcioma grupami (w tym „anulowanie” i „zawieszenie”): poprawna odpowiedź bez anulowania dostała 0,67, poprawna z BackgroundWorkerem 0,83, poprawna odpowiedź Qwen 0,83; lista słów „doevents reentrancy async progress cancel zawieszenie” 1.
- **Zmiana i dowód:** ponowne wejście wymaga zdania z czynnością (pozwala, powoduje, wykonuje się); podejście — mechanizmu w zdaniu z czynnością lub etykietą „właściwie”. Postęp i anulowanie są dodatkiem, nie warunkiem. Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,83 → 1 (odpowiedź poprawna).

### 759. `wpf-binding` — sprawdzony

- **Kontrakt:** dwie części po ½: XAML `Text="{Binding Nazwa, Mode=TwoWay}"` (bez `Mode` tylko z wyjaśnieniem, że TextBox.Text jest domyślnie TwoWay; `OneWay`/`OneTime` zeruje część) i `INotifyPropertyChanged` jako wymagany interfejs (zaprzeczenie zeruje część). Zasada wiązania przejęta z `wpf_review.wpf`.
- **Błąd:** stary `must_have` w otoczce `wpf_review.wpf` obcinał do 0,5 zamiast liczyć części: lista słów „inotifypropertychanged binding twoway mode” dostała 0,5, a błędna odpowiedź (`Mode=OneWay`, „INotifyPropertyChanged nie jest potrzebny”) też 0,5.
- **Zmiana i dowód:** każda część liczona osobno; interfejs musi być wskazany jako wymagany lub implementowany (także pod nagłówkiem i w bloku kodu) albo przez zgłaszanie `PropertyChanged`. Przeszło 12 prób karty i regresje `test_0545`, `test_0560`, `test_0564`, `test_0483` (plik `f0213_f0239_original.json`), `test_0821`. Qwen: 1 → 1.

### 760. `ef-podstawy` — sprawdzony

- **Kontrakt:** cztery części po ¼: rola kontekstu (`DbContext` jako sesja / jednostka pracy: śledzenie, `SaveChanges`), domyślne śledzenie a jego wyłączenie (encje nieśledzone, zmian nie zapisze), metoda (`AsNoTracking()` albo `QueryTrackingBehavior.NoTracking`) oraz przypadek tylko do odczytu z uzasadnieniem pamięcią (brak wpisów / migawek w trackerze). Bez nazwy metody wynik najwyżej ½, jak w dawnym `_ef_no_tracking`; odwrócenie domyślnego trybu zeruje drugą i czwartą część.
- **Błąd:** dawny `_ef_no_tracking` wymagał słów „DbContext” i „DbSet”, o które polecenie nie pyta: poprawna odpowiedź bez „DbSet” dostała 0,8, poprawna bez obu słów 0,6, poprawna odpowiedź Qwen 0,6; lista słów „dbcontext dbset tracking odczyt pamięć AsNoTracking” 1.
- **Zmiana i dowód:** rola wymaga zdania definiującego (to / jest / „=” / pełni), uzasadnienie pamięcią — zdania z przyczyną (bo, mniej, bez wpisów, narzut); błędna metoda (`TrackAll`) nie liczy się jako nazwa. Przeszło 11 prób karty i regresje `test_1658`, `test_1659`, `test_1660`, `test_2249`, `test_0821`. Qwen: 0,6 → 1 (odpowiedź poprawna).

### 761. `webforms-u-wydajnosc-strony` — sprawdzony

- **Kontrakt:** pomiar (½): profiler, trace, czasy odpowiedzi / zapytań, liczba zapytań na żądanie, plan wykonania (samo „monitoruj logi zapytań” to nie pomiar, B.2y); uporządkowanie ładowania — dwie rodziny po ¼ z: stronicowanie po stronie bazy, jedno zapytanie zamiast N+1, projekcja kolumn, bufor, ładowanie tylko przy potrzebie (`IsPostBack`, zmiana filtrów), indeksy, ograniczenie ViewState.
- **Błąd:** stary `must_have` wymagał grupy „postback / stan / widok”: poprawna odpowiedź z MiniProfilerem, paginacją i buforem dostała 0,8, poprawna odpowiedź Qwen 0,8; lista słów „pomiar zapytań stronicowanie cache postback” 1.
- **Zmiana i dowód:** pomiar uznawany za narzędzie lub miarę (profiler, `EXPLAIN`, czas odpowiedzi) albo za „zmierz / pomiar” z czynnością; rodzina uporządkowania liczy się w zdaniu z czynnością (dodaj, stronicuj, nie ładuj, eliminuj). Przeszło 10 prób karty i regresje `test_0844`, `test_0821`. Qwen: 0,8 → 1 (odpowiedź poprawna: APM i czasy, `EXPLAIN`, paginacja, indeksy, projekcja, cache).

### 762. `mvvm-u-dwukierunkowe-wiazanie` — sprawdzony

- **Kontrakt:** dwie części po ½: kiedy wiązanie przenosi wartość (moment aktualizacji, domyślnie przy utracie fokusu / LostFocus — stąd utrata przy zamknięciu bez zmiany fokusu) i jak to kontrolować (`UpdateSourceTrigger=PropertyChanged`, `Explicit` z `UpdateSource()`, wymuszenie zatwierdzenia przed zapisem). Teza, że wiązanie zawsze przenosi natychmiast, zeruje pierwszą część; rada `Mode=OneWay` — drugą.
- **Błąd:** stary `must_have` z pięcioma grupami słów: poprawna odpowiedź bez słów „wymuś / zatwierdź” dostała 0,8; błędna („zawsze natychmiast”, „ustaw Mode=OneWay”) 0,6; lista słów „tryb wiązania fokus utrata zatwierdź walidacja” 1; poprawne wyjaśnienie LostFocus 0,4, sama poprawka `PropertyChanged` 0.
- **Zmiana i dowód:** moment wymaga utraty fokusu / LostFocus w zdaniu o domyślnym zachowaniu lub wyzwalaczu; kontrola — wartości wyzwalacza lub wymuszenia z czynnością. Walidacja jest dodatkiem. Przeszło 11 prób karty i regresja `test_0821`. Qwen: 1 → 1.

### 763. `winforms-u-layout-dpi` — sprawdzony

- **Kontrakt:** dwie części: co pęknie — dwie rodziny po ¼ z: przycinanie tekstu, nachodzenie kontrolek, zły rozmiar, rozmycie przy skalowaniu bitmapowym, brak dopasowania przy zmianie rozmiaru okna; projekt układu — dwie rodziny po ¼ z: `AutoScaleMode = Dpi/Font`, `Anchor`/`Dock`, `TableLayoutPanel`/`FlowLayoutPanel`/`AutoSize`, świadomość DPI per monitor (manifest, `HighDpiMode`), jednostki względne. Teza, że nic nie pęknie, zeruje pierwszą część.
- **Błąd:** stary `must_have` z sześcioma grupami: poprawna odpowiedź bez słów „Location / współrzędne” dostała 0,83, poprawna odpowiedź Qwen 0,67; lista słów „autoscalemode anchor location permonitor skalowanie przycinanie” 1; trafne objawy bez projektu 0,17.
- **Zmiana i dowód:** objaw liczy się w zdaniu z orzeczeniem („się przytnie”, „będą nachodzić”), środek projektu — w zdaniu z czynnością (ustaw, użyj, zamiast, „=”). Przeszło 10 prób karty i regresja `test_0821`. Qwen: 0,67 → 1 (odpowiedź poprawna, ogólna: przycięcia i nachodzenie, menedżery układu, zakotwiczenia, per-monitor DPI).

### 764. `winforms-h-errorprovider` — sprawdzony

- **Kontrakt:** cztery części po ¼ jak w dawnym `_error_provider`: komponent `ErrorProvider`, przypisanie komunikatu (`SetError(kontrolka, komunikat)` albo `IDataErrorInfo` z `DataSource`), widok dla użytkownika (ikona przy polu, podpowiedź) i usunięcie (`SetError(kontrolka, "")`, `Clear()`, pusty komunikat). Bez komponentu i przypisania wynik najwyżej ½.
- **Błąd:** dawny `_error_provider` uznawał same słowa: lista „errorprovider seterror ikona tooltip pusty napis” dostała 1.
- **Zmiana i dowód:** przypisanie wymaga wywołania `SetError(...)` (lub ścieżki z `IDataErrorInfo`), widok — ikony / podpowiedzi w zdaniu z relacją (przy, obok, pojawia się), usunięcie — kodu z pustym komunikatem albo pustego komunikatu w zdaniu z czynnością (usuwa, zwraca, po poprawieniu). Przeszło 10 prób karty i regresje `test_0517`, `test_0520`, `test_0521`, `test_0821`. Qwen: 1 → 1.

## Sprawdzenia zbiorcze

Weryfikacja partii względem `06387f2`, w WSL:

- **Próby autora i wskazane regresje:** 435 zaliczonych (289 prób kart i 146 regresji). Pominięto jeden historyczny przypadek `test_v3_warstwa`, wymagający danych z `LOCALBENCH_NOTES`.
- **Kontrakty v3:** wszystkie 27 kart ma specyfikację i schemat kanału A zgodne z `results/runspec-9e0a390d7cb4.json`; każdy wzorzec otrzymuje 1. Ponowna ocena zapisanych odpowiedzi Qwen: 19 wzrostów, 8 wyników bez zmian, 0 spadków.
- **Manifest zadań:** wygenerowany manifest odtwarza `manifest/tasks-manifest.json`. Zmieniło się dokładnie 27 rubryk, bez zmian treści zadań; etykieta zestawu to `ts-f4e7d8dabd89`.
- **Migracja i audyt v3:** `--check` potwierdza zgodność 1786 zadań, `manifest/task-spec-v3.json` pozostaje bez zmian. Audyt: 5/5 kontroli, 0 błędów, tak jak na `06387f2`.
- **Lista rdzenia i dobór:** `rdzen_lista.py --check` potwierdza 74 kandydatów i 0 przyjęć; w `manifest/core-v1.json` zmieniła się tylko etykieta zestawu. `dobor_rozszerzenia_rdzenia.py --sprawdz`: wszystkie 19 partii `zgodna`.
- **Pełny przebieg na natywnym systemie plików WSL** (`-m "not toolchain" -n 4 --dist loadscope`): **15 356 zaliczonych, 0 porażek**, 249 pominiętych, 1 xfail (35 min 54 s). Wynik z zachowanego logu przebiegu partii; porównano kod, testy i pozostałe zmiany kopii użytej do przebiegu z drzewem roboczym.

Kontynuacja: [partia 765–814](rozszerzenie-core-v1-765-814.md).
