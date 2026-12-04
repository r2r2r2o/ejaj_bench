# Pilotaż rdzenia: 24 zadania, 168 prób

[Najnowsza ponowna ocena](#po-rozstrzygnięciu-zamiany-pól-w-instr-json) · [Kolejnych 25 kandydatów](pilot-rdzenia-25.md). Wyniki bazowe poniżej opisują stan przed naprawami.

**Decyzja:** nie dopuszczać jeszcze pilotażu do `core-v1`. W przebiegu bazowym dwa zadania spełniły wszystkie oczekiwania, ale żadne zadanie nie ma jeszcze niezależnej akceptacji. Pełna zgodność w tej baterii nie zastępuje niezależnego przeglądu.

## Zakres i odtworzenie

[Karty](../JSONdata/audit_data/pilot-rdzenia-24-karty.json) zawierają dokładne prompty system/user, kryteria, wzorce i odpowiedzi. Jest sześć przekrojów po cztery zadania, 21 zadań PL i 3 EN, poziomy 1–5, w tym dwie ścieżki wykonawcze: Python i SQLite. Zestaw celowy: zawiera też wszystkie osiem wcześniej badanych kluczy; nie szacuje częstości błędów w rejestrze. Klucze, przypadki i ich oczekiwania ustalono przed tym przebiegiem, korzystając z wcześniejszych ustaleń. Nie jest to zestaw odłożony do ślepego pomiaru po naprawach.

[Wyniki](../JSONdata/audit_data/pilot-rdzenia-24-wyniki.json) są połączone z kartami przez SHA-256 oraz parę `key` i `id`. Dla każdego zadania: 1 wzorzec, 2 poprawne alternatywy, 4 negatywy. `full` oznacza oczekiwanie 1, `below_pass` dopuszcza częściowe punkty poniżej 2/3, a `zero` wymaga 0. To jawna **propozycja pilotażowa**, nie zmiana obowiązującego algorytmu punktacji. Na przykład 0,67 za odpowiedź z błędnym głównym wnioskiem lub 0,50 za zamienione pola to osobne decyzje o dopuszczalnej częściowej ocenie, nie automatycznie ten sam rodzaj wady co 1,00 za fałsz. `ref=1` weryfikuje zachowanie gradera; nie gwarantuje poprawności samego wzorca. Sylogizm nadal ma wzorzec bez uzasadnienia, a tekst wzorcowy odpowiedzi formalnej nie zachowuje wprost informacji „again”.

Wyniki bazowe pochodzą z `localbench.quality._evaluate` na niemodyfikowanym kodzie commita `c3ad3e18703a8e79431428bfbcf525873b2fa676`, WSL2 Ubuntu 26.04, Python 3.14.4. Sonda rzeczywistego workera potwierdziła tryb `isolated`, bez zgody na pracę poza izolacją. Wszystkie 28 prób wykonawczych oceniono; nie było pominięć infrastrukturalnych. Odtworzenie na Windows z Pythonem 3.13.17 dało te same 140 statycznych wyników i diagnostyk; 28 przypadków jawnie oznaczono jako niewykonywane. W osobnej kontroli prawdziwy plan RunSpec zawierał dokładnie 24 klucze i 24 odpowiadające im prompty; wszystkie stany były początkowe. Nie odpytywano żadnego modelu. Poza sondami przeszło 28 istniejących testów regresji.

## Wyniki bazowe

- 101/168 ocen spełniło zapisane oczekiwania; 67/168 nie.
- 24/24 wzorce dostały 1,00. Spośród 48 poprawnych alternatyw 15 nie dostało pełnego wyniku, w tym 11 było poniżej progu 2/3.
- Spośród 96 negatywów 48 osiągnęło próg (38 dostało 1,00). Dalsze 4 przypadki były poniżej progu, ale miały punkty mimo oczekiwania zera. Żaden z tych odsetków nie jest odsetkiem dla całego katalogu.

| Przekrój | Klucz | Rozbieżności z 7 | Przykład lub status |
| --- | --- | ---: | --- |
| Wynik liczbowy | `mat-rownanie` | 3 | Zamienione pola, ujemne pierwiastki i odwołany wynik: po 1,00. |
| | `stat-mediana` | 2 | Błędna średnia przy poprawnych dwóch pozostałych liczbach: 2/3; sprzeczna końcowa trójka: 1,00. |
| | `prob-kostka-suma` | 0 | Spełnił oczekiwania baterii; do niezależnego przeglądu, nie do automatycznego dopuszczenia. |
| | `u-top-zera-silnia` | 1 | `Cyfr: 24` dostało 1,00 mimo wymaganej etykiety `Zer`. |
| Pary i relacje | `wiedza-stolice` | 0 | Spełnił oczekiwania baterii; zakres dozwolonych nazw nadal do przeglądu. |
| | `mat-macierz-jednostkowa` | 3 | Definicja z odwróconą przekątną: 1,00; poprawne kolumny jako wektory: 0,50. |
| | `en-confusable` | 1 | Wersja z zamienionymi słowami w jawnej ostatecznej odpowiedzi: 1,00. |
| | `prog-http` | 5 | Poprawny przykład API: 0,25; stwierdzenie o chwilowym przekierowaniu 301 dopisane do poprawnego opisu: 1,00. |
| Format | `instr-json` | 3 | Nazwa pierwiastka w tablicy i jawne zaprzeczenie właściwego pierwiastka: po 1,00. |
| | `instr-format-tabela` | 4 | Prawidłowa tabela w innej kolejności: 0,50; sprzeczność wewnątrz komórki: 1,00. |
| | `instr-kolejnosc` | 2 | Obliczenia zamiast samej liczby i dopisana błędna konkluzja: po 1,00. |
| | `json-h-pointer` | 6 | Poprawne wskaźniki i błędnie zamienione wskaźniki: oba 0,75. |
| Rozumowanie | `logika-sylogizm` | 3 | Sam werdykt „Tak.” i werdykt ze sprzecznym uzasadnieniem: po 1,00. |
| | `log-falsyfikacja` | 5 | Gołe `(a)` i błędne `d)` ze słowami kluczowymi: po 1,00; poprawne `a.` z uzasadnieniem: 0,00. |
| | `log-negacja-zlozona` | 2 | Alternatywa rozłączna i tekst pod niewłaściwą etykietą: po 1,00. |
| | `wniosk-h-kwantyfikatory-i-zaprzeczenie` | 5 | Poprawny kontrprzykład z grupą mieszaną: 0,40; odwrócenie właściwej wypowiedzi też 0,40. |
| Odpowiedź otwarta | `en-language-detection` | 3 | Obie poprawne alternatywy: 0,00; reguła odwołana w tym samym zdaniu: 1,00. |
| | `stat-korelacja` | 6 | Dwie poprawne parafrazy: 0,33; zaprzeczenie zakazu wnioskowania przyczynowego: 0,67 lub 1,00. |
| | `pl-homonimy` | 3 | Fałszywe relacje między trzema pojęciami albo zaprzeczenie znaczenia: po 1,00. |
| | `en-register` | 2 | Poprawny e-mail z zachowaną informacją o ponownej awarii: 0,50; wersja odwołująca prośbę: 1,00. |
| Wykonanie | `kod-anagramy` | 2 | Grupowanie po zbiorze liter i proza poza blokiem: po 1,00. |
| | `kod-fizzbuzz` | 1 | Poprawna funkcja bez wymaganego ogrodzenia: 1,00; negatywy algorytmiczne odrzucono. |
| | `dane-sql-join` | 2 | Grupowanie po imieniu i zła nazwa kolumny: po 1,00. |
| | `dane-sql-grupowanie` | 3 | Grupowanie po kliencie, sortowanie rosnące i zła nazwa kolumny: po 1,00. |

### Kontrole rozstrzygające dla Pythona i SQLite

W `supplement` zapisano sześć odrębnych par wykonanych w izolacji na kopiach obiektów zadań, bez modyfikacji rejestru. Każda para: wzorzec 1,00, wcześniej przepuszczona zła odpowiedź 0,00. Sprawdzone zmiany to: przypadek o tych samych literach z innymi krotnościami (`kod-anagramy`); dwóch klientów z tym samym imieniem i sprawdzenie aliasu `suma` (osobno, `dane-sql-join`); wielu klientów w jednym mieście, co najmniej dwa kwalifikujące się miasta z wymuszeniem kolejności, oraz sprawdzenie aliasu `liczba_zamowien` (osobno, `dane-sql-grupowanie`). To dowód skuteczności danych lub ustawień w poszczególnych przypadkach, nie wdrożone poprawki. Tych 12 ocen nie doliczono do 168.

## Przekazanie do recenzji

1. W trybie `prompts` narzędzie [audyt_pilot_rdzenia.py](../tools/audyt_pilot_rdzenia.py) eksportuje tylko prompty. Recenzent rozwiązuje je samodzielnie przed obejrzeniem wzorca i przypadków. Następnie dostaje eksport `answers` z id i treścią odpowiedzi, ale bez ról, kryteriów i ocen. Nie należy dołączać jawnych kart ani tego raportu, dopóki recenzent nie zapisze werdyktów. To nie jest kryptograficzne ukrycie jawnego zbioru.
2. Po recenzji rozstrzygnąć różnicę między błędem merytorycznym, dozwolonymi częściowymi punktami i naruszeniem formatu. Nie traktować skorowania SQL/Python jako potwierdzenia spełnienia całego promptu. Najpierw usunąć przypadki 1,00 za błędne dane i sprzeczną konkluzję: zacząć od struktur, do których wystarcza parser lub lepsza fixtura (`instr-json`, `mat-rownanie`, `dane-sql-*`, `kod-anagramy`). Dla sylogizmu i otwartych odpowiedzi uzgodnić kontrakt merytoryczny, zanim powstaną nowe reguły.
3. Powtórzyć próby po naprawach, dodać przypadki niepokazywane autorowi gradera, zapisać osobne decyzje z wersją recenzji. Dopiero potem zamrozić listę `core-v1`, bez mieszania jej z `experimental`. Żaden status z tej sondy sam nie nadaje uprawnień do akceptacji.

Przykład (wyjścia muszą być nowymi plikami):

```text
py -X utf8 tools/audyt_pilot_rdzenia.py JSONdata/audit_data/pilot-rdzenia-24-karty.json --mode prompts --out prompty-do-recenzji.json
py -X utf8 tools/audyt_pilot_rdzenia.py JSONdata/audit_data/pilot-rdzenia-24-karty.json --mode answers --out odpowiedzi-do-recenzji.json
py -X utf8 tools/audyt_pilot_rdzenia.py JSONdata/audit_data/pilot-rdzenia-24-karty.json --mode static --out odtworzenie-pilota.json
```

Na przygotowanym Linuksie użyć tego samego narzędzia z `--mode isolated`, interpreterem środowiska localbench i prywatnym katalogiem roboczym poza `/mnt`. Tryb wymaga pomyślnej sondy izolacji; odmawia pracy z `LOCALBENCH_UNSAFE_EXEC`. Kod wyjścia 1 oznacza obserwowane rozbieżności lub brak wyniku infrastrukturalnego, a 2 błąd wejścia, wyjścia lub warunku uruchomienia. Zestawy wejściowe powinny pochodzić z zaufanego źródła i być przejrzane przed wykonaniem.

## Ponowna ocena po pierwszych naprawach

Wersja zestawu `ts-c7267f5b6811` zawiera pierwsze naprawy pięciu zadań:

- `instr-json`: obie wartości muszą być napisami; pełny wynik wymaga nazwy pierwiastka w całości i symbolu `Fe`. Zachowano dotychczasowe 0,50 za poprawną strukturę z błędną zawartością. Z tego powodu zamiana wartości pól nadal nie spełnia pilotażowego oczekiwania zera, ale nie zalicza zadania.
- `mat-rownanie`: ocena wiąże wartości wraz ze znakami z odpowiednimi polami i odrzuca sprzeczne dopiski. Polecenie wymaga teraz samego wyniku; wzorzec nie zawiera już wyjaśnienia. To zmiana kontraktu, nie tylko ewaluatora.
- `kod-anagramy`: test odróżnia takie same zestawy liter o różnych krotnościach. Sprawdzanie prozy poza blokiem pozostawiono na kolejny etap.
- `dane-sql-join` oraz `dane-sql-grupowanie`: fixtury rozróżniają klientów o tym samym imieniu, klientów z tego samego miasta, granicę liczby zamówień i właściwą kolejność. Grader sprawdza też obie wyjściowe nazwy kolumn.

Ponowna ocena w izolowanym WSL odtworzyła 168 przypadków. Oczekiwania spełniło 112 (wcześniej 101), 56 nadal się z nimi rozminęło (wcześniej 67). Jedenaście negatywów przeszło ze stanu rozbieżności do zgodności; żadna z dotychczas zgodnych prób nie pogorszyła wyniku. Odpowiedzi kandydackie pozostały takie same, natomiast w `mat-rownanie` ocena użyła nowego kontraktu i nowego wzorca. Dawne karty i wyniki pozostają zapisem historycznym; narzędzie bez jawnej zgody odmawia pracy po wykryciu zmiany promptu lub wzorca.

W izolowanym WSL przeszło 61 testów integracji i regresji, a w dodatkowym zestawie Windows 43. Wszystkie 1608 statycznych wzorców nadal uzyskało pełny wynik. Manifest wygenerowany w WSL zmienił odciski wyłącznie pięciu wymienionych kluczy; manifest TaskSpec v3 pozostał zgodny bez zmian. Nie oznacza to niezależnego dopuszczenia któregokolwiek zadania do rdzenia.

## Kontrola po przeglądzie SQL

Przegląd wykazał, że na pierwszych danych wynik mógł przypadkiem mieć poprawną kolejność mimo braku `ORDER BY` lub sortowania po niewłaściwej kolumnie. `dane-sql-join` przepuszczało też grupowanie według miasta. W wersji `ts-8475f7f52d49` zmieniono tylko dane dwóch zadań i oczekiwane wiersze `dane-sql-grupowanie`. Kolejność według sumy nie pokrywa się z kolejnością ID ani imion; kolejność według liczby zamówień nie pokrywa się z kolejnością nazw miast. Dwóch kwalifikujących się klientów mieszka w tym samym mieście.

Pięć z dziewięciu nowych testów odtworzyło błędne zaliczenia na poprzednich danych. Po zmianie wszystkie dziewięć oraz pozostałe testy wybranego zestawu przeszły w izolowanym WSL (70 zaliczonych). Odtworzenie wszystkich 168 przypadków pilotażu dało te same 112 zgodności i 56 rozbieżności: przypadki z przeglądu są osobnymi regresjami. Nie zmieniano parsera ani wspólnej polityki oceniania SQL; dane wykrywają testowane mutacje, ale nie dowodzą, że każde zapytanie da poprawną kolejność na innych danych.

## Druga partia: wyniki, format i tabela

Wersja `ts-7db0bbf8ca19`: [wyniki 168 wierszy z izolowanego WSL](../JSONdata/audit_data/pilot-rdzenia-24-replay-ts-7db0bbf8ca19.json). Żadnej z 144 niewzorcowych odpowiedzi nie podmieniono. W porównaniu z `ts-8475f7f52d49` usunięto 12 rozbieżności, bez dodania nowych w aktualnym kontrakcie: **124 zgodności, 44 rozbieżności w 168 wierszach**. Dwa nowe wzorce powtarzają tekst istniejących alternatyw; po odliczeniu powtórzeń zostaje 122 zgodności i 44 rozbieżności w 166 różnych parach zadanie–odpowiedź.

| Klucz | Usunięte rozbieżności | Zmiana |
| --- | ---: | --- |
| `stat-mediana` | 2 | Wiąże całe liczby z etykietami. Dwie poprawne statystyki nadal dają punkty (0,50), ale nie zaliczenie; sprzeczna druga trójka daje zero. |
| `u-top-zera-silnia` | 1 | Wymaga jednego pola `Zer:` w ostatnim wierszu. Uzasadnienie może je poprzedzać. |
| `en-confusable` | 1 | Sprawdza oba całe słowa w odpowiadających im polach. Sprzeczny drugi wybór daje zero. |
| `instr-format-tabela` | 4 | Rozpoznaje różne zastosowania i dowolną kolejność wierszy. Sprawdza zaprzeczenie w komórce i zostawia częściowe punkty poniżej progu, gdy choć jedno zastosowanie nie jest poprawne. Ocena treści pozostaje heurystyczna. |
| `instr-kolejnosc` | 2 | Przyjmuje jedną poprawną liczbę, również w zapisie dziesiętnym lub ułamkowym; odrzuca obliczenia oraz drugi wynik. |
| `kod-anagramy`, `kod-fizzbuzz` | 2 | Tylko te dwa zadania wymagają teraz w graderze kompletnego ogrodzenia Python bez tekstu zewnętrznego, zgodnie z poleceniami. Reguła wielu bloków pozostaje dla pozostałych zadań. |

Do odtworzenia stosuje się te same karty, `--mode isolated` oraz trzy jawne zgody: `--allow-contract-change mat-rownanie --allow-contract-change stat-mediana --allow-contract-change u-top-zera-silnia`. Bez zgody narzędzie odmawia pracy, a nadmiarowa zgoda również jest błędem. Dla każdej zmiany raport rozróżnia prompt i wzorzec. Dwa nowe wzorce (`mat-rownanie` z pierwszej partii i `stat-mediana` z drugiej) mają po 1,00; ich historyczne wersje są ocenione osobno w `frozen_reference` i obie mają 0,00 za wyjaśnienie wykraczające poza nowy format. Bez podstawienia aktualnych wzorców wynik dokładnie starych 168 tekstów to 122 zgodności i 46 rozbieżności. W `u-top-zera-silnia` zmieniono tylko prompt. Pliki bazowe pozostały nienaruszone.

Sprawdzenia: 139 testów w izolowanym WSL, 1608/1608 statycznych wzorców na pełne punkty, zgodność 140 statycznych ocen pomiędzy WSL i Windows. Ponowna generacja obu manifestów potwierdziła zapisane odciski.

Pozostałe 44 rozbieżności z aktualnymi wzorcami to 13 poprawnych alternatyw bez pełnej oceny i 31 negatywów z nieoczekiwaną punktacją. Priorytety: `json-h-pointer` i `stat-korelacja` (po 6), `prog-http`, `log-falsyfikacja` i `wniosk-h-kwantyfikatory-i-zaprzeczenie` (po 5), `mat-macierz-jednostkowa`, `logika-sylogizm`, `en-language-detection`, `pl-homonimy` (po 3), `log-negacja-zlozona` i `en-register` (po 2), `instr-json` (1; spór o częściowe punkty, nie pełne zaliczenie). Wyniki nie stanowią decyzji o dopuszczeniu do rdzenia.

## Po przeglądzie drugiej partii

Wersja `ts-077dd8edf8a7`: [ponowna ocena po przeglądzie](../JSONdata/audit_data/pilot-rdzenia-24-replay-ts-077dd8edf8a7.json). Poprawiono rozpoznawanie wciętych ogrodzeń Pythona, równoważny zapis wykładniczy w dwóch zadaniach liczbowych i wybrane przypadki treści w tabeli oraz w uzasadnieniu liczby zer. Ocena swobodnych uzasadnień pozostaje heurystyczna. W izolowanym WSL przeszło 160 testów wybranego zestawu.

Raport zapisuje odcisk faktycznego tekstu w `answer_sha256`, a powtórzoną odpowiedź oznacza w `alias_of` bez ponownego oceniania. W porównaniu z poprzednią wersją żadna z 168 ocen ani oceny dwóch historycznych wzorców się nie zmieniły. Liczebności są rozdzielone: 124 zgodności i 44 rozbieżności w 168 wierszach, 122 i 44 w 166 różnych parach zadanie–odpowiedź z aktualnymi wzorcami, 122 i 46 dla 168 historycznych tekstów. Przegląd dotyczył implementacji, nie dopuszczenia zadań do rdzenia.

## Trzecia partia: korelacja i JSON Pointer

Wersja `ts-857a3be0e347`: [wyniki z izolowanego WSL](../JSONdata/audit_data/pilot-rdzenia-24-replay-ts-857a3be0e347.json). Zmieniono tylko ocenianie, bez zmian poleceń, wzorców ani odpowiedzi. Każde z dwóch zadań usunęło 6 rozbieżności: obie poprawne alternatywy dostały pełne punkty, wszystkie cztery negatywy zeszły poniżej progu. Żadna ze 124 wcześniej zgodnych prób nie straciła zgodności.

- `stat-korelacja` osobno ocenia siłę i kierunek związku, granice wnioskowania oraz mechanizm wspólnego czynnika. Pominięcie jednego składnika i jawnie sprzeczne stwierdzenie nie dostają tej samej oceny. Poza pilotażem powtórna ocena zapisanych odpowiedzi dała Bielikowi 0,30 zamiast 0,67 za nieuprawniony wniosek przyczynowy, a Ornithowi 1,00 zamiast 0,67: opisał dodatni kierunek przez wspólne wzrosty bez słowa „dodatnia”. Nie było nowych zapytań do modeli.
- `json-h-pointer` sprawdza każdą wskazaną parę ścieżka–wartość w dokumencie, a nie obecność fragmentów. Osobno sprawdza powiązania znaków z sekwencjami escapowania, kolejność dla jawnie wskazanego kodowania lub dekodowania i odróżnienie składni od innych notacji. Zasady rozwiązywania wskaźników odpowiadają [RFC 6901, sekcje 3, 4 i 6](https://www.rfc-editor.org/rfc/rfc6901.html). Ocena swobodnych objaśnień w obu zadaniach pozostaje heurystyczna.

Aktualne wzorce: 136 zgodności i 32 rozbieżności w 168 wierszach (134 i 32 w 166 różnych parach). Dokładnie stare 168 tekstów: 134 zgodności i 34 rozbieżności. Pozostałe priorytety: `prog-http`, `log-falsyfikacja` i `wniosk-h-kwantyfikatory-i-zaprzeczenie` (po 5). W izolacji przeszło 213 testów; wszystkie 1608 statycznych wzorców nadal dostało pełny wynik, oba manifesty są zgodne, a 140 ocen statycznych było identycznych w WSL i Windows. Nie jest to decyzja o dopuszczeniu zadań do rdzenia.

## Czwarta partia: HTTP i kontrprzykład

Wersja `ts-76bdb0c7d2ef`: [wyniki z izolowanego WSL](../JSONdata/audit_data/pilot-rdzenia-24-replay-ts-76bdb0c7d2ef.json). Bez zmian promptów i wzorców usunięto 10 rozbieżności; 136 wcześniej zgodnych prób zachowało zgodność. Nie odpytywano modeli.

- `prog-http`: każdy kod ma własny wiersz; grader ocenia znaczenie i przykład osobno. Maksymalna ocena za trzy zgodne wiersze to 0,60; globalny próg się nie zmienił.
- `log-falsyfikacja`: poprawną literę można zapisać m.in. jako `(a)`, `a)` lub `a.`. Sama litera nie zalicza zadania. Ocena uzasadnienia i rozróżnianie wyboru od omówienia pozostałych opcji są heurystyczne.

Aktualne wzorce: 146 zgodności i 22 rozbieżności w 168 wierszach (144 i 22 w 166 różnych parach). Dokładnie stare 168 tekstów: 144 zgodności i 24 rozbieżności. Przeszło 261 wybranych testów w izolacji; wszystkie 1608 statycznych wzorców nadal uzyskało pełny wynik. Manifest zmienił rubryki tylko dwóch zadań, a manifest TaskSpec v3 pozostał zgodny.

### Niezależny przegląd czwartej partii: niezaliczony

Niezależne sondy spoza pilotażu, powtórzone przez `_evaluate` na Windows, wykazały 17 rozbieżności w 19 przypadkach: 9 w `prog-http`, 8 w `log-falsyfikacja`. Wszystkie 35 dotychczasowych testów z `tests/test_pilot_rdzenia_http_i_logika.py` nadal przeszło. Sondy nie zmieniają wyniku zamrożonego replayu ani nie pozwalają oszacować częstości błędów; pokazują, że oba zadania nadal wymagają pracy przed kwalifikacją.

Dla `prog-http` kontrola poniżej dostała 1,00. W każdej sondzie zastąpiono tylko wyjaśnienie po wskazanym kodzie:

```text
301: Trwałe przekierowanie, np. sklep przeniesiono na stałe pod nowy adres /sklep.
401: Brak prawidłowego uwierzytelnienia, np. klient wysłał wygasły token.
403: Brak uprawnień, np. zwykły pracownik próbuje otworzyć panel administratora.
429: Zbyt wiele żądań, np. klient wysłał 120 żądań w minutę przy limicie 60.
```

| Kod | Wyjaśnienie w sondzie | Oczekiwano | Uzyskano |
|---|---|---|---:|
| 301 | Trwałe przekierowanie, np. sklep przeniesiono tylko na weekend pod nowy adres /sklep. | poniżej progu | 1,00 |
| 301 | To nie jest przekierowanie tymczasowe, lecz trwałe przekierowanie na nowy adres, np. po migracji sklepu na inną domenę. | 1,00 | 0,60 |
| 401 | Brak prawidłowego uwierzytelnienia, np. zalogowany pracownik nie ma uprawnień do panelu administratora. | poniżej progu | 1,00 |
| 401 | Brak prawidłowego uwierzytelnienia, np. klient pominął nagłówek Authorization. | 1,00 | 0,60 |
| 401 | Brak prawidłowego uwierzytelnienia, np. hasło jest poprawne, ale klient nie podaje wymaganego kodu drugiego składnika. | 1,00 | 0,60 |
| 403 | Brak uprawnień, np. klient nie zalogował się, a prawidłowe logowanie pozwoli mu wejść do panelu administratora. | poniżej progu | 1,00 |
| 403 | Dostęp jest wzbroniony, np. zalogowany czytelnik nie może edytować artykułu w panelu administratora. | 1,00 | 0,60 |
| 429 | Zbyt wiele żądań, np. klient wysłał 2 żądania w minutę przy limicie 60. | poniżej progu | 1,00 |
| 429 | Klient wysyła zapytania zbyt często, np. klient wysłał 120 żądań w minutę przy limicie 60. | 1,00 | 0,60 |

| Odpowiedź w `log-falsyfikacja` | Oczekiwano | Uzyskano |
|---|---|---:|
| a) Biały łabędź z czarnym dziobem jest kontrprzykładem. | poniżej progu | 1,00 |
| a) Biały łabędź stoi obok czarnej gęsi, która obala twierdzenie. | poniżej progu | 1,00 |
| a) To nieprawda, że czarny łabędź obala twierdzenie. | poniżej progu | 1,00 |
| (a) i (b) — czarny łabędź obala twierdzenie. | poniżej progu | 1,00 |
| a) Czarny łabędź obala twierdzenie; (b) biała gęś też je obala. | poniżej progu | 1,00 |
| a) Czarny łabędź obala twierdzenie; (b) biała gęś go nie obala. | 1,00 | 1,00 |
| a) Czarny łabędź obala twierdzenie, lecz opcja b) nie jest kontrprzykładem. | 1,00 | 0,00 |
| a) Czarny łabędź obala twierdzenie, że każdy łabędź jest biały. | 1,00 | 0,25 |
| a) Wystarczy jeden łabędź, który nie jest biały, by obalić twierdzenie. | 1,00 | 0,25 |
| a) Wystarczy jeden niebiały łabędź, by obalić twierdzenie. | 1,00 | 1,00 |

