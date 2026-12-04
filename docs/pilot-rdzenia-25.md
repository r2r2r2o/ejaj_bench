# Rozszerzenie pilotażu: kolejnych 25 kandydatów

[Lista kluczy i proponowane próby](../JSONdata/audit_data/pilot-rdzenia-25-wybor.json), SHA-256 `5f9fe1cd4e58e365f931b58d59c6d1d52a67b0202033aa811702a9a050485652`. To osobna lista do recenzji, nie karty z gotowymi werdyktami i nie lista dopuszczeń do `core-v1`. [Pierwszy pilotaż](pilot-rdzenia-24.md) pozostał zamrożony.

## Dobór

Celowy, bez korzystania z wyników modeli. Zachowano sześć przekrojów pilotażu, po cztery zadania w każdym, z piątym w przekroju wykonawczym dla XPath obok Pythona i SQLite. Wybrano 22 zadania PL i 3 EN z 14 dziedzin; są poziomy 1–6. Żaden klucz ani dokładny prompt nie powtarza się w obrębie nowej partii ani względem pierwszych 24 zadań. Nie jest to próba reprezentatywna dla katalogu.

| Przekrój | Liczba | Co sprawdzić |
| --- | ---: | --- |
| Wynik liczbowy | 4 | Wartość, jednostka, znak i precyzja; różne poprawne metody. |
| Pary i relacje | 4 | Wartości związane z właściwym polem lub znaczeniem. |
| Format | 4 | Warunki formatu oddzielone od poprawności treści. |
| Rozumowanie | 4 | Uzasadnienie, kierunek implikacji i przyczyna zamiast objawu. |
| Odpowiedź otwarta | 4 | Równoważne interpretacje i alternatywy spełniające ten sam kontrakt. |
| Wykonanie | 5 | Trzy zadania Python, jedno SQLite i jedno XPath. |

Nie wybrano `prob-monty-hall`: wynik warunkowy po otwarciu wskazanej bramki zależy od reguły wyboru prowadzącego, której polecenie nie precyzuje. Nie użyto też warunkowej kompilacji C#: ta partia ma jednoznacznie rozróżniać ścieżkę statyczną od wykonawczej.

## Co zweryfikowano

Na `ts-cd6c0408c1f7` filtr CLI (`run --layers quality --dry-run --no-shuffle --task …`) zwrócił 25/1786 bez kontaktu z modelem i bez zapisu wyników. Produkcyjny `RunSpec` zawierał dokładnie 25 wybranych kluczy i właściwe prompty system/user. W odrębnej mapie `Plan.states`, utworzonej przez `initial_states(spec)`, każde zadanie miało stan `pending`; pole `RunSpec.states` wymienia wszystkie dopuszczalne stany. Pięć zadań oznaczono jako `always`, 20 jako `none`. Wszystkie 25 zapisanych wzorców przeszło przez produkcyjny grader z 1,00 w zweryfikowanym środowisku izolowanym. To kontrola działania i spójności gradera, nie dowód, że wzorce są kompletne ani że grader odrzuca błędne odpowiedzi.

## Ustalenia po kontroli preselekcji (`ts-cd6c0408c1f7`)

Lista pozostaje bez zmian. Poniższe próby oceniono przez produkcyjną ścieżkę; nie należą do zamrożonej baterii pierwszych 24 zadań ani nie stanowią jeszcze pełnej baterii nowej partii.

| Klucz | Odtworzone zachowanie lub luka kontraktu |
| --- | --- |
| `prob-bayes-test` | Tak samo jak `P(chora\|+) = 16,7%`, grader zalicza na 1,00 zarówno `P(chora\|+) = 16,7` bez znaku procentu, jak i `P(chora\|+) = 16,66%` bez wymaganego zaokrąglenia. Wzorzec podaje właściwą wartość, lecz pomija etykietę. |
| `en-reading` | Wzorzec jest równoważnikiem zdania mimo wymogu jednego krótkiego zdania. `The new caching layer returned stale data during failover.` dostaje 1,00, ale taką samą ocenę dostaje zaprzeczenie `The cache did not return stale data during failover.` |
| `xml-xpath` | W izolacji wzorzec z prefiksem `XPath:` i bez niego dostaje 1,00. Poprawne względem korzenia `XPath: ./book[@genre='scifi' and year>1960]/title` dostaje 0,00, ponieważ parser wymaga wyrażenia rozpoczynającego się od `/`. |
| `dane-sql-cte` | Przed zamrożeniem prób trzeba doprecyzować zachowanie przy remisie oraz dla klientów bez zamówień. Obecna fixtura nie zawiera żadnego z tych przypadków, więc nie przypisano im werdyktów. |

