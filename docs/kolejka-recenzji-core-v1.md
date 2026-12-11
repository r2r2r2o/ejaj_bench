# Kolejka recenzji `core-v1` — 20 otwartych decyzji

Doczepiona do [audytu wykonalności](walidacja-rdzenia.md). Ten plik NIE podejmuje
żadnej decyzji: porządkuje to, co artefakt już wie, i pokazuje, czego nie wie.
Admitowanych nadal **0**.

Odtworzenie:

```bash
python tools/rdzen_lista.py --wpisz     # przelicza manifest (76 s, pomiar włączony)
python tools/rdzen_lista.py --kolejka   # te 20 pozycji w 16 sekcjach, bez oceniania
python tools/rdzen_lista.py --material  # + treść: polecenie, odpowiedź, motywacja oceny
```

Liczniki z tego samego przebiegu co `manifest/core-v1.json`: `kandydaci: 74`,
`admitowani: 0`, `gotowi_do_recenzji: 34`, `blokada_z_pomiaru: 0`,
`rozjezd_nagrania: 70`, `decyzje_otwarte: 20`, `kandydaci_z_decyzja: 16`,
`brak_rozstrzygniecia: 24`, `brak_slepej_recenzji: 24`,
`z_inna_karta_promptu: 10` (patrz sekcja o pochodzeniu).

## Materiał recenzji (`--material`) — tabela kolejki nie mówi, o co spór

`--kolejka` podaje, że ślepy recenzent powiedział `reject`, ale nie podaje, czego
mu zabrakło, a dla ośmiu pozycji nie podaje tego nikt. `--material` dokłada to,
czego artefakt celowo nie nosi: **pełne dzisiejsze polecenie**, **zamrożoną
odpowiedź będącą przedmiotem sporu** i **motywację oceny, którą grader wystawia
dziś** — `detail` z `localbench.quality._evaluate`, z którego artefakt bierze
tylko `score`, bo pełne teksty odpowiedzi przy 74 kandydatach to 178 kB.

Zmierzone na bieżącym drzewie (`--material`, 28 718 B, 20 sekcji, `rc=0`):

| ile | co |
|---|---|
| 20 z 20 | żywy `score` **równy** temu z `manifest/core-v1.json` — drzewo nie uciekło od `--wpisz`; rozjazd ma czerwienić w teście, nie w uwadze recenzenta |
| 20 z 20 | grader wystawił czytelną motywację oceny — dla ośmiu pozycji bez zapisanego sporu to jedyny tekst meritum do wytworzenia decyzji |
| 6 z 20 | notka ślepego recenzenta |
| 12 z 20 | stanowisko autora: `full` 8, `pending` 4 (z uzasadnieniem) |
| 8 z 20 | brak wpisu autora — zostaje werdykt bez uzasadnienia plus motywacja gradra |

Materiał nie zawiera oceny ani rekomendacji. To nie przeoczenie, tylko egzekwowanie
pkt 3: samoocena modelu nie jest niezależnym recenzentem, więc narzędzie, które
dorzuca treść, musi milczeć co do werdyktu. Jedynym dopuszczalnym głosem są
sygnały sprzeczności, wypisane na starcie pliku: `ROZJAZD z artefaktem` i
`Nie zmierzono`.