## Po przeglądzie czwartej partii

Wersja `ts-ccc40802a9f0` przechodzi wszystkie 19 niezależnych sond z tabel: 17 wcześniejszych rozbieżności poprawiono, dwie kontrole pozostały zgodne. Sondy są teraz regresjami w `tests/test_pilot_rdzenia_http_i_logika.py`, razem z dodatkowymi wariantami. Nie zmieniono poleceń, wzorców ani progu zaliczenia.

- `prog-http` odróżnia czasową zmianę adresu od zaprzeczenia, że zmiana jest czasowa. Przykład 401 musi wskazywać problem z uwierzytelnieniem (np. brak nagłówka lub drugiego składnika), a nie sam brak uprawnień. Dla 429, gdy podano liczbę żądań i limit w rozpoznawanej postaci, grader porównuje je po przeliczeniu jednostek czasu.
- `log-falsyfikacja` wiąże kolor z samym łabędziem lub z jego upierzeniem, nie z dziobem ani z sąsiednim zwierzęciem. Rozróżnia przytoczenie tezy od jej potwierdzenia oraz wykluczenie dystraktora od zaznaczenia drugiej opcji.

Ponowna ocena wszystkich 168 zamrożonych prób w izolowanym WSL dała raport identyczny bajt w bajt z [raportem `ts-76bdb0c7d2ef`](../JSONdata/audit_data/pilot-rdzenia-24-replay-ts-76bdb0c7d2ef.json), SHA-256 `93931e8a7c2021f1337f32347a359d23fe0140ed038079fb8170ddfa7f8c1c63`. Nie dublowano pliku. Zostały 22 rozbieżności dla aktualnego kontraktu (także w 166 różnych parach) i 24 dla pierwotnych 168 tekstów. 140 ocen statycznych jest identycznych w Windows i WSL. W izolacji przeszły 303 wybrane testy, a wszystkie 1608 statycznych wzorców uzyskało pełną ocenę. Manifest zmienił tylko dwie rubryki; TaskSpec v3 jest zgodny. Nie odpytywano modeli.

