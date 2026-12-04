# Trzecia partia pilotażu: kolejnych 25 kandydatów

[Wybór i obszary prób](../JSONdata/audit_data/pilot-rdzenia-25b-wybor.json), SHA-256 `2f88e31895a4af90c396e3e63730029cbd71bfc2d135c095456a80a330a91d0e`. Celowy dobór bez wyników modeli, niereprezentatywny dla katalogu. Zadań ani dokładnych promptów nie powtórzono względem [pierwszych 24](pilot-rdzenia-24.md) i [drugiej partii 25](pilot-rdzenia-25.md), zarówno w ich wersjach zamrożonych, jak i obowiązujących w chwili doboru. Przekroje: 4 wyniki liczbowe, 4 pary i relacje, 4 wymagania formatu, 4 zadania rozumowania, 4 odpowiedzi otwarte i 5 zadań wykonawczych (cztery Python, jedno SQLite). Poziomy 1–5, 15 dziedzin, 23 zadania PL i 2 EN.

CLI `run --layers quality --dry-run --no-shuffle --task …` znalazło dokładnie 25 z 1786 zadań, bez odpytania modelu i zapisu wyników. Produkcyjny `RunSpec` (`50e5d530ee4b067de2b682c0d199c0167ea073bfb8adde787bc4c5a6e9cba5a2`) zawierał dokładnie 25 zgodnych par promptów system/user; `Plan.states` zawierał 25 stanów `pending`.

## Baza (`ts-9254fa80a4f5`)

[Zamrożone karty](../JSONdata/audit_data/pilot-rdzenia-25b-karty.json), SHA-256 `c40cefbf93561fdb36180973044a1ff71576de71a31ae1257ca84ee2ccdc136f`. Przed pierwszą oceną zapisano 175 różnych par zadanie–odpowiedź: 25 wzorców, 50 alternatyw i 100 negatywów. Oczekiwania z kart nie są jeszcze niezależnymi werdyktami. Dotyczy to także poprawności wzorców: np. `stat-odchylenie` w referencji pomija wymagane dwa miejsca dziesiętne, a `prob-urny-bayes` skraca etykietę prawdopodobieństwa. Wzorców i poleceń nie zmieniono po obejrzeniu wyników.

[Pierwszy replay w izolowanym WSL](../JSONdata/audit_data/pilot-rdzenia-25b-replay-ts-9254fa80a4f5.json), SHA-256 `1cd5300929a9b22966faae232dbbcc70c675f33967b9f63f567e4e355a362ad0`: 131/175 zgodności i 44 rozbieżności na 21 zadaniach. Według kart zaliczono 28 negatywów, a 16 alternatyw straciło pełne punkty (11 poniżej progu, 5 nadal zaliczonych). Wszystkie wzorce uzyskały pełną ocenę; żadnej próby nie pominięto.

## Pierwsze naprawy (`ts-0d217e3662f1`)

- `en-article-choice` i `en-collocations`: całe słowo na każdą pozycję, bez sprzecznych opcji i zaliczania fragmentów dłuższego słowa. Jeden błędny przedimek nie daje już zaliczenia.
- `log-notacja-zbiorow` i `mat-ciag-geometryczny`: wiązanie wszystkich wartości z ich polami; odrzucanie powtórzeń i sprzecznych wyników. Równoważny ułamek i inna kolejność elementów zbioru są dopuszczalne.
- `kod-statystyki`, `kod-liczby-rzymskie`, `kod-json-flatten`: egzekwowanie istniejącego wymogu jednego bloku Python bez dodatkowego tekstu. Zakaz `statistics` nadal jest sprawdzany na odpowiedzi z prawidłowym ogrodzeniem.
- `sqlite-podstawy`: fixtura rozróżnia dobór według pensji od wpisania identyfikatorów znanych z przykładu; zawiera wartości tuż poniżej i powyżej progu oraz nową najwyższą pensję. Prompt i wzorzec nie uległy zmianie.

