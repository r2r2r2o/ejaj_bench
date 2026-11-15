"""Etap 28 — partia 6: H/V/U do 4/4/4 w dziedzinach partii 3b (cz. 1).

Dziedziny: bash, csharp, debug, instrukcje.

Zasady (wyuczone na partiach 1–5):
  * grupa `must_have` to FRAZA-KONKLUZJA, nigdy słowo z promptu,
  * H = 4 grupy, V = 5, U = 6,
  * `solution` musi trafiać we WSZYSTKIE grupy dosłownie (uwaga na odmianę!),
  * dla zadań „napisz kod" oceniamy konkretne użycie, nie obecność słowa.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [

        # ═════════════════════════════════════════════════════════════ BASH ══
        Task(key="bash-h-ifs-rozszerzenie", domain="bash", difficulty=3, tags=["edge", "statyczna"],
             title="Bash: IFS i rozdzielanie słów (hard)",
             prompt=(
                 "Pętla `for f in $lista` działa dla prostych nazw, a przy nazwach ze spacjami "
                 "rozbija je na kawałki. Wyjaśnij, co robi powłoka z niecytowaną zmienną."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['rozdzielanie słów', 'rozdzielaniu slow', 'word splitting', 'dzielenie na slowa'],
                 ['niecytowan', 'cytowanie', 'cudzyslow', 'bez cudzyslowow'],
                 ['tablic', 'array', 'mapfile', 'tablica'],
                 ['spacj w nazwie', 'spacja rozbija', 'nazwy ze spacjami', 'rozpada sie'],
             ]),
             solution=(
                 "Niecytowana zmienna przechodzi przez ROZDZIELANIE SŁÓW po znakach z IFS "
                 "(domyślnie spacja, tab, nowa linia) — dlatego nazwa ze spacjami rozpada się na "
                 "kilka elementów. Poprawka: cytować (`\"$lista\"`, `\"$@\"`) albo trzymać kolekcję "
                 "w TABLICY i iterować po `\"${tablica[@]}\"`, ewentualnie czytać po linii przez "
                 "`mapfile`."
             ),
             expect="Niecytowana zmienna przechodzi word splitting po IFS; cytuj lub użyj tablicy."),

        Task(key="bash-h-kod-wyjscia-potoku", domain="bash", difficulty=3, tags=["edge", "statyczna"],
             title="Bash: kod wyjścia potoku (hard)",
             prompt=(
                 "Skrypt sprawdza `if polecenie | grep wzor; then`, ale wynik jest zawsze "
                 "pozytywny. Wyjaśnij, czyj kod wyjścia widzi `if`."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['ostatniego polecenia', 'status ostatniego', 'prawostronn', 'rightmost'],
                 ['pierwszy niezerowy', 'pierwszy blad', 'pierwszy niezerowy status'],
                 ['pipefail', 'set -o pipefail'],
                 ['kod wyjscia', 'exit code', 'status potoku'],
             ]),
             solution=(
                 "W potoku status bierze się z OSTATNIEGO polecenia — tu z `grep`, a nie z tego "
                 "pierwszego. Jeśli chcesz status prawostronnego, ale wykrywać błąd wcześniejszego, "
                 "włącz `set -o pipefail`: wtedy potok zwraca pierwszy niezerowy status. Bez "
                 "`pipefail` `if` widzi tylko kod wyjścia `grep`."
             ),
             expect="Potok zwraca status ostatniego; pipefail daje pierwszy błąd."),

        Task(key="bash-h-glob-vs-regex", domain="bash", difficulty=3, tags=["edge", "statyczna"],
             title="Bash: glob a rozszerzone wzorce (hard)",
             prompt=(
                 "Chcesz dopasować pliki kończące się na `.log` lub `.txt`. `ls *.log *.txt` "
                 "wywala błąd, gdy któryś wzorzec nic nie pasuje. Jak to rozwiązać bez błędu?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["nullglob", "shopt", "glob null", "brak dopasowań nie jest błędem"],
                 ["failglob", "failglob", "błąd"],
                 ["find", "znajdź", "znajdz", "szukaj"],
                 ["extglob", "rozszerzon", "rozszerzony wzorzec", "+(", "@("],
             ]),
             solution=(
                 "Domyślnie niepasujący glob zostaje w poleceniu jako LITERAŁ (stąd błąd `ls`), "
                 "a nie znika. Włącz `shopt -s nullglob`, żeby niepasujący wzorzec dawał zero "
                 "argumentów. Alternatywy: `find` (nie zależy od globów powłoki) albo `extglob` "
                 "z jednym wzorcem `*.@(log|txt)`. `failglob` robi odwrotnie — wymusza BŁĄD, gdy "
                 "nic nie pasuje."
             ),
             expect="Niepasujący glob zostaje literałem; nullglob/find/extglob rozwiązują problem."),

        Task(key="bash-v-pulapka-cd-w-skrypcie", domain="bash", difficulty=4, tags=["statyczna"],
             title="Bash: skrypt zmienia katalog i niszczy wywołującego (very hard)",
             prompt=(
                 "Skrypt wywołany jako `source skrypt.sh` psuje sesję: po zakończeniu jesteś "
                 "w innym katalogu, a zmienne środowiskowe są zaśmiecone. Wyjaśnij i napraw."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["source", "kropka", ". skrypt", "wykonywany w bieżącej powłoce", "bieżącej powłoce"],
                 ["podpowłok", "podpowloce", "podshella", "osobny proces", "proces potomny"],
                 ["cd", "katalog", "wróć", "wroc", "pushd", "popd", "subshell"],
                 ["eksport", "export", "zmienne globalne", "zaśmieca", "zasmieca", "przeciek"],
                 ["local", "declare", "ogranicz", "funkcj"],
             ]),
             solution=(
                 "`source` (albo `.`) wykonuje skrypt w BIEŻĄCEJ POWŁOCE, więc każdy `cd`, "
                 "`export` i zmiana ustawień zostaje w sesji — to jest cała różnica wobec "
                 "uruchomienia w PODPOWŁOCE (osobny proces potomny). Poprawka: albo uruchamiać "
                 "skrypt bez `source`, albo w skrypcie zapamiętać katalog i wrócić "
                 "(`pushd`/`popd`), a zmienne trzymać jako `local` w funkcji i nie eksportować "
                 "ich globalnie — inaczej dochodzi do przecieku do środowiska."
             ),
             expect="source wykonuje w bieżącej powłoce; cd/export zostają. Użyj podpowłoki lub pushd/popd."),

        Task(key="bash-v-cytowanie-w-find-exec", domain="bash", difficulty=4, tags=["statyczna"],
             title="Bash: `find -exec` a znak zachęty (very hard)",
             prompt=(
                 "`find . -name '*.log' -exec rm {} \\;` działa, ale z `+` na końcu skrypt się "
                 "wywala przy dużej liczbie plików. Wyjaśnij różnicę i podaj bezpieczne użycie."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["średnik", "srednik", ";;", "jedno wywołanie na plik", "osobno dla każdego"],
                 ["+", "plus", "wiele plików naraz", "batch", "partiami"],
                 ["argument", "limit", "arg max", "zbyt długa", "za długa", "e2big"],
                 ["xargs", "-n", "-0", "null"],
                 ["cytowanie", "cudzysłow", "cudzyslow", "spacj", "nazwy z"],
             ]),
             solution=(
                 "Z `\\;` polecenie jest wołane OSOBNO dla każdego pliku, z `+` — JEDNO wywołanie "
                 "z wieloma plikami naraz (partiami). To drugie jest szybsze, ale dobija do limitu "
                 "ARG_MAX („zbyt długa lista argumentów”, E2BIG). Bezpieczniej: `xargs -0` z "
                 "`-n` (porcje) albo `find -delete`; a przy nazwach ze spacjami trzeba pilnować "
                 "CYTOWANIA i używać `-print0`, żeby spacja nie rozbiła nazwy."
             ),
             expect="\\; = per plik, + = batch (ryzyko ARG_MAX); bezpieczniej xargs -0 lub -delete."),

        Task(key="bash-v-pulapka-trap", domain="bash", difficulty=4, tags=["statyczna"],
             title="Bash: sprzątanie po przerwaniu (very hard)",
             prompt=(
                 "Skrypt tworzy katalog tymczasowy, ale po Ctrl+C zostawia śmieci. Jak zapewnić "
                 "sprzątanie w każdym scenariuszu wyjścia?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["trap", "pułapk", "pulapk", "signal"],
                 ["exit", "exitu", "na wyjściu", "on exit"],
                 ["int", "term", "hup", "sygnał", "sygnal", "ctrl+c"],
                 ["mktemp", "temp", "tymczasow"],
                 ["trap -", "wyłącz trap", "wylacz trap", "reset trap", "nie dziedzicz"],
             ]),
             solution=(
                 "Trzeba ustawić `trap` na `EXIT` (sprząta przy każdym wyjściu: normalnym, "
                 "przez `exit`, błąd) oraz osobno na `INT`/`TERM`/`HUP` (Ctrl+C, kill). Katalog "
                 "tworzyć przez `mktemp -d`, żeby nazwa była unikalna. Ważne: w funkcji "
                 "sprzątającej zrobić `trap - EXIT` przed własnym wyjściem, inaczej trap może "
                 "odpalić się rekurencyjnie."
             ),
             expect="trap na EXIT + INT/TERM; mktemp -d; trap - EXIT w sprzątaniu."),

        Task(key="bash-u-rownoleglosc-bezpieczna", domain="bash", difficulty=5, tags=["statyczna"],
             title="Bash: 500 zadań równolegle bez zabicia maszyny (ultra hard)",
             prompt=(
                 "Masz 500 pozycji do przetworzenia i chcesz wykorzystać wiele rdzeni, ale nie "
                 "przeciążyć systemu. Zaprojektuj rozwiązanie i wskaż ryzyka."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["xargs", "parallel", "gnu parallel", "-p", "jobs"],
                 ["limit", "współbieżnoś", "wspolbieznos", "max-procs", "ile naraz", "pula"],
                 ["spacj", "spacja", "null", "-0", "print0", "cytowan"],
                 ["kod wyjścia", "status", "błąd", "blad", "nie zgin", "zbierz"],
                 ["log", "wyjście", "wyjscie", "wynik", "wyniki", "plik"],
                 ["pamięć", "pamiec", "ram", "io", "dysk", "obciąż", "obciaz"],
             ]),
             solution=(
                 "Użyć `xargs -P N` (albo GNU `parallel`) jako puli o LIMICIE WSPÓŁBIEŻNOŚCI — "
                 "zadania idą partiami po `-P` naraz, a nie 500 procesów na raz. Argumenty "
                 "przekazywać przez `-0`/`print0`, bo nazwy ze SPACJĄ inaczej się rozjadą. Trzeba "
                 "zbierać KOD WYJŚCIA każdego zadania (xargs zwraca 123, gdy któreś padło) i pisać "
                 "LOG/wyniki do osobnych plików — inaczej wyjścia się przeplatają. Ryzyka: "
                 "przeciążenie PAMIĘCI i I/O przy zbyt dużym `-P`, brak limitu czasu zawiesza "
                 "całą pulę."
             ),
             expect="xargs -P / parallel + limit, -0 dla spacji, zbiór kodów i logów; pilnuj RAM i I/O."),

        Task(key="bash-u-ciasteczka-bezpieczne", domain="bash", difficulty=5, tags=["statyczna"],
             title="Bash: skrypt z hasłem w ciasteczku (ultra hard)",
             prompt=(
                 "Napisz skrypt, który pobiera dane z API z tokenem pobranym ze zmiennej "
                 "środowiskowej i nie wycieka go do logów ani do listy procesów. Wskaż pułapki."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["curl", "wget", "http"],
                 ["-h ", "--header", "authorization", "nagłówek", "naglowek"],
                 ["set +x", "xtrace", "nie loguj", "bez logowania", "maskuj", "redakcj"],
                 ["ps", "lista procesów", "lista procesow", "argumenty", "argv", "widać w ps"],
                 ["plik", "chmod", "600", "uprawnie", "netrc", "config"],
                 ["kod wyjścia", "status", "sprawdź odpowiedź", "sprawdz odpowiedz", "http_code"],
             ]),
             solution=(
                 "Token przekazywać przez nagłówek w `curl -H \"Authorization: Bearer $TOKEN\"` "
                 "(albo plik `.netrc`/config z `chmod 600`), nigdy jako argument `-u`/URL — "
                 "argumenty widać na liście procesów przez `ps` i w historii powłoki. W skrypcie "
                 "wyłączyć `xtrace` (`set +x`) albo maskować token, żeby nie trafił do logu. "
                 "Czytać sekret z pliku o uprawnieniach 600 albo ze zmiennej środowiskowej, nie "
                 "z argumentu. Na końcu sprawdzić `http_code`/kod wyjścia, bo cichy 401 daje "
                 "puste dane."
             ),
             expect="Nagłówek zamiast argumentu (ps!), set +x, plik 600, sprawdzenie http_code."),

        Task(key="bash-u-bezpieczne-usuwanie", domain="bash", difficulty=5, tags=["statyczna"],
             title="Bash: usuwanie plików bez samobójstwa (ultra hard)",
             prompt=(
                 "Skrypt ma czyścić katalog z plików starszych niż 30 dni. Zaprojektuj go tak, "
                 "żeby nie dało się skasować niczego poza celem."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["-maxdepth", "maxdepth", "ogranicz", "tylko w tym katalogu", "bez podkatalog"],
                 ["mtime", "30 dni", "starsze", "newer", "czas"],
                 ["-print", "dry", "test", "symulacj", "najpierw pokaz", "sprawdz"],
                 ["zmienn", "quoted", "cytuj", "spacj", "null", "print0"],
                 ["zmienna", "nie ustawion", "unset", "set -u", ":?", "wymagaj", "walidacj"],
                 ["rm -rf", "rm -r", "ryzyk", "zabezpiecz", "guard"],
             ]),
             solution=(
                 "`find` z `-maxdepth 1` ogranicza do TEGO katalogu (bez schodzenia w "
                 "podkatalogi), `-mtime +30` wybiera STARSZE pliki, a `-print` w trybie DRY-RUN "
                 "pozwala najpierw zobaczyć, co poleci. Ścieżkę celu trzymać w ZMIENNEJ i "
                 "sprawdzać, czy jest ustawiona i niepusta (`:?` przy `set -u`), bo `rm -rf "
                 "\"$PUSTA\"/…` kasuje wszystko. Nazwy ze SPACJĄ obsłużyć przez `-print0` z "
                 "`xargs -0`/`while read -d ''` i CYTOWAĆ zmienne. Dopiero po weryfikacji "
                 "podmienić `-print` na `-delete`."
             ),
             expect="-maxdepth 1 + -mtime +30 + dry-run -print; waliduj zmienną, -print0, potem -delete."),

        # ═══════════════════════════════════════════════════════════ CSHARP ══
        Task(key="cs-h-lock-wartosc", domain="csharp", difficulty=3, tags=["edge", "statyczna"],
             title="C#: `lock` na wartości, nie na obiekcie (hard)",
             prompt=(
                 "Kod robi `lock (this)` w jednej klasie i `lock (typeof(X))` w drugiej. "
                 "Wyjaśnij, dlaczego to ryzykowne i jak blokować poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["prywatn", "private", "osobny obiekt", "dedykowan", "obiekt blokady"],
                 ["wewnątrz", "zewnętrzn", "wołający", "klient", "inny kod", "nie kontrolujesz"],
                 ["typeof", "typ", "globaln", "proces", "appdomain", "wszystkie instancje"],
                 ["readonly", "deadlock", "zakleszcz"],
             ]),
             solution=(
                 "`lock (this)` blokuje na obiekcie, który widzi ZEWNĘTRZNY kod — wołający może "
                 "równie dobrze zablokować ten sam obiekt i doprowadzić do zakleszczenia. "
                 "`lock (typeof(X))` jest jeszcze gorszy: to blokada GLOBALNA dla całego typu "
                 "(wszystkie instancje, cały proces). Poprawnie: PRYWATNE, dedykowane pole "
                 "`private readonly object _sync = new();`."
             ),
             expect="Blokowanie na this/typeof jest podatne na zakleszczenie; użyj prywatnego readonly obiektu."),

        Task(key="cs-h-string-vs-rozmiar", domain="csharp", difficulty=3, tags=["edge", "statyczna"],
             title="C#: `Length` a liczba znaków (hard)",
             prompt=(
                 "Walidacja odrzuca tekst z emoji, bo `tekst.Length` jest większe niż limit, "
                 "choć użytkownik widzi krótki tekst. Wyjaśnij przyczynę i poprawne rozwiązanie."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["utf-16", "utf16", "jednostk", "code unit", "16 bit"],
                 ["surrogat", "parę zastępczą", "pare zastepcza", "poza bmp"],
                 ["graphem", "grapheme", "element graficzn", "run", "StringInfo", "text element"],
                 ["StringInfo", "GetTextElementEnumerator", "StringInfo.LengthInTextElements", "Rune"],
             ]),
             solution=(
                 "`string.Length` liczy JEDNOSTKI UTF-16 (code units), nie znaki widoczne dla "
                 "użytkownika. Znak spoza BMP (np. emoji) zajmuje parę SURROGATÓW, czyli dwa "
                 "`char`. Poprawnie liczyć ELEMENTY GRAFICZNE: `StringInfo."
                 "LengthInTextElements`, `GetTextElementEnumerator` albo `Rune` (licząc runy). "
                 "Dla emoji ze skóry tonu jeden GRAPHEME może składać się z kilku run."
             ),
             expect="Length liczy jednostki UTF-16; emoji to surogaty. Licz graphemy przez StringInfo."),

        Task(key="cs-h-struktura-vs-klasa", domain="csharp", difficulty=3, tags=["edge", "statyczna"],
             title="C#: struktura kopiuje przy przypisaniu (hard)",
             prompt=(
                 "Zmiana pola w strukturze przekazanej do metody nie działa na oryginale, a ta sama "
                 "operacja na klasie działa. Wyjaśnij, dlaczego."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['kopia', 'kopiowanie', 'kopiowana', 'wartosciowa'],
                 ['typ wartosciowy', 'value type', 'typ referencyjny'],
                 ['ref', 'out', 'zwrocic nowa', 'zwrócenie nowej'],
                 ['boxing', 'zapakowan', 'rzutowanie na interfejs'],
             ]),
             solution='Struktura jest typem wartościowym (value type): przy przypisaniu i przekazaniu do metody powstaje KOPIA, więc modyfikacja działa na kopii, nie na oryginale. Klasa to typ referencyjny — kopia to tylko referencja na ten sam obiekt. Poprawnie: przekazać przez `ref`/`out`, zwrócić nową wartość (styl funkcyjny) albo użyć klasy. Uwaga na boxing przy rzutowaniu na interfejs.',
             expect="Struct kopiuje się przy przekazaniu (typ wartościowy); użyj ref/out lub zwróć nowy."),

        Task(key="cs-v-async-w-petli", domain="csharp", difficulty=4, tags=["statyczna"],
             title="C#: `await` w pętli szereguje pracę (very hard)",
             prompt=(
                 "Pętla pobiera 100 elementów po kolei i trwa 100 sekund. Jak wykonać to "
                 "współbieżnie i jakie są ograniczenia takiego rozwiązania?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["Task.WhenAll", "WhenAll", "równolegl", "rownolegl", "wszystkie naraz"],
                 ["SemaphoreSlim", "limit", "współbieżnoś", "wspolbieznos", "throttl", "pula"],
                 ["wyjątek", "wyjatek", "AggregateException", "pierwszy", "obsłuż", "obslug"],
                 ["CancellationToken", "timeout", "anulow", "przerwa"],
                 ["DbContext", "nie jest thread-safe", "thread safe", "współdzielon", "wspoldzielon", "scoped"],
             ]),
             solution=(
                 "Zbierać zadania w listę i czekać na `Task.WhenAll` — wtedy żądania lecą "
                 "RÓWNOLEGLE, nie po kolei. Bez LIMITU WSPÓŁBIEŻNOŚCI dostawca API odpowie 429, "
                 "więc trzeba `SemaphoreSlim` (pula). Gdy padnie kilka zadań, `WhenAll` rzuca "
                 "tylko PIERWSZY wyjątek, resztę trzeba przejrzeć z `AggregateException`. "
                 "Przerwanie: `CancellationToken` z timeoutem. Pułapka: `DbContext` NIE JEST "
                 "thread-safe i jest SCOPE-owany — współdzielony między równoległe zadania sypie "
                 "się, więc każdemu zadaniu daj osobny kontekst."
             ),
             expect="WhenAll + SemaphoreSlim + obsługa wyjątków + CancellationToken; DbContext nie współdziel."),

        Task(key="cs-v-record-vs-klasa", domain="csharp", difficulty=4, tags=["statyczna"],
             title="C#: `record` a równość i mutowalność (very hard)",
             prompt=(
                 "Zamieniono klasę na `record`, ale słownik przestał działać: dwa obiekty "
                 "o tych samych danych trafiają do osobnych wpisów. Wyjaśnij."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["wartościow", "wartosciow", "strukturaln", "strukturalne", "po zawartości", "po zawartosci"],
                 ["GetHashCode", "Equals", "hash", "hashcode"],
                 ["zawartość", "zawartosc", "pola", "wszystkich pól", "wszystkich pol"],
                 ["referencj", "referencyjn", "to samo miejsce", "identity"],
                 ["mutowaln", "init", "with", "niemutowaln", "nagryw"],
             ]),
             solution=(
                 "`record` ma WARTOŚCIOWĄ (strukturalną) równość — `Equals` i `GetHashCode` "
                 "liczą się z ZAWARTOŚCI wszystkich pól, a nie z tożsamości referencji. W "
                 "słowniku kluczem staje się wartość, więc… to zwykle jest pożądane, ale jeśli "
                 "klucz jest mutowalny, zmiana pola zmienia HASH i wpis znika z indeksu. "
                 "Dlatego rekordy robi się NIEMUTOWALNE (`init`, `with`), a klucze słowników "
                 "powinny być niezmienne."
             ),
             expect="record ma równość strukturalną (pola); mutowalny klucz psuje hash w słowniku."),

        Task(key="cs-v-kontener-di-cykl", domain="csharp", difficulty=4, tags=["statyczna"],
             title="C#: cykl w DI (very hard)",
             prompt=(
                 "Aplikacja nie startuje: kontener DI zgłasza cykl zależności. Jakie są przyczyny "
                 "i jak przerwać cykl bez łamania architektury?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["cykl", "cycle", "cykliczn", "pętl", "petl"],
                 ["konstruktor", "ctor", "wtrysk przez konstruktor", "zależność w konstruktorze"],
                 ["Lazy", "Func<", "fabryk", "delegat", "odrocz"],
                 ["interfejs", "rozdziel", "rozbij", "pośredni", "posredni", "wydziel"],
                 ["scoped", "transient", "singleton", "czas życia", "czas zycia", "lifetime"],
                 ["service locator", "IServiceProvider", "antywzorc", "antywzorec", "unikaj"],
             ]),
             solution=(
                 "Cykl oznacza, że A potrzebuje B w KONSTRUKTORZE, a B potrzebuje A — kontener nie "
                 "potrafi zbudować żadnego. Przerwanie: WYDZIELIĆ wspólną część do trzeciego "
                 "interfejsu, ROZBIĆ klasę albo ODROCZYĆ zależność (`Lazy<T>`, `Func<T>`, "
                 "fabryka), żeby jedno z nich powstało później. Trzeba też sprawdzić CZAS ŻYCIA: "
                 "singleton łapiący scoped to inny, często spotykany błąd konfiguracji. Nie "
                 "obchodzić tego przez `IServiceProvider` w środku klasy — to SERVICE LOCATOR, "
                 "antywzorzec, który chowa zależności."
             ),
             expect="Cykl = wzajemne zależności w konstruktorach; rozbij/wydziel lub Lazy/Func; sprawdź lifetime."),

        Task(key="cs-u-pulapka-closure-petli", domain="csharp", difficulty=5, tags=["statyczna"],
             title="C#: domknięcia w pętli i `foreach` (ultra hard)",
             prompt=(
                 "W pętli rejestrujesz 5 handlerów; wszystkie reagują na ostatnią wartość. Opisz "
                 "mechanizm, różnicę między `for` i `foreach` oraz poprawki."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ['domknięc', 'domkniec', 'closure', 'przechwytuje', 'przechwytuj'],
                 ['jedna zmienna', 'ta sama zmienna', 'wspóln', 'wspoln'],
                 ['nowa zmienna w kazdej iteracji', 'nowa zmienna w każdej iteracji', 'osobna kopia', 'osobna zmienna'],
                 ['jedna na całą pętlę', 'jedna na cala petle', 'jedna na całą petle', 'wspólny iterator'],
                 ['kopia lokaln', 'kopia lokalna', 'int copy', 'przypisz do zmiennej'],
                 ['wartość końcowa', 'wartosc koncowa', 'po pętli', 'po petli', 'rozmiarowi'],
             ]),
             solution='Wyrażenie lambda to DOMKNIĘCIE — PRZECHWYTUJE ZMIENNĄ, nie jej wartość. W `for` jest JEDNA ZMIENNA, czyli jedna na całą pętlę, więc wszystkie domknięcia widzą jej wartość końcową (po pętli iterator równa się rozmiarowi). W `foreach` od C# 5 każda iteracja dostaje nową zmienną w każdej iteracji, więc problem nie występuje. Poprawka dla `for`: zrobić kopię lokalną w ciele (`int copy = i;`) albo przejść na `foreach`.',
             expect="Closure przechwytuje zmienną; for ma jedną i (wartość końcowa), foreach nową."),

        Task(key="cs-u-wydajnosc-alokacji", domain="csharp", difficulty=5, tags=["statyczna"],
             title="C#: GC w pętli na gorącej ścieżce (ultra hard)",
             prompt=(
                 "Serwer HTTP ma wysokie opóźnienia przez GC. Kod tworzy dużo małych obiektów "
                 "w pętli. Zaprojektuj optymalizację i wyjaśnij, na czym polega kompromis."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["Span", "stackalloc", "Memory", "struct", "bez alokacji"],
                 ["ArrayPool", "pula", "pool", "współdzielon", "wspoldzielon", "reuse", "wielokrotn"],
                 ["LOH", "large object heap", "85", "duże obiekty", "duze obiekty"],
                 ["gen0", "gen1", "gen2", "pokolen", "kolekcj", "GC"],
                 ["string", "StringBuilder", "konkatenacj", "interpolacj", "string.Create"],
                 ["kompromis", "czytelno", "ryzyk", "ryzyko", "utrzymani", "złożonoś", "zlozonos"],
             ]),
             solution='Najpierw zmierzyć, potem redukować ALokacje: `Span<T>`/`stackalloc` zamiast tablic na małe bufory, `ArrayPool<T>` zamiast `new` w pętli (obiekty są WIELOKROTNIE używane, ale trzeba je zwracać i czyścić), `struct` zamiast klasy dla małych, krótko żyjących wartości. Kolekcje GC małych obiektów to gen0, przeżywalne trafiają do gen1 i gen2 — im mniej alokacji, tym rzadsza kolekcja. Duże bufory (>85 kB) lądują w LOH i prawie nigdy nie są kompaktowane, dlatego pula jest tam szczególnie ważna. Stringi: `StringBuilder`/`string.Create` zamiast KONKATENACJI i interpolacji w pętli. Kompromis: kod staje się mniej CZYTELNY i trudniejszy w UTRZYMANIU, więc optymalizuj tylko na zmierzonych gorących ścieżkach.',
             expect="Span/ArrayPool/struct, uwaga na LOH (>85 kB), StringBuilder; kompromis = utrzymanie."),

        Task(key="cs-u-kontrakt-nullable", domain="csharp", difficulty=5, tags=["statyczna"],
             title="C#: nullable reference types w granicach systemu (ultra hard)",
             prompt=(
                 "Włączono nullable reference types, ale ostrzeżenia znikają dopiero po "
                 "dodaniu `!` w kilkudziesięciu miejscach. Jak zrobić to porządnie?"
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["nie ufaj", "nie wierzymy", "walidacj", "waliduj", "sprawdź na granicy", "sprawdz na granicy"],
                 ["granic", "wejści", "wejsci", "deserializacj", "z zewnątrz", "api"],
                 ["warnings as errors", "traktuj ostrzeżenia", "traktuj ostrzezenia", "error", "build"],
                 ["ArgumentNullException", "ThrowIfNull", "ArgumentNull", "rzucaj", "wyjątek", "wyjatek"],
                 ["!", "null-forgiving", "wycisza", "tłumi", "tlumi", "ukrywa"],
                 ["NotnullWhen", "MaybeNull", "attribute", "atrybut", "adnotacj", "kontrakt"],
             ]),
             solution='`!` (null-forgiving) tylko WYCISZA ostrzeżenie, nie naprawia PROBLEMU — jeśli w tym miejscu naprawdę jest null, dostaniesz wyjątek w runtime. Porządnie: WALIDACJA na GRANICY systemu (deserializacja, API, wejście z zewnątrz), bo tam kompilator nic nie wie — użyć `ArgumentNullException.ThrowIfNull` albo `required`. W środku systemu nie ufaj `!`, tylko modeluj kontrakt: atrybuty `NotNullWhen`/`MaybeNull` opisują przypadki, których kompilator nie widzi. Do tego `Warnings as errors` w buildzie, żeby ostrzeżenia nie wróciły.',
             expect="Waliduj na granicy, nie używaj `!` do wyciszania, adnotacje i warnings-as-errors."),

        # ════════════════════════════════════════════════════════════ DEBUG ══
        Task(key="debug-h-blad-w-warunku", domain="debug", difficulty=3, tags=["edge", "statyczna"],
             title="Debug: warunek zawsze prawdziwy (hard)",
             prompt=(
                 "Funkcja zwraca wynik dla wszystkich elementów, choć miała filtrować. W kodzie "
                 "jest `if x >= 0 or x <= 10`. Co jest źle i jak formułować takie warunki?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["zawsze prawdziw", "zawsze prawdziwy", "tautolog", "zawsze spełnion", "zawsze spelnion"],
                 # `i` USUNIĘTE: jednoliterowy spójnik trafiał w KAŻDE zdanie
                 # („kontekstu i od wymagań” — 8/8 próbek śmieci). Zostaje `and`,
                 # bo to konkretna konstrukcja, której zadanie dotyczy.
                 ["and", "koniunkcj", "spójnik", "spojnik"],
                 ["zakres", "przedział", "przedzial", "od do", "dolna i górna"],
                 ["negacj", "zanegowan", "poza zakresem", "poza przedzialem", "warunek odwrot"],
             ]),
             solution=(
                 "Warunek `x >= 0 or x <= 10` jest TAUTOLOGIĄ — każda liczba spełnia jedną z "
                 "części, więc `if` jest ZAWSZE PRAWDZIWY. Do sprawdzania, czy wartość mieści "
                 "się w PRZEDZIALE, potrzebna jest KONIUNKCJA (`and`): `0 <= x <= 10`. Jeśli "
                 "chcesz wykluczyć zakres, użyj NEGACJI: `x < 0 or x > 10`."
             ),
             expect="`or` zamiast `and` daje tautologię; przedział wymaga koniunkcji."),

        Task(key="debug-h-off-by-one-indeks", domain="debug", difficulty=3, tags=["edge", "statyczna"],
             title="Debug: pętla gubi ostatni element (hard)",
             prompt=(
                 "Pętla `for i in range(len(xs) - 1)` nie przetwarza ostatniego elementu. Jak "
                 "rozpoznać ten wzorzec i gdzie jeszcze się pojawia?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['górna granica', 'gorna granica', 'granica otwarta', 'wyłączny', 'wylaczny', 'exclusive'],
                 ['o jeden', 'jeden element', 'jeden indeks', 'za wcześnie', 'za wczesnie'],
                 ['enumerate', 'zip', 'bez indeksu', 'iterator', 'iteracja po elementach'],
                 ['len(xs)', 'len(', 'pełna długość', 'pelna dlugosc', 'bez odejmowania'],
             ]),
             solution=(
                 "`len(xs) - 1` kończy pętlę o JEDEN indeks za wcześnie — to klasyczny "
                 "OFF-BY-ONE: przy `range` potrzebujesz `len(xs)`, bo górna granica jest "
                 "otwarta. Ten sam wzorzec pojawia się przy `xs[i - 1]`, przy wycinaniu "
                 "`[:-1]` (świadome pominięcie OSTATNIEGO) i przy dzieleniu przedziałów. "
                 "Najczęściej lepiej w ogóle nie liczyć INDEKSÓW: `enumerate`/`zip`."
             ),
             expect="len(xs)-1 gubi ostatni element (range jest otwarty); lepiej enumerate/zip."),

        Task(key="debug-h-cichy-wyjatek", domain="debug", difficulty=3, tags=["edge", "statyczna"],
             title="Debug: połknięty wyjątek (hard)",
             prompt=(
                 "Program kończy pracę z pustym wynikiem i bez błędu, choć dane wejściowe są złe. "
                 "W kodzie jest `except Exception: pass`. Jak diagnozować?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["połkni", "polkni", "polyka", "przechwytuje i milczy", "cicho", "tłumi", "tlumi"],
                 ["log", "logging", "traceback", "raises", "re-raise", "ponownie rzuc"],
                 ["wąsk", "wask", "konkretny wyjątek", "konkretny wyjatek", "typ wyjątku", "typu wyjątku"],
                 ["debugger", "breakpoint", "pdb", "print", "sledz", "śledź", "sledz"],
             ]),
             solution=(
                 "`except Exception: pass` POŁKNĄŁ wyjątek — program milczy i zwraca puste dane, "
                 "bo błąd został CICHO stłumiony. Diagnostyka: tymczasowo dodać `log`/`traceback` "
                 "albo `raise` (ponownie rzucić), żeby zobaczyć prawdziwą przyczynę; można też "
                 "ustawić breakpoint w `pdb` na wyjątku. Docelowo: łapać WĄSKIE typy wyjątków, a "
                 "nie `Exception`, i zawsze logować."
             ),
             expect="`except: pass` tłumi błąd; dodaj log/re-raise i łap wąskie typy."),

        Task(key="debug-v-stan-wspoldzielony", domain="debug", difficulty=4, tags=["statyczna"],
             title="Debug: dwie funkcje psują sobie dane (very hard)",
             prompt=(
                 "Wywołanie funkcji pomocniczej zmienia listę wywołującego, choć „nie powinno”. "
                 "Jak znaleźć sprawcę i jak zapobiec na przyszłość?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["ta sama referencja", "ta samą referencję", "współdziel", "wspoldziel", "alias", "nie kopia"],
                 ["mutacj", "mutuje", "modyfikuje w miejscu", "in place", "append", "sort("],
                 ["kopia", "copy", "deepcopy", "list(", "tuple("],
                 ["id(", "identyfik", "referencj", "operator is", "ta sama referencja"],
                 ["kontrakt", "dokumentacj", "dokumentuj", "typy niemutowaln", "nie mutuj"],
             ]),
             solution=(
                 "Najczęściej to ALIAS: funkcja dostała TĘ SAMĄ REFERENCJĘ (nie kopię), więc "
                 "MUTUJE dane wołującego w miejscu (`append`, `sort`, przypisanie do elementu). "
                 "Diagnostyka: porównać `id()` przed i po, sprawdzić, czy argument nie jest tym "
                 "samym obiektem co źródło. Poprawka: pracować na KOPII (`copy()`, `deepcopy`) "
                 "albo w ogóle nie mutować (zwracać nową kolekcję). Docelowo: KONTRAKT w "
                 "dokumentacji i typy NIEMUTOWALNE tam, gdzie się da."
             ),
             expect="Alias + mutacja w miejscu; kopiuj lub nie mutuj, dokumentuj kontrakt."),

        Task(key="debug-v-blad-tylko-na-produkcji", domain="debug", difficulty=4, tags=["statyczna"],
             title="Debug: działa lokalnie, pada na produkcji (very hard)",
             prompt=(
                 "Testy przechodzą, lokalnie działa, na produkcji błąd. Jakie klasy przyczyn "
                 "sprawdzać w jakiej kolejności?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["środowisk", "srodowisk", "konfiguracj", "env", "zmienne środowiskowe", "zmienne srodowiskowe"],
                 ["wersj", "version", "bibliotek", "zależnoś", "zaleznos", "lock"],
                 ["danych", "dane", "rozmiar", "wolumen", "skala", "inny zestaw"],
                 ["czas", "timezone", "strefa", "locale", "strefy czasowe", "utc"],
                 ["uprawnie", "uprawnienia", "dostęp", "dostep", "sieć", "siec", "firewall"],
                 ["log", "monitoring", "metryk", "sledz", "śledz", "reprodukcj"],
             ]),
             solution=(
                 "Kolejność: 1) ŚRODOWISKO — inne zmienne i konfiguracja; 2) WERSJE zależności "
                 "(lock/build pinowany inaczej); 3) DANE — inny rozmiar i SKALA (to, co przechodzi "
                 "na 10 rekordach, pada na milionie); 4) CZAS i LOCALE — strefa czasowa, UTC vs "
                 "lokalny, format liczb; 5) UPRAWNIENIA i SIEĆ — firewall, uprawnienia do plików. "
                 "Bez LOGÓW i METRYK z produkcji nie da się tego ustalić, więc najpierw trzeba "
                 "zapewnić obserwowalność i REPRODUKCJĘ na kopii danych."
             ),
             expect="Środowisko → wersje → dane/skala → czas/locale → uprawnienia/sieć; potrzebne logi."),

        Task(key="debug-v-blokada-zakleszczenie", domain="debug", difficulty=4, tags=["statyczna"],
             title="Debug: aplikacja zawiesza się losowo (very hard)",
             prompt=(
                 "Serwer przestaje odpowiadać na kilka sekund i wraca do normy. W logach brak "
                 "błędów. Jakie hipotezy i jak je potwierdzić?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zakleszcz", "deadlock", "deadlock", "blokad", "lock", "mutex"],
                 ["pula", "pool", "wątków", "watkow", "thread", "wyczerpan", "starvation", "głodzenie"],
                 ["dump", "zrzut", "stack", "stos", "profil", "sampler", "traces"],
                 ["sieć", "siec", "timeout", "połączen", "polaczen", "dns", "baza"],
                 ["gc", "odśmiec", "odsmiec", "pauz", "stop-the-world"],
                 ["metryk", "reprodukcj", "obciążeniow", "obciazeniow", "load test", "wąskie gardło", "waskie gardlo"],
             ]),
             solution=(
                 "Hipotezy: ZAKLESZCZENIE na blokadach (deadlock/contention), wyczerpanie PULI "
                 "WĄTKÓW (starvation), wolne zależności (SIEĆ/BAZA/timeout), pauzy GC. "
                 "Potwierdzenie: ZRZUT stosów (dump/stack traces) w momencie zawieszenia pokaże, "
                 "gdzie wątki czekają; profiler/sampler wskaże wąskie gardło. Do tego METRYKI "
                 "(czas odpowiedzi, kolejka, użycie puli). Dopiero potem REPRODUKCJA testem "
                 "OBCIĄŻENIOWYM — bez tego każda poprawka jest zgadywaniem."
             ),
             expect="Deadlock/starvation/sieć/GC; potwierdź dumpem stosów i reprodukcją pod obciążeniem."),

        Task(key="debug-u-blad-niedeterministyczny", domain="debug", difficulty=5, tags=["statyczna"],
             title="Debug: błąd raz na 10 000 żądań (ultra hard)",
             prompt=(
                 "Raz na 10 tysięcy żądań pojawia się niepoprawna odpowiedź. Jak podejść do "
                 "problemu, którego nie da się powtórzyć na żądanie?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["logging", "log", "strukturaln", "korelacj", "trace id", "identyfikator żądania"],
                 ["reprodukcj", "odtworzen", "deterministycz", "ziarno", "seed", "powtarzaln"],
                 ["izolacj", "bisect", "zawęzi", "zawezi", "wyklucz", "eksperyment"],
                 ["wyścig", "wyscig", "race", "kolejność", "kolejnosc", "współbieżn", "wspolbiezn"],
                 ["metryk", "dash", "alert", "próbk", "probk", "statystyk"],
                 ["obciążeni", "obciazeni", "stres", "chaos", "wstrzykiw", "inject"],
             ]),
             solution=(
                 "Zbierać pełny kontekst: LOGI STRUKTURALNE z identyfikatorem korelacji (trace id) "
                 "żądania, żeby porównać udane i nieudane przypadki. Szukać wzorca (ten sam "
                 "użytkownik? czas? wersja?) i dążyć do REPRODUKCJI z ustalonym ziarnem. Dalej "
                 "IZOLACJA — bisect po komponentach i eksperymenty — oraz sprawdzenie WYŚCIGU i "
                 "zależności od KOLEJNOŚCI, bo to typowa przyczyna niedeterminizmu. Wsparcie: "
                 "METRYKI i alerty na odsetek błędów, a do potwierdzenia test OBCIĄŻENIOWY lub "
                 "wstrzykiwanie błędów (chaos)."
             ),
             expect="Trace id + logi strukturalne, reprodukcja z ziarnem, bisect, hipoteza wyścigu, chaos."),

        Task(key="debug-u-pamiec-rosnaca", domain="debug", difficulty=5, tags=["statyczna"],
             title="Debug: pamięć rośnie i nie wraca (ultra hard)",
             prompt=(
                 "Usługa po kilku godzinach zjada całą pamięć i trzeba ją restartować. "
                 "Zaprojektuj diagnozę i wskaż typowe przyczyny."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["wyciek", "leak", "nie zwalnia", "nie jest zwalnian", "trzyma referencj"],
                 ["cache", "kesz", "słownik rośnie", "slownik rosnie", "bez limitu", "ttl", "lru"],
                 ["handler", "subskrypcj", "event", "listener", "nie odpięt", "nie odpiet", "rejestracj"],
                 ["zrzut", "heap", "dump", "tracemalloc", "profil", "snapshot", "analiz"],
                 ["globaln", "static", "singleton", "statyczn", "czas życia", "czas zycia"],
                 ["restart", "maskuje", "objaw", "nie rozwiąz", "nie rozwiaz"],
             ]),
             solution=(
                 "Restart maskuje OBJAW, nie rozwiązuje problemu. Diagnoza: porównać ZRZUTY sterty "
                 "(heap dump/snapshot) w odstępach — co przyrosło, to WYCIEK. Typowe przyczyny: "
                 "CACHE/słownik rosnący BEZ LIMITU i TTL, SUBSCKRYPCJE i handlery, których nikt nie "
                 "odpina, oraz obiekty trzymane w polach STATYCZNYCH/singletonach przez cały CZAS "
                 "ŻYCIA procesu. Rozwiązanie zależy od przyczyny: LRU/TTL dla cache, odpinanie "
                 "listenerów, słabe referencje — ale najpierw trzeba zmierzyć, a nie zgadywać."
             ),
             expect="Heap dumpy porównawcze; cache bez TTL, nieodpięte handlery, pola statyczne."),

        Task(key="debug-u-lancuch-przyczyn", domain="debug", difficulty=5, tags=["statyczna"],
             title="Debug: objaw daleko od przyczyny (ultra hard)",
             prompt=(
                 "Raport pokazuje złe liczby, ale błąd jest w zupełnie innym miejscu systemu. "
                 "Jak pracować z takim łańcuchem przyczynowym?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["przyczyn", "root cause", "źródłow", "zrodlow", "pierwotn"],
                 ["wstecz", "cofaj", "od końca", "trace", "śledź", "sledz", "linia po linii"],
                 ["dane źródłowe", "dane zrodlowe", "wejści", "wejsc", "surow", "pierwotn"],
                 ["potwierdz", "sprawdz", "weryfik", "hipotez", "eksperyment"],
                 ["zakres", "zawęzi", "zawezi", "bisect", "połow", "polow"],
                 ["test", "regresj", "zabezpiecz", "dodaj przypadek", "pokrycie"],
             ]),
             solution=(
                 "Pracować WSTECZ od OBJAWU do PRZYCZYNY ŹRÓDŁOWEJ: sprawdzić DANE ŹRÓDŁOWE na "
                 "każdym etapie (wejście → transformacja → wyjście) i znaleźć pierwsze miejsce, "
                 "gdzie wartość przestaje się zgadzać. Zawężać ZAKRES metodą połowienia (bisect) "
                 "po etapach, a każdą HIPOTEZĘ POTWIERDZAĆ eksperymentem, nie przeczuciem. Na "
                 "końcu dodać TEST REGRESYJNY, który zabezpieczy przypadek — inaczej błąd wróci."
             ),
             expect="Od objawu wstecz do źródła, bisect po etapach, potwierdzanie hipotez, test regresyjny."),

        # ══════════════════════════════════════════════════════ INSTRUKCJE ══
        Task(key="instr-h-format-narzucony", domain="instrukcje", difficulty=3, tags=["edge", "statyczna"],
             title="Instrukcje: format sprzeczny z treścią (hard)",
             prompt=(
                 "Polecenie brzmi: „odpowiedz w dokładnie trzech punktach, każdy po jednym zdaniu, "
                 "łącznie maksymalnie 20 słów”. Gdzie jest problem i jak go rozstrzygnąć?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['wymagania sprzeczne', 'sprzeczne wymagania', 'wykluczają się', 'wykluczaja sie', 'nie da się pogodzić', 'nie da sie pogodzic'],
                 ['budżet słów', 'budzet slow', 'limit słów', 'limit slow', 'limit jest twardy'],
                 ['trzy punkty', 'trzy zdania', 'trzech punktach', 'liczba punktów', 'liczba punktow'],
                 ['skrócić', 'skrocic', 'skrócenie', 'skrocenie', 'zwięźlej', 'zwiezlej', 'uprościć', 'uproscic'],
             ]),
             solution=(
                 "Wymagania sprzeczne, czyli wykluczają się: trzy punkty po jednym zdaniu to zwykle więcej niż 20 "
                 "słów (każde zdanie ma podmiot, orzeczenie i dopełnienie), więc nie da się "
                 "spełnić obu naraz. Rozstrzygnięcie: ustalić PRIORYTET (zwykle limit słów jest "
                 "twardy) i SKRÓCIĆ treść — albo zostawić trzy ultra-krótkie punkty, albo "
                 "powiedzieć wprost, że warunki się wykluczają."
             ),
             expect="Sprzeczność: 3 zdania > 20 słów; ustal priorytet i skróć."),

        Task(key="instr-h-liczba-a-slowo", domain="instrukcje", difficulty=3, tags=["edge", "statyczna"],
             title="Instrukcje: „dokładnie 5 słów” i granice liczenia (hard)",
             prompt=(
                 "Polecenie: „napisz dokładnie 5 słów, w tym odpowiedź”. Jak liczyć słowa i co "
                 "zrobić z interpunkcją?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['białe znaki', 'biale znaki', 'separatorami', 'ciągi między', 'ciagi miedzy'],
                 ['nie dzieli', 'nie rozdziela', 'przyklejona', 'przylega', 'jedno słowo z kropką'],
                 ['łącznik', 'lacznik', 'dywiz', 'myślnik', 'myslnik'],
                 ['konwencj', 'jednoznaczn', 'sprawdzić przed', 'sprawdzic przed', 'ustalić regułę'],
             ]),
             solution=(
                 "Słowa liczy się po SEPARATORACH, czyli BIAŁE ZNAKI, a każde ciąg znaków "
                 "między spacjami to jedno słowo. INTERPUNKCJA przyklejona do słowa go nie "
                 "dzieli: „tak.” to jedno słowo, nie dwa. Wyjątkiem są ŁĄCZNIKI i MYŚLNIKI — "
                 "„biało-czerwony” bywa liczony jako jedno albo dwa słowa, zależnie od "
                 "konwencji, więc trzeba to ustalić. Najbezpieczniej: pisać tak, żeby LICZYĆ "
                 "można było jednoznacznie, i sprawdzić wynik przed wysłaniem."
             ),
             expect="Słowa po białych znakach; interpunkcja nie dzieli, łącznik bywa sporny."),

        Task(key="instr-h-zakaz-cyfr", domain="instrukcje", difficulty=3, tags=["edge", "statyczna"],
             title="Instrukcje: odpowiedź bez cyfr (hard)",
             prompt=(
                 "Masz opisać wynik dziewięciu pomnożonych przez siedem, nie używając żadnej "
                 "cyfry. Jak to zrobić poprawnie i gdzie łatwo się pomylić?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['słownie', 'slownie', 'zapis słowny', 'zapis slowny', 'słowami', 'slowami'],
                 ['cyfra arabsk', 'cyfry arabsk', 'cyfr arabsk', '0-9'],
                 ['rzymski', 'rzymskiej', 'punktory', 'punktor', 'numeracji listy'],
                 ['drobiazg', 'numeracja', 'daty', 'jednostki', 'uwaga na'],
             ]),
             solution='Wynik trzeba podać słownie (zapis słowny, słowami: „sześćdziesiąt trzy”). Trzeba pilnować, żeby w odpowiedzi nie było żadnej cyfry arabskiej, czyli znaków 0-9 — także w numeracji listy, gdzie zamiast arabskiej trzeba użyć punktora albo liczby RZYMSKIEJ. Uwaga na drobiazgi: numeracja, daty i jednostki zapisane cyfrą.',
             expect="Pisać słownie; unikać cyfr także w numeracji (użyj rzymskich/punktorów)."),

        Task(key="instr-v-kolejnosc-vs-tresc", domain="instrukcje", difficulty=4, tags=["statyczna"],
             title="Instrukcje: kolejność wykonania zagnieżdżona (very hard)",
             prompt=(
                 "Polecenie: „weź trzecią literę słowa ALGORYTM, potem zamień ją na następną w "
                 "alfabecie, a wynik podaj wielką literą”. Wykonaj i pokaż kroki."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['litera o', 'to o', 'jest o', 'otrzymujemy o', 'wypada o'],
                 ['litera p', 'to p', 'jest p', 'otrzymujemy p', 'wynosi p'],
                 ['trzecia pozycja', 'na pozycji trzeciej', 'indeks 2', 'trzeci znak'],
                 ['wielkie p', 'wielka litera p', 'wersalik', 'uppercase'],
             ]),
             solution='Krok pierwszy: TRZECIA litera (trzeci znak) słowa ALGORYTM to O (A–L–G–O…). Krok drugi: następna litera w alfabecie po O to P. Krok trzeci: wielkie P, bo wynik podajemy wielką literą. Odpowiedź: P. Kolejność jest istotna — zamiana przed wyborem litery dałaby inny wynik (trzecia litera po zamianie), a to nie to samo.',
             expect="ALGORYTM → trzecia litera O → następna P → wielka P."),

        Task(key="instr-v-ograniczenie-formatu", domain="instrukcje", difficulty=4, tags=["statyczna"],
             title="Instrukcje: lista bez czasowników (very hard)",
             prompt=(
                 "Podaj trzy powody, dla których warto pisać testy, ale bez użycia czasowników. "
                 "Jak to zrobić i gdzie jest granica wykonalności?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['nominalizacj', 'rzeczownikow', 'formie rzeczownikow', 'rzeczownikowa', 'odczasownikow'],
                 ['orzeczen', 'orzeczenia', 'bez czasownikow', 'wyrażenia rzeczownikowe'],
                 ['niezręczn', 'niezreczn', 'nienaturaln', 'sztuczn', 'trudny', 'zubaz'],
                 ['kompromis', 'granic', 'częściow', 'czesciow', 'uproszczen', 'nie absolutn'],
             ]),
             solution=(
                 "Sztuczka: budować wyrażenia RZECZOWNIKOWE (nominalizacja) zamiast ORZECZEŃ — "
                 "np. „wykrywanie regresji”, „ochrona przed błędami”, „bezpieczeństwo zmian” "
                 "zamiast „wykrywają”, „chronią”, „zabezpieczają”. Granica: bez CZASOWNIKÓW tekst "
                 "staje się TRUDNY i NIEZRĘCZNY, więc zwykle da się to utrzymać tylko w krótkiej "
                 "liście. Rozsądny KOMPROMIS to forma nominalna, a nie absolutny zakaz — "
                 "całkowite jego przestrzeganie wymaga UPROSZCZEŃ, które zubażają treść."
             ),
             expect="Nominalizacja (rzeczowniki odczasownikowe); granica = niezręczność i uproszczenia."),

        Task(key="instr-v-stala-dlugosc", domain="instrukcje", difficulty=4, tags=["statyczna"],
             title="Instrukcje: każde zdanie tej samej długości (very hard)",
             prompt=(
                 "Napisz trzy zdania o segregacji odpadów, każde dokładnie siedem słów. Jak "
                 "kontrolować długość i co jest najtrudniejsze?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['liczy', 'odlicz', 'przelicz', 'policzyc', 'kontrola liczby'],
                 ['interpunkcj', 'granic zdania', 'granicami zdan', 'kropka konczy'],
                 ['spojnik', 'skrocic', 'dodac slowo', 'usunac slowo', 'poprawk'],
                 ['sens', 'tresci', 'naturaln', 'skladni', 'zubaza'],
                 ['iteracj', 'kilku prob', 'kilka prob', 'szkic', 'dopasow'],
             ]),
             solution=(
                 "Trzeba LICZYĆ słowa w każdym zdaniu osobno i dopasowywać je iteracyjnie — "
                 "najpierw szkic, potem ODLICZANIE i poprawki (dodać albo USUNĄĆ słowo, zmienić "
                 "SPÓJNIK). Najtrudniejsze jest utrzymanie SENSU i naturalnej SKŁADNI przy "
                 "sztywnym limicie, bo polszczyzna wymaga słów funkcyjnych. Zwykle potrzeba "
                 "KILKU PRÓB, a granice zdań trzeba ustalić jednoznacznie (INTERPUNKCJA)."
             ),
             expect="Liczyć słowa per zdanie, iterować; trudność = sens przy sztywnym limicie."),

        Task(key="instr-u-wielopoziomowy-warunek", domain="instrukcje", difficulty=5, tags=["statyczna"],
             title="Instrukcje: warunki zależne od wyniku (ultra hard)",
             prompt=(
                 "Polecenie: „podaj liczbę liter w słowie KOT; jeśli jest parzysta, napisz TAK, "
                 "w przeciwnym razie NIE”. Wykonaj krok po kroku i wskaż, gdzie ludzie się mylą."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['trzy litery', 'trzyliterow', 'ma trzy', 'liczy trzy'],
                 ['nieparzysta', 'nie jest parzysta', 'nieparzystosci'],
                 ['odpowiedz nie', 'wynik nie', 'wypada nie', 'daje nie'],
                 ['krok liczenia', 'najpierw policzyc', 'pominiecie', 'przeskakuj', 'odwrocenie warunku'],
                 ['jedno potkniecie', 'odwrotna odpowiedz', 'blad w liczeniu'],
             ]),
             solution=(
                 "Krok pierwszy: słowo KOT ma TRZY litery (K–O–T). Krok drugi: TRZY to liczba "
                 "NIEPARZYSTA, więc warunek „jeśli jest parzysta” nie jest spełniony. Krok trzeci: "
                 "wypada gałąź „w przeciwnym razie”, czyli odpowiedź NIE. Ludzie MYLĄ się, "
                 "przeskakując krok liczenia albo odwracając warunek — a wystarczy jedno "
                 "potknięcie, żeby dać odwrotną odpowiedź."
             ),
             expect="KOT = 3 litery → nieparzysta → NIE. Błąd z pominięcia kroku liczenia."),

        Task(key="instr-u-format-liczbowy", domain="instrukcje", difficulty=5, tags=["statyczna"],
             title="Instrukcje: format liczbowy i zaokrąglanie (ultra hard)",
             prompt=(
                 "Polecenie: „podaj wynik 10/3 z dokładnością do dwóch miejsc po przecinku, "
                 "z przecinkiem jako separatorem i bez spacji”. Wykonaj i omów pułapki."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['trzy i trzydziesci trzy setne', '3,33', 'trzydzieści trzy setne', 'trzydziesci trzy setne'],
                 ['trzecie miejsce', 'trzecia cyfra', 'zaokraglenie w dol', 'zaokrąglenie w dół'],
                 ['przecinek', 'konwencja polska', 'separator dziesietny'],
                 ['okresow', 'nieskonczon', '0,3333', 'ulamek dziesietny'],
                 ['bez spacji', 'spacja przy tysiacach', 'nie wstawiac spacji'],
             ]),
             solution=(
                 "10/3 to 3,3333… (ułamek DZIESIĘTNY OKRESOWY), więc z dokładnością do dwóch "
                 "miejsc daje 3,33 — z ZAOKRĄGLENIEM trzeba patrzeć na TRZECIE miejsce (tu 3, "
                 "więc w dół). Format: PRZECINEK jako separator (konwencja polska), nie kropka, i "
                 "BEZ SPACJI (uwaga: przy tysiącach Polacy wstawiają spację, więc przy większych "
                 "liczbach łatwo złamać warunek). Warunek „dokładnie DWA MIEJSCA” oznacza, że "
                 "zapis 3,3 jest błędem — trzeba dopisać zero."
             ),
             expect="3,33 — przecinek, dwa miejsca, bez spacji; zaokrąglenie patrzy na 3. cyfrę."),

        Task(key="instr-u-lancuch-przeksztalcen", domain="instrukcje", difficulty=5, tags=["statyczna"],
             title="Instrukcje: łańcuch przekształceń tekstu (ultra hard)",
             prompt=(
                 "Weź słowo PROGRAMOWANIE. Usuń wszystkie litery A i O. Odwróć wynik. Podaj "
                 "pierwszą i ostatnią literę. Wykonaj krok po kroku."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['prgrmwnie', 'po usunieciu', 'bez a i o', 'usuwa a i o'],
                 ['einwmrgrp', 'odwrocony', 'odwrocenie', 'reverse'],
                 ['pierwsza litera to e', 'zaczyna sie na e', 'na poczatku e'],
                 ['ostatnia litera to p', 'konczy sie na p', 'na koncu p'],
                 ['najczestszy blad', 'odwrocenie przed', 'pominiecie przeksztalcenia'],
             ]),
             solution=(
                 "Krok pierwszy: słowo PROGRAMOWANIE. Krok drugi: po USUNIĘCIU liter A i O "
                 "zostaje „PRGRMWNIE” (P-R-G-R-M-W-N-I-E, bez A i O). Krok trzeci: ODWRÓCENIE "
                 "daje „EINWMRGRP”. Krok czwarty: PIERWSZA litera to E (odwrócenie sprawia, że "
                 "dawne ostatnie E staje się pierwsze), a ostatnia litera to P. Najczęstszy błąd: "
                 "odwrócenie przed usunięciem albo pominięcie jednego z przekształceń."
             ),
             expect="PROGRAMOWANIE → PRGRMWNIE → EINWMRGRP → pierwsza E, ostatnia P."),
    ]

    register(zadania)