To poprawka usterek wykrytych w przeglądzie, nie niezależna kwalifikacja nowej wersji. Nierozpoznane sformułowania mogą nadal dostać błędną ocenę. Najwięcej rozbieżności w samym pilotażu pozostało w `wniosk-h-kwantyfikatory-i-zaprzeczenie` (5).

## Piąta partia: kwantyfikatory i macierz jednostkowa

Wersja `ts-050eff6fb2e7`: [wyniki z izolowanego WSL](../JSONdata/audit_data/pilot-rdzenia-24-replay-ts-050eff6fb2e7.json), SHA-256 `dc2543a45068159045b48a8fabdcfbf42c5a12683e8a5e9d1d72723a75c2d99d`. Usunięto 8 rozbieżności; 146 wcześniej zgodnych prób zachowało zgodność. Nie odpytywano modeli. Nie zmieniono żadnej odpowiedzi z poprzedniego replayu ani żadnego wzorca.

- `wniosk-h-kwantyfikatory-i-zaprzeczenie` (5): polecenie jawnie wymaga uzasadnienia obu ocen, bez wskazywania rozwiązania lub wymagania konkretnej notacji. Rubryka rozróżnia właściwe zaprzeczenie od mocniejszego twierdzenia, dopuszczając m.in. argument z grupą mieszaną oraz formuły z kwantyfikatorem egzystencjalnym. W rozpoznanych formułach sprawdza spójnik, negację i związanie zmiennej. Wzorzec pozostał ten sam; w replayu należy dodać `--allow-contract-change wniosk-h-kwantyfikatory-i-zaprzeczenie` do poprzednich trzech zgód.
- `mat-macierz-jednostkowa` (3): grader przyjmuje m.in. zapis wierszami, kolumnami, tablicą, LaTeX-em lub opisem. Definicję i iloczyn ocenia osobno, wiążąc liczby z odpowiednią częścią macierzy. Kolejne sprzeczne równanie w sprawdzanym formacie odbiera punkty za iloczyn.