[Replay po pierwszych naprawach](../JSONdata/audit_data/pilot-rdzenia-25b-replay-ts-0d217e3662f1.json), SHA-256 `ae7cc7cd3c80f8c6099a114592ff3b7fbacbe40f06ed44918d692778b8fee3ae`: 145/175 zgodności. Naprawiono 13 błędnych zaliczeń i jedną niesłusznie odrzuconą odpowiedź. Nie pojawiła się żadna nowa rozbieżność na zamrożonych kartach. Pozostałe 30 rozbieżności to 15 zaliczonych negatywów i 15 niedokredytowanych alternatyw (10 poniżej progu oraz 5 nadal zaliczonych) według kart; do niezależnego rozstrzygnięcia.

Przeszło 698 wybranych testów w izolowanym WSL i 30 statycznych testów Windows. Wszystkie 1608 statycznych wzorców dostało pełną ocenę. Windows odtworzył te same 140 statycznych ocen co WSL. Replaye dwóch poprzednich partii pozostały identyczne bajt w bajt. Manifest zmienił siedem rubryk i jedną fixturę; TaskSpec v3 bez zmian. Nie odpytywano modeli. Nie dopuszczono zadań do `core-v1`.

## Ślepa recenzja i naprawy (`ts-055682c6dfe0`)

[Surowe werdykty](../JSONdata/audit_data/pilot-rdzenia-25b-slepa-recenzja.json) i [zestawienie kart, wyników i recenzji](../JSONdata/audit_data/pilot-rdzenia-25b-rozstrzygniecia.json): 69 odpowiedzi pełnych, 104 do odrzucenia i 2 niejednoznaczne. Wszystkie 175 werdyktów powiązano z dokładnym tekstem, kartą i oboma wcześniejszymi ocenami. Po pierwszych naprawach recenzja potwierdziła 15 błędnych zaliczeń, 10 poprawnych odpowiedzi poniżej progu i 5 zaliczonych bez pełnej oceny. Osobno odnotowano sześć rozbieżności co do wzorca oraz dwa sporne wymagania formatu.

- Wyniki liczbowe muszą być przypisane do właściwej etykiety, mieć wymaganą precyzję i nie mogą przeczyć sobie nawzajem. Wynik Bayesa można zapisać równoważnym ułamkiem, ale nie odwracając warunku.
- Grader przyjmuje poprawne krótkie polskie frazy, liczy słowa w trzech zadanych zdaniach oddzielnie od wyjaśnienia i sprawdza każdą parę antonimów w osobnym wierszu. Uznaje obie kolejności członów w dowodzie przez rozdzielność.
- Zadania opisowe sprawdzają wymagane elementy odpowiedzi zamiast samych słów kluczowych, m.in. kompletność poprawionego zdania, poprawne warunkowanie w definicji p-value, dwie składnie napisu w YAML oraz rozróżnienie skutku operacji HTTP od statusu odpowiedzi. Nadal są to ograniczone rubryki tekstowe, nie ogólna ocena semantyczna.
- `kod-json-flatten` sprawdza zachowanie pustego składnika ścieżki także wtedy, gdy jest on kluczem obiektu nadrzędnego. Python i SQLite odtworzono przez produkcyjny worker w izolacji.

[Decyzje dotyczące ośmiu spornych prób](../JSONdata/audit_data/pilot-rdzenia-25b-decyzje-kontraktu-ts-055682c6dfe0.json): poprawiono lub uproszczono sześć wzorców. Stary wzorzec zadania z monetą nadal zalicza, bo poprawnie podaje niezależność, prawdopodobieństwo i nazwę błędu; zastąpiono go krótszym, bez niejednoznacznej dygresji. Dwa prompty doprecyzowano zgodnie z istniejącymi testami: współczesny zapis odejmujący liczb rzymskich oraz kolejność kolumn `imie`, `pensja`. Te decyzje nie zmieniają zapisanych ślepych werdyktów ani zamrożonych kart.

