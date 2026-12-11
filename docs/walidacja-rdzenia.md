# Walidowany rdzeń localbench — audyt wykonalności

[Pilotaż 24 zadań i 168 prób](pilot-rdzenia-24.md) · [Druga partia: 25 kandydatów](pilot-rdzenia-25.md) · [Trzecia partia: 25 kandydatów](pilot-rdzenia-25b.md) · [Kolejka 20 otwartych decyzji](kolejka-recenzji-core-v1.md).

**Rekomendacja:** wydzielić osobny, wersjonowany zestaw zadań jakości. Zacząć od 24 zadań pilotażowych, a po sprawdzeniu procesu dopuścić około 120 do `core-v1`. Nie nazywać rdzeniem ani katalogu `localbench/tasks/core/`, ani pierwszych 120 kluczy w rejestrze. Na razie audyt nie zatwierdza żadnego zadania: sprawdza mechanikę wyboru i pokazuje, jakie błędy przepuszcza obecna ocena.

Po trzech pilotażach lista obejmuje **74 różnych kandydatów**, nie 74 dopuszczenia. Replaye dają **518/518 zgodnych prób** według aktualnych kontraktów (516 różnych par zadanie–odpowiedź) oraz **508/518 na zamrożonych tekstach**. Pozostałe dziesięć różnic to zastąpione wzorce. Następna bramka: niezależny zestaw prób niewidzianych przy naprawach i osobna decyzja dla każdego klucza. Dopiero po niej oceniać powiększenie listy i zdolność rozróżniania modeli.

## Co jest, a czego brakuje

- Rejestr w commicie `c3ad3e18703a8e79431428bfbcf525873b2fa676` ma 1786 unikatowych kluczy. Zbiory kluczy w obu wersjonowanych manifestach są identyczne z żywym rejestrem. Liczebność według **deklarowanego** trybu wykonania: `none` 1608, `always` 165, `if_cs_compile` 13. To nie jest pomiar gotowości żadnego z tych zadań ani narzędzi wykonawczych.
- `manifest/tasks-manifest.json` identyfikuje treść i sygnatury rubryk; `manifest/task-spec-v3.json` zapisuje m.in. wymagania formatu, ścieżkę oceny i status kalibracji. Żaden nie jest listą dopuszczeń z dowodami niezależnej recenzji. [Istniejące regresje](../tests/test_2244_independently_adjudicated_answers.py) i `tools/audit_answers.py` dostarczają materiału do preselekcji, ale nie zastępują takiej listy.
- Wbudowany audyt tych samych ośmiu kluczy: 49 prób, 5 zadań zgłoszonych jako problematyczne, kod wyjścia 1, bez pominięć infrastrukturalnych. Oznaczył `logika-sylogizm` i `instr-json` jako czyste. Oba dostały pełny wynik za konkretną błędną odpowiedź w sondzie poniżej. Zielony audyt mutacyjny nie jest kryterium przyjęcia.

## Co pokazały ręcznie dobrane odpowiedzi

[Pełny zapis sondy](../JSONdata/audit_data/walidacja-rdzenia-pilot.json) wiąże każdy przypadek z dokładnym promptem użytkownika, odpowiedzią i wynikiem z `localbench.quality._evaluate`. Sonda jest celowa, a nie losowa: 52 przypadki bazowe i 13 uzupełniających. Bez generowania odpowiedzi przez model i bez wykonania kodu odpowiedzi. Porównanie oceny do znaczenia odpowiedzi jest etykietą audytową, nie niezależną recenzją przez drugą osobę.

- **8 wzorców z 8** otrzymało 1,00. Wzorzec sylogizmu to jednak samo „Tak”, mimo że zadanie żąda uzasadnienia.
- **8 z 22 poprawnych alternatyw** wypadło poniżej progu `2/3` (pięć zer, dwie oceny 0,33, jedna 0,50).
- **16 z 35 błędnych lub niepełnych odpowiedzi** osiągnęło próg `2/3` (14 × 1,00 i 2 × 0,67). Dwie kolejne dostały 0,50: nie osiągnęły progu, ale wchodzą do punktacji. W raportach przedział od `2/3` do wartości poniżej pełnego wyniku jest wykazywany osobno jako `partial`.
- Siedem z ośmiu zadań miało co najmniej jedną błędną odpowiedź na progu lub powyżej. To nie jest szacunek odsetka takich błędów w rejestrze ani w odpowiedziach modeli. Nie wszystkie warianty mają osobne, unikatowe znaczenie: część to kontrolowane zmiany zapisu tego samego przypadku.