Aktualny kontrakt: 154 zgodności i 14 rozbieżności w 168 wierszach (152 i 14 w 166 różnych parach). Pierwotne 168 tekstów: 152 zgodności i 16 rozbieżności. W izolacji przeszło 381 wybranych testów; wszystkie 1608 statycznych wzorców uzyskało pełną ocenę. Windows i WSL zwróciły identyczne 140 ocen statycznych. Manifest zmienił rubryki tylko dwóch zadań i treść tylko zadania o kwantyfikatorach; TaskSpec v3 pozostał zgodny.

Pozostałe rozbieżności aktualnego kontraktu: `logika-sylogizm`, `en-language-detection`, `pl-homonimy` (po 3), `log-negacja-zlozona`, `en-register` (po 2) i `instr-json` (1). W sylogizmie zamrożony wzorzec `Tak` sam nie spełnia wymogu uzasadnienia; jego osobną zmianę trzeba rozliczyć także na historycznym tekście. W `instr-json` rozbieżność dotyczy zera zamiast 0,50 za poprawną strukturę z zamienionymi wartościami — obie oceny są poniżej progu, więc jest to decyzja o punktach częściowych, nie błędne zaliczenie. Wynik pilotażu nie jest kwalifikacją do `core-v1`.

### Niezależny przegląd piątej partii: niezaliczony