Ogrodzenia bloków są dobierane pod najdłuższy ciąg backticków w treści —
odpowiedzi bywają kodem z własnym ` ``` `, a blok, który otwiera się treścią,
ucina materiał recenzenta bez ostrzeżenia (to samo rozróżnienie co w `test_0607`).

## Nagranie opisuje inne drzewo niż dzisiejsze — i to jest liczba, nie ostrzeżenie

| źródło | wartość |
|---|---|
| `base_commit` kart wszystkich trzech partii | `c3ad3e187` |
| `set_label_at_freeze` partii 25 | `ts-567e034ddf1c` |
| `set_label_at_freeze` partii 25b | `ts-9254fa80a4f5` |
| `set_label` rozstrzygnięć 25b | `ts-0d217e3662f1` |
| rejestr na dzisiejszym drzewie | `ts-af40bd735d71` |

Żadna z tych wartości nie jest dzisiaj aktualna — ale to liczba **zbiorcza** i w
takiej postaci mówiła za dużo, więc jest tu poprawiona na liczbę per zadanie. Dla
werdyktu recenzenta liczy się bowiem jedno: czy polecenie *tego* zadania jest tym,
pod którym recenzent orzekał.

| porównanie `prompt` z karty z `build_user_prompt(task)` dziś | n |
|---|---|
| kandydaci pilotażu | 74 |
| — polecenie identyczne | 64 |
| — polecenie **zmienione** | **10** |
| pozycje w kolejce decyzji | 20 |
| — polecenie identyczne | 14 |
| — polecenie **zmienione** | **6** |

Te sześć to `instr-h-zakaz-cyfr/reference`, `json-v-schema-warunkowy/reference`,
`kod-liczby-rzymskie/wrong_four`, `kod-parser-csv/reference`,
`kod-parser-csv/quote_aware_split`, `sqlite-podstawy/swapped_columns`. Dla nich ślepy
werdykt jest zdaniem o tamtym brzmieniu i nie da się ich rozstrzygnąć bez przeczytania
zadania na nowo. Pozostałe czternaście porównanie dotyczy **co do bajtu tego samego
tekstu** — czyli aggregate `set_label` nie unieważnia tam werdyktu; unieważnić go może
tylko zmiana ewaluatora, a ta leży poza tym porównaniem.

Artefakt nosi od teraz oba odciski: `prompt_efektywny_sha256` (dziś) i
`prompt_z_karty_sha256` (zamrożony w karcie). Rozjazd jest **ostrzeżeniem** walidatora,
nie blokadą — i to świadomie: decyzję, czy zmiana polecenia kasuje dowody z pilotażu,
podejmuje człowiek, a narzędzie nie ma prawa jej podjąć po cichu.

Zmierzone przy tej okazji: **żaden z tej dziesiątki nie jest `gotowy_do_recenzji`**,
więc dzisiejsze 34 nie opiera się na starym tekście. Ale piątkę z nich blokuje
**tylko** `brak_rozstrzygniecia` + `brak_slepej_recenzji`: `log-negacja-zlozona`,
`mat-rownanie`, `stat-mediana`, `u-top-zera-silnia`,
`wniosk-h-kwantyfikatory-i-zaprzeczenie`. Nie mają otwartej decyzji, więc recenzent,
który domknie im lukę, nie dostanie niczego o tym, że przenoszony werdykt powstał pod
innym poleceniem — chyba że przeczyta ostrzeżenie z `--check`. To jedyny punkt w tym pliku, gdzie widzę sens zmiany w narzędziu (podnieść
ostrzeżenie do rangi blokady) i świadomie jej **nie** wprowadziłem.

Uchwyt warstw to `sha256(f"{key}:{case_id}")[:16]`
(`tools/audyt_pilot_rdzenia.py:104`): w partiach 25 i 25b jest po **175 uchwytów,
wszystkie osiągalne z kart, zero obcych** — powiązać warstwy da się bezbłędnie, ale
bezbłędne powiązanie nie przenosi poprawności werdyktu na inny tekst zadania.

## Tabela kolejki

`ślepy` = werdykt ślepego recenzenta z nagrania, policzony uchwytem przypadku.
`autor` = stanowisko z `pilot-rdzenia-25-decyzje-autora.json`. Wszystkie 20 mają
dziś `zgodne: True` — grader jest zgodny z kartą, a kartę kwestionuje recenzent,
więc **żadnego z tych wpisów nie zdejmie przegranie biegu**.

| kandydat | przypadek | status | ślepy | autor | tekst sporu |
|---|---|---|---|---|---|
| `en-h-countable` | `reference` | `card_review_disagreement` | reject | brak wpisu | **brak** |
| `instr-h-zakaz-cyfr` | `reference` | `needs_adjudication` | reject | `pending` | uzasadnienie autora |
| `json-v-schema-warunkowy` | `reference` | `needs_contract_decision` | uncertain | `pending` | notka recenzenta+uzasadnienie autora |
| `kod-json-flatten` | `reference` | `card_review_disagreement` | reject | brak wpisu | **brak** |
| `kod-liczby-rzymskie` | `wrong_four` | `ambiguous_contract` | uncertain | brak wpisu | **brak** |
| `kod-parser-csv` | `quote_aware_split` | `needs_contract_decision` | uncertain | `pending` | notka recenzenta+uzasadnienie autora |
| `kod-parser-csv` | `reference` | `needs_contract_decision` | uncertain | `pending` | notka recenzenta+uzasadnienie autora |
| `logika-blad-wnioskowania` | `polish_synonym` | `needs_adjudication` | reject | `full` | uzasadnienie autora |
| `mat-procent-odwrotny` | `parts` | `needs_adjudication` | reject | `full` | uzasadnienie autora |
| `mat-procent-odwrotny` | `reference` | `needs_adjudication` | reject | `full` | uzasadnienie autora |
| `mat-wyznacznik-3x3` | `elimination` | `needs_adjudication` | reject | `full` | uzasadnienie autora |
| `mat-wyznacznik-3x3` | `reference` | `needs_adjudication` | reject | `full` | uzasadnienie autora |
| `prob-bayes-test` | `decimal_dot` | `needs_contract_decision` | uncertain | `full` | notka recenzenta+uzasadnienie autora |
| `prob-bayes-test` | `same_decimal` | `needs_contract_decision` | uncertain | `full` | notka recenzenta+uzasadnienie autora |
| `prob-h-moneta-pamieta-historie` | `reference` | `card_review_disagreement` | reject | brak wpisu | **brak** |
| `prob-urny-bayes` | `reference` | `card_review_disagreement` | reject | brak wpisu | **brak** |
| `sqlite-podstawy` | `swapped_columns` | `ambiguous_contract` | uncertain | brak wpisu | **brak** |
| `stat-h-pvalue-to-nie-szanse` | `reference` | `card_review_disagreement` | reject | brak wpisu | **brak** |
| `stat-odchylenie` | `reference` | `card_review_disagreement` | reject | brak wpisu | **brak** |
| `wniosk-h-konieczny-czy-wystarczajacy` | `reference` | `needs_contract_decision` | uncertain | `full` | notka recenzenta+uzasadnienie autora |

Rozkład: `reject` 12 / `uncertain` 8; `reference` 12 z 20 (spór o wzorzec własny
zadania); autor `full` 8, autor `pending` 4, brak stanowiska 8; tekst meritum ma
12 z 20.

## Cztery pozycje `pending`: luka, o której autor pisze, nie istnieje już na drzewie

To jest część, która zmienia plan pracy. Autor dla czterech pozycji wpisał
`pending` z uzasadnieniem wskazującym konkretną lukę w poleceniu. Sprawdzona na
dzisiejszym drzewie (`git diff c3ad3e1 HEAD -- <plik zadania>`): **we wszystkich
czterech polecenie zostało doprecyzowane** — w commicie `8a3209a` (2026-12-04),
czyli *po* bazie pilotażu. Nie ma więc czego poprawiać; jest coś, co trzeba
przeglądać od nowa.

### `kod-parser-csv` → `reference` i `quote_aware_split`

Sporządzony spór (notka ślepego recenzenta, `reference`):

> Działa dla rekordu bez znaku końca wiersza, ale zachowuje końcowe LF lub CRLF w
> ostatnim polu. Nie określono, czy wejściowa linia zawiera terminator.

Stanowisko autora: `pending` — „Polecenie nie ustala, czy przekazywana linia może
zawierać terminator LF lub CRLF; wzorzec nie usuwa terminatora."

Polecenie na dzisiejszym drzewie (`localbench/tasks/code/0066_kod-parser-csv_E.py`,
diff `+4/−1`):

> Argument zawiera jeden rekord **bez końcowego separatora linii LF lub CRLF**;
> nie obcinaj spacji należących do pól.

Dokładnie ta luka jest dziś zastrzeżona w treści, a razem z nią do `test_code`
doszedł asert `parse_csv(' a ," b "') == [' a ', ' b ']`. Zachowanie wzorca na
wejściu *z* terminatorem jest poza kontraktem, więc werdykt `uncertain` z nagrania
dotyczy stanu, którego polecenie już nie dopuszcza.

### `json-v-schema-warunkowy` → `reference`

Notka recenzenta:

> Trafny opis techniki i pułapki kompozycji, ale nie wyjaśnia, jak odróżnić
> dopasowanie konkretnej wartości od braku pola sterującego. Polecenie nie wymaga
> kompletnego kodu schematu.

Autor: `pending` — „wzorzec nie określa jawnie, czy pole sterujące jest wymagane
globalnie ani co zrobić, gdy go brak".

Polecenie dziś (`localbench/tasks/data/0326_json-v-schema-warunkowy_V.py`, diff
`+57/−20`):

> Brak pola sterującego ma być dozwolony i nie może uruchamiać warunkowej
> wymagalności.

Zmienił się też sam ewaluator: z listy słów `must_have([...])` na semantyczny
`_conditional_schema` (m.in. rozdzielenie projektu od omówienia pułapki przez
`allOf`, wymóg `additionalProperties: false`, sprawdzenie ról pól w `if`/`then`).
Czyli ewaluator, który był częścią zarzutu, też już jest inny.

### `instr-h-zakaz-cyfr` → `reference`

Autor: `pending` — „Wzorzec ostrzega przed cyframi w numeracji, ale nie opisuje
błędu rachunkowego. Polecenie nie określa zakresu wyjaśnienia pułapki."

Polecenie dziś (`localbench/tasks/core/0035_instr-h-zakaz-cyfr_H.py`):

> Podaj wynik słownie i wyjaśnij jedną pułapkę rachunkową przy tym mnożeniu; samo
> ostrzeżenie przed użyciem cyfr nie wystarczy.

Przepisane zostały także `solution` (teraz wskazuje konkretny błąd: dodać zamiast
pomnożyć) i ewaluator (`_ARITHMETIC_PITFALL`, z częściowym punktem `0,5` za brak
pułapki). Zakres wyjaśnienia, którego żądał autor, jest w treści polecenia.

**Wniosek dla planowania:** dla tych czterech pozycji jedyną uczciwą operacją jest
nowa runda recenzji na bieżącym tekście, nie edycja tekstu. Zmiana polecenia
wymaga bumpu rubryki i nowej recenzji — to decyzja człowieka, więc w tym commicie
**żaden tekst zadania nie został zmieniony**.

## Osiem pozycji bez zapisanego sporu

`en-h-countable/reference`, `kod-json-flatten/reference`,
`kod-liczby-rzymskie/wrong_four`, `prob-h-moneta-pamieta-historie/reference`,
`prob-urny-bayes/reference`, `sqlite-podstawy/swapped_columns`,
`stat-h-pvalue-to-nie-szanse/reference`, `stat-odchylenie/reference` — 6 ×
`card_review_disagreement`, 2 × `ambiguous_contract`, w każdym ślepy `reject` albo
`uncertain`, grader dziś `1,000` (albo `0,000` dla dwóch `below_pass`), i **ani
jednego zdania o tym, czego recenzentowi zabrakło**.

Dla nich „podejm decyzję" nie jest poleceniem wykonalnym: przedmiot sporu trzeba
doprowadzić do postaci zdania, czyli zmierzyć z kartą w ręku. Wcześniejsza
propozycja „25 recenzji do podjęcia" była o te osiem pozycji zbyt hojna.

Po zmierzeniu porównania promptu ta ósemka rozwarstwia się na dwa różne kłopoty:
**dwie pozycje są podwójnie zamrożone** — `kod-liczby-rzymskie/wrong_four` i
`sqlite-podstawy/swapped_columns` nie mają ani zdania o sporze i dodatkowo mają
polecenie inne niż w karcie, więc nie ma nawet czego porównywać z dzisiejszym
tekstem; **sześć pozostałych** ma polecenie identyczne co dziś, więc `--material`
daje recenzentowi pełną podstawę do sformułowania sporu od nowa (dzisiejsze
polecenie, zamrożoną odpowiedź i motywację oceny). To pierwsza liczba w tym pliku,
która mówi, ile pracy jest do wykonania teraz, a ile wymaga odtworzenia tamtego
stanu.

## Osiem pozycji, gdzie autor stanął po stronie gradra

`mat-procent-odwrotny/{parts,reference}`, `mat-wyznacznik-3x3/{elimination,reference}`,
`logika-blad-wnioskowania/polish_synonym`, `prob-bayes-test/{decimal_dot,same_decimal}`,
`wniosk-h-konieczny-czy-wystarczajacy/reference` — autor orzekł `full`, ślepy
recenzent powiedział `reject` (albo `uncertain` przy formacie liczby). To spór o
to, czy poboczny tekst i sposób zapisu odpowiedzi mieszczą się w poleceniu — najczystsza postać
problemu, który cały audyt nazywa „keyword-dump": grader nagradza odpowiedź,
która zawiera to, czego rubryka szuka.

## Co zdejmuje blokadę

Nie przegranie biegu. Blokadę `decyzja:<przypadek>:<status>` zdejmuje wyłącznie
nowe nagranie z decyzją: stanowisko autora, werdykt niezależnego recenzenta na
bieżącym tekście zadania i dowód. Narzędzie nadal pilnuje, żeby recenzent nie był
autorem poprawki. Do tego czasu wpis pozostaje w `recenzja_otwarta`, a kandydat
nie wchodzi do `gotowi_do_recenzji`.

## Sources

- `manifest/core-v1.json` → `recenzja_otwarta`, `blokada`, `rozjezd_nagrania`
- `tools/rdzen_lista.py` → `_werdykty_slepe`, `_chwyt`, `kolejka_decyzji`, `material_recenzji`, `podsumowanie`
- `localbench/quality.py::_evaluate` → motywacja oceny cytowana w materiale
- `JSONdata/audit_data/pilot-rdzenia-{24,25,25b}-{karty,rozstrzygniecia,slepa-recenzja}.json`
- `JSONdata/audit_data/pilot-rdzenia-25-decyzje-autora.json`
- `tools/audyt_pilot_rdzenia.py:104` — receptura uchwytu przypadku
- `git diff c3ad3e1 HEAD -- localbench/tasks/code/0066_kod-parser-csv_E.py`
- `git diff c3ad3e1 HEAD -- localbench/tasks/data/0326_json-v-schema-warunkowy_V.py`
- `git diff c3ad3e1 HEAD -- localbench/tasks/core/0035_instr-h-zakaz-cyfr_H.py`