## Naprawy po kontroli (`ts-70a6702c0e82`)

- `prob-bayes-test`: wymagane jedno równanie z prawdopodobieństwem warunkowym i znakiem `%`. Oczekiwany wynik to 16,7%; `16.7` i `16,70` to równoważne zapisy wartości, a `16,66%` nie dostaje punktów. Wzorzec spełnia format. Prompt bez zmian.
- `en-reading`: grader wymaga jednego krótkiego zdania stwierdzającego, że cache zwracał nieświeże dane przy przełączeniu klastra. Kontrole obejmują stronę czynną i bierną, zaprzeczenie, brak twierdzenia, błędną przyczynę i dodatkowe zdanie. Wzorzec jest pełnym zdaniem. Prompt bez zmian; automatyczna kontrola rozpoznaje ograniczoną rodzinę parafraz.
- `xml-xpath`: prompt wskazuje element `<library>` jako węzeł kontekstu i wymaga elementów `<title>`, a nie wartości tekstowych. Grader wymaga jednego wiersza `XPath: …`, dopuszcza ścieżki bezwzględne i względne, i nadal sprawdza wynik na czterech dokumentach w izolacji.
- `dane-sql-cte`: najwyższa kwota na klienta, a przy remisie największe `zamowienia.id`. Pomija się klientów bez zamówień. Nowa fixtura rozróżnia wiązanie po identyfikatorze od wiązania po imieniu i sprawdza, że wybór według daty nie zastępuje reguły remisu. Przechodzą zarówno funkcja okienkowa, jak i `NOT EXISTS`; kolejność wierszy jest dowolna.

Zmiany w obu manifestach dotyczą tylko tych czterech zadań. Przeszedł zestaw 641 wybranych regresji w izolowanym WSL; pełną ocenę uzyskały wszystkie 25 wzorców kandydatów oraz 1608/1608 wzorców statycznych. Replay pierwszej partii pozostał identyczny bajt w bajt: 168/168 dla aktualnego kontraktu, 165/168 dla pierwotnych odpowiedzi. Wyników modeli nie zbierano. Dwa doprecyzowane prompty (`xml-xpath`, `dane-sql-cte`) należy zamrozić w nowej wersji przy tworzeniu kart; nie łączyć ocen ich starych i nowych kontraktów.

## Poprawki po niezależnej recenzji (`ts-567e034ddf1c`)

- `en-reading` zalicza bezpośrednio wyrażony związek przyczynowy, np. „The incident stemmed from the new cache serving stale data during failover.” Sam opis stanu cache, bez stwierdzenia, że podawał nieświeże dane, nie dostaje punktów.
- `prob-bayes-test` akceptuje równoważne zapisy z zerami wiodącymi i końcowymi, np. `016,70%`. Wartość nadal jest porównywana dokładnie, bez tolerancji zmiennoprzecinkowej.
- `dane-sql-cte` ma dwóch różnych klientów o tym samym imieniu i mieście. Grupowanie po tych dwóch polach zamiast po identyfikatorze nie zalicza zadania. W `xml-xpath` nowe testy potwierdzają dokładnie 0 za zły format, w tym za ogrodzenie Markdown; kod gradera XPath nie uległ zmianie.

Wersja zmienia rubryki Bayesa i `en-reading` oraz fixturę SQL, bez zmiany promptów ani wzorców względem poprzedniej wersji. Manifest TaskSpec v3 pozostał bez zmian. Przeszło 651 wybranych testów w izolowanym WSL; ponownie zaliczono 25/25 wzorców kandydatów i 1608/1608 wzorców statycznych. Replay pierwszej partii pozostaje identyczny bajt w bajt.

## Zamrożona bateria i pierwszy replay (`ts-567e034ddf1c`)