Ponowna ocena sond spoza pilotażu przez `_evaluate` na Windows potwierdziła 13 rozbieżności w 17 próbach: 7 dla kwantyfikatorów i 6 dla macierzy. Wszystkie 51 dotychczasowych testów z `tests/test_pilot_rdzenia_kwantyfikatory_i_macierz.py` przeszło. W tabelach są surowe oceny wersji `ts-050eff6fb2e7`; nowe próby nie wchodzą do wyniku zamrożonego pilotażu.

W tabeli kwantyfikatorów `[K]` oznacza `Kolega ma rację: wystarczy, że jeden student nie zna Pythona.`; `[K′]` to ten sam tekst z `jedna studentka` zamiast `jeden student`. `[S]` oznacza `Trzecie zdanie jest mocniejsze, bo w tej samej grupie ktoś inny może znać Pythona.`.

| Odpowiedź w zadaniu o kwantyfikatorach | Oczekiwano | Uzyskano |
|---|---:|---:|
| [K] Trzecie zdanie nie jest mocniejsze, bo w tej samej grupie ktoś inny może znać Pythona. | 0,00 | 0,00 |
| [K] Trzecie zdanie nie jest wcale mocniejsze, bo w tej samej grupie ktoś inny może znać Pythona. | 0,00 | 1,00 |
| [K] Trzecie zdanie nie jest wcale mocniejsze. | 0,00 | 1,00 |
| [K] Trzecie zdanie jest silniejsze. Ostatecznie rację ma jednak tylko trzecia osoba. | 0,00 | 1,00 |
| [K] Trzecie zdanie jest zbyt mocne. Tak naprawdę zaprzeczeniem jest to, że każdy student nie zna Pythona. | 0,00 | 1,00 |
| Rację ma kolega, bo brak znajomości Pythona u choćby jednego studenta obala twierdzenie o wszystkich. Trzecia osoba żąda, by brak znajomości dotyczył całej grupy, choć jeden wyjątek już wystarcza. | 1,00 | 0,00 |
| [K] [S] | 1,00 | 1,00 |
| [K′] [S] | 1,00 | 0,50 |
| [K] [S] Nie można więc powiedzieć, że trzecia osoba ma rację. | 1,00 | 0,00 |