[Replay w izolowanym WSL](../JSONdata/audit_data/pilot-rdzenia-25b-replay-ts-055682c6dfe0.json), SHA-256 `eff8d421cf1d444db736aaaadfdf990bc704c10b37cb48e53dc064cda1b1073c`: **175/175 według aktualnego kontraktu** po naprawieniu wszystkich 30 potwierdzonych rozbieżności; **170/175 na pierwotnych tekstach i oczekiwaniach kart**. Pięć różnic to zastąpione wzorce, które nowa ocena prawidłowo odrzuca. Wszystkie 25 aktualnych wzorców ma pełną ocenę i nie pominięto żadnej próby. Windows odtworzył te same 140 ocen statycznych, a wszystkie 1608 statycznych wzorców rejestru dostało pełne punkty. Odtworzone replaye dwóch wcześniejszych partii są identyczne bajt w bajt z ich zapisanymi wynikami.

Manifest wersji zmienia 14 rubryk i pozycje treści ośmiu zadań; TaskSpec v3 zmienia metadane sześciu wzorców, bez zmian typu verifiera lub wymagań wykonania. Wynik dotyczy tej baterii, nie kalibracji całego katalogu. Nie odpytywano modeli i nie dopuszczono zadań do `core-v1`.

W Windows przeszło 78 wybranych regresji statycznych. W powtórzonym przebiegu w izolowanym WSL przeszły wszystkie 834 wybrane testy. Pierwszy przebieg miał pojedynczy wynik 0,50 zamiast 1,00 dla wzorca `linux-potok`, spoza tej partii; ten sam test uruchomiony osobno przeszedł przed i po zmianach. Nie zmieniano gradera `linux-potok`.

## Poprawki po niezależnej recenzji kodu (`ts-de6983a09f82`)

- `rest-idempotencja`: uzasadnienie GET lub DELETE nie zastępuje uzasadnienia PATCH. Odpowiedź może wyjaśnić PATCH w jego polu albo po wyliczeniu metod; nie może twierdzić, że idempotencja PATCH jest niemożliwa.
- `yaml-h-norweski`: zaprzeczenie, że YAML 1.2 zamienia `NO` na wartość logiczną, nie jest błędem. Samo zaprzeczenie nadal nie wyjaśnia zachowania PyYAML.
- `en-h-countable`: kopia wejścia wskazana jako oryginał lub jako lewa strona korekty nie jest proponowaną odpowiedzią. Wciąż wymagane są reguła oraz pełne poprawione zdanie z zachowaniem ilości.

Manifest zmienia tylko trzy rubryki; prompty, wzorce i TaskSpec v3 pozostały bez zmian. Wszystkie trzy replaye są identyczne bajt w bajt z zapisanymi wynikami. Nowe regresje rozszerzają pokrycie poza zamrożone karty, zamiast zwiększać wynik pilotażu. Przeszło 744 wybranych testów w izolowanym WSL, 89 statycznych regresji w Windows i wszystkie 1608 statycznych wzorców.

## Niestabilne wykonanie `linux-potok` w WSL

Osobna sonda wykazała, że 3 z 20 kolejnych ocen tego samego wzorca spadły do 0,50. Stderr zawierał `failed to spawn thread` oraz `Resource temporarily unavailable`, mimo że ostatnie polecenie potoku zwracało 0. Zainstalowany `sort` (uutils coreutils 0.10.0) domyślnie dobiera rozmiar puli wątków do liczby dostępnych CPU; w tej ścieżce dwie instancje `sort` pracują jednocześnie. Testy grup oceny zapisują teraz diagnostykę przy nieoczekiwanej ocenie.

Worker Bash na Linuksie widzi jeden CPU zamiast dwunastu na badanej maszynie. Regresja sprawdza, że limit 64 procesów/wątków pozostał bez zmian i nie zmieniono affinity procesu nadrzędnego. Po poprawce wzorzec otrzymał 1,00 w 20/20 kolejnych ocenach. W izolowanym WSL przeszły 873 wybrane testy; pominięto test uruchomienia Kotlin z powodu brakującego narzędzia. W Windows przeszło 12 wybranych testów bez wymagań wykonawczych. Wszystkie trzy replaye i oba manifesty są zgodne; grader i kontrakt `linux-potok` pozostały bez zmian.