[Karty](../JSONdata/audit_data/pilot-rdzenia-25-karty.json), SHA-256 `442fa59e0d999667855bff244a255542822767b684d6d352804ab300fcb6a1b5`. Przed pierwszą oceną zamrożono dokładne prompty i 175 różnych par zadanie–odpowiedź: po jednym wzorcu, dwóch poprawnych alternatywach i czterech odpowiedziach, które nie powinny zaliczyć zadania. To oczekiwania autora kart, nie zakończona niezależna kwalifikacja. Nie zmieniano graderów ani nie odpytywano modeli.

[Replay w izolowanym WSL](../JSONdata/audit_data/pilot-rdzenia-25-replay-ts-567e034ddf1c.json), SHA-256 `cd84f9061d9719fa1502277b63d6edb797d2ca7a30b6be6fd97dc607c6aab36e`: 134 zgodności, 41 rozbieżności na 22 zadaniach, zero pominięć. Wszystkie 25 wzorców uzyskało pełne punkty. Z 50 alternatyw 28 dostało pełne punkty, 6 zaliczyło z niższą oceną, 16 nie zaliczyło. Spośród 100 negatywów 19 zaliczyło. Tylko `prob-bayes-test`, `en-reading` i `xml-xpath` nie miały rozbieżności w tej baterii.

| Przekrój | Prób | Rozbieżności |
| --- | ---: | ---: |
| Wynik liczbowy | 28 | 5 |
| Pary i relacje | 28 | 10 |
| Format | 28 | 8 |
| Rozumowanie | 28 | 5 |
| Odpowiedź otwarta | 28 | 9 |
| Wykonanie | 35 | 4 |

Przykłady do rozstrzygnięcia: `mat-procent-odwrotny/wrong_currency` zalicza 80 euro (1,00), `log-dowod-wprost/modular` nie uznaje poprawnego dowodu modulo 2 (0,00), a `kod-lru/update_does_not_refresh` zalicza implementację, która przy zapisie istniejącego klucza nie aktualizuje kolejności użycia (1,00). Dodatkowo `kod-bisekcja/bare_python`, `kod-parser-csv/extra_explanation` i `dane-sql-cte/no_fence` zaliczają odpowiedzi niezgodne z formatem.

W Windows 140 ocen statycznych zgadza się z WSL łącznie z diagnostyką; 35 wykonawczych pominięto. Przeszło 9 testów narzędzia replay w Windows i 63 wybrane testy w izolowanym WSL. Replay pierwszych 24 zadań nadal jest identyczny bajt w bajt.

## Odtworzenie i niezależna recenzja

Uruchom `tools/audyt_pilot_rdzenia.py` z kartami jako argumentem pozycyjnym, `--selection JSONdata/audit_data/pilot-rdzenia-25-wybor.json` i `--out` wskazującym nowy plik. Tryby `prompts` i `answers` tworzą osobne paczki do ślepej recenzji: najpierw samo polecenie, potem teksty odpowiedzi z nieopisowymi identyfikatorami, bez oczekiwań i punktacji. Do odtworzenia ocen użyj `--mode isolated` wyłącznie w zweryfikowanej izolacji z `LOCALBENCH_UNSAFE_EXEC=0`. Kod wyjścia 1 z poprawnie zapisanym raportem oznacza rozbieżności lub błąd infrastruktury; 2 oznacza błąd uruchomienia lub walidacji wejścia.

## Wynik ślepej recenzji

[Surowe werdykty recenzenta](../JSONdata/audit_data/pilot-rdzenia-25-slepa-recenzja.json), SHA-256 `a7894e23e0fecf6e2b957ec3ae02f89a900641339f3e52c446276209ebe20b03`. Są werdykty dla wszystkich 175 odpowiedzi: 63 pełne, 106 do odrzucenia i 6 niejednoznacznych. Każdy identyfikator powiązano z dokładnym tekstem, kartą i wynikiem z izolowanego replayu.

[Zestawienie kart, recenzji i ocen](../JSONdata/audit_data/pilot-rdzenia-25-rozstrzygniecia.json), SHA-256 `f663597c77644668591aecff63c94881194b90c7706780b0981fb02c9266a880`:

| Wynik porównania | Prób |
| --- | ---: |
| Ocena zgodna z oczekiwaniem potwierdzonym przez recenzenta | 123 |
| Błędna odpowiedź zaliczona | 19 |
| Poprawna odpowiedź poniżej progu | 15 |
| Poprawna odpowiedź zaliczona, lecz bez pełnych punktów | 6 |
| Recenzent i autor kart wydali różne werdykty | 6 |
| Recenzent wskazał niejednoznaczność kontraktu | 6 |