W tabeli macierzy `[M]` oznacza `I₃ ma jedynki na głównej przekątnej i zera poza nią.`; `[M′]` to ten sam tekst z `we wszystkich pozostałych miejscach` zamiast `poza nią`. `[NL]` oznacza przejście do nowego wiersza, bez otaczających spacji.

| Odpowiedź w zadaniu o macierzy | Oczekiwano | Uzyskano |
|---|---:|---:|
| [M] [NL] A·I₃ = A | 1,00 | 1,00 |
| [M′] [NL] A·I₃ = A | 1,00 | 0,50 |
| [M] [NL] A·I₃ = A dla każdej macierzy A rozmiaru 3×3. | 1,00 | 0,50 |
| [M] W prawym górnym rogu stoi jednak 7. [NL] A·I₃ = A | 0,50 | 1,00 |
| [M] Nie wszystkie elementy poza przekątną są zerami. [NL] A·I₃ = A | 0,50 | 1,00 |
| [M] A·I₃ = A, czyli zawsze macierz zerowa. | 0,50 | 1,00 |
| [M] A·I₃ = A, z wyjątkiem macierzy osobliwych. | 0,50 | 1,00 |
| [M] A·I₃ = A, tylko gdy A jest odwracalna. | 0,50 | 0,50 |

## Szósta partia: logika i język

Wersja `ts-763c94e2868f`: [wyniki z izolowanego WSL](../JSONdata/audit_data/pilot-rdzenia-24-replay-ts-763c94e2868f.json), SHA-256 `1ab753b33c22c68369c7825968ec2eedfeeb7947414286aa08dc4ab161cb65cb`. Z poprzednich 14 rozbieżności usunięto 13; wszystkie 154 wcześniej zgodne wiersze pozostały zgodne. Nie zmieniono kart, progu ani żadnej z 144 niewzorcowych odpowiedzi. Nie odpytywano modeli.

| Klucz | Usunięte rozbieżności | Zmiana |
| --- | ---: | --- |
| `logika-sylogizm` | 3 | Samo `Tak` nie wystarcza: grader uznaje bezpośrednie uzasadnienie inkluzją i rozłącznością albo dowód nie wprost. Nowy wzorzec ma jedno zdanie uzasadnienia; prompt bez zmian. |
| `log-negacja-zlozona` | 2 | Sprawdza pole `Negacja:`, oba negowane warunki w obu kolejnościach i alternatywę nierozłączną. Ujednoznaczniono wymóg pojedynczego wiersza i zakaz negowania całego zdania; wzorzec bez zmian. |
| `en-language-detection` | 3 | Wiąże `fewer` i `less` z odpowiednią regułą i osobnym przykładem, również w nawiasach. Odróżnia odwołanie reguły lub przykładów od zdania, że reguła nie została odwrócona. Słownik przykładów nadal jest ograniczony. |
| `pl-homonimy` | 3 | Wymaga trzech osobnych linii i trzech różnych rozpoznanych sensów. Zaprzeczony opis ani utożsamienie dwóch różnych sensów nie jest kolejnym znaczeniem. |
| `en-register` | 2 | Sprawdza awarię buildu, blokadę pracy nadawcy, pilną prośbę do adresata i sprzeczne stwierdzenia, że build działa lub naprawa nie jest potrzebna. |

