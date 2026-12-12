# Przegląd ukończonych odpowiedzi kandydatów `core-v1`

Źródło: `results/bench-20261211-155835.json` i `runspec-9e0a390d7cb4.json`, rejestr `ts-af40bd735d71`. Spośród 74 kandydatów przejrzano wszystkie 61 odpowiedzi z `finish_reason=stop`, liczbą tokenów w zapisanym limicie, bez błędu i bez skróconego zapisu. Pozostałe 13 zakończyło się z `length`. Polecenia systemowe i użytkownika z RunSpecu są zgodne z bieżącymi; odciski poleceń użytkownika zgadzają się też z manifestem kandydatów.

Odpowiedzi służą do wykrywania usterek rubryk. Przypadki regresyjne w `tests/test_core_completed_answer_review.py` wywiedziono z poleceń: uwzględniają niezależne poprawne warianty, odpowiedzi częściowe i błędne odpowiedzi zawierające słowa lub rachunki kojarzone z poprawnym wynikiem. Nie jest to decyzja o dopuszczeniu kandydatów.

## Różnice przy ponownej ocenie zapisanych tekstów

| Zadanie | Punkty przed → po | Podstawa oceny |
|---|---:|---|
| `en-h-countable` | 0 → 0,5 | Reguła niepoliczalności poprawna; `some advice` nie zachowuje małej ilości wyrażonej przez `few`. |
| `en-idiom` | 0,5 → 1 | Poprawny przykład zawodowy może być wydzielony wewnątrz tego samego zdania. |
| `en-register` | 0,5 → 1 | Formalna wiadomość zachowuje awarię, blokadę i prośbę o pilną naprawę. Sama prośba o naprawę w dogodnym terminie nie wystarcza. |
| `instr-wyklucz` | 0 → 1 | Trafna definicja API w dwóch zdaniach, bez zakazanych słów. Niezwiązana definicja z poprawnymi słowami w drugim zdaniu nie wystarcza. |
| `json-v-schema-warunkowy` | 0 → 1 | Jawny schemat ma prawidłowe warunki i zamknięcie, a opis prawidłowo wyjaśnia zakres `additionalProperties` przy `allOf`. Zapisany schemat przeszedł też sześć prób w niezależnym walidatorze Draft 2020-12. |
| `log-dowod-wprost` | 0 → 1 | Poprawne założenie, sprzeczność i wniosek w notacji matematycznej. Poprawne rozwinięcie nie ratuje błędnego stwierdzenia, że kwadrat dzieli się przez 2. |
| `log-obwod-bramki` | 0 → 1 | Łańcuch równości sam pokazuje zastosowanie rozdzielności. Sam poprawny werdykt bez dowodu daje część punktu. |
| `pl-homonimy` | 0 → 1 | Budowla, mechanizm zamykający i zapięcie błyskawiczne to trzy znaczenia. Trzy parafrazy tego samego znaczenia nie są trzema odpowiedziami. |
| `prog-http` | 0,6 → 1 | Brak autoryzacji jest właściwym opisem 403, kiedy przykład pokazuje brak uprawnień po zalogowaniu. Brak danych logowania nadal nie spełnia tego kryterium. |
| `stat-h-pvalue-to-nie-szanse` | 0 → 1 | Poprawny ogon pod hipotezą braku różnicy oraz poprawna uwaga o nadinterpretacji. Sama poprawna definicja nie wystarcza do pełnych punktów. |
| `wniosk-h-konieczny-czy-wystarczajacy` | 0 → 1 | Dwa uzasadnione werdykty i poprawne kierunki implikacji. Jedna uzasadniona część może otrzymać pół punktu. |
| `wniosk-h-kwantyfikatory-i-zaprzeczenie` | 0,5 → 1 | Poprawny kontrprzykład i wyjaśnienie, dlaczego twierdzenie trzeciej osoby jest silniejsze, także w następnym zdaniu. |
| `yaml-v-listy-wcięcia` | 0 → 0,5 | Poprawna przykładowa struktura listy obiektów z listami, ale bez zasad wcięć YAML. Przykładowy kod odczytu nie jest błędnym przykładem danych. |

48 ocen pozostało bez zmiany. Wśród nich `kod-json-flatten` nadal daje 0: puste wejście zapisuje jako parę z pustym kluczem zamiast pustego wyniku. `mat-macierz-jednostkowa` nadal daje 0,5: wynik iloczynu jest poprawny, definicji macierzy brakuje.

Odtworzenie przez `localbench.v3.quality_bridge.evaluate_response_b` w izolowanym WSL, na tych samych 61 zapisanych odpowiedziach: **77,00% → 95,64%** ważone. To diagnostyka rubryk na podzbiorze, który dostarczył przykłady, nie nowy pomiar modelu ani wynik całego przebiegu.
