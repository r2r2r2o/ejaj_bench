"""Etap 28 — partia 8c: dopełnienie typescript, vbnet, winforms do 4/4/4."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have, reject_specific_claim


def fill() -> None:
    zadania = [

        # ═════════════════════════════════════════════════════════ TYPESCRIPT ══
        Task(key="ts-h-readonly-tablica", domain="typescript", difficulty=3, tags=["edge", "statyczna"],
             title="TypeScript: readonly i płytkość ochrony",
             prompt=(
                 "Funkcja ma nie modyfikować przekazanej tablicy. Zapisz sygnaturę i wyjaśnij, "
                 "dlaczego to nie chroni przed zmianą zawartości obiektów w środku."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["readonly", "readonlyarray"],
                 ["płytk", "shallow"],
                 ["wewnątrz", "element", "referencj"],
                 ["kopia", "spread", "skopiuj", "deep"],
             ]),
             solution=(
                 "Sygnatura: `function f(items: readonly T[]): void` — albo `ReadonlyArray<T>`. "
                 "Ochrona jest PŁYTKA: blokuje `push`, `sort` i przypisanie elementu po indeksie, "
                 "ale obiekt WEWNĄTRZ tablicy jest tą samą REFERENCJĄ, więc zmiana jego pola "
                 "skompiluje się bez błędu. Chcesz pełnej ochrony — użyj `readonly` także w typie "
                 "ELEMENTU (albo `as const`) lub zrób KOPIĘ (spread) i pracuj na niej; przy "
                 "zagnieżdżonych strukturach potrzebna jest kopia DEEP."
             ),
             expect="readonly T[] chroni płytko; elementy to te same referencje."),

        Task(key="ts-h-wyczerpujaca-unia", domain="typescript", difficulty=3, tags=["edge", "statyczna"],
             title="TypeScript: wyczerpujący switch",
             prompt=(
                 "Masz unię trzech wariantów rozróżnianych polem `kind`. Funkcja ma obsłużyć "
                 "wszystkie, a kompilator ma zgłosić błąd, gdy dojdzie czwarty wariant. Opisz technikę."
             ),
             max_tokens=600,
             # F0471: prompt prosi o TECHNIKĘ, nie o switch — równoważny
             # łańcuch if-else z never na końcu jest tak samo wyczerpujący.
             evaluator=must_have([
                 ["never"],
                 ["default", "assertnever", "assert never", "ostatni else", "ostatnim else",
                  "końcowy else", "koncowy else", "na końcu łańcucha", "na koncu lancucha"],
                 ["switch", "if (", "if(", "łańcuch if", "lancuch if", "warunek if", "warunek `if`", "kaskad",
                  "else if", "elseif"],
                 ["błąd kompilacji", "nie skompiluje", "exhaustive", "wyczerpuj"],
             ]),
             solution=(
                 "W gałęzi `default` (albo w funkcji pomocniczej) przypisujemy zmienną do typu "
                 "`never`: `const _exhaustive: never = shape;`. Dopóki `switch` obsługuje "
                 "wszystkie warianty, kompilator zawęża typ do `never` i przypisanie przechodzi. "
                 "Gdy dojdzie czwarty wariant, w `default` zostaje niezawężony typ i pojawia się "
                 "BŁĄD KOMPILACJI — to mechanizm wyczerpującego sprawdzenia (exhaustive check). "
                 "Wariant z funkcją `assertNever(x: never): never` daje czytelniejszy komunikat w "
                 "czasie wykonania. Równoważna technika to ŁAŃCUCH IF-ELSE: `if (s.kind === 'a') "
                 "... else if (s.kind === 'b') ... else { assertNever(s); }` — w OSTATNIM ELSE "
                 "typ też zawęża się do `never`, więc nowy wariant też daje błąd kompilacji."
             ),
             expect="default z przypisaniem do never daje błąd przy nowym wariancie."),

        Task(key="ts-v-infer-warunkowy", domain="typescript", difficulty=4,
             title="TypeScript: infer i dystrybucja",
             prompt=(
                 "Napisz typ, który wyciąga typ elementu z tablicy oraz typ zwracany z funkcji, "
                 "także gdy argument jest unią. Opisz, co dzieje się z unią."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["infer"],
                 ["extends"],
                 ["returntype", "return type", "zwracan"],
                 ["dystrybu", "distributive", "każdego członu"],
                 ["never"],
             ]),
             solution=(
                 "Wzorzec opiera się na typie warunkowym z `infer`: `type Elem<T> = T extends "
                 "readonly (infer U)[] ? U : never` oraz `type Ret<T> = T extends (...a: any) => "
                 "infer R ? R : never`. Kluczowe jest to, że typ warunkowy z nagim parametrem "
                 "rozdziela się DYSTRYBUTYWNIE po unii: dla `A | B` wynikiem jest `Elem<A> | "
                 "Elem<B>`, a nie jeden wspólny typ. Dlatego unia funkcji zwraca unię typów "
                 "zwracanych. Jeśli dystrybucji nie chcesz, opakowuje się parametr w krotkę. "
                 "Gałęzie niezgodne dają `never`, które w unii znika."
             ),
             expect="infer w typie warunkowym; dystrybucja po unii; krotka blokuje dystrybucję."),

        Task(key="ts-v-typ-znacznikowy", domain="typescript", difficulty=4,
             title="TypeScript: rozróżnienie dwóch identyfikatorów",
             prompt=(
                 "Chcesz, by dwa identyfikatory będące napisami — jeden użytkownika, drugi "
                 "zamówienia — nie były wzajemnie przypisywalne. Opisz technikę i jej koszt."
             ),
             max_tokens=650,
             # F0475: przecięcie string & {brand} JEST podtypem string (spełnia
             # każdy człon) — odwrócenie tego kierunku to błąd. Strażnik zbija
             # tezę „brand nie przypisuje się do string".
             evaluator=reject_specific_claim(must_have([
                 ["brand", "branded", "opaque", "nominaln"],
                 ["&", "przecięc", "intersection"],
                 ["rzutowan", "rzut", "as UserId", "as OrderId"],
                 ["erased", "znik", "nie istnieje w runtime", "kasowan"],
                 ["walidacj", "sprawdza", "runtime"],
                 ["do string", "do napisu", "do gołego", "podtyp", "podzbior"],
             # Wzorce strażnika BEZ diakrytyków: body jest foldowane, wzorce nie.
             ]), ["nie jest przypisywaln\\w* do (golego |zwyklego |string|napisu)",
                   "nie przypisze\\w* do string", "ani do golego napisu",
                   "nie da sie przypisac do string", "nie mozna przypisac do string"]),
             solution=(
                 "Technika to typy ZNACZNIKOWE (branded, inaczej opaque): `type UserId = string & "
                 "{ readonly __brand: 'UserId' }`. Przecięcie (`&`) z fantomowym polem sprawia, że "
                 "`UserId` nie jest przypisywalny do `OrderId` — TS zachowuje się wtedy "
                 "NOMINALNIE między brandami. Ale uwaga na kierunek: brand JEST PODTYPEM gołego "
                 "napisu, więc `UserId` przypisze się DO STRING bez rzutowania (przecięcie "
                 "spełnia każdy człon); to goły napis nie spełnia brandu i wymaga RZUTOWANIA "
                 "(`as UserId`) w jednym, kontrolowanym miejscu. Koszt: znacznik istnieje tylko "
                 "w typach, jest ERASED w kompilacji i NIE ISTNIEJE W RUNTIME, więc poprawność "
                 "danych i tak musi sprawdzić WALIDACJA przy wejściu."
             ),
             expect="Branded types przez & z fantomowym polem; erased, wymaga rzutowania i walidacji."),

        Task(key="ts-u-deep-readonly", domain="typescript", difficulty=5,
             title="TypeScript: rekurencyjny typ tylko do odczytu",
             prompt=(
                 "Napisz typ, który rekurencyjnie czyni wszystkie pola tylko do odczytu, poprawnie "
                 "obsługując tablice, krotki i unie."
             ),
             max_tokens=750,
             # F0474: gałąź `(infer U)[] ? ReadonlyArray<U>` gubi krotki (pozycje
             # i długość) — poprawny szkielet jest HOMOMORFICZNY: mapowanie po
             # `keyof T` zachowuje tablice i krotki z natury języka.
             evaluator=reject_specific_claim(must_have([
                 ["mapped", "mapowan"],
                 ["keyof"],
                 ["readonly"],
                 ["extends"],
                 ["krotk", "tuple", "readonlyarray"],
                 ["rekurencj", "rekursj", "zagnieżdż"],
                 ["homomorficz", "k in keyof", "keyof t", "mapowanie zachow"],
             # Wzorce BEZ diakrytyków (body jest foldowane, wzorce nie).
             ]), ["\\(infer U\\)\\[\\] \\? ReadonlyArray", "ReadonlyArray<DeepReadonly<U>>",
                   "infer U[^.]{0,60}plaska"]),
             solution=(
                 "Szkielet to HOMOMORFICZNY typ mapowany: `type DeepReadonly<T> = T extends "
                 "Function ? T : T extends object ? { readonly [K in keyof T]: DeepReadonly<T[K]> } "
                 ": T`. Mapowanie HOMOMORFICZNE (`K in keyof T` wprost po parametrze) ZACHOWUJE "
                 "strukturę: zastosowane do KROTKI daje krotkę (pozycje i długość ocalone), do "
                 "tablicy — tablicę. Dlatego osobna gałąź tablicowa wyciągająca element "
                 "przez infer i zwracająca płaską tablicę tylko do odczytu jest nie tylko "
                 "zbędna, ale SZKODLIWA: mutable `[string, number]` pasuje do niej z "
                 "`U = string | number` i zwraca płaską tablicę unii zamiast krotki. Trzy "
                 "kontrakty. Po pierwsze: funkcje i typy wbudowane (Date, Map) nie są mapowane "
                 "w głąb (gałąź `Function` / jawna lista). Po drugie: unia rozdziela się "
                 "dystrybutywnie, więc warunek trzeba czasem opakować w krotkę, by nie zjadło "
                 "`null`. Po trzecie: REKURENCJA musi mieć warunek stopu (gałąź `: T`), inaczej "
                 "na typach cyklicznych kompilator się zapętli."
             ),
             expect="Mapped type + readonly + keyof, osobna gałąź dla krotek, warunek stopu."),

        Task(key="ts-u-wariancja-tablic", domain="typescript", difficulty=5,
             title="TypeScript: wariancja tablic i dziura bezpieczeństwa",
             prompt=(
                 "Dlaczego tablicę typów pochodnych można przypisać tam, gdzie oczekiwana jest "
                 "tablica typów bazowych, a mimo to zapis może być niebezpieczny? Opisz regułę "
                 "i obejście."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["kowariancj", "covariant", "wariancj"],
                 ["mutacj", "zapis", "dodanie elementu", "push"],
                 ["unsound", "niebezpieczn", "dziur", "niespójn"],
                 ["readonly", "tylko do odczytu", "niemutowaln"],
                 ["strictfunctiontypes", "strict"],
                 ["generyk", "generic", "parametr typu"],
             ]),
             solution=(
                 "Tablica jest w TS KOWARIANCYJNA: tablicę psów wolno przypisać do tablicy zwierząt, "
                 "bo pies jest zwierzęciem. Problem w tym, że przez tę samą referencję można do niej "
                 "DODAĆ (mutacja, `push`) kota — kompilator tego nie zablokuje, a w runtime pod "
                 "typem tablicy psów siedzi kot. To świadoma dziura w systemie typów, czyli "
                 "konstrukcja UNSOUND. Obejście: przyjmować `readonly Animal[]` (tylko do odczytu), "
                 "wtedy zapisu nie ma i kowariancja jest bezpieczna. Flaga `strictFunctionTypes` "
                 "naprawia analogiczny problem dla PARAMETRÓW funkcji (kontrawariancja), ale nie dla "
                 "tablic mutowalnych — tam ochrona jest wyłącznie przez `readonly` i projektowanie "
                 "GENERYKÓW tak, by nie zapisywały do wejścia."
             ),
             expect="Kowariancja + mutacja = unsound; readonly[] albo generyk bez zapisu."),

    ]
    register(zadania)


def fill_vb() -> None:
    zadania = [
        Task(key="vb-h-stringbuilder", domain="vbnet", difficulty=3, tags=["edge", "statyczna"],
             title="VB.NET: sklejanie napisów w pętli",
             prompt=(
                 "Metoda dokleja pięćdziesiąt tysięcy krótkich napisów operatorem `&`. Wyjaśnij, "
                 "dlaczego to wolne, i podaj poprawkę."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["stringbuilder"],
                 ["nowy napis", "alokacj", "kopiowan", "niezmienn"],
                 ["append", "dołącz"],
                 ["kwadratow", "o(n^2)", "złożonoś"],
             ]),
             solution=(
                 "Napis w .NET jest NIEZMIENNY, więc każde `&` tworzy NOWY NAPIS i kopiuje całą "
                 "dotychczasową treść — n-ta iteracja kopiuje n znaków, co sumarycznie daje "
                 "złożoność KWADRATOWĄ i lawinę ALOKACJI obciążających GC. Poprawka: "
                 "`StringBuilder` z metodą `APPEND` i jednym `ToString()` na końcu — bufor rośnie "
                 "amortyzowanie, a kopia powstaje raz. Jeśli z góry znasz przybliżony rozmiar, podaj "
                 "pojemność w konstruktorze."
             ),
             expect="Napis niezmienny, więc O(n^2); StringBuilder.Append."),

        Task(key="vb-h-tablica-dynamiczna", domain="vbnet", difficulty=3, tags=["edge", "statyczna"],
             title="VB.NET: powiększanie tablicy a kolekcja",
             prompt=(
                 "Tablica ma stały rozmiar. Wyjaśnij, jak dodać do niej element i czym różni się "
                 "to od kolekcji dynamicznej."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["redim", "redim preserve"],
                 ["list(of", "kolekcj"],
                 ["kopiowan", "nowa tablica", "realokacj"],
                 ["preserve", "zachow"],
             ]),
             solution=(
                 "Dodanie elementu wymaga utworzenia NOWEJ TABLICY o większym rozmiarze i "
                 "SKOPIOWANIA zawartości — w VB służy do tego `ReDim Preserve`, które robi realokację "
                 "i KOPIOWANIE. Bez `Preserve` zawartość zostaje wyzerowana, więc to najczęstsza "
                 "pomyłka. Kolekcja dynamiczna, np. `List(Of T)`, robi to samo wewnątrz, ale "
                 "amortyzowanie (podwajanie pojemności), więc seria dodawań jest liniowa, a nie "
                 "kwadratowa. Do częstych zmian rozmiaru zawsze kolekcja, nie tablica."
             ),
             expect="ReDim Preserve kopiuje do nowej tablicy; List(Of T) amortyzuje."),

        Task(key="vb-v-async-sub", domain="vbnet", tags=["statyczna"], difficulty=4,
             title="VB.NET: Async Sub i pożarte wyjątki",
             prompt=(
                 "Procedura obsługi zdarzenia jest asynchroniczna, a wyjątek z niej nie dochodzi do "
                 "bloku przechwytującego w kodzie wywołującym. Wyjaśnij i popraw."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["asynchroniczn"],
                 ["unhandled", "nieobsłużon", "zabije proces", "crash"],
                 ["async function", "async task", "zwracaj"],
                 ["try", "catch", "obsłuż wewnątrz"],
                 ["wyjątek", "exception"],
             ]),
             solution='Procedura `Async Sub` jest asynchroniczna, ale nie zwraca niczego do obserwacji — nie ma obiektu zadania, na którym można by `Await` i złapać wyjątek. Wyjątek poleci więc jako UNHANDLED do pętli komunikatów i ZABIJE PROCES, zamiast trafić do `Try` w kodzie wywołującym. Poprawka: używać `Async Function ... As Task` wszędzie, gdzie to możliwe, i `Await`ować wywołanie. W procedurze obsługi zdarzenia, gdzie VB wymusza sygnaturę, trzeba mieć wewnętrzny `Try/Catch` obejmujący całe ciało — inaczej wyjątek z `Await` ucieka poza metodę jako nieobsłużony.',
             expect="Async Sub nie ma Task, więc wyjątek leci jako unhandled; Async Function/Task."),

        Task(key="vb-v-late-binding", domain="vbnet", tags=["statyczna"], difficulty=4,
             title="VB.NET: późne wiązanie i nazwa metody",
             prompt=(
                 "Kod wywołuje metodę na zmiennej typu Object i działa, ale po zmianie nazwy metody "
                 "błąd pojawia się dopiero u klienta. Opisz mechanizm i poprawkę."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["late binding", "późn"],
                 ["reflection", "refleksj"],
                 ["runtime", "w czasie wykonania"],
                 ["option strict on", "wczesn", "early"],
                 ["interfejs", "siln typowan", "deklaracj"],
             ]),
             solution=(
                 "Na zmiennej typu Object kompilator nie zna typu, więc stosuje LATE BINDING: nazwa "
                 "metody jest rozwiązywana w RUNTIME przez REFLEKSJĘ. Zmiana nazwy nie jest więc "
                 "błędem kompilacji — wychodzi dopiero w czasie wykonania, u klienta. Poprawka: "
                 "`Option Strict On` wymusza EARLY BINDING i wyłapuje literówkę przy budowaniu. "
                 "Docelowo zmienną zadeklarować jako INTERFEJS albo konkretny typ (silne typowanie), "
                 "a jeśli późne wiązanie jest konieczne — opakować wywołanie w `Try/Catch` i "
                 "sprawdzać `Type.GetMember` przed wywołaniem."
             ),
             expect="Late binding przez refleksję; Option Strict On i interfejs dają early binding."),

        Task(key="vb-u-linq-odroczone", domain="vbnet", tags=["statyczna"], difficulty=5,
             title="VB.NET: odroczone wykonanie LINQ",
             prompt=(
                 "Zapytanie zwraca za każdym razem inne wyniki, choć programista nie zmienił danych "
                 "w swoim mniemaniu. Wyjaśnij mechanizm i konsekwencje."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["odroczon", "deferred", "leniw"],
                 ["enumeracj", "iteracj", "foreach"],
                 ["tolist", "toarray", "materializacj"],
                 ["domknięc", "closure", "przechwyt"],
                 ["modyfikacj", "wielokrotn"],
                 ["ienumerable", "zapytani"],
             ]),
             solution=(
                 "Zapytanie LINQ jest ODROCZONE: deklaracja buduje tylko plan, a wykonanie następuje "
                 "przy ENUMERACJI (pierwsze `For Each`, `Count`, `ToList`). Jeśli więc źródło "
                 "zmieni się między iteracjami — także przez DOMKNIĘCIE przechwytujące zmienną "
                 "modyfikowaną w pętli — każde przejście da inny wynik. Konsekwencje: kosztowna "
                 "operacja wykonuje się WIELOKROTNIE, a wynik może być niespójny. Rozwiązanie: "
                 "MATERIALIZACJA przez `ToList`/`ToArray` w miejscu, gdzie chcesz migawkę. Typ "
                 "wyniku to `IEnumerable`, który właśnie tę właściwość koduje w sygnaturze."
             ),
             expect="Deferred execution przy enumeracji; ToList robi migawkę; domknięcia pułapką."),

        Task(key="vb-u-struktura-kopia", domain="vbnet", tags=["statyczna"], difficulty=5,
             title="VB.NET: struktura przekazana do metody",
             prompt=(
                 "Struktura z polem publicznym jest przekazywana do metody, a zmiana pola w metodzie "
                 "nie jest widoczna na zewnątrz. Wyjaśnij i podaj dwie poprawki."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["typ wartościow", "value type", "kopiowan"],
                 ["byval", "kopia"],
                 ["byref", "referencj"],
                 ["immutable", "niemutowaln"],
                 ["klasa", "typ referencyjn"],
                 ["boxing", "opakowan", "konwersj"],
             ]),
             solution='Struktura jest TYPEM WARTOŚCIOWYM (VALUE TYPE), więc domyślne `ByVal` przekazuje KOPIĘ — metoda modyfikuje własną kopię, a oryginał zostaje bez zmian. Poprawka pierwsza (najprostsza): `ByRef`, wtedy metoda dostaje REFERENCJĘ do oryginału. Poprawka druga (lepsza projektowo): uczynić strukturę NIEMUTOWALNĄ (immutable) i zwracać nową wartość z metody, a przy potrzebie współdzielenia stanu użyć KLASY (typ referencyjny). Osobna pułapka: struktura w kolekcji niebędącej tablicą ulega BOXINGOWI, więc modyfikacja przez interfejs działa na opakowaniu.',
             expect="ByVal kopiuje strukturę; ByRef albo niemutowalna struktura lub klasa."),

        Task(key="vb-u-kultura-liczb", domain="vbnet", tags=["statyczna"], difficulty=5,
             title="VB.NET: parsowanie liczb a ustawienia regionalne",
             prompt=(
                 "Parsowanie liczb działa na twoim komputerze, a u testera z innym ustawieniem "
                 "regionalnym rzuca błąd. Wyjaśnij i popraw."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["culture", "kultur", "locale"],
                 ["invariantculture", "invariant"],
                 ["tryparse", "parse"],
                 ["przecinek", "kropka", "separator dziesiętn"],
                 ["decimal", "double"],
                 ["format", "wyjątek", "błąd"],
             ]),
             solution='Konwersja bez podanej CULTURE korzysta z ustawień bieżącego wątku, a te różnią się separatorem DZIESIĘTNYM i grupowaniem: w jednej kulturze tekst z przecinkiem znaczy półtora, w innej tysiąc pięćset (kropka kontra przecinek). Dlatego tekst zapisany w formacie jednej kultury rzuca FormatException w drugiej. Poprawka: zawsze podawać `CultureInfo.InvariantCulture` przy danych technicznych (pliki, API, baza), a bieżącą kulturę zostawić tylko interfejsowi użytkownika. Do danych pieniężnych używać `Decimal` (a nie `Double`), a parsowanie robić przez `TryParse`, które zamiast wyjątku zwraca `False` i pozwala obsłużyć błąd.',
             expect="Kultura bieżąca psuje separator; InvariantCulture, TryParse, Decimal."),
    ]
    register(zadania)


def _error_provider(text: str, reference: str = '') -> tuple[float, str]:
    import re

    body = (text or '').casefold()
    provider = bool(re.search(r'\berror\s*provider\b', body))
    binding = 'idataerrorinfo' in body and bool(re.search(r'\b(?:datasource|bindtodataanderrors)\b', body))
    update = binding or bool(re.search(r'\bseterror\b', body))
    displays = bool(re.search(r'\b(?:ikon\w*|tooltip\w*|podpowied\w*)\b', body))
    clear = bool(re.search(r'\bseterror\s*\([^,\n]+,\s*(?:""|string\.empty)\s*\)', body)
                 or re.search(r'\b(?:pust\w*\s+(?:napis|komunikat|tekst|łańcuch)|string\.empty)\b', body)
                 or re.search(r'\b(?:errorprovider\w*|provider\w*)\.clear\s*\(', body)
                 and re.search(r'\b(?:ponown\w*|przywr\w*)[^.;\n]{0,55}\bpozostał\w*', body))
    score = 0.25 * sum((provider, update, displays, clear))
    return (score if provider and update else min(score, 0.5)), (
        f'komponent={provider} | ustawienie={update} | wskazanie={displays} | czyszczenie={clear}'
    )


def fill_wf() -> None:
    zadania = [
        Task(key="winforms-h-errorprovider", domain="winforms", difficulty=3, tags=["edge", "statyczna"],
             title="WinForms: wskazywanie błędnych pól",
             prompt=(
                 "W formularzu WinForms chcesz wskazywać błędy przy poszczególnych polach, bez "
                 "otwierania okien dialogowych. Wskaż wbudowany komponent do tego celu i opisz, "
                 "jak przypisać komunikat do pola, jak zobaczy go użytkownik oraz jak taki komunikat usunąć."
             ),
             max_tokens=550,
             evaluator=_error_provider,
             solution=(
                 "Służy do tego komponent `ErrorProvider` umieszczony na formularzu. Dla każdej "
                 "kontrolki wywołujesz `SetError(kontrolka, komunikat)`, a pusty napis błąd czyści — "
                 "komunikat pojawia się w podpowiedzi przy IKONIE obok kontrolki. Walidację robi się "
                 "np. w zdarzeniu `Validating` albo przy obsłudze przycisku Zapisz. Dzięki temu użytkownik widzi "
                 "wszystkie błędy naraz, bez modalnych okien."
             ),
             expect="ErrorProvider.SetError(kontrolka, komunikat) pokazuje ikonę z podpowiedzią; pusty komunikat usuwa wskazanie."),

        Task(key="winforms-h-klawiatura-enter", domain="winforms", difficulty=3, tags=["edge", "statyczna"],
             title="WinForms: Enter w polu tekstowym",
             prompt=(
                 "Formularz ma reagować na Enter w polu tekstowym, ale nie wysyłać formularza, gdy "
                 "użytkownik tylko przechodzi między polami. Opisz obsługę."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["keydown", "keypress", "keyup"],
                 ["handled", "suppres"],
                 ["multiline", "acceptsreturn", "jednolinijkow"],
                 ["processcmdkey", "isinputkey", "dialogresult"],
             ]),
             solution=("Jednolinijkowy TextBox może dostać Enter w KeyDown, np. gdy formularz "
                       "nie ma AcceptButton. W handlerze sprawdź Keys.Enter, ustaw SuppressKeyPress "
                       "i przejdź do kolejnego pola. Gdy AcceptButton obsługuje Enter wcześniej, "
                       "zmień tę konfigurację albo rozważ ProcessCmdKey/IsInputKey. DialogResult "
                       "określa wynik dialogu, a nie wybiera domyślnego przycisku. Multiline i "
                       "AcceptsReturn mają znaczenie dla wpisywania nowej linii."),
             expect="Enter może trafić do KeyDown; uwzględnij AcceptButton i SuppressKeyPress, w razie potrzeby ProcessCmdKey."),

        Task(key="winforms-v-dialogresult", domain="winforms", tags=["statyczna"], difficulty=4,
             title="WinForms: okno zamyka się mimo błędnej walidacji",
             prompt=(
                 "Okno dialogowe kończy pracę komunikatem sukcesu także po nieudanej walidacji. "
                 "Wyjaśnij przyczynę i popraw."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["dialogresult"],
                 ["przycisk", "button", "acceptbutton"],
                 ["none", "dialogresult.none"],
                 ["closing", "formclosing", "zamykan"],
                 ["walidacj", "cancel", "anuluj"],
             ]),
             solution=(
                 "Przycisk ma ustawioną właściwość `DialogResult`, więc kliknięcie ustawia wynik "
                 "okna i automatycznie je zamyka — niezależnie od tego, co mówi WALIDACJA. Poprawka: "
                 "w obsłudze kliknięcia sprawdzić dane i przy błędzie ustawić `DialogResult = "
                 "DialogResult.NONE`, co anuluje zamknięcie; wynik ustawić dopiero po sukcesie. "
                 "Drugie miejsce kontroli to zdarzenie `FormClosing`, gdzie można przerwać zamykanie "
                 "przez `e.Cancel = True`. Warto też ustawić `AcceptButton` formularza, żeby Enter "
                 "szedł tą samą, sprawdzoną ścieżką."
             ),
             expect="DialogResult na przycisku zamyka okno; ustaw None i anuluj w FormClosing."),

        Task(key="winforms-v-wyciek-zdarzen", domain="winforms", tags=["statyczna"], difficulty=4,
             title="WinForms: wyciek przez subskrypcje zdarzeń",
             prompt=(
                 "Formularz otwierany wielokrotnie zużywa coraz więcej pamięci. Podejrzewasz "
                 "zdarzenia. Wyjaśnij mechanizm i sposób weryfikacji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["subskrypcj", "subskryb", "addhandler"],
                 ["odsubskrybow", "unsubscribe", "usun"],
                 ["siln", "strong reference", "trzyma referencj"],
                 ["garbage", "gc", "nie zwolni"],
             ]),
             solution='Delegat trzyma SILNĄ REFERENCJĘ do obiektu docelowego. Jeśli źródło zdarzenia żyje dłużej niż subskrybent (np. klasa statyczna albo długo żyjący serwis), to SUBSKRYPCJA trzyma zamknięty formularz w pamięci i GARBAGE COLLECTOR go NIE ZWOLNI. Stąd wzrost pamięci przy każdym otwarciu. Weryfikacja: licznik instancji albo profil pamięci po kilkunastu cyklach otwórz/zamknij. Poprawka: ODSUBSKRYBOWAĆ w `FormClosed`/`Dispose` albo użyć słabych referencji (WeakEventManager) tam, gdzie źródło jest długowieczne.',
             expect="Silna referencja w delegacie; odsubskrybować w Dispose/FormClosed."),

        Task(key="winforms-u-timer-reentrancy", domain="winforms", tags=["statyczna"], difficulty=5,
             title="WinForms: timer szybszy niż obsługa",
             prompt=(
                 "Zdarzenie System.Windows.Forms.Timer odpala się co dwieście milisekund, a synchroniczna obsługa trwa czasem pół "
                 "sekundy. Opisz skutki i rozwiązania."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["wątek", "watek", "message", "ui"],
                 ["stop", "start", "wyłącz", "wylacz", "flaga"],
                 ["tło", "tlo", "async", "await"],
                 ["opóźnien", "opoznien", "dryf", "lag", "pomijan", "gubion"],
             ]),
             solution=("System.Windows.Forms.Timer działa na wątku UI. Długi synchroniczny Tick "
                       "blokuje komunikaty i opóźnia następne wywołania; pomijane interwały nie "
                       "tworzą kolejki osobnego zdarzenia dla każdego okresu. To samo w sobie nie "
                       "jest reentrancy; może się ona pojawić przy DoEvents lub async Tick po await. "
                       "Przenieś długą pracę w tło i wróć z wynikiem na UI; użyj Stop/Start w finally "
                       "albo flagi, żeby nie rozpoczynać kolejnej pracy. Interwał nie gwarantuje "
                       "dokładnego harmonogramu."),
             expect="Forms.Timer: blokada UI i pomijane/opóźnione takty, reentrancy tylko przy oddaniu sterowania; ogranicz nakładanie i przenieś pracę w tło."),

        Task(key="winforms-u-doublebuffer", domain="winforms", tags=["statyczna"], difficulty=5,
             title="WinForms: migotanie własnej kontrolki",
             prompt=(
                 "Rysowana własnoręcznie kontrolka migocze przy odświeżaniu. Opisz przyczynę i trzy "
                 "poziomy poprawy."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["doublebuffer", "podwójn"],
                 ["onpaint", "paint"],
                 ["invalidate", "refresh", "odśwież"],
                 ["setstyle", "allpaintinginwmppaint"],
                 ["bitmap", "graphics", "bufor"],
                 ["flicker", "migotani", "migan"],
             ]),
             solution=(
                 "Migotanie bierze się z tego, że każdy `Invalidate`/`Refresh` powoduje wywołanie "
                 "`OnPaint`, a tło jest czyszczone i rysowane osobno — użytkownik widzi stan "
                 "pośredni. Poziom pierwszy: `SetStyle(ControlStyles.OptimizedDoubleBuffer Or "
                 "ControlStyles.AllPaintingInWmPaint, True)`, czyli PODWÓJNE buforowanie i brak "
                 "czyszczenia tła. Poziom drugi: własny BUFOR — rysować do obiektu `Bitmap`/"
                 "`Graphics` w pamięci i przenosić gotowy obraz jednym wywołaniem. Poziom trzeci: "
                 "odświeżać tylko brudny prostokąt i przenosić kosztowne obliczenia poza `OnPaint`, "
                 "żeby paint był szybki, co redukuje widoczne MIGOTANIE."
             ),
             expect="Double buffering + AllPaintingInWmPaint; bufor Bitmap; Invalidate(rect)."),

        Task(key="winforms-u-doevents", domain="winforms", tags=["statyczna"], difficulty=5,
             title="WinForms: blokująca operacja w wątku interfejsu",
             prompt=(
                 "Długa operacja blokuje interfejs. Ktoś proponuje wywoływanie w pętli metody, która "
                 "przetwarza oczekujące komunikaty. Wyjaśnij, dlaczego to zły pomysł, i podaj "
                 "właściwe podejście."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["doevents"],
                 ["reentrancy", "ponown", "zagnieżdżon"],
                 ["async", "await", "task.run"],
                 ["progress", "postęp"],
                 ["cancel", "anulow", "cancellationtoken"],
                 ["zawies", "zamraz", "zamroż", "blokow"],
             ]),
             solution='Wywoływanie `DoEvents` w pętli przetwarza komunikaty wewnątrz bieżącej operacji, co otwiera drzwi do REENTRANCY: użytkownik może kliknąć ten sam przycisk drugi raz, zamknąć formularz albo wywołać inną akcję, zanim pierwsza się skończy — i kod działa wtedy na wpół zmienionym stanie. Do tego pętla nie chroni przed ponownym wejściem, a błędy zagnieżdżonych handlerów wyglądają jak błędy głównej operacji. Właściwe podejście: `Async`/`Await` z `Task.Run` dla pracy w tle, raportowanie POSTĘPU przez `IProgress` (co wraca na wątek UI bez blokowania), możliwość ANULOWANIA przez `CancellationToken`, a na czas pracy wyłączenie przycisków — wątek interfejsu nie może się ZAMRAŻAĆ ani BLOKOWAĆ, ma czekać asynchronicznie.',
             expect="DoEvents daje reentrancy; async/await, IProgress, CancellationToken."),
    ]
    register(zadania)