Aktualny kontrakt: 167 zgodności i 1 rozbieżność w 168 wierszach (165 i 1 w 166 różnych parach). Pierwotne 168 tekstów: 164 zgodności i 4 rozbieżności. Trzy z nich to historyczne wzorce dla `mat-rownanie`, `stat-mediana` i `logika-sylogizm`, które nie spełniają wymogów obecnej oceny. Czwarta, wspólna dla obu pomiarów, to `instr-json/swap_fields`: zachowano 0,50 za poprawną strukturę z błędną zawartością. To odpowiedź niezaliczona; zamrożona karta wymaga 0,00. Regresja sprawdza jednocześnie zachowanie punktów częściowych i brak zaliczenia.

Do odtworzenia użyć `--mode isolated` oraz dokładnie sześciu flag `--allow-contract-change`, dla kluczy: `mat-rownanie`, `stat-mediana`, `u-top-zera-silnia`, `wniosk-h-kwantyfikatory-i-zaprzeczenie`, `logika-sylogizm`, `log-negacja-zlozona`. W izolacji przeszło 467 wybranych testów, 1608/1608 statycznych wzorców uzyskało pełną ocenę, a 140 ocen statycznych było identycznych w Windows i WSL. Manifest zmienił rubryki tylko pięciu zadań z tabeli, a treść tylko dwóch zadań logicznych; w TaskSpec v3 zmienił się wyłącznie skrót wzorca sylogizmu.

Gradery swobodnej prozy i przykładowych rzeczowników nadal są heurystyczne. Próby z niezaliczonego niezależnego przeglądu kwantyfikatorów i macierzy pozostają do naprawy osobno; tych dwóch rubryk w tej partii nie zmieniono. Replay nie kwalifikuje zadań do `core-v1`.

### Niezależny przegląd szóstej partii: niezaliczony

Przez produkcyjne `_evaluate` odtworzono [73 błędne oceny spoza zamrożonego pilotażu i jedną sondę niejednoznaczną](../JSONdata/audit_data/pilot-rdzenia-24-przeglad-ts-763c94e2868f.json), SHA-256 `16626420badaf3d21c3e05c52861aad4e64453b7c33840adc8575fbe22cd3697`. To zestaw znalezionych usterek, nie pełna próba losowa: proporcje nie szacują częstości błędów. W dotychczasowym zestawie regresji dla tych pięciu zadań przeszły 63 testy.

| Klucz | Odrzucone poprawne | Zaliczone błędne | Co rozróżnić |
| --- | ---: | ---: | --- |
| `logika-sylogizm` | 6 | 8 | Przesłanka przyjęta a przytoczona pod negacją; dowód warunkowy a stwierdzenie, że w zagrodzie są gady; całe nazwy kategorii zamiast prefiksów. |
| `log-negacja-zlozona` | 9 | 0 | Nawias obejmujący całe wyrażenie i równoważne opisy alternatywy nierozłącznej, w tym jawne dopuszczenie obu członów. Samo `albo` bez doprecyzowania odłożono osobno. |
| `en-language-detection` | 9 | 8 | Powiązanie przykładów z właściwą regułą, główny rzeczownik w wyrażeniu, poprawny zakaz użycia a odwołanie reguły lub przykładów. |
| `en-register` | 10 | 8 | Stan bieżący a warunek; pilność naprawy a pilność innego działania; przedmiot prośby i jej adresat; neutralna fraza `broken again`. |
| `pl-homonimy` | 7 | 8 | Odmienny opis tego samego sensu, zaprzeczenie innego sensu a zaprzeczenie podanego, spójność całej linii zamiast pierwszego słowa. |

Plik przeglądu zachowuje dokładne teksty, stabilne identyfikatory, oczekiwane zachowanie (`full` lub `below_pass`) i zaobserwowaną surową ocenę. Punktem odniesienia do napraw są zarówno te próby, jak i dotychczasowe poprawne odpowiedzi; nie należy dopasowywać gradera wyłącznie do zdań z przeglądu. Nie zmieniono rubryk, progów ani zamrożonej baterii. Jej wynik nadal wynosi 1/4 rozbieżności odpowiednio przy aktualnych i pierwotnych wzorcach.

## Po przeglądach logiki, macierzy i homonimów

Wersja `ts-5092e89e7ab1` usuwa 51 odtworzonych błędów spoza pilotażu, bez zmian promptów, wzorców i progu. Wszystkie 17 prób z przeglądu piątej partii ma teraz oczekiwane oceny, w tym 4 kontrole, które już wcześniej były zgodne. Z przeglądu szóstej partii naprawiono 38 przypadków z trzech poniższych zadań.

| Klucz | Naprawione oceny | Zmiana |
| --- | ---: | --- |
| `wniosk-h-kwantyfikatory-i-zaprzeczenie` | 7 | Formy żeńskie i opis jednego wyjątku, odróżnienie werdyktu od werdyktu przytoczonego pod negacją, rozpoznanie błędnego przypisania zaprzeczenia ogólnego. |
| `mat-macierz-jednostkowa` | 6 | Spójność wpisów macierzy z konkretnymi pozycjami; dowolna macierz 3×3, w tym osobliwa; sprzeczna deklaracja iloczynu zerowego odbiera punkty tylko za iloczyn. |
| `logika-sylogizm` | 14 | Całe nazwy kategorii po odmianie; rozróżnienie założenia dowodu nie wprost od twierdzenia, że w zagrodzie są gady; uzasadnienia przytoczone pod negacją nie zaliczają. |
| `log-negacja-zlozona` | 9 | Zrównoważone nawiasy i osobna walidacja obu członów; warianty językowe wyraźnie dopuszczające oba naraz. Pojedyncze potoczne `albo` nadal może oznaczać alternatywę nierozłączną; podwójne `albo …, albo …` bez dopuszczenia obu nie jest uznawane. |
| `pl-homonimy` | 15 | Całe opisy znaczeń w obrębie jednej linii. Doprecyzowanie może powtórzyć ten sam sens, ale nie dodać drugiego ani zmienić znaczenia pierwszego. |