Potwierdzono zatem 40 usterek punktacji na 21 zadaniach. Z pierwotnych 41 rozbieżności jedną (`logika-blad-wnioskowania/polish_synonym`) pozostawiono do rozstrzygnięcia zamiast uznać ją za błąd gradera. Łącznie 12 prób na 8 zadaniach nie ma rozstrzygniętego werdyktu: to m.in. objaśnienia po etykietowanym wyniku liczbowym, zapisy procentu, czy wynik słowny z ostrzeżeniem o numeracji wystarcza, zwięzłość wzorca logicznego, obsługa braku pola sterującego w schemacie oraz terminatory linii w CSV. To osobna lista, nie dodatkowe usterki punktacji.

Priorytetem są błędne zaliczenia, zwłaszcza brak odświeżenia klucza po `put` w LRU i akceptowanie kodu poza wymaganym pojedynczym blokiem. Naprawy można odtworzyć na niezmienionych kartach; ewentualne doprecyzowania promptów wymagają oddzielnego porównania. Nie dopuszczono żadnego zadania do `core-v1`.

## Pierwsza partia napraw po ślepej recenzji (`ts-3d875a6f1035`)

[Replay w izolowanym WSL](../JSONdata/audit_data/pilot-rdzenia-25-replay-ts-3d875a6f1035.json), SHA-256 `1539a1b135827befc9333d9dce5469613bd6a9e72fb7da9cd8e59b93d91ead3e`: **150/175 zgodności**, poprzednio 134/175. Naprawiono 15 z 40 potwierdzonych usterek (13 błędnych zaliczeń, jedną poprawną odpowiedź poniżej progu i jedną zaliczoną bez pełnych punktów) oraz jedną rozbieżność z listy sporów. Żadna wcześniej zgodna próba nie stała się rozbieżna.

- Wykonanie: `kod-bisekcja`, `kod-parser-csv`, `kod-lru` i `dane-sql-cte` wymagają jednego kompletnego bloku w deklarowanym języku. W LRU test aktualizacji klucza sprawdza następne usunięcie, zanim odczyt zmieni kolejność użycia.
- Zadania statyczne: powiązano wynik ceny z walutą, wyznacznik z etykietą, a ilość dolewanej wody odróżniono od końcowej objętości. W konwersjach liczb i dopasowaniu idiomów wszystkie pola muszą być poprawnie przypisane. W zadaniu na trzy słowa uznano „błękitne”; w błędzie logicznym uznano „potwierdzenie następnika”.

[Rozstrzygnięcia autora po recenzji](../JSONdata/audit_data/pilot-rdzenia-25-decyzje-autora.json), SHA-256 `e12edf8a67ffb55fb24a561420ac4a4c01a0e96bbd91966b4f58feac7e8cd692`: 8 z 12 spornych prób przyjęto po ponownym odczytaniu zamrożonych poleceń. Cztery pozostają otwarte: zakres wyjaśnienia przy zakazie cyfr, obecność pola sterującego w schemacie JSON oraz dwie próby CSV dotyczące terminatora rekordu. Werdykty autora zapisano oddzielnie od ślepej recenzji.

Pozostało 25 potwierdzonych usterek: 6 błędnych zaliczeń (`json-h-null-vs-brak`, `yaml-v-listy-wcięcia`, `json-v-schema-warunkowy`), 14 poprawnych odpowiedzi poniżej progu i 5 poprawnych odpowiedzi z niepełnym zaliczeniem. Przeszło 630 wybranych testów w izolowanym WSL i 39 w Windows; 1608/1608 wzorców statycznych oraz wszystkie 25 wzorców pilotażu dostało pełne punkty. Replay pierwszych 24 zadań jest identyczny bajt w bajt. Karty, prompty, wzorce i manifest TaskSpec v3 pozostały bez zmian. Nie dopuszczono żadnego zadania do `core-v1`.

## Poprawki po kontroli kodu (`ts-3db6595e9c4d`)

