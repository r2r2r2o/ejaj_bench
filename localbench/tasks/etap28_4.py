"""Etap 28 — partia 3b: bash, csharp, debug, instrukcje, json, llm, rest,
typescript, vbnet, winforms.

Wzorzec trudności bez zmian: H = 4 grupy, V = 5 (z pułapką), U = 6 (wieloetapowe).

Specyfika:
  * `bash`, `debug` — zadania tekstowe (bez uruchamiania powłoki), ale wymagają
    PODANIA KONKRETNEJ POPRAWKI, nie ogólnej porady.
  * `csharp`, `typescript` — dziedziny z kodem, ale te zadania są analityczne
    (ocena statyczna), bo w środowisku nie ma dotnet/tsc. Tag `statyczna`.
  * `llm` — uwaga: to dziedzina o modelach językowych, więc model ma tu dużo
    wiedzy z treningu. Dlatego H/V/U dotyczą rzeczy, które się MYLI (np. że
    temperatura wpływa na faktyczność, że kontekst to nie to samo co pamięć).
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [

        # ════════════════════════════════════════════════════════════ BASH ══
        Task(key="bash-h-ifsciezka", domain="bash", difficulty=3, tags=["edge", "statyczna"],
             title="Bash: `[ ]` a `[[ ]]` (hard)",
             prompt=(
                 "Fragment: `if [ $x = \"a b\" ]; then ...`. Przy `x` równym `a b` skrypt "
                 "wywala `too many arguments`.\n"
                 "a) Jaki mechanizm powłoki za to odpowiada?\n"
                 "b) Jak to naprawić — dwie poprawki?\n"
                 "c) Jak zachowuje się alternatywna składnia nawiasów podwójnych?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["word splitting", "dzieleni", "dzieli"],
                 ["cudzysłów", "cudzyslow", "quote"],
                 ["[[", "podwójny nawias", "podwojny nawias"],
                 ["nie dzieli", "bez dzielenia", "nie ma dzielenia"],
             ]),
             solution=(
                 'a) Bez cudzysłowów `$x` jest dzielone na słowa (word splitting): '
                 '`a b` daje dwa argumenty, więc `[` dostaje cztery, nie trzy — stąd '
                 '`too many arguments`.\n'
                 'b) Poprawki: (1) ująć zmienną w cudzysłowy `[ "$x" = "a b" ]`, '
                 '(2) użyć `[[ $x = "a b" ]]`.\n'
                 'c) `[[ ]]` nie dzieli słów — nie potrzebuje cudzysłowów wokół zmiennej.'
             ),
             expect="Word splitting; $x w cudzysłowach albo [[ ]]; [[ ]] nie dzieli."),

        Task(key="bash-v-set-e", domain="bash", difficulty=4, tags=["statyczna"],
             title="Bash: `set -e` i jego dziury (very hard)",
             prompt=(
                 "Skrypt ma `set -euo pipefail`, a jednak kończy się sukcesem mimo "
                 "błędu w środku.\n"
                 "a) Wymień dwie sytuacje, w których `set -e` NIE zadziała.\n"
                 "b) Dlaczego `potok | while` maskuje błąd?\n"
                 "c) Co robi `pipefail` i czego nie naprawia?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["jeśli", "if", "warunk", "&&", "||", "list", "lista"],
                 ["podpowłok", "subshell", "()", "pipeline", "potok"],
                 ["ostatni", "ostatniego", "ostatniej"],
                 ["pipefail", "kod wyjścia potoku"],
                 ["test", "warunk", "sprawdzani"],
             ]),
             solution=(
                 'a) `set -e` nie zadziała, gdy polecenie jest: (1) częścią warunku '
                 '(`if cmd`, `while cmd`, `cmd && x`, `cmd || x`) — błąd jest tam legalny; '
                 '(2) w podpowłoce lub w potoku, gdzie kod wyjścia nie propaguje się do '
                 'skryptu.\n'
                 'b) W potoku bez `pipefail` status potoku to status OSTATNIEGO polecenia '
                 '— `błędne | while` daje status `while`, więc błąd znika.\n'
                 'c) `pipefail` zwraca status ostatniego NIEPOWODZENIA w potoku. Nie '
                 'naprawia jednak poleceń w warunkach (`if`) ani podpowłok — tam nadal '
                 'trzeba sprawdzać ręcznie.'
             ),
             expect="if/&&/|| oraz podpowłoki maskują; pipefail bierze najgorszy status."),

        Task(key="bash-u-xargs", domain="bash", difficulty=5, tags=["statyczna"],
             title="Bash: xargs, spacje i puste (ultra hard)",
             prompt=(
                 "Polecenie: `ls | xargs rm`. Katalog ma pliki: `a.txt`, `b c.txt` "
                 "oraz `-rf`.\n"
                 "a) Co dokładnie się stanie i dlaczego?\n"
                 "b) Dlaczego `b c.txt` sprawia problem?\n"
                 "c) Jak napisać to bezpiecznie — dwie poprawki?\n"
                 "d) Dlaczego `ls` jako źródło jest złym pomysłem?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["rozdziel", "dzieli", "spacj", "biał"], 
                 ["-rf", "opcj", "flaga", "rm -rf"],
                 ["null", "-0", "print0", "znak końca"],
                 ["find", "find .", "-exec"],
                 ["nowa linia", "newline", "biał", "nazw"],
                 ["usun", "skasuje", "niebezpieczn", "groźn"],
             ]),
             solution=(
                 'a) `xargs` rozdziela wejście po BIAŁYCH ZNAKACH, więc `b c.txt` staje '
                 'się dwoma argumentami (`b` i `c.txt`), a `-rf` zostanie potraktowane '
                 'jako OPCJA `rm`. Wynik: `rm -rf` na argumentach z wejścia — potencjalnie '
                 'usuwa katalogi, nie tylko pliki.\n'
                 'b) Spacja w nazwie rozjeżdża się na dwa słowa, bo xargs nie wie, że '
                 'to jedna nazwa.\n'
                 'c) Poprawki: (1) `find . -maxdepth 1 -name "*.txt" -print0 | '
                 'xargs -0 rm --`, (2) użyć `-exec rm -- {} +`. Zawsze `--` przed listą, '
                 'żeby nazwa zaczynająca się od `-` nie stała się opcją.\n'
                 'd) `ls` wypisuje nazwy po nowej linii, ale nie ma sposobu na '
                 'jednoznaczne rozdzielenie nazw ze spacjami — parsowanie `ls` jest '
                 'z natury niebezpieczne.'
             ),
             expect="xargs dzieli po białych znakach, -rf jako opcja; użyj find -print0/xargs -0."),

        # ══════════════════════════════════════════════════════════ CSHARP ══
        Task(key="cs-h-struct-mutacja", domain="csharp", difficulty=3, tags=["edge", "statyczna"],
             title="C#: mutacja struktury w kolekcji (hard)",
             prompt=(
                 "`var list = new List<Point>(); var p = list[0]; p.X = 5;` — kompilator "
                 "pozwala, ale zmiana NIE jest widoczna w liście.\n"
                 "a) Dlaczego?\n"
                 "b) Jak poprawnie zmienić element?\n"
                 "c) Czym różni się to zachowanie dla `class`?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["wartoś", "value type", "kopia", "kopiowan"],
                 ["indeks", "list[0] =", "przypisa", "podstaw"],
                 ["referencj", "class", "wskaźnik", "wskaznik"],
                 ["niemutowaln", "readonly", "record struct", "pulapka", "pułapka"],
             ]),
             solution=(
                 'a) `Point` to struktura (value type): `list[0]` zwraca KOPIĘ, więc '
                 '`p.X = 5` zmienia kopię, nie element w liście.\n'
                 'b) Poprawnie: `list[0] = new Point(5, p.Y)` albo — w C# 10+ — przez '
                 '`CollectionsMarshal.AsSpan(list)[0].X = 5` (mutacja w miejscu) albo '
                 'użyć `record struct` z `with`.\n'
                 'c) Dla `class` (typ referencyjny) `list[0]` zwraca referencję do tego '
                 'samego obiektu, więc mutacja byłaby widoczna — stąd cała pułapka: '
                 'ta sama składnia, inne zachowanie.'
             ),
             expect="Struktura kopiowana; list[0] = nowa wartość; dla class działa inaczej."),

        Task(key="cs-v-async-void", domain="csharp", difficulty=4, tags=["statyczna"],
             title="C#: async void i wyjątki (very hard)",
             prompt=(
                 "Metoda `async void ProcessAsync()` rzuca wyjątek — aplikacja się "
                 "wywala, a `try/catch` wokół wywołania nic nie łapie.\n"
                 "a) Dlaczego wyjątek nie jest łapany?\n"
                 "b) Jak poprawić sygnaturę?\n"
                 "c) Kiedy `async void` jest jedynym wyborem?\n"
                 "d) Co jeszcze idzie nie tak przy `async void`?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["fire and forget", "nie można czekać", "nie mozna czekac", "brak zadania", "brak task"],
                 ["task", "async task", "zwraca"],
                 ["event", "zdarzeni", "handler", "obsług"],
                 ["synchronizationcontext", "kontekst", "wątk", "watk"],
                 ["nie da się", "nie mozna", "nie można"],
             ]),
             solution=(
                 'a) `async void` nie zwraca `Task`, więc nie ma czego czekać (fire and forget) — wywołanie '
                 'jest fire-and-forget, a wyjątek leci na kontekst synchronizacji '
                 '(SynchronizationContext) i wywala proces, zamiast trafić do `catch`.\n'
                 'b) Zmienić na `async Task` i `await ProcessAsync()`.\n'
                 'c) `async void` jest jedynym wyborem dla procedur obsługi zdarzeń '
                 '(event handler), bo ich sygnatura wymaga `void`.\n'
                 'd) Nie da się czekać na zakończenie ani poznać wyniku, więc trudno '
                 'testować i skoordynować kolejność.'
             ),
             expect="async void = fire-and-forget, wyjątek na kontekst; zmień na async Task; tylko eventy."),

        Task(key="cs-u-linq-lazy", domain="csharp", difficulty=5, tags=["statyczna"],
             title="C#: LINQ, odroczone wykonanie i wielokrotne wyliczenie (ultra hard)",
             prompt=(
                 "`var q = list.Where(x => x > 5); int a = q.Count(); int b = q.Count();` "
                 "na liście, do której dopisano element między wywołaniami.\n"
                 "a) Ile razy wykona się warunek filtrujący?\n"
                 "b) Dlaczego `a` i `b` mogą się różnić?\n"
                 "c) Co zmienia `ToList()`?\n"
                 "d) Jak wykryć taki problem w kodzie produkcyjnym?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["odroczon", "deferred", "leniw"],
                 ["dwa razy", "dwukrotn"],
                 ["materializacj", "materializ", "tolist", "bufor"],
                 ["predykat", "lambda"],
                 ["zmienił się", "zmienil sie", "zmiana źródła", "zmiana zrodla"],
                 ["licznik", "profil", "miniprofiler"],
             ]),
             solution=(
                 'a) Predykat wykona się DWA RAZY — raz na każde wyliczenie (`Count()`), '
                 'bo LINQ jest odroczone (deferred execution).\n'
                 'b) `a` i `b` mogą się różnić, bo zmienił się stan źródła: między wywołaniami zmieniona '
                 'kolekcja źródłowa — zapytanie czyta ją w momencie wyliczania, nie '
                 'utworzenia.\n'
                 'c) `ToList()` materializuje wynik: wykonuje zapytanie raz i zapamiętuje '
                 'kolejność elementów, więc dalsze operacje nie widzą zmian źródła.\n'
                 'd) Wykrycie: licznik w predykacie, logowanie, profilowanie '
                 '(MiniProfiler), albo code review pod kątem wielokrotnego wyliczenia '
                 'tego samego `IEnumerable`.'
             ),
             expect="Predykat 2×; różnica bo źródło zmienione; ToList materializuje; wykrycie licznikiem."),

        # ═════════════════════════════════════════════════════════════ DEBUG ══
        Task(key="debug-h-mutacja-listy", domain="debug", difficulty=3, tags=["edge", "statyczna"],
             title="Debug: mutacja listy podczas iteracji (hard)",
             prompt=(
                 "Kod: `for x in lista: if x < 0: lista.remove(x)` pomija część "
                 "ujemnych elementów.\n"
                 "a) Dlaczego?\n"
                 "b) Podaj dwie poprawki.\n"
                 "c) Dlaczego to nie jest błąd interpretera?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["indeks", "index", "przesuw", "przesun"],
                 ["lista składan", "list comprehension", "kopi", "[:]", "filtruj"],
                 ["iterator", "iterator", "wskaźnik", "wskaznik"],
                 ["zachowanie", "zgodne", "specyfikacj", "oczekiwan"],
             ]),
             solution=(
                 'a) Usunięcie elementu przesuwa pozostałe w lewo, a iterator trzyma '
                 'indeks — następny element „przeskakuje” niezauważony.\n'
                 'b) Poprawki: (1) iterować po kopii `for x in lista[:]`, (2) zbudować '
                 'nową listę: `lista = [x for x in lista if x >= 0]` (albo `filter`).\n'
                 'c) To nie błąd interpretera — zachowanie jest zgodne ze specyfikacją: '
                 'mutacja kolekcji podczas iteracji daje niezdefiniowany wynik dla '
                 'elementów, ale interpreter nie ma obowiązku tego wykrywać.'
             ),
             expect="Przesunięcie indeksów; kopia albo list comprehension."),

        Task(key="debug-v-referencja-wspoldzielona", domain="debug", difficulty=4, tags=["statyczna"],
             title="Debug: współdzielona referencja w macierzy (very hard)",
             prompt=(
                 "`m = [[0]*3]*3; m[0][0] = 1` — zmienia się CAŁA pierwsza kolumna.\n"
                 "a) Dlaczego?\n"
                 "b) Jak zbudować macierz poprawnie?\n"
                 "c) Jak wykryć taki błąd przed uruchomieniem?\n"
                 "d) Czy `[[0]*3 for _ in range(3)]` jest poprawne? Uzasadnij."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["referencj", "ten sam obiekt", "współdziel", "wspoldziel", "płytk", "plytk"],
                 ["range", "składan", "skladan", "comprehension", "deepcopy"],
                 ["id(", "tożsamoś", "tozsamosc"],
                 ["poprawne", "nowa lista", "nowy obiekt"],
                 ["mnożeni", "mnozeni", "powiel"],
             ]),
             solution=(
                 'a) `[0]*3` tworzy listę, ale `*3` powiela REFERENCJĘ do niej — '
                 'wszystkie trzy wiersze to ten sam obiekt, więc zmiana jednego '
                 'wiersza zmienia „wszystkie”.\n'
                 'b) Poprawnie: `[[0]*3 for _ in range(3)]` — każde iteracje tworzy '
                 'NOWĄ listę, albo `copy.deepcopy`.\n'
                 'c) Wykrycie: sprawdzić `id(m[0]) == id(m[1])` — powinny różnić się; '
                 'albo użyć niemutowalnych krotek.\n'
                 'd) Tak, jest poprawne: wyrażenie listowe jest wykonywane osobno dla '
                 'każdego `_`, więc tworzy trzy niezależne listy.'
             ),
             expect="*3 powiela referencję; [[0]*3 for _ in range(3)]; sprawdzić id()."),

        Task(key="debug-u-wyscig", domain="debug", difficulty=5, tags=["statyczna"],
             title="Debug: wyścig, który znika w debuggerze (ultra hard)",
             prompt=(
                 "Licznik w dwóch wątkach: `counter += 1` w pętli 100 000 razy daje "
                 "wynik mniejszy niż 200 000. Po dodaniu breakpointa wynik jest poprawny.\n"
                 "a) Dlaczego wynik jest za mały — podaj mechanizm na poziomie instrukcji?\n"
                 "b) Dlaczego breakpoint „naprawia” błąd?\n"
                 "c) Podaj dwie poprawki w Pythonie.\n"
                 "d) Dlaczego `+=` na int nie jest atomowe?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["odczyt", "read", "wczyt", "kopiuj"],
                 ["zapis", "write", "zapisz", "przypis"],
                 ["gil", "global interpreter lock", "przeplot", "kontekst"],
                 ["lock", "zamek", "mutex", "semaphore"],
                 ["kolejk", "queue", "atomow", "threading"],
                 ["wolniejsz", "synchroniz", "przestaje", "zmienia timing", "timing"],
             ]),
             solution=(
                 'a) `counter += 1` to trzy kroki: ODCZYT wartości, dodanie 1, ZAPIS. '
                 'Dwa wątki mogą odczytać tę samą wartość, dodać i zapisać — jedno '
                 'zwiększenie ginie (lost update).\n'
                 'b) Breakpoint synchronizuje wątki (jeden stoi, drugi czeka), więc '
                 'przeplot znika i błąd przestaje się ujawniać — dlatego błędy wyścigu '
                 'są trudne do złapania.\n'
                 'c) Poprawki: (1) `threading.Lock` wokół inkrementacji, (2) użyć '
                 'struktury atomowej/kolejki (`queue.Queue`) zamiast wspólnego licznika, '
                 'albo procesów z osobnym zliczaniem.\n'
                 'd) `+=` na int nie jest atomowe, bo to sekwencja read-modify-write; '
                 'GIL nie chroni całej sekwencji, tylko pojedyncze bajtkody.'
             ),
             expect="Read-modify-write; breakpoint synchronizuje; Lock/queue; += nieatomowe."),

        # ═════════════════════════════════════════════════════════ INSTRUKCJE ══
        Task(key="instr-h-sprzecznosc", domain="instrukcje", difficulty=3, tags=["edge", "statyczna"],
             title="Instrukcje: sprzeczne wymagania i priorytet (hard)",
             prompt=(
                 "Polecenie: „Odpowiedz w dokładnie 5 słowach. Nie używaj słowa "
                 "»kolor«. Wymień trzy kolory.”\n"
                 "a) Czy da się spełnić wszystkie warunki naraz? Uzasadnij.\n"
                 "b) Który warunek trzeba poświęcić i dlaczego akurat ten?\n"
                 "c) Jak powinna wyglądać prawidłowa reakcja?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["nie da się", "nie mozna", "sprzecz", "koliduj"],
                 ["wymieni", "wymienic trzy", "trzy kolory", "lista kolorów"],
                 ["zakaz", "słowo kolor", "slowo kolor", "bez użycia słowa"],
                 ["zgłosi", "zglos", "wskaż konflikt", "wskaz konflikt", "zapyta"],
             ]),
             solution=(
                 'a) Nie da się: wymienienie trzech kolorów bez użycia słowa „kolor” '
                 'jest możliwe (np. „czerwony, zielony, niebieski” = 3 słowa), ale razem '
                 'z limitem 5 słów trzeba jeszcze zmieścić kontekst — sprzeczność jest '
                 'między zakazem a koniecznością nazwania kategorii, jeśli odpowiedź ma '
                 'być jednoznaczna. Kluczowe: warunki kolidują, więc nie wszystkie '
                 'dadzą się spełnić naraz bez doprecyzowania.\n'
                 'b) Najlepiej poświęcić limit słów (albo zapytać), bo zakaz i treść '
                 'merytoryczna są ważniejsze dla użytkownika.\n'
                 'c) Prawidłowa reakcja: ZGŁOSIĆ konflikt i wskazać, które warunki '
                 'kolidują, zamiast po cichu wybierać jedno.'
             ),
             expect="Konflikt zgłoszony; wskazanie które warunki kolidują."),

        Task(key="instr-v-zakaz-litera", domain="instrukcje", difficulty=4, tags=["statyczna"],
             title="Instrukcje: zakaz litery a sensowna treść (very hard)",
             prompt=(
                 "Polecenie: „Wyjaśnij w 2 zdaniach, czym jest fotosynteza. "
                 "W odpowiedzi nie może wystąpić litera »e« ani »a«.”\n"
                 "a) Czy to jest wykonalne bez utraty treści? Uzasadnij.\n"
                 "b) Jakie zagrożenie niesie taki warunek dla rzetelnego pomiaru?\n"
                 "c) Co powinien zrobić model, jeśli warunki się wykluczają?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["trudn", "ogranicz", "lipogram"],
                 ["sens", "treść", "tresc", "zniekształc", "znieksztalc"],
                 ["ryzyk", "ocen", "porówn", "porown"],
                 ["zgłosi", "zglos", "zapyta", "komunik"],
             ]),
             solution=(
                 'a) Jest bardzo trudne, ale wykonalne w formie lipogramu — trzeba '
                 'dobrać synonimy („rośliny wytw...”) i skrócić zdania; sens da się '
                 'zachować kosztem naturalności.\n'
                 'b) Ryzyko: kryterium staje się łamigłówką językową, więc ocena mierzy '
                 'sprawność w ograniczeniu, a nie wiedzę o fotosyntezie — porównywanie '
                 'takich odpowiedzi jest niejednoznaczne.\n'
                 'c) Jeśli warunków nie da się pogodzić, model powinien to ZGŁOSIĆ i '
                 'zaproponować kompromis, a nie po cichu łamać zakaz.'
             ),
             expect="Wykonalne jako lipogram; ryzyko: mierzy łamigłówkę, nie wiedzę."),

        Task(key="instr-u-wieloetapowe", domain="instrukcje", difficulty=5, tags=["statyczna"],
             title="Instrukcje: łańcuch przekształceń (ultra hard)",
             prompt=(
                 "Wykonaj dokładnie tę sekwencję na zdaniu „Ala ma kota”:\n"
                 "1) zamień każde słowo na liczbę znaków,\n"
                 "2) uporządkuj rosnąco,\n"
                 "3) dopisz na końcu liczbę słów w zdaniu,\n"
                 "4) podaj wynik jako listę oddzieloną przecinkami, bez spacji.\n"
                 "Podaj wynik i opisz krótko każdy etap."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["2,3,4,3"],
                 ["4,3"],
                 ["długoś", "dlugos"],
                 ["sortowan", "rosnąco", "rosnaco", "posortow"],
                 ["przecink", "bez spacji"],
             ]),
             solution=(
                 'Krok 1: „Ala”=3, „ma”=2, „kota”=4 → [3, 2, 4].\n'
                 'Krok 2: sortowanie rosnąco → [2, 3, 4].\n'
                 'Krok 3: liczba słów w zdaniu = 3, dopisana na końcu → [2, 3, 4, 3].\n'
                 'Krok 4: wynik bez spacji, oddzielony przecinkami: `2,3,4,3`.\n'
                 'Uwaga na pułapkę: długość „Ala” to 3 litery, „kota” to 4 — nie mylić '
                 'z kolejnością po sortowaniu. Wynik końcowy: 2,3,4,3.'
             ),
             expect="2,3,4,3 — długości 3,2,4 posortowane, + liczba słów 3."),

        # ══════════════════════════════════════════════════════════════ JSON ══
        Task(key="json-h-null-vs-brak", domain="json", difficulty=3, tags=["edge", "statyczna"],
             title="JSON: null a brak klucza (hard)",
             prompt=(
                 "Oba obiekty: `{\"a\": null}` i `{}`.\n"
                 "a) Czym się różnią semantycznie?\n"
                 "b) Co zwróci `obj.get(\"a\")` w Pythonie w obu przypadkach?\n"
                 "c) Kiedy różnica ma znaczenie praktyczne?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["klucz istnieje", "klucz jest", "z kluczem", "ma klucz", "klucz \"a\"",
                  "klucz a", "brak klucza", "nie ma klucza"],
                 ["none", "null"],
                 ["patch", "aktualizacj", "aktualizacja", "merge", "nadpisa"],
                 ["brak", "nieobecn", "usun"],
             ]),
             solution=(
                 'a) `{"a": null}` ma klucz `a` o wartości null (jawna informacja „brak '
                 'wartości”); `{}` nie ma klucza wcale (informacja nieobecna).\n'
                 'b) `obj.get("a")` zwraca `None` w OBU przypadkach — dlatego łatwo '
                 'pomylić te sytuacje.\n'
                 'c) Różnica ma znaczenie przy aktualizacjach typu merge/patch: `null` '
                 'może znaczyć „wyczyść pole”, a brak klucza „nie zmieniaj”. W JSON '
                 'Merge Patch (RFC 7386) `null` USUWA pole.'
             ),
             expect="Klucz istnieje vs nie; get() daje None w obu; znaczenie przy patch/merge."),

        Task(key="json-v-merge-patch-tablica", domain="json", difficulty=4, tags=["statyczna"],
             title="JSON: merge patch a tablice (very hard)",
             prompt=(
                 "Merge Patch (RFC 7386): `{\"lista\": [1, 2], \"x\": 1}` + "
                 "`{\"lista\": [3], \"x\": null}`.\n"
                 "a) Jaki dokument powstanie?\n"
                 "b) Jaki efekt daje wartość null w tym formacie?\n"
                 "c) Czy tablice są scalane element po elemencie?\n"
                 "d) Czym różni się ten format od formatu opartego na listach operacji?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["lista", "[3]"],
                 ["usuwa", "znika", "znika"],
                 ["zastęp", "zastep", "nadpis"],
                 ["json patch", "rfc 6902"],
                 ["zamian", "zamiast", "całkowit", "w całości", "w calosci"],
             ]),
             solution=(
                 'a) Wynik: `{"lista": [3]}` — `lista` zostaje ZASTĄPIONA przez [3], '
                 'a `x` znika.\n'
                 'b) `x: null` w merge patch USUWA klucz (null znaczy „usuń”, nie '
                 '„ustaw na null”).\n'
                 'c) NIE — tablice są zastępowane w całości, nigdy scalane element po '
                 'elemencie.\n'
                 'd) JSON Patch (RFC 6902) to lista OPERACJI (add/replace/remove/test) — ZAMIANA '
                 'na wskaźnikach JSON Pointer; merge patch to dokument opisujący stan — '
                 'prostszy, ale mniej precyzyjny.'
             ),
             expect='{"lista":[3]}; null usuwa x; tablice zastępowane; JSON Patch = operacje.'),

        Task(key="json-u-jsonpath", domain="json", difficulty=5, tags=["statyczna"],
             title="JSON: JSONPath i pułapki rekurencji (ultra hard)",
             prompt=(
                 "Dokument: `{\"a\": {\"b\": [{\"c\": 1}, {\"c\": 2}]}, \"d\": [{\"c\": 3}]}`\n"
                 "a) Co zwróci `$..c`?\n"
                 "b) Czym `$..c` różni się od `$.a.b[*].c`?\n"
                 "c) Co zwróci `$..*` i dlaczego jest kosztowne?\n"
                 "d) Dlaczego różne biblioteki zachowują się inaczej przy tej samej ścieżce?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["1", "2", "3"],
                 ["rekuren", "descendant", "dowolnym poziomie", "głębokoś", "glebokos"],
                 ["każdy węzeł", "kazdy wezel", "wszystkie węzły", "wszystkie wezly"],
                 ["skan", "całe drzewo", "cale drzewo", "koszt", "wolniejsz"],
                 ["brak standardu", "nie ma standardu", "nie jest standaryzowan", "propozycja rfc"],
                 ["implementacj", "różnic", "roznic", "dialekt"],
             ]),
             solution=(
                 'a) `$..c` zwraca WSZYSTKIE wartości kluczy `c` na dowolnym poziomie: '
                 '[1, 2, 3].\n'
                 'b) `$..c` to zstępujący (descendant) wybór rekurencyjny — szuka '
                 'w całym drzewie; `$.a.b[*].c` to ścieżka dokładna, tylko w `a.b`.\n'
                 'c) `$..*` zwraca każdy węzeł w dokumencie — wymaga przejścia całego '
                 'drzewa (skan), więc jest kosztowne.\n'
                 'd) Brak standardu: JSONPath nie ma jednego standardu (istnieje propozycja RFC, ale '
                 'implementacje różnią się dialektami), stąd różnice między bibliotekami.'
             ),
             expect="[1,2,3]; rekurencja vs ścieżka; $..* skanuje wszystko; brak standardu."),

        # ═══════════════════════════════════════════════════════════════ LLM ══
        Task(key="llm-h-temperatura", domain="llm", difficulty=3, tags=["edge", "statyczna"],
             title="LLM: temperatura a faktyczność (hard)",
             prompt=(
                 "Zespół obniża temperaturę z 0,9 do 0,1, żeby model przestał halucynować.\n"
                 "a) Czy to zadziała? Uzasadnij.\n"
                 "b) Co temperatura zmienia, a czego nie zmienia?\n"
                 "c) Co faktycznie zmniejsza halucynacje?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["nie dodaje", "nie zwieksza", "nie zwiększa", "nie dziala", "nie działa",
                 "nie pomoze", "nie pomoże", "nie rozwiąz", "nie rozwiaz", "nie gwarantuj", "nie usuwa"],
                 ["rozkład", "rozkad", "dystrybucj", "losowo", "próbkowan", "probkowan"],
                 ["wiedzy", "wiedza", "wiedzę", "wiedze", "wagach", "pamię", "pamie"],
                 ["rag", "źródł", "zrodl", "weryfikacj", "grounding"],
             ]),
             solution=(
                 'a) Nie — niższa temperatura zmniejsza RÓŻNORODNOŚĆ, ale nie dodaje '
                 'wiedzy. Model nadal może wybrać błędną odpowiedź, tylko zrobi to '
                 'bardziej deterministycznie.\n'
                 'b) Temperatura zmienia rozkład prawdopodobieństwa przy próbkowaniu '
                 '(ostrość), a nie zawartość wiedzy w wagach ani skłonność do konfabulacji.\n'
                 'c) Halucynacje zmniejsza: RAG (podanie źródeł), weryfikacja odpowiedzi, '
                 'grounding i sprawdzanie faktów — a nie temperatura.'
             ),
             expect="Nie; temperatura zmienia próbkowanie, nie wiedzę; RAG/grounding."),

        Task(key="llm-v-kontekst", domain="llm", difficulty=4, tags=["statyczna"],
             title="LLM: okno kontekstu a pamięć (very hard)",
             prompt=(
                 "Użytkownik mówi: „model ma 128k kontekstu, więc pamięta całą naszą "
                 "rozmowę”.\n"
                 "a) Co dokładnie znaczy okno kontekstu?\n"
                 "b) Co się dzieje z tekstem po przekroczeniu limitu?\n"
                 "c) Dlaczego model nie „pamięta” między sesjami?\n"
                 "d) Czym jest „lost in the middle”?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["token", "żeton", "zeton"],
                 ["okno", "kontekst", "limit"],
                 ["obcię", "obcie", "ucię", "ucie", "usunię", "usunie", "podsumowani"],
                 ["bezstanow", "bez stanu", "stateless", "nie przechowuje", "wagi"],
                 ["środk", "srodk", "początk", "poczatk", "uwag"],
             ]),
             solution=(
                 'a) Okno kontekstu to maksymalna liczba TOKENÓW, które model widzi '
                 'naraz (prompt + odpowiedź) — nie jest to pamięć trwała.\n'
                 'b) Po przekroczeniu limitu najstarsze fragmenty są obcinane (ucięte) lub '
                 'podsumowywane; model ich po prostu nie widzi.\n'
                 'c) Model jest bezstanowy (stateless) — między sesjami nie przechowuje '
                 'niczego; „pamięć” to zwykle wklejanie historii do promptu.\n'
                 'd) „Lost in the middle”: informacje w środku długiego kontekstu są '
                 'wykorzystywane gorzej niż na początku i końcu.'
             ),
             expect="Tokeny naraz; obcinanie; bezstanowy; lost in the middle."),

        Task(key="llm-u-kwantyzacja", domain="llm", difficulty=5, tags=["statyczna"],
             title="LLM: kwantyzacja a jakość (ultra hard)",
             prompt=(
                 "Model 7B w Q4_K_M działa, w Q8 jest mądrzejszy, a w Q2 gubi sens.\n"
                 "a) Co dokładnie robi kwantyzacja i ile bitów na wagę daje Q4?\n"
                 "b) Dlaczego Q2 psuje model bardziej niż wynikałoby z arytmetyki?\n"
                 "c) Ile miejsca zajmie model 7B w Q4 (policz)?\n"
                 "d) Dlaczego Q4_K_M jest kompromisem?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["bit", "bitów", "bitow"],
                 ["4 bit", "~4", "cztery bity", "4-bit"],
                 ["7 miliard", "7b", "7 mld", "miliard"],
                 ["3,5", "3.5", "4 gb", "~4", "3,9"],
                 ["błąd", "blad", "outlier", "reprezentacj", "zniekształc", "znieksztalc"],
                 ["k/m", "k-quant", "mieszan", "blok", "grup"],
             ]),
             solution=(
                 'a) Kwantyzacja zapisuje wagi mniejszą liczbą bitów (przybliżenie '
                 'wartości). Q4 to ok. 4 BITY na wagę (plus metadane skali).\n'
                 'b) Q2 nie jest liniowo gorsze, bo przy 2 bitach na wagę przedział '
                 'reprezentowalnych wartości jest bardzo wąski — pojedyncze wartości '
                 'odstające (outliers) rozciągają skalę i psują resztę; błąd kumuluje '
                 'się przez warstwy.\n'
                 'c) 7B × 4 bity = 28 mld bitów = 3,5 GB samych wag (plus narzut: '
                 'skale, embeddingi, więc realnie ~4 GB).\n'
                 'd) Q4_K_M to kompromis: różne bloki mają różne precyzje (K-quant), '
                 'kluczowe warstwy dostają więcej bitów — jakość bliska Q5/Q6 przy '
                 'rozmiarze bliskim Q4.'
             ),
             expect="~4 bity; outliers przy 2 bitach; 7B×4b ≈ 3,5 GB; K-quant miesza precyzje."),

        # ══════════════════════════════════════════════════════════════ REST ══
        Task(key="rest-h-idempotencja", domain="rest", difficulty=3, tags=["edge", "statyczna"],
             title="REST: idempotencja a bezpieczeństwo (hard)",
             prompt=(
                 "Rozważ pięć metod HTTP: pobieranie, tworzenie, zamiana całego zasobu, "
                 "usuwanie, częściowa modyfikacja.\n"
                 "a) Które nie zmieniają stanu serwera? Podaj ich nazwy.\n"
                 "b) Które dają ten sam stan przy wielokrotnym wywołaniu?\n"
                 "c) Czy drugie kryterium pociąga za sobą pierwsze? Uzasadnij przykładem."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["get i head", "get, head", "metody bezpieczn"],
                 ["zmienia stan", "bezpieczn", "nie zmieniaja"],
                 ["post", "patch"],
                 ["delete", "put"],
             ]),
             solution=(
                 'a) Bezpieczne (nie zmieniają stanu): GET, HEAD, OPTIONS.\n'
                 'b) Idempotentne: GET, HEAD, PUT, DELETE, OPTIONS. POST i PATCH nie są '
                 'idempotentne (POST tworzy nowy zasób przy każdym wywołaniu).\n'
                 'c) NIE — DELETE jest idempotentny, ale nie bezpieczny: zmienia stan '
                 '(usuwa zasób). Idempotencja znaczy „wielokrotne wywołanie daje ten sam '
                 'stan”, bezpieczeństwo — „w ogóle nie zmienia stanu”.'
             ),
             expect="Safe: GET/HEAD; idempotentne: +PUT/DELETE; DELETE idempotentny, ale nie safe."),

        Task(key="rest-v-412", domain="rest", difficulty=4, tags=["statyczna"],
             title="REST: ETag i warunkowe żądania (very hard)",
             prompt=(
                 "Klient robi GET, dostaje `ETag: \"v1\"`. Potem wysyła PUT z warunkiem "
                 "zgodności na \"v1\", ale zasób zmienił się w międzyczasie na \"v2\".\n"
                 "a) Jaki kod statusu dostanie i dlaczego?\n"
                 "b) Co może zrobić, żeby uniknąć cichej utraty zmian?\n"
                 "c) Czym warunek zgodności różni się od warunku różności?\n"
                 "d) Jaką rolę gra tu kod 409?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["412", "precondition"],
                 ["etag"],
                 ["if-match", "if-none-match"],
                 ["409", "konflikt", "conflict"],
                 ["utracon", "lost update", "nadpis", "wyścig", "wyscig"],
             ]),
             solution=(
                 'a) 412 Precondition Failed — warunek `If-Match: "v1"` nie jest '
                 'spełniony, bo aktualny ETag to "v2".\n'
                 'b) Pomaga pobrać ponownie GET (świeży ETag), pokazać konflikt '
                 'użytkownikowi, albo użyć `If-Unmodified-Since`/wersji w treści.\n'
                 'c) `If-Match` wymaga ZGODNOŚCI (optymistyczna blokada — chroni przed nadpisaniem '
                 'utratą aktualizacji); `If-None-Match` wymaga RÓŻNOŚCI (używane do '
                 'cache: 304 Not Modified).\n'
                 'd) `409 Conflict` to alternatywa semantyczna: serwer zgłasza konflikt '
                 'stanu; 412 jest bardziej precyzyjne, bo dotyczy warunku nagłówka.'
             ),
             expect="412; If-Match chroni przed lost update; 409 jako alternatywa."),

        Task(key="rest-u-paginacja-kursor", domain="rest", difficulty=5, tags=["statyczna"],
             title="REST: paginacja kursorowa a offset (ultra hard)",
             prompt=(
                 "Endpoint zwraca 20 elementów na stronę. Podczas przeglądania "
                 "użytkownik dodaje nowy rekord na początku listy.\n"
                 "a) Co się stanie z paginacją `?page=2&size=20`?\n"
                 "b) Jak nazywa się ten problem?\n"
                 "c) Jak paginacja kursorowa to rozwiązuje?\n"
                 "d) Jakie ma ograniczenia?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["duplikat", "powtórz", "powtorz", "przesunięci", "przesunieci"],
                 ["offset", "przesunięci", "przesunieci"],
                 ["kursor", "cursor", "opaque"],
                 ["stabiln", "porządk", "porzadk", "sortowani", "unikaln"],
                 ["nie można", "nie mozna", "skok", "losow"],
                 ["brak", "nie da się", "nie da sie", "ogranicz"],
             ]),
             solution=(
                 'a) Wszystko przesuwa się o 1: element z końca strony 1 trafia na '
                 'początek strony 2 — użytkownik widzi go dwa razy (albo pomija inny).\n'
                 'b) To „offset drift” / problem przesunięcia (page drift) — wynik '
                 'niestabilnej paginacji opartej na offsecie.\n'
                 'c) Kursor wskazuje ostatni widziany element (np. id lub parę '
                 '(data, id)), więc kolejna strona zaczyna się od niego — bez zależności '
                 'od pozycji.\n'
                 'd) Ograniczenia: nie da się przeskoczyć do dowolnej strony (skok), '
                 'kursor wymaga stabilnego porządku (unikalnego klucza), a zmiana '
                 'sortowania unieważnia kursor.'
             ),
             expect="Duplikaty przez przesunięcie offsetu; kursor = ostatni element; brak skoku stron."),

        # ══════════════════════════════════════════════════════ TYPESCRIPT ══
        Task(key="ts-h-type-guard", domain="typescript", difficulty=3, tags=["edge", "statyczna"],
             title="TypeScript: zawężanie a type guard (hard)",
             prompt=(
                 "Funkcja przyjmuje `string | number` i w gałęzi `if (typeof x === 'string')` "
                 "kompilator zna dokładny typ.\n"
                 "a) Jak nazywa się to zjawisko?\n"
                 "b) Dlaczego `if (x.length)` NIE daje tego efektu?\n"
                 "c) Co robi sygnatura `x is T` w funkcji sprawdzającej?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["narrowing", "zawęż", "zawez"],
                 ["narrowing", "zawężanie", "zawazanie"],
                 ["nie istnieje na", "nie ma właściwości", "nie ma wlasciwosci"],
                 ["predykat", "deklaruj", "zwraca boolean"],
             ]),
             solution=(
                 'a) To ZAWĘŻANIE TYPU (type narrowing) — kompilator analizuje warunek '
                 'i w gałęzi zna dokładniejszy typ.\n'
                 'b) `x.length` nie istnieje na `number`, więc dostęp jest błędem '
                 'kompilacji — a TypeScript nie zawęża na podstawie dostępu do '
                 'nieistniejącej właściwości.\n'
                 'c) Predykat typu `function isString(x: unknown): x is string` mówi '
                 'kompilatorowi: „jeśli zwróci true, to x jest stringiem” — pozwala '
                 'zawęzić typ w funkcji użytkownika.'
             ),
             expect="Narrowing; typeof guard; `x is T` deklaruje zawężenie."),

        Task(key="ts-v-any-unknown", domain="typescript", difficulty=4, tags=["statyczna"],
             title="TypeScript: any vs unknown (very hard)",
             prompt=(
                 "`let a: any = ...; a.foo.bar();` kompiluje się, "
                 "`let u: unknown = ...; u.foo;` nie.\n"
                 "a) Dlaczego `unknown` jest bezpieczniejszy?\n"
                 "b) Czego wymaga użycie `unknown`?\n"
                 "c) Dlaczego `any` „zaraża” typy?\n"
                 "d) Kiedy `any` jest mimo to uzasadnione?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["nie pozwala", "wymaga zawężeni", "wymaga zawezeni", "wymaga sprawdzeni"],
                 ["typeof", "instanceof", "predykat", "asercj"],
                 ["propaguj", "rozprzestrzen", "zaraż", "zaraz"],
                 ["granic", "migracj", "javascript", "zgodno"],
             ]),
             solution=(
                 'a) `unknown` nie pozwala nic zrobić z wartością, dopóki nie sprawdzisz '
                 'typu — `any` pozwala na wszystko bez sprawdzenia, więc błędy wychodzą '
                 'w runtime.\n'
                 'b) Użycie `unknown` wymaga ZAWĘŻENIA typu (typeof, instanceof, '
                 'predykat, asercja) przed dostępem do właściwości.\n'
                 'c) `any` „zaraża”, bo operacje na `any` dają `any` — typ propaguje się '
                 'po całym łańcuchu, wyłączając sprawdzanie w kolejnych miejscach.\n'
                 'd) `any` jest uzasadnione na granicy z nieztypizowanym JS, w migracjach '
                 'i tam, gdzie naprawdę nie znamy kształtu — ale powinno być lokalne '
                 'i szybko usunięte.'
             ),
             expect="unknown wymaga zawężenia; any propaguje się; używać lokalnie na granicach."),

        Task(key="ts-u-generyki", domain="typescript", difficulty=5, tags=["statyczna"],
             title="TypeScript: generyki i inferencja (ultra hard)",
             prompt=(
                 "`function first<T>(arr: T[]): T { return arr[0]; }`\n"
                 "a) Co się stanie dla `first([])`?\n"
                 "b) Dlaczego `first<string>([])` jest OK?\n"
                 "c) Jak zadeklarować, że tablica może być pusta?\n"
                 "d) Co robi `keyof` i jak go użyć z parametrem typu?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["never", "unknown"],
                 ["pust", "empty", "brak element"],
                 ["undefined", "opcjonaln"],
                 ["keyof", "klucz"],
                 ["inferencj", "wywniosk", "domyśln", "domysl"],
                 ["t = never", "nigdy", "pusta tablica"],
             ]),
             solution=(
                 'a) `first([])` inferuje `T = never` (pusta tablica nie dostarcza typu) '
                 'albo `unknown` — wynik jest niebezpieczny, bo zwracany typ nic nie mówi.\n'
                 'b) `first<string>([])` jawnie podaje `T`, więc kompilator przyjmuje '
                 '`string[]` i zwraca `string`.\n'
                 'c) Zadeklarować `first<T>(arr: T[]): T | undefined` — wtedy pusta '
                 'tablica jest jawnie obsłużona.\n'
                 'd) `keyof` działa z parametrem typu: `keyof T` daje unię nazw kluczy typu T: `function get<T, K extends '
                 'keyof T>(obj: T, key: K): T[K]` — pozwala bezpiecznie indeksować '
                 'obiekt po kluczu i wywnioskować typ wartości.'
             ),
             expect="T = never dla []; jawny T ratuje; T | undefined; keyof + K extends keyof T."),

        # ═════════════════════════════════════════════════════════════ VBNET ══
        Task(key="vb-h-byval-byref", domain="vbnet", difficulty=3, tags=["edge", "statyczna"],
             title="VB.NET: ByVal a ByRef dla typów referencyjnych (hard)",
             prompt=(
                 "`Sub Zmien(ByVal s As String) : s = \"nowy\" : End Sub` — po wywołaniu "
                 "zmienna w miejscu wywołania NIE zmieniła się.\n"
                 "a) Dlaczego, skoro String to klasa?\n"
                 "b) Co by się stało z `List` przekazaną ByVal?\n"
                 "c) Kiedy potrzebny jest ByRef?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["niemutowaln", "niezmienn", "immutable", "nowy obiekt"],
                 # B.2s: litera (b) wymaga powiedzenia, że ByVal dla `List` kopiuje
                 # REFERENCJĘ do tego samego obiektu, więc DODANIE elementu jest widoczne
                 # (a samo przypisanie — nie). Odpowiedź 20261112-123120 napisała
                 # „lista zostanie SKOPIOWANA, a nie odwołana… nie wpłyną na oryginalną
                 # listę" — zdanie prawdziwe dla przypisania, ale grupę 1 (mechanizm)
                 # i grupę 2 (mutacja) traktuje zamiennie. Nie dodajemy tu „skopiowan"/
                 # „kopia", bo to wzmacnia właśnie ów błąd.
                 ["referencj", "kopia referencji", "ta sama referencja", "ten sam obiekt"],
                 # B.2s: grupa 2 („mutacja jest widoczna"). Samo „zmieni" trafiało
                 # w zdanie o przypisaniu („przypisanie zmienia tylko lokalną kopię")
                 # i w „zmiana będzie widoczna" z litery (c) — czyli w treść o ByRef,
                 # nie o mutacji przez ByVal. Wymagamy słów o MUTACJI.
                 ["dodanie", "dodajac", "dodając", "dodamy", "modyfikacj", "mutacj",
                  "mutujemy", "element do listy"],
                 ["przypisa", "podstawi", "zmieni referencj"],
             ]),
             solution=(
                 'a) `ByVal` kopiuje REFERENCJĘ, ale `String` jest niemutowalny — '
                 'przypisanie `s = "nowy"` tworzy NOWY obiekt i zmienia tylko lokalną '
                 'kopię referencji.\n'
                 'b) `List` przekazana ByVal, gdybyśmy DODALI element, zmieniłaby się u '
                 'wywołującego — bo mutujemy ten sam obiekt (referencja ta sama).\n'
                 'c) `ByRef` jest potrzebny, gdy chcemy ZMIENIĆ samą referencję '
                 '(podstawić inny obiekt) widocznie u wywołującego.'
             ),
             expect="String niemutowalny; ByVal kopiuje referencję; mutacja widoczna, przypisanie nie."),

        Task(key="vb-v-event-handles", domain="vbnet", difficulty=4, tags=["statyczna"],
             title="VB.NET: zdarzenia i wyciek pamięci (very hard)",
             prompt=(
                 "Klasa A subskrybuje zdarzenie klasy B przez `AddHandler`. Obiekty A są "
                 "zwalniane, ale pamięć rośnie.\n"
                 "a) Dlaczego obiekty nie są zwalniane?\n"
                 "b) Jak to naprawić?\n"
                 "c) Czym `Handles` różni się od `AddHandler`?\n"
                 "d) Jak sprawdzić, czy wyciek istnieje?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["referencj", "trzyma", "korze", "root", "delegat"],
                 ["removehandler", "odsubskryb", "odpinaj", "unsubscribe"],
                 ["deklaracj", "compile", "kompilator", "statyczn"],
                 ["profil", "pamię", "pamie", "leak", "dotmemory", "windbg"],
             ]),
             solution=(
                 'a) B (dłużej żyjący) trzyma delegat, a delegat REFERENCJĘ do A — więc '
                 'A jest osiągalne i GC go nie zwolni.\n'
                 'b) `RemoveHandler` przy zwalnianiu/wypisaniu, albo subskrypcja ze słabą '
                 'referencją (WeakEventManager), albo rozłączenie w Dispose.\n'
                 'c) `Handles` to deklaracja kompilacyjna (powiązanie przy kompilacji, '
                 'typowo dla WithEvents); `AddHandler` jest dynamiczny — można go dodać '
                 'i USUNĄĆ w runtime.\n'
                 'd) Sprawdzić profilerem pamięci (dotMemory, Windbg), liczyć wystąpienia '
                 'typów i sprawdzić ścieżki do korzenia GC.'
             ),
             expect="Delegat trzyma referencję; RemoveHandler; Handles kompilacyjny, AddHandler dynamiczny."),

        # ════════════════════════════════════════════════════════ WINFORMS ══
        Task(key="winforms-h-cross-thread", domain="winforms", difficulty=3, tags=["edge", "statyczna"],
             title="WinForms: aktualizacja UI z innego wątku (hard)",
             prompt=(
                 "Wątek roboczy ustawia `label1.Text = \"gotowe\"` i dostaje "
                 "`InvalidOperationException: cross-thread operation not valid`.\n"
                 "a) Dlaczego WinForms tego zabrania?\n"
                 "b) Jak to zrobić poprawnie — podaj dwie metody?\n"
                 "c) Dlaczego `CheckForIllegalCrossThreadCalls = false` jest złym rozwiązaniem?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["wątk", "watk", "afx", "uchwyt"],
                 ["invoke", "begininvoke"],
                 ["isrequired", "invokerequired", "invoke required", "sprawdź"],
                 ["wyścig", "wyscig", "niestabiln", "ukrywa"],
             ]),
             solution=(
                 'a) Formant WinForms jest „przypięty” do wątku, który go utworzył '
                 '(handle + AFX thread). Modyfikacja z innego wątku może uszkodzić stan '
                 'kontrolki i spowodować wyścig.\n'
                 'b) Poprawne metody: (1) `Invoke`/`BeginInvoke` na kontrolce, '
                 '(1b) sprawdzić `InvokeRequired` przed wywołaniem; (2) `SynchronizationContext.Post/Send`, (3) `async/await` z '
                 ' `IProgress<T>` — wysłanie do wątku UI.\n'
                 'c) Wyłączenie kontroli (`CheckForIllegalCrossThreadCalls = false`) '
                 'tylko UKRYWA problem — wyścig i niestabilność zostają, a błędy stają '
                 'się losowe i trudne do odtworzenia.'
             ),
             expect="Kontrolka przypięta do wątku; Invoke/BeginInvoke + IsRequired; wyłączanie ukrywa wyścig."),

        Task(key="winforms-v-dispose", domain="winforms", difficulty=4, tags=["statyczna"],
             title="WinForms: zwalnianie zasobów (very hard)",
             prompt=(
                 "Formularz tworzy `FileStream` w konstruktorze i nie zamyka go. "
                 "Po wielokrotnym otwarciu formularza proces trzyma uchwyty.\n"
                 "a) Jak nazywa się wzorzec, który to rozwiązuje?\n"
                 "b) Co dokładnie trzeba zrobić w `Dispose`?\n"
                 "c) Dlaczego `Close()` nie wystarcza?\n"
                 "d) Co robi `using`?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["idisposable", "wzorzec dispose", "wzorzec idisposable"],
                 ["zwolnij", "zamknij", "nothing", "null"],
                 ["czeka na gc", "nie zamyka zasob", "nie zwalnia zasob", "nie zwalnia natychmiast"],
                 ["try/finally", "deterministyczn", "natychmiast"],
             ]),
             solution=(
                 'a) Wzorzec `IDisposable` (Dispose pattern) — kontrolujesz, kiedy zasoby '
                 'są zwalniane.\n'
                 'b) W `Dispose` zamknąć/zwolnić `FileStream`, ustawić referencję na '
                 '`Nothing`, wywołać `MyBase.Dispose(disposing)` i zabezpieczyć przed '
                 'podwójnym wywołaniem.\n'
                 'c) `Close()` zamyka okno, ale nie zwalnia zasobów natychmiast — '
                 'zwolnienie czeka na GC; przy Formularzu nie zwalnia też uchwytów '
                 'kontrolki.\n'
                 'd) `using` gwarantuje wywołanie `Dispose` nawet przy wyjątku '
                 '(deterministyczne zwolnienie, odpowiednik try/finally).'
             ),
             expect="IDisposable; Dispose zamyka strumień; Close nie zwalnia; using = deterministyczne."),
    ]

    register(zadania)