| Klucz | Odtworzony problem lub kontrola | Decyzja dla pilotażu |
| --- | --- | --- |
| `logika-sylogizm` | Samo „Tak” i „Tak” z uzasadnieniem przeczącym wnioskowi: 1,00. [Ewaluator bada początek odpowiedzi](../localbench/tasks/logic/0113_logika-sylogizm_B.py#L29-L40). | Rozdzielić ocenę werdyktu i uzasadnienia. Uzupełnić wzorzec albo jawnie zmienić zadanie na ocenę samej decyzji. |
| `log-falsyfikacja` | `d)` z wzmianką o czarnym łabędziu: 1,00. Poprawne uzasadnienie zaczęte od `a.`: 0,00; po zmianie tylko zapisu litery na `(a)`: 1,00. [Ewaluator](../localbench/tasks/logic/0756_log-falsyfikacja_E.py#L28-L44). | Powiązać wybraną literę z uzasadnieniem; nie wymagać nieogłoszonej interpunkcji. |
| `log-negacja-zlozona` | Poprawny człon z dopiskiem „ale nie oba naraz”: 1,00. Wzorcowy tekst po etykiecie zaczyna się od „nie”, choć [polecenie mówi o formie bez „nie” na początku](../localbench/tasks/logic/0761_log-negacja-zlozona_E.py#L27-L47). Da się zgodnie napisać „Przynajmniej jedno z dwojga…”. | Wyjaśnić zakres zakazu, sprawdzać alternatywę nierozłączną i odrzucać dopisaną sprzeczność. |
| `wiedza-stolice` | Dwie poprawne wersje: 1,00; sześć negatywów, m.in. zamiana par, duplikat i sprzeczne dopowiedzenie w tej samej linii: 0,00. [Parser par](../localbench/tasks/_internal/optional_rubric_review.py#L16-L34). | Kandydat do recenzji, nie zatwierdzony. Ustalić dozwolone aliasy, zwłaszcza dla `Delhi` i `New Delhi`. |
| `instr-json` | Deklaracja „to nie żelazo, tylko miedź” z `Fe` i nazwa jako tablica zamiast napisu: po 1,00. Zamiana wartości obu pól: 0,50. Powtórzone klucze: 0,00. [Parser i ocena wartości](../localbench/tasks/core/0021_instr-json_E.py#L28-L62). | Zachować parser; porównywać wartości i typy zamiast konwertować i szukać fragmentu. Jawnie zdecydować, za co wolno dostać częściowe punkty. |
| `mat-macierz-jednostkowa` | Zamiana przekątnej z pozostałymi pozycjami: 1,00. Poprawny opis kolumn wektorami bazowymi i poprawny iloczyn: 0,50. Także poprawny iloczyn odwołany w końcowym zdaniu: 1,00. [Ewaluator](../localbench/tasks/_internal/shard08_structured.py#L70-L80). | Wiązać wartości z pozycjami i sprawdzać końcową równość; dopuścić równoważne przedstawienia macierzy. |
| `en-language-detection` | Poprawna reguła z przykładami w nawiasach: 0,00. Poprawna reguła odwołana w tym samym zdaniu: 1,00. [Ewaluator](../localbench/tasks/_internal/english_review.py#L33-L44). | Rozdzielić sprawdzenie reguły i przykładów; usunąć zależność od zamkniętej listy rzeczowników albo jawnie zawęzić zadanie. |
| `stat-korelacja` | Dwie poprawne parafrazy: 0,33. Wniosek przyczynowy lub odwrócony znak: 0,67; wniosek przyczynowy dopisany po poprawnych punktach: 1,00. [Grupy fraz](../localbench/tasks/_internal/grupy_ocena.py#L107). | Powiązać znak, interpretację i możliwy czynnik zakłócający z odpowiednimi kryteriami. Określić, czy błąd w głównym wniosku unieważnia zaliczenie, niezależnie od innych punktów. |

## Jak oddzielić rdzeń od eksperymentów

`run --layers quality --task …` wystarczy do **ręcznego pilotażu**, pod warunkiem sprawdzenia dokładnej listy. W wykonanym `--dry-run` dwa klucze dały 2/1786; dołożenie `--domain instrukcje` dało 1/1786, a puste `--task` — 1786/1786. Nieznany klucz obok poprawnego został odrzucony z kodem 2. CLI nie utrwala w dry-run pełnego RunSpecu. Przed startem należy sprawdzać równość zbioru kluczy, brak duplikatów i zgodność kolejności planu z przyjętą polityką, nie tylko liczbę.

To nie jest jeszcze stabilna tożsamość rdzenia. W sondzie przygotowano prawdziwy plan dla `instr-json`, zmieniono **tylko w pamięci** treść niewybranego `logika-sylogizm` i przeliczono manifest. Klucze, efektywny prompt, model i ustawienia nie zmieniły się; zmieniły się globalny `content_hash` i `spec_id`, ponieważ [RunSpec pobiera globalny manifest](../localbench/runspec.py#L99-L121) po filtrowaniu zadań. Ten eksperyment dotyczy identyfikacji, nie dowodzi wpływu zadania spoza planu na punktację. Dodatkowo nagłówek raportu pokazuje metadane pełnego katalogu, nie liczbę zadań w filtrze.

**Obie te wady są naprawione** — od `SCHEMA_VERSION = 3` (`localbench/runspec.py`). Opis wyżej zostaje jako przyczyna, bo bez niej nie widać, po co istnieją nowe pola. Szczegóły, liczby i konsekwencje dla plików v2: „Stan wdrożenia punktu 2".

Proponowany kontrakt (pkt 1, 2 i 3 mają implementację; szczegóły w sekcjach „Stan wdrożenia” poniżej):

1. `core-v1` to jawna, wersjonowana lista kluczy. Akceptowana rewizja każdego klucza ma odciski efektywnego promptu, wzorca i rubryki wraz z zależnościami oraz numer polityki oceny. Lista nie może być pusta, zawierać duplikatów ani cicho przecinać się z innym filtrem. `experimental` jest dopełnieniem listy przy danej wersji rejestru, uruchamianym i raportowanym osobno.
2. W wyniku rozdzielić globalny hash rejestru (pochodzenie) od identyfikatora i liczebności zestawu użytego w RunSpecie. Zmiana wyłącznie eksperymentu nie powinna zmieniać tożsamości rdzenia; zmiana jego członkostwa, kolejności, treści, użytej rubryki lub polityki musi być wykrywalna. Nie wyłączać wersjonowania współdzielonego kodu oceny. Sprawdzić `report`, `resume` i `merge`, nie tylko CLI.
3. Podawać wynik z liczbą **ocenionych i zaplanowanych**. Na przykład w rzeczywistej funkcji `score_pct` dwa zadania o równych wagach z ocenami 1 i 0 dały 50%; przy oznaczeniu drugiego jako błąd infrastruktury ta sama funkcja dała 100% z jednego ocenionego. Wynik rdzenia z niepełnym pokryciem oznaczać jako niepełny, a nie porównywalny ranking. Nie zamieniać awarii infrastruktury w błąd modelu. Nie mieszać warstw `speed` lub `mini-SWE` z wynikiem rdzenia jakości.

## Stan wdrożenia punktu 1

`tools/rdzen_lista.py` + `manifest/core-v1.json` realizują jawną listę członkostwa. Odciski nie są wymyślone na nowo: efektywny prompt z `build_user_prompt` (z dyrektywą językową — patrz WADA #74), wzorzec z `localbench.v3.reference.reference_solution` (właściciel reguły ogrodzeń), CONTENT/RUBRIC z `tasks_version.sygnatura_zadania`, numer polityki z `runspec.GRADER_VERSION`. Dzięki temu walidator wykrywa rozjazd przyjęcia ze zmianą promptu, wzorca, rubryki albo polityki oceny, zamiast wymagać przepisania wpisów.

Kandydatury (74) pochodzą z baterii pilotażu `pilot-rdzenia-24/25/25b` — z kart, rozstrzygnięć i ślepej recenzji — nie z heurystyki po rejestrze. `experimental` jest raportowane jako dopełnienie rejestru. `zamrozona` przy pustej liście admitowanych jest błędem; rozjazd `rejestr_set_label` jest ostrzeżeniem, bo inaczej każdy niespokrewniony bump rubryki czerwieniłby kontrolę bez decyzji do podjęcia.

**Admitowanych: 0.** Dopuszczenie wymaga wpisu z `przywiazanie` (autor, recenzent, wersja recenzji, decyzja, dowody) oraz `autor != recenzent` — to punkt 3 planu w kodzie, więc zielony replay sam w niczym nie kwalifikuje.

### Liczby z nagrań NIE są stanem drzewa

Pierwsza wersja tej listy blokowała kandydatów po `status` z `*-rozstrzygniecia.json` i dawała obraz „20 zadań z fałszywymi zaliczeniami, 16 z fałszywymi odrzuceniami”. Przepomiar tych samych zamrożonych odpowiedzi na obecnym drzewie tego nie potwierdza:

| status z nagrania | przypadków | zgodne z oczekiwaniem dziś | nadal złe |
|---|---|---|---|
| `false_pass` | 34 | 34 | **0** |
| `false_reject` | 25 | 25 | **0** |
| `undercredited_pass` | 11 | 11 | **0** |
| `card_review_disagreement` | 6 | 1 | 5 |
| `needs_adjudication` | 6 | 5 | 1 |
| `needs_contract_decision` | 6 | 5 | 1 |
| `ambiguous_contract` | 2 | 2 | 0 |

Siedem „nadal złych” początkowo wyglądało na defekt groźniejszy niż wszystko powyżej — wszystkie to `id=reference` z wynikiem `0,000`, czyli wzorzec nie przechodzi własnego gradra. Po sprawdzeniu: **zero defektów, błąd pomiaru**. Karta pilotażu trzyma w `reference` prozę recenzenta, a nie zamrożony wzorzec; przez właściwą ścieżkę (`v3.reference.reference_solution`, reguła A25) tych samych siedem zadań daje `1,000`. Np. `prob-urny-bayes`: karta `P = 1/3 (…)` vs wzorzec `P(A|czerwona) = 1/3 (…)`; `stat-odchylenie`: `σ = 2` vs `σ = 2,00`.

Wniosek wdrożony w kodzie: **blokada musi być potwierdzona pomiarem na bieżącym drzewie**. Etykieta blokady nosi identyfikator przypadku, więc `sprawdz` umie odróżnić blokadę uzasadnioną od podanej w próżnię. Trzy stany, nie dwa:

| stan przypadku | skutek |
|---|---|
| zmierzony i zgodny z oczekiwaniem | blokada odpada, wpis ląduje w `rozjezd_nagrania` (70 takich) |
| zmierzony i rozbieżny | `rozstrzygniecie:<id>:<status>` — prawdziwy dug |
| nierozwiązywalny | `rozstrzygniecie:<id>:<status>:niezmierzone` — blokada zostaje |

Ten trzeci stan jest celowy: **brak podstawy do pomiaru nie może znaczyć „zdrowy gradr"**. Pierwsza wersja tej logiki wrzucała przypadki nierozwiązywalne do `rozjezd_nagrania`, więc deklarowała zdrowe gradery tam, gdzie nic nie zmierzono — fałszywy zielony tego samego rodzaju, który w tym repo już kosztował zielone bramki nic nie pilnujące. Zatrzymał go test konsystencji napisany razem z tą logiką: 12 błędów na zamrożonym artefakcie.

Trzeci stan jest dziś pusty, bo jedyne przypadki potrzebujące tekstu spoza karty to `reference`, a one mają źródło właściwe dla zadawanego pytania: `reference_solution(task)`, z poprzeczką `pass` a nie `full` (pełny punkt zamieniałby surowość rubryki w „defekt wzorca", a to wyrok recenzenta). Zmierzone: zamrożony wzorzec każdego kandydata przechodzi własny grader.

### Trzy rodziny statusów, nie dwie — i dwie pomyłki, które z tego wynikły

Tabela wyżej ma kolumnę „nadal złe" zmierzoną PRZED naprawą źródła `reference`.
Przepomiar po naprawie rozdziela 350 nagranych pozycji (74 kandydatów, partie
`24/25/25b`, bez powtórzeń trójek `(key, id, status)` — surowo 20 = po
deduplikacji 20) na trzy rodziny, a nie dwie:

| rodzina | statusy z nagrań | n | czy pomiar na drzewie rozstrzyga |
|---|---|---|---|
| domknięte | `confirmed_met` | 260 | — (zgoda, nic nie otwiera) |
| twierdzenie o gradrze | `false_pass` 34 · `false_reject` 25 · `undercredited_pass` 11 | 70 | **tak** — dziś wszystkie 70 zgodne, więc blokada odpada |
| stan decyzji recenzenta | `needs_adjudication` 6 · `needs_contract_decision` 6 · `card_review_disagreement` 6 · `ambiguous_contract` 2 | 20 | **nie** |

Pierwsza pomyłka była dokładnie ta, której ten plik miał pilnować: kod wrzucał
trzecią rodzinę do `rozjezd_nagrania` na tej samej zasadzie co drugą („grader
dziś zgodny z kartą ⇒ historia"). Dla `false_pass` to prawda. Dla decyzji to
błąd logiczny — recenzent kwestionuje **kartę**, a zgoda gradra z kartą jest
właśnie tym, co jest przedmiotem sporu. Zmierzone: **wszystkie 20 pozycji
decyzji ma dziś `zgodne: True`**, więc demotcja usunęła całą kolejkę z artefaktu.
Skutek liczony w zamrożonym pliku: `blokada: []` u **ośmiu** kandydatów
(`instr-h-zakaz-cyfr`, `json-v-schema-warunkowy`, `kod-parser-csv`,
`logika-blad-wnioskowania`, `mat-procent-odwrotny`, `mat-wyznacznik-3x3`,
`prob-bayes-test`, `wniosk-h-konieczny-czy-wystarczajacy`), policzonych do ówczesnych
„25 gotowych do recenzji". Po poprawce: `decyzja:<przypadek>:<status>` jako
blokada, zwierciadło w `recenzja_otwarta`, status spoza trzech rodzin zatrzymuje
narzędzie (`rozstrzygniecie-nieznany:`), a `sprawdz` rejects przemylenie statusu
decyzji w `rozstrzygniecie:` albo w `rozjezd_nagrania`.

Druga pomyłka wyszła przy robieniu kolejki: czytnik ślepych recenzji obsługiwał
tylko kształt `{"cards": [...]}`, a `pilot-rdzenia-25b-slepa-recenzja.json` ma
`{"schema", "source", "inputs", "verdicts": {key: …}}`. Czytany dawniej zwracał
**zero** werdyktów dla całej partii 25b — 175 ocen recenzenta znikało bez
ostrzeżenia, a kandydaci recenzowani tylko w 25b dostawali
`brak_slepej_recenzji`. Uchwyt przypadku to `sha256(f"{key}:{case_id}")[:16]`
(`tools/audyt_pilot_rdzenia.py:104`), i on jest sprawdzony: w obu partiach ze
ślepą recenzją jest po **175 uchwytów, wszystkie osiągalne z kart, zero obcych**
(próba zbiegania warstw po odcisku odpowiedzi dawała 175/175 pudel).

Stan artefaktu po kolejnym przeliczeniu (`manifest/core-v1.json`, `pomiar.wykonany: true`,
`tools/rdzen_lista.py --wpisz`, czas 85 s):

- `blokada_z_pomiaru: 0` — **żaden kandydat nie jest blokowany rozjazdem, który reprodukuje się na bieżącym drzewie**;
- `rozjezd_nagrania: 70` (34 `false_pass` + 25 `false_reject` + 11 `undercredited_pass`; wcześniej 90, bo wchodziło w to 20 decyzji);
- `decyzje_otwarte: 20` w `kandydaci_z_decyzja: 16`, w tym **12 na przypadku `reference`**, czyli na wzorcu własnym zadania; werdykty ślepe: `reject` 12, `uncertain` 8; wszystkie `zgodne: True`;
- luki procesu: `brak_rozstrzygniecia` 24, `brak_slepej_recenzji` **24** (było 49, dopóki partia 25b była niewidoczna);
- `z_inna_karta_promptu: 10` — tyle kandydatów ma dziś polecenie inne niż w zamrożonej karcie; **zero** z nich jest w `gotowi_do_recenzji`, więc liczba 34 poniżej nie dotknęła tej wady (patrz akapit o trzecim odcisku);
- **34 bez żadnej blokady**: `dane-sql-cte`, `ds-nawiasy-kod`, `en-article-choice`, `en-collocations`, `en-idiom`, `en-phrasal`, `en-reading`, `instr-3-slowa`, `instr-priorytet`, `instr-u-format-liczbowy`, `instr-v-stala-dlugosc`, `instr-wyklucz`, `json-h-null-vs-brak`, `kod-bisekcja`, `kod-lru`, `kod-statystyki`, `log-cnf`, `log-dowod-wprost`, `log-notacja-zbiorow`, `log-obwod-bramki`, `mat-bitowe`, `mat-ciag-geometryczny`, `mat-srednia-wazona`, `mat-transpozycja`, `mat-vhard-1-mieszanie`, `pl-antonimy`, `pl-idiom-2`, `pl-v-imieslow`, `prog-async`, `rest-idempotencja`, `rest-v-201-202`, `xml-xpath`, `yaml-h-norweski`, `yaml-v-listy-wcięcia`.

Ścieżka liczb: 25 (ogłoszone wcześniej) → 17 (po wyjęciu 8 z otwartą decyzją) →
**34** (po odzyskaniu ślepej recenzji 25b). Żadna z tych trzech liczb nie jest
admisją: `admitowani: 0` bez zmian.

### Kolejka decyzji (`--kolejka`) i materiał dla recenzenta (`--material`)

Sama blokada `decyzja:reference:needs_adjudication` nie mówi recenzentowi, o co
idzie spór, więc artefakt oddaje teraz materiał: `--kolejka` renderuje 20 pozycji
w 16 sekcjach z kolumnami `przypadek / oczekiwane / ślepy / grader dziś / status`.
To agregacja bierna — bierze `recenzja_otwarta` z artefaktu i nic nie dodaje;
nie jest recenzją, bo kontrakt punktu 3 mówi wprost, że samoocena modelu nie jest
niezależnym recenzentem.

Co ta kolejka naprawdę zawiera (liczone z nagrań, nie z etykiet): **8 pozycji**,
gdzie autor stanu orzekł `full` wbrew ślepemu `reject`; **4 pozycje** oznaczone
`pending` z uzasadnieniem autora, który sam wskazuje lukę w poleceniu
(`kod-parser-csv/reference`, `kod-parser-csv/quote_aware_split`,
`json-v-schema-warunkowy/reference`, `instr-h-zakaz-cyfr/reference`); **8 pozycji
bez żadnego stanowiska autora**. Tekst meritum sporu ma **12 z 20** pozycji:
6 notek ślepego recenzenta (wszystkie przy `needs_contract_decision`) i 12
uzasadnień autora, z nadpisaniami. **Osiem pozycji nie ma żadnego zapisanego
sporu** — to dokładnie te bez wpisu autora: `en-h-countable/reference`,
`kod-json-flatten/reference`, `kod-liczby-rzymskie/wrong_four`,
`prob-h-moneta-pamieta-historie/reference`, `prob-urny-bayes/reference`,
`sqlite-podstawy/swapped_columns`, `stat-h-pvalue-to-nie-szanse/reference`,
`stat-odchylenie/reference` (6 × `card_review_disagreement` + 2 ×
`ambiguous_contract`). Dla nich „podejm decyzję" znaczyłoby wymyślenie przedmiotu
sporu od nowa: trzeba go zmierzyć z kartą w ręku, a nie wyciągnąć z etykiety.

Żeby dało się to zrobić bez odtwarzania sporu z pamięci, to samo narzędzie ma
`--material`: dla każdej z 20 pozycji wypisuje dzisiejsze polecenie, zamrożoną
odpowiedź będącą przedmiotem sporu i motywację oceny z bieżącego gradra (to, co
artefakt odrzuca, trzymając tylko `score`). Zmierzone: **20 z 20 żywych `score`
równa się tym z artefaktu**, więc materiał nie rozmija się z zamrożonym liczeniem;
motywację oceny ma wszystkie 20. Materiał nie zawiera werdyktu ani rekomendacji —
to samo, co wymusza pkt 3 na autorze listy, obowiązuje narzędzie, które dorzuca
treść. Szczegóły i tabela: [kolejka recenzji](kolejka-recenzji-core-v1.md).

Trzeci odcisk w wpisie: `prompt_z_karty_sha256`. Artefakt pinował do tej pory tylko
dzisiejszy prompt, więc po edycji polecenia wpis mógł wyglądać na zdrowy, podczas gdy
cała jego dowodowa historia (ślepy werdykt, rozstrzygnięcie) dotyczyła tamtego
brzmienia. Zmierzone: **10 z 74 kandydatów** i **6 z 20 otwartych pozycji** ma dziś
polecenie inne niż w zamrożonej karcie. Rozjazd jest **ostrzeżeniem** walidatora, nie
blokadą — świadomie, bo decyzja „czy zmiana polecenia kasuje dowody\" jest merytoryczna
i należy do człowieka. Zmierzone też: **żaden** z tej dziesiątki nie jest
`gotowy_do_recenzji`, więc obecne 34 nie opiera się na starym tekście; ryzyko jest
przeniesione w czas — piątkę z nich blokuje wyłącznie `brak_rozstrzygniecia` +
`brak_slepej_recenzji` i to przy ich domykaniu ktoś musi przeczytać ostrzeżenie.

Kontrola **nie jest** podpięta pod `tools/gates.sh` — dopóki lista nie jest zamrożona, jej wynik nie powinien decydować o kolorze bramek. Wymaga tego osobna decyzja.

## Stan wdrożenia punktu 2

Od `SCHEMA_VERSION = 3` w `localbench/runspec.py` hashowany rdzeń przebiegu nie zawiera już globalnego skrótu rejestru. Podział jest taki:

| pole | co twierdzi | w `spec_id`? |
| --- | --- | --- |
| `scoring.planned_task_count`, `scoring.plan_content_hash`, `scoring.plan_rubric_hash`, `scoring.plan_set_hash`, `scoring.plan_set_label` (`ps-<12>`) | tożsamość i liczebność **zbioru zadań użytego w planie**, liczone z sygnatur per zadanie | tak |
| `scoring.interface_version`, `scoring.grader_version` | wersje współdzielonego kodu oceny i formatu zadania | tak |
| `scoring.worker_slots`, `scoring.worker_nproc` | odchylenie mechanizmu: dopisywane **tylko gdy** `LOCALBENCH_WORKER_SLOTS ≠ 1` | tak |
| `registry.task_count`, `registry.content_hash`, `registry.rubric_hash`, `registry.set_hash`, `registry.set_label` (`ts-<12>`) | **pochodzenie**: z jakiego katalogu zadań wzięto te pozycje | **nie** |
| `planned_keys` | plan razem z **kolejnością** | tak |

Kolejność jest osobno od tożsamości zbioru: `plan_set_hash` jest liczony po posortowanych kluczach, więc przetasowanie planu nie zmienia `ps-…`, a zmienia `spec_id` — bo `planned_keys` też jest w rdzeniu. To rozdzielenie jest zamierzone: „ten sam zestaw" i „ten sam plan" to dwa różne zdania.

Zmierzone na żywym rejestrze (WSL Debian, `pytest` 9.2.0, log `~/pkt2c-20261210T133758Z.log`):

| przebieg | `plan_set_label` | `plan_content_hash` | `spec_id` |
| --- | --- | --- | --- |
| plan `instr-json` + `logika-sylogizm` | `ps-3132950bdc5d` | `506b69afd3a4` | `e1e9dc96323a…` |
| plan `instr-json` | `ps-d6f26fd23d2f` | `883b9e99d221` | `a553ef71bc2c…` |

Pochodzenie w obu jednakowe: `ts-af40bd735d71`, treść `8c7826f3aee6`, rubryka `f4803d0447af`, 1786 zadań. Dawniej tymi samymi trzema skrótami opisywano i katalog, i przebieg.

`verify_runspec_integrity` nazywa po imieniu to, czego **nie** pilnuje: dla przebiegu v3 zwraca `niechronione_pola: ["registry", "states"]`. Warstwa pochodzenia jest więc celowo poza ochroną — i nie wolno przedstawiać jej podmiany jako wykrytej przez ten audyt.

**Konsekwencje dla artefaktów v2.** `spec_id` dokumentu `schema_version 2` był liczony z globalnego skrótu rejestru, czyli znaczy co innego i **nie da się go odtworzyć obecnym kodem**. `verify_runspec_integrity` mówi to wprost zamiast chować się za „nieznany format": `RunSpec schema_version 2 — tożsamość liczona z globalnego skrótu rejestru; nieodtwarzalna od schema_version 3 (pkt 2)`. Nie jest to migracja wsteczna ani tym bardziej uwierzytelnienie — pliki v2 zostają tym, czym są, a ich `spec_id` nie jest równoważny z v3.

Zachowanie trzech konsumentów, które kontrakt kazał sprawdzić, nie tylko CLI:

* **`resume`** (`localbench/resume_coverage.py`): sprzeczność `plan_set_label` / `plan_set_hash` / `grader_version` / `schema_version` → odmowa przed zapisem. Rozjazd `registry_*` albo `tasks_*` (nazwa ze schema 2) jest tylko sprawdzony co do typu i **nie blokuje** — to dokładnie ta wada, którą punkt 2 usuwa. `POLICY_VERSION` zostaje `declared-plan-v1`: opisuje arytmetykę pokrycia, a nie walidację referencji, i przesunięcie jej przy tej zmianie byłoby kłamstwem.
* **`merge`** (`localbench/merge_utils.py`): odrzuca po `plan_set_hash` („różny ZESTAW UŻYTY W PLANIE"), a rozjazd pochodzenia **zapisuje** jako `pochodzenie_rejestru_rozbiezne: true` bez odmowy. Dokument bez `plan_set_hash` (v2) nie dostaje tej ulgi — dla niego zostaje dawne, ostrożniejsze porównanie skrótów, bo nie ma czym się powołać na identyczny zestaw.
* **`report`** (`localbench/report.py`): nagłówek ma dwa zdania — „Katalog pytań (pochodzenie)" mówi o rejestrze (`ts-…`, 1786), „Zestaw w planie" o tym, na czym policzono liczby (`ps-…`, 2). Bez tożsamości zestawu raport pokazuje liczebność planu i jawnie przyznaje, że jej nie zna, zamiast milczeć.

Całość pilnuje `tests/test_runspec_pochodzenie_rejestru_nie_jest_tozsamoscia_zestawu.py` (12 przypadków): reprodukcja eksperymentu z tego dokumentu (mutacja poza planem nie rusza `spec_id`, a pochodzenie musi się ruszyć, bo test nie może udawać, że czegoś dotknął), wrażliwość na członkostwo, treść, rubrykę, liczebność i kolejność, wersjonowanie współdzielonego kodu oceny, trzy odmowy fail-closed (pusty plan, duplikaty, klucz planu poza rejestrem) oraz po jednym przejściu przez `merge` i `report`. Przebieg partii docelowej: 373 testów w 9 grupach, każda `rc=0`, ten sam log.

Czego punkt 2 **nie** robi: nie memoizuje pełnych przejść rejestru (to osobna decyzja, bo cache może zamaskować zmianę gradera), nie rusza `manifest/core-v1.json` ani polityki admitowania, i nie czyni artefaktów v2 porównywalnymi z v3.

## Stan wdrożenia punktu 3

Od tej wersji mianownik wyniku ma nazwę, a pokrycie niepełne jest podpisane jako niepełne. Zmienione miejsca to wyłącznie **znakowanie**: kolejność rankingu ani liczby punktowe nie zostały przestawione.

### Jedna definicja, nie cztery kopie progu

`localbench/pokrycie.py` jest właścicielem progu (`PROG_POKRYCIA = 90,0`), nazw mianownika i stanów. Dawniej ta sama liczba żyła osobno w trzech miejscach `report.py` (sort tabeli konsoli, sort tabeli Markdown, wybór `winner()`) i czwarty raz w audycie liczników — podniesienie progu rozjeżdżało definicje po cichu. Moduł jest osobny, a nie dołożony do `scoring`, z powodów praktycznych: `report.py` bywa uruchamiany poza repozytorium i na świeżym checkoutcie, a `from .scoring import ...` wciąga `localbench.tasks`, czyli budowę rejestru 1786 zadań. `pokrycie.py` nie importuje niczego z pakietu.

| stan | kiedy | jak wygląda w raporcie |
| --- | --- | --- |
| `pelne` | mianownikiem jest plan, a `coverage_pct ≥ 90` | bez etykiety — oznaczamy niepełne, nie normalne |
| `niepelne` | mianownikiem jest plan, pokrycie pod progiem | `· NIEPEŁNY`, adnotacja „wynik NIEPEŁNY (pokrycie pod progiem), nieporównywalny z pełnym” |
| `nieznane` | brak deklaracji planu albo dokument starszy niż pole | `· mianownik bez planu`, „pokrycie NIEZNANE (brak deklaracji planu)” |

Trzeci stan nie jest ostrożnością stylistyczną: `scoring.summarize()` bez argumentu `planned` przyjmuje mianownik „ile zapisaliśmy”, więc `coverage_pct == 100,00` znaczyło tyle co „każda znana odpowiedź ma ocenę”, a nie „każde zaplanowane zadanie wysłano”. Teraz ta różnica jest w dokumencie, nie w domyśle czytającego: `coverage_basis` to `plan`, `zapisane` albo `nieznana`.

Podstawa to pomiar przytoczony w kontrakcie, odtworzony od nowa na prawdziwej `score_pct` w `tests/test_pokrycie_para_ocenione_i_zaplanowane.py`: dwa zadania o równych wagach z ocenami 1 i 0 dają **50,00%**, a po oznaczeniu drugiego jako awarię infrastruktury ta sama funkcja daje **100,00%** z jednego ocenionego. Obie liczby są prawdziwe; bez pary ocenionych i zaplanowanych nie da się ich od siebie odróżnić.

### Gdzie stoi mianownik

| miejsce | jak wygląda po zmianie |
| --- | --- |
| tabela Markdown | kolumna `Pokrycie (ocen./plan.)`, komórka `50.00% 5/10 · NIEPEŁNY` |
| podsumowanie konsoli | tabela konsoli **nie ma** kolumny pokrycia, więc dostaje dopisek `NIEPEŁNE POKRYCIE — …` z wyliczeniem wierszy: `#1 m 5/10 (50.00%, NIEPEŁNY)` |
| werdykt raportu | `… pkt ważonych, ocenionych 3/5)` + adnotacja o stanie |
| `run` (runner) | linia warstwy jakości i linia mini-SWE dostają parę oraz adnotację stanu |
| `merge`/`resume` w CLI | linia `WYNIK:` z parą i adnotacją stanu |
| mini-SWE w raporcie | komórka `100.00% 2/2 · plan 5 · NIEPEŁNY`, bullet „… repo, zaplanowanych 5” |

### Nowe pola — tylko dodane

Warstwa jakości: `coverage_basis`, `coverage_state`. Warstwa mini-SWE: `planned_repos`, `scored_repos`, `coverage_basis`, `coverage_pct`, `coverage_state`. `SCHEMA_VERSION` się nie zmienia, bo pola nie ruszają tożsamości przebiegu (hashowany rdzeń to RunSpec, nie podsumowanie) ani formatu dokumentu, a wszyscy konsumenci czytają je przez `.get()`.

`total` mini-SWE **pozostaje** mianownikiem wyniku, czyli repo bez awarii infrastruktury (wada #52) — to nie jest plan. Celowo te dwie liczby mogą się różnić: `coverage_pct` warstwy liczy repo, które wróciły z oceną, względem wszystkich wybranych. Przy pustym wyborze `coverage_pct` to `null`, a nie `0,00` — zero repozytoriów to brak pomiaru, nie pokrycie zerowe.

### Audyt liczników

`tools/audits/coverage_counter_audit.py` dostał licznik `niezgodny_stan`: jeśli plik deklaruje `coverage_state`, audyt sprawdza, czy nie przeczy własnemu procentowi i własnemu mianownikowi (`pelne` przy 40%, `pelne` bez nazwanego `coverage_basis`). Dokument starszy niż pole nie dostaje sygnału za jego brak. Audyt nadal nie ustala, która z liczb jest prawdziwa — tylko czy plik nie twierdzi dwóch naraz.

### Czego punkt 3 nie robi

Nie przestawia rankingu: spychanie wierszy z pokryciem pod progiem na koniec tabeli i preferencja `winner()` działają jak wcześniej, zmieniło się tylko źródło progu. Nie zamienia awarii infrastruktury w błąd modelu (`infra_skips` osobno, `model_errors` osobno). Nie miesza warstw — `speed` i mini-SWE mają własne pary i nie wchodzą do procentu jakości. Nie dowodzi prawdziwości planu: po `resume` `not_sent_tasks` nadal jest `null`, bo brak rekordu nie dowodzi, że zadania nie wysłano. Nie migruje artefaktów dawnych przebiegów — one po prostu nie mają nowego pola i dostają stan `nieznane`.

### Pomiary

WSL Debian (4 rdzenie, Python 3.13, `pytest` 9.2.0 + `pytest-xdist` 3.8.0).

Pełna bramka `bash tools/gates.sh --parallel=4` na drzewie z punktem 3: **rc=0**,
`7723 passed, 249 skipped, 1 xfailed in 760,95 s`, manifest
`ts-af40bd735d71 8c7826f3aee6 f4803d0447af 1786 ZGODNY True`, TaskSpec v3
`{"ok": 5, "checks": 5, "bledy": 0, "wszystkie_ok": true}`, log
`~/gate-logs/20261210T153134Z`. Powtórka kilka minut wcześniej, na drzewie
różniącym się jedną zdublowaną linią importu w `mini_swe.py`: `rc=0`,
`7723 passed … in 740,69 s`, `~/gate-logs/20261210T151756Z`. Przyrost wobec
pkt 2 to `7702 → 7723`, czyli dokładnie strażnik: `21 passed in 2,41 s`
(`~/pkt3check-20261210T151329Z.log`).

Grupy celowe, dwie partie (`~/pkt3-20261210T145955Z.log`,
`~/pkt3b-20261210T150523Z.log`). Tych wierszy **nie wolno sumować** — pliki
dobierane globami zachodzą na siebie (ten sam plik bywa w grupie mini-SWE
i w grupie merge):

| grupa | plików | wynik |
| --- | --- | --- |
| pokrycie-semantyka | 8 | 21 passed, 3 skipped |
| `resume` i pokrycie | 7 | 106 passed |
| raport Markdown | 9 | 62 passed, 1 skipped |
| raport konsoli | 3 | 31 passed |
| audyty liczników | 2 | 68 passed |
| mini-SWE (+globy) | 65 | 778 passed, 15 skipped, **1 failed** |
| merge i CLI (+globy) | 42 | 229 passed, 6 skipped, **1 failed** |
| postęp (progress) | 38 | 21 passed |
| podsumowania i jakość | 14 | 82 passed |
| strażnik pkt 3 | 1 | 21 passed |

Te dwie czerwienie nie pochodzą z tego drzewa. `test_0607_reference_answers_score_high`
i `test_1230_0194_duplicate_client_names_group_by_client` padają identycznie na
czystym `a3ecef5` bez punktu 3 (`2 failed in 122,81 s` tam i `2 failed in 120,00 s`
tu — log `~/pkt3check-20261210T151329Z.log`), a bramka je odselekcjonowuje
(`2 deselected` przy `-m "not toolchain"`). Przyczyny: na tej maszynie brak
node/PGlite oraz odpowiedzi wzorcowe części zadań, które nie przechodzą własnych
ewaluatorów statycznych. To osobna sprawa do decyzji, nie element punktu 3.

## Plan dopuszczenia

1. **Najpierw 24 zadania pilotażowe.** Zróżnicować typy: wynik liczbowy, pary/relacje, format strukturalny, rozumowanie, odpowiedź otwarta i zadanie wykonywalne. Uwzględnić PL i EN oraz różne trudności. Z góry ustalić przekroje, zachować powód wykluczenia i nie dobierać zadań do wyniku jednego modelu. Jeśli ścieżki wykonania nie da się wiarygodnie odtworzyć w izolacji, nie włączać jej do rdzenia ani nie przedstawiać statycznego zastępstwa jako testu wykonania.
2. **Karta zadania:** cel i wymagania obowiązkowe, pełna odpowiedź wzorcowa, zasady częściowego wyniku, dokładny prompt, wejścia i środowisko oceny. Przepuścić przez realną ścieżkę wzorzec, przynajmniej dwie różne poprawne odpowiedzi i cztery negatywy: naturalny błąd oraz, gdzie mają sens, zamiana relacji, negacja i sprzeczny wniosek. Dla kodu stosować analogiczne przypadki wykonania i wadliwe implementacje; dla kontraktów zamkniętych — błędne wartości i typy. Nie dodawać sztucznej mutacji, jeśli jej poprawność jest niejasna; odnotować zastąpienie. Przy takim minimum pilotaż oznacza co najmniej 168 ocen, a 120 zadań — 840, przed dodatkowym zestawem kontrolnym.
3. **Niezależna recenzja:** osoba inna niż autor zadania lub naprawy samodzielnie wyprowadza rozwiązanie, ocenia przypadki bez oglądania wyników automatu i dopiero potem rozstrzyga rozbieżności. Zapis przyjęcia wiąże identyfikację autora i recenzenta, wersje, decyzję oraz dowody. Brak recenzji, błędnie zaliczony negatyw, odrzucony pełnoprawny pozytyw, nieuzasadnione częściowe punkty albo niezgodność promptu ze wzorcem blokują przyjęcie. Poprawki mają przechodzić także przypadki trzymane poza pętlą dostrajania. Sama samoocena modelu nie jest niezależnym recenzentem.
4. **Dopiero po pilotażu zwiększyć do około 120.** Zamrozić zestaw przed pomiarem, publikować wyniki per grupa i pokrycie, użyć różnych rodzin modeli i powtórek. Redukować bliskie duplikaty; 120 podobnych pytań nie zastąpi przekroju kompetencji. Jeżeli wyniki modeli są bliskie lub mało jest różniących się ocen par, raportować niepewność, nie wymuszać rankingu. Jakość rubryk i moc rozróżniania modeli to osobne warunki.

## Punkty odniesienia

CheckList rozróżnia przypadki minimalne, niezmienniki i oczekiwane zmiany wyniku.[1] To użyteczny podział do projektowania prób, nie dowód, że ich przejście waliduje całą dziedzinę.

SWE-bench Verified jest przykładem wydzielenia podzbioru po recenzji merytorycznej.[2] Późniejszy audyt pokazał, że przegląd nie usuwa ryzyka nadmiernie wąskich testów ani zapamiętania publicznych zadań.[3]

EvalPlus pokazał, że rozszerzenie testów wykonawczych wykrywa wcześniej zaliczane błędne programy i może zmienić kolejność modeli.[4]

Autorzy MT-Bench wskazali między innymi wpływ pozycji odpowiedzi na ocenę sędziów LLM.[5] To dodatkowy powód, by nie opierać dopuszczeń na samoocenie.

## Odtworzenie

Użyć checkoutu podanego w zapisie sondy. Z JSON można powtórzyć każde wywołanie `_evaluate(get_task(row['key']), row['answer'])` po sprawdzeniu `build_user_prompt(task) == row['prompt']`. W weryfikacji Windows z Pythonem 3.13.17 przeszły 32 testy regresji dotyczące oceny, częściowych punktów i RunSpecu. Sonda nie uruchamiała modeli, nie mierzyła rozdzielczości rankingu i nie walidowała infrastruktury dla zadań wykonywalnych.

## Sources

[1] https://aclanthology.org/2020.acl-main.442
[2] https://openai.com/index/introducing-swe-bench-verified
[3] https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified
[4] https://proceedings.neurips.cc/paper_files/paper/2023/hash/43e9d647ccd3e4b7b5baab53f0368686-Abstract.html
[5] https://papers.nips.cc/paper_files/paper/2023/hash/91f18a1287b398d378ef22505bf41832-Abstract-Datasets_and_Benchmarks.html