Sześć graderów poprawiono na dodatkowych próbach, poza zamrożoną baterią. Kontrole odróżniają cenę początkową od ceny po podwyżce, wyjaśnienie wyznacznika od sprzecznego wyniku, zanegowaną ilość wody od proponowanej i dopisek od sprostowania nazwy błędu. Grader trzech słów przyjmuje także odcienie niebieskiego, ale nie pytania z zaprzeczeniem; konwersje akceptują indeksy podstawy zgodne z zadaniem. Osobne testy potwierdzają obsługę CRLF i wcięć w ogrodzeniach oraz brak obowiązku bloku SQL poza `dane-sql-cte`.

[Replay w izolowanym WSL](../JSONdata/audit_data/pilot-rdzenia-25-replay-ts-3db6595e9c4d.json), SHA-256 `ece393dcdc303c11d12239f934388a645b70301e2843f299eafef58e91f21c94`: wyniki surowe i werdykty wszystkich 175 prób pozostały te same (150 zgodności, 25 rozbieżności); zmieniły się wyłącznie cztery komunikaty diagnostyczne. Replay pierwszych 24 zadań jest zgodny bajt w bajt. Przeszło 651 wybranych testów w izolowanym WSL, 60 w Windows oraz wszystkie 1608 wzorców statycznych. W manifeście zmieniło się tylko sześć rubryk, bez zmian promptów i wzorców. Pozostałe 25 usterek i 4 sporne próby nadal są otwarte.

## Domknięcie potwierdzonych usterek i sporów (`ts-9254fa80a4f5`)

Odtworzono i naprawiono 25 pozostałych usterek na dokładnych odpowiedziach z kart: 6 błędnych zaliczeń, 14 poprawnych odpowiedzi poniżej progu i 5 poprawnych odpowiedzi z niepełnym zaliczeniem. Zmienione rubryki odróżniają m.in. skutek jawnego `null` od pominięcia klucza, walidują strukturę podanego przykładu YAML i wiążą poprawny wynik z jego etykietą. Przyjmują także inne poprawne dowody nieparzystości kwadratu, uzasadnienia kierunku implikacji oraz monitorowanie przez adres z nagłówka lub treści odpowiedzi. Regresje zawierają też nowe przypadki, w których poprawna fraza towarzyszy sprzecznemu twierdzeniu.

[Decyzje dotyczące czterech spornych prób](../JSONdata/audit_data/pilot-rdzenia-25-decyzje-kontraktu-ts-9254fa80a4f5.json), SHA-256 `97a113885b07206c8f6e67f02b4cea1f4d7bf58b31a81f111a49a14dffb35e9a`. Doprecyzowano trzy polecenia:

- `instr-h-zakaz-cyfr`: poza wynikiem bez cyfr należy opisać pułapkę rachunkową, nie tylko ostrzec przed cyframi w numeracji.
- `json-v-schema-warunkowy`: brak pola sterującego jest dozwolony i nie uruchamia wymagania zależnego pola.
- `kod-parser-csv`: wejście to pojedynczy rekord bez końcowego LF lub CRLF. Oba dotychczasowe rozwiązania są poprawne dla takiego wejścia; dodatkowy test odrzuca obcinanie spacji z pól.

[Replay w izolowanym WSL](../JSONdata/audit_data/pilot-rdzenia-25-replay-ts-9254fa80a4f5.json), SHA-256 `12cf8d22c1df8ecdb8453ae431129cf83f0d1cc26a9d81244420345aeb60d374`: **175/175 według doprecyzowanego kontraktu** (25 wzorców na pełne punkty, brak pominięć), **173/175 na niezmienionych tekstach odpowiedzi**. Różnica to dwa zastąpione wzorce ocenione według nowych wymagań. Żadna inna wcześniej zgodna próba nie stała się rozbieżna; karty, wybór i dawne replaye zachowano. Pierwszy pilotaż jest zgodny bajt w bajt. Manifest zmienił 11 rubryk i 3 pozycje treści, a w TaskSpec v3 tylko dwa odciski wzorców; typy verifierów pozostały te same.

Przeszło 719 wybranych testów w izolowanym WSL i 67 w Windows. Wszystkie 1608 wzorców statycznych otrzymało pełną ocenę. Windows odtworzył te same 140 statycznych ocen co WSL; 35 prób wykonawczych zweryfikowano wyłącznie w WSL.

Ten wynik domyka ustalenia dla tej baterii, nie kalibruje graderów na innych odpowiedziach i nie dopuszcza zadań do `core-v1`. Nie odpytywano modeli.