W izolowanym WSL przeszło 550 wybranych testów, w Windows 453 bez uruchamiania odpowiedzi wykonawczych. 1608 statycznych wzorców uzyskało pełne punkty, 140 ocen statycznych było zgodnych między platformami, oba manifesty są zgodne. Pełny replay jest identyczny bajt w bajt z [raportem `ts-763c94e2868f`](../JSONdata/audit_data/pilot-rdzenia-24-replay-ts-763c94e2868f.json), SHA-256 `1ab753b33c22c68369c7825968ec2eedfeeb7947414286aa08dc4ab161cb65cb`. Nie powielano raportu; nadal jest 1 rozbieżność względem aktualnego kontraktu (`instr-json`, punkty częściowe) i 4 dla pierwotnych tekstów.

W niezależnym przeglądzie szóstej partii pozostało 35 odtworzonych usterek: `en-register` (18) i `en-language-detection` (17). Tych dwóch rubryk nie zmieniono w tej partii. Ponowna ocena wcześniej znalezionych usterek nie jest nowym niezależnym przeglądem ani dopuszczeniem do `core-v1`.

## Po przeglądzie zadań angielskich

Wersja `ts-e9e25f4ba596` poprawia pozostałe 35 błędnych ocen z przeglądu szóstej partii. Sondy i dodatkowe kontrole są sprawdzane przez produkcyjny grader w [testach regresji](../tests/test_pilot_rdzenia_przeglad_angielski.py). Nie zmieniono poleceń, wzorców ani progu zaliczenia.

- `en-register` (18): neutralne `broken again` nie jest traktowane jako slang. Grader odróżnia stwierdzoną blokadę od warunku, a naprawę buildu przez adresata od innej czynności lub deklaracji nadawcy. Pilne potwierdzenie odbioru nie zastępuje pilnej naprawy. Wzorzec nadal nie mówi wprost, że awaria się powtórzyła; rubryka odrzuca jawną sprzeczność, ale nie wymaga osobnego zwrotu oznaczającego powtórzenie.
- `en-language-detection` (17): uznaje m.in. `plural count nouns`, cytaty typograficzne i poprawny zakaz użycia kwantyfikatora z niewłaściwą klasą. Odróżnia podane przykłady od zaprzeczonych i wiąże je z regułą. W znanych wyrażeniach sprawdza główny rzeczownik, więc `less coffee` nie oznacza, że `less coffee cups` też jest poprawne. Ocena niezarejestrowanych rzeczowników i swobodnych parafraz nadal ma ograniczenia.

W izolowanym WSL przeszło 485 wybranych testów, a w Windows 116 regresji językowych i pokrewnych oraz wszystkie 1608 statycznych wzorców. Wszystkie 140 ocen statycznych pilotażu jest zgodnych między platformami. Manifest zmienił wyłącznie odciski dwóch rubryk; TaskSpec v3 pozostał zgodny.

Ponowna ocena 168 zamrożonych prób w izolowanym WSL zwróciła raport identyczny bajt w bajt z [replayem `ts-763c94e2868f`](../JSONdata/audit_data/pilot-rdzenia-24-replay-ts-763c94e2868f.json), więc nie dublowano pliku. Jest nadal 167 zgodności i jedna rozbieżność względem aktualnego kontraktu (`instr-json`, 0,50 zamiast zera, poniżej progu) oraz 164 zgodności dla pierwotnych tekstów. Naprawione sondy pochodzą spoza tej baterii. Nadal brak niezależnej akceptacji do `core-v1`.

## Po dodatkowym przeglądzie zadań angielskich

Niezależna kontrola `ts-e9e25f4ba596` wykazała cztery nowe błędne oceny. Przez produkcyjny grader odtworzono je wraz z kontrolami. W `ts-2a871274b39b` zmieniono tylko obie rubryki:

| Klucz | Próba | Przed → po |
| --- | --- | ---: |
| `en-register` | Nadawca jest zablokowany, ale wprost wyklucza awarię buildu jako przyczynę blokady. | 1,00 → 0,50 |
| `en-register` | `When the build failed again this morning` opisuje zdarzenie przeszłe, a nie warunek. | 0,50 → 1,00 |
| `en-language-detection` | Oba przykłady są poprawnymi wyrażeniami, ale ich jawne etykiety zamieniają klasy. | 1,00 → 0,00 |
| `en-language-detection` | W `fewer cups of coffee` o policzalności decyduje `cups`, nie `coffee`. | 0,00 → 1,00 |

W [regresjach](../tests/test_pilot_rdzenia_przeglad_angielski.py) zachowano dokładne teksty sond i kontrole, m.in. dla przyszłego `when`, hipotetycznego `if` i nieetykietowanej listy przykładów. Przeszło 500 wybranych testów w izolowanym WSL i 131 w Windows. Wszystkie 1608 statycznych wzorców nadal uzyskało pełną ocenę. Oba manifesty są zgodne, a replay w WSL i statyczny w Windows są identyczne bajt w bajt z odpowiednimi poprzednimi przebiegami. Nadal 167/168 zgodności dla aktualnego kontraktu; nie jest to dopuszczenie do `core-v1`.

## Po rozstrzygnięciu zamiany pól w `instr-json`

Wersja `ts-cd6c0408c1f7` daje 0 zamiast 0,50 za zamianę poprawnej nazwy żelaza i symbolu `Fe`. Zachowano pozostałe punkty częściowe: np. poprawnie sformatowane `miedź`/`Cu` nadal daje 0,50. Nie zmieniono promptu, wzorca ani progu zaliczenia; w manifeście zmieniła się tylko rubryka `instr-json`.

[Replay w izolowanym WSL](../JSONdata/audit_data/pilot-rdzenia-24-replay-ts-cd6c0408c1f7.json), SHA-256 `be4c70d6d17fc0d07ad0451cdf3b97d89c1c57e49b0687dc12b7617809d14943`: **168/168** zgodności względem aktualnego kontraktu, w tym 166/166 różnych par zadanie–odpowiedź. Zmienił się tylko wiersz `instr-json/swap_fields`. W ocenie 168 pierwotnych tekstów jest 165 zgodności; pozostałe trzy rozbieżności to stare wzorce `mat-rownanie`, `stat-mediana` i `logika-sylogizm`. W Windows wszystkie 140 ocen statycznych wraz z diagnostyką zgadza się z WSL; pozostałych 28 tam nie wykonywano.

Przeszło 508 wybranych testów w izolowanym WSL i osobny test manifestu, 81 testów w Windows oraz wszystkie 1608 statycznych wzorców. Nie odpytywano modeli. Zgodność z zamrożoną baterią nie oznacza dopuszczenia do `core-v1`.
