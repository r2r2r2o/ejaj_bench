"""Etap 28 — partia 8b: dopełnienie json, llm, logo, rest do 4/4/4."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have, reject_specific_claim


def fill() -> None:
    zadania = [

        # ═══════════════════════════════════════════════════════════════ JSON ══
        Task(key="json-h-duplikaty-kluczy", domain="json", difficulty=3, tags=["edge", "statyczna"],
             title="JSON: zduplikowany klucz w obiekcie",
             prompt=(
                 "Dokument zawiera w jednym obiekcie dwa razy to samo pole, z różnymi wartościami. "
                 "Powiedz, jak zachowa się typowy parser i dlaczego nie wolno na tym polegać."
             ),
             max_tokens=500,
             # F0480: punkt za zachowanie typowego parsera i caveat, nie za
             # wymienienie konkretnych API (prompt o nie nie prosi).
             evaluator=must_have([
                 ["wygrywa ostatni", "ostatni wygrywa", "ostatnia warto"],
                 ["parser", "bibliotek", "implementacj", "json.loads", "json.parse"],
                 ["nie jest gwarantowan", "niezdefiniowan", "specyfikacja milczy",
                  "różne implementacje", "interoperacyjn"],
                 ["wykryw", "odrzuc", "nie wolno produkować", "nie wolno produkowac",
                  "nie produkować", "nie produkowac"],
             ]),
             solution=(
                 "Większość parserów (`json.loads` po stronie serwera, `JSON.parse` w przeglądarce) "
                 "zatrzyma tylko jedną wartość — zwykle wygrywa ostatni duplikat, wcześniejszy jest "
                 "cicho odrzucany. Kolejność nie jest gwarantowana przez standard, więc inne "
                 "biblioteki mogą zostawić pierwszy, a różne implementacje dają różne wyniki. To "
                 "zabójca interoperacyjności: duplikatów nie wolno produkować, a przy odbiorze "
                 "trzeba je wykrywać i odrzucać dokument."
             ),
             expect="Wygrywa ostatni w większości parserów, ale standard tego nie gwarantuje."),

        Task(key="json-h-precyzja-liczb", domain="json", difficulty=3, tags=["edge", "statyczna"],
             title="JSON: duże liczby całkowite",
             prompt=(
                 "W dokumencie jest identyfikator 9007199254740993. Opisz, co się z nim stanie po "
                 "wczytaniu tam, gdzie liczby trzymane są jako wartości zmiennoprzecinkowe, i jak "
                 "temu zapobiec."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["2^53", "2**53", "9007199254740992", "poza zakresem bezpieczn"],
                 ["zaokrągl", "utrac", "zmieni ostatnią cyfrę", "zginie"],
                 ["napisu", "string", "tekst"],
                 ["bigint", "decimal", "bignumber", "parse_float"],
             ]),
             solution=(
                 "Liczba całkowita ponad 2^53 nie mieści się dokładnie w typie double, więc "
                 "9007199254740993 zostanie zaokrąglona do 9007199254740992 — ginie ostatnia "
                 "cyfra. To cicha utrata danych: parser nie zgłasza błędu. Ratunek: trzymać "
                 "identyfikatory jako napis (string) po obu stronach kontraktu albo użyć typu "
                 "dowolnej precyzji (BigInt, decimal, a w Pythonie parse_float i parse_int z "
                 "Decimal)."
             ),
             expect="Ponad 2^53 precyzja ginie; identyfikatory trzymać jako string."),

        Task(key="json-v-schema-warunkowy", domain="json", difficulty=4,
             title="JSON Schema: wymagalność warunkowa",
             prompt=(
                 "Opisz schemat obiektu, w którym jedno pole jest obowiązkowe tylko przy konkretnej "
                 "wartości innego pola, a nieznane pola mają być odrzucane. Wskaż też pułapkę "
                 "związaną z łączeniem schematów."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["if", "then", "else"],
                 ["required"],
                 ["additionalproperties", "additional properties"],
                 ["allof", "anyof", "oneof"],
                 ["unevaluatedproperties", "draft 2019", "draft 2020"],
             ]),
             solution=(
                 "Wymagalność warunkową wyraża się przez `if` / `then` / `else`: w `if` opisujemy "
                 "warunek na polu sterującym, w `then` listę `required` dla pól obowiązkowych. "
                 "Odrzucanie nieznanych pól to `additionalProperties: false`. Pułapka: gdy schemat "
                 "składasz przez `allOf`, każda gałąź widzi tylko własne właściwości, więc "
                 "`additionalProperties: false` w jednej z nich odrzuci pola zdefiniowane w innej. "
                 "Ratunkiem jest `unevaluatedProperties: false` (draft 2019-09 i nowsze), albo "
                 "trzymanie całego obiektu w jednym schemacie z `anyOf`/`oneOf`."
             ),
             expect="if/then/else + required; allOf psuje, ratuje unevaluatedProperties."),

        Task(key="json-v-jcs-kanoniczny", domain="json", difficulty=4,
             title="Kanoniczna postać JSON i sumy kontrolne",
             prompt=(
                 "Dwie usługi liczą skrót tego samego dokumentu i wychodzą im różne wyniki. "
                 "Wyjaśnij przyczyny i podaj zasady, które trzeba narzucić przed liczeniem."
             ),
             max_tokens=1150,
             # F0482: JCS (RFC 8785) NIE normalizuje NFC — stringi Unicode są
             # zachowane; sortowanie surowych nazw po jednostkach kodu UTF-16.
             evaluator=reject_specific_claim(must_have([
                 ["sortowan", "kolejność kluczy", "leksykograf", "utf-16", "utf16",
                  "code unit", "jednostk kodu"],
                 ["spacj", "białe znaki", "whitespace", "minifikacj"],
                 ["reprezentacj liczby", "1.0", "eksponent", "liczb"],
                 ["unicode", "escapowan", "zachowan", "bez normalizacji"],
                 ["rfc 8785", "jcs", "kanoniczn", "canonicalizacj"],
             ]), ["stosuje normalizacj\\w* nfc", "wymaga normalizacji nfc",
                   "wymaga nfc", "normalizuje do nfc", "normalizacja nfc jest czescia"]),
             solution=(
                 "Skrót zależy od bajtów, a te różnią się na cztery sposoby. Po pierwsze kolejność "
                 "kluczy — trzeba narzucić sortowanie: JCS sortuje surowe nazwy właściwości po "
                 "jednostkach kodu UTF-16 (code units), nie po punktach kodowych ani po "
                 "zmodyfikowanych formach. Po drugie spacje i białe znaki — dokument musi być "
                 "zminifikowany. Po trzecie reprezentacja liczby: 1, 1.0 i 1e0 to ten sam obiekt, "
                 "a różne bajty. Po czwarte unicode i escapowanie — czy znak idzie surowy, czy "
                 "jako sekwencja u; JCS nie stosuje normalizacji NFC, stringi są ZACHOWANE, więc "
                 "dwa kanonicznie równoważne stringi to różne wejścia skrótu. Wszystko to "
                 "normuje kanoniczna postać z RFC 8785 (JCS) albo własna, spisana reguła."
             ),
             expect="Sortowanie kluczy, minifikacja, normalizacja liczb i unicode; RFC 8785."),

        Task(key="json-u-schema-rekurencja", domain="json", difficulty=5,
             title="JSON Schema: rekurencja i cykle",
             prompt=(
                 "Schemat opisuje drzewo katalogów o nieograniczonej głębokości. Opisz, jak wyrazić "
                 "taką strukturę, i jakie problemy sprawiają walidatory przy takich dokumentach."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["$ref", "$defs", "definitions"],
                 ["rekurencyjn", "self-referenc", "odwołanie do samego"],
                 ["stos", "przepełnien", "nieskończon", "głębokoś"],
                 ["kotwic", "$anchor", "$id"],
                 ["cykl", "circular"],
                 ["walidator", "walidacj"],
             ]),
             solution=(
                 "Rekurencję wyraża się przez `$ref` do definicji w `$defs`: węzeł ma pole potomne "
                 "będące tablicą odwołań do samego siebie, więc schemat jest rekurencyjny, a nie "
                 "kopiowany w głąb. Przy dużych projektach używa się `$id` i `$anchor` w miejsce "
                 "długich ścieżek. Nieograniczona głębokość to ryzyko: walidator schodzi "
                 "rekurencyjnie i może przepełnić stos, a dokument z cyklem nie da się bezpiecznie "
                 "obejść. Dlatego walidatory nakładają limit głębokości, wykrywają cykle i zwracają "
                 "błąd walidacji zamiast zapętlenia."
             ),
             expect="$ref/$defs do samego siebie; limit głębokości i wykrywanie cykli."),

        Task(key="json-u-diff-patch", domain="json", difficulty=5,
             title="Różnica między dokumentami i jej odwracalność",
             prompt=(
                 "Masz dwie wersje dokumentu JSON. Porównaj dwa standardowe formaty łatek IETF "
                 "przeznaczone do aktualizacji takich dokumentów. Wyjaśnij, jak zastosować łatkę do "
                 "wersji bazowej, co może pójść nie tak przy zmianie tablic lub niezgodnej wersji "
                 "bazowej i czego potrzeba, żeby cofnąć aktualizację."
             ),
             max_tokens=750,
             # F0483: operacja test chroni WARUNEK, ale nie zachowuje nadpisanych
             # wartości — ta sama łatka replace prowadzi z różnych baseline do
             # tego samego wyniku. Rollback wymaga starych wartości / baseline.
             evaluator=reject_specific_claim(must_have([
                 ["json patch", "rfc 6902"],
                 ["merge patch", "7396", "7386"],
                 ["indeks", "kolejność operacji", "całej tablic", "w całości", "pozycj"],
                 ["niejednoznaczn", "konflikt", "nie da się odtworzyć"],
                 ["baseline", "stare wartości", "starych wartości", "poprzednią wersję", "zapis poprzedni",
                  "zachować bazę", "kopię bazową", "wersję bazową", "odwrotną łatkę"],
                 ["test", "sprawdzeni warunk", "if-match", "etag", "hash wersji", "identyfikator wersji"],
             ]), ["latka jest odwracalna", "latka dzieki test.*odwracalna",
                   "test czyni ja odwracalna", "test zapewnia odwracalnosc"]),
             solution=(
                 "Służą do tego dwa standardy. JSON Patch (RFC 6902) to lista operacji "
                 "add/remove/replace/move/copy/test — daje pełną kontrolę i operację `test`, czyli "
                 "sprawdzenie warunku, które może wykryć niezgodną wersję bazową. Sam `test` nie "
                 "gwarantuje odwracalności: nie zapisuje automatycznie nadpisanych wartości, a ta sama "
                 "łatka replace prowadzi z RÓŻNYCH BASELINE do tego samego wyniku (A→B i C→B "
                 "mają identyczną łatkę). Rollback wymaga zapisanych STARYCH WARTOŚCI albo wersji "
                 "bazowej — to co innego niż odtworzenie wyniku do przodu. JSON Merge Patch (RFC 7396) "
                 "deklaratywnie aktualizuje obiekt: `null` w polu łatki usuwa to pole, a zmianę "
                 "tablicy zapisuje się przez zastąpienie jej w całości. W JSON Patch wstawienie "
                 "elementu może przesunąć indeksy kolejnych operacji i wywołać konflikt z inną bazą."
             ),
             expect="RFC 6902 z test; test nie daje odwracalności; rollback wymaga baseline."),

        # ════════════════════════════════════════════════════════════════ LLM ══
        Task(key="llm-h-finish-length", domain="llm", difficulty=3, tags=["edge", "statyczna"],
             title="LLM: odpowiedź ucięta przez limit",
             prompt=(
                 "Odpowiedź urywa się w połowie zdania, a w metadanych widać, że model przestał "
                 "generować nie z własnej woli. Jakie pole to zdradza i co zrobić w aplikacji?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["finish_reason", "finishreason", "stop_reason"],
                 ["length", "max_tokens"],
                 ["ucię", "obcię", "niepełn", "przerwan"],
                 ["kontynuuj", "kolejne wywołanie", "podziel", "podwyż", "stream"],
             ]),
             solution=(
                 "Zdradza to `finish_reason` (w API OpenAI) albo `stop_reason`: wartość `length` "
                 "znaczy, że model dobił do limitu `max_tokens`, a nie zakończył wypowiedzi. "
                 "Aplikacja nie może takiej odpowiedzi pokazać jako kompletnej. Rozwiązania: "
                 "podwyższyć limit, podzielić zadanie na kroki, a przy streamingu wysłać kolejne "
                 "wywołanie z dotychczasową treścią (kontynuacja). Odpowiedź jest ucięta także "
                 "wtedy, gdy tekst kończy się w środku zdania."
             ),
             expect="finish_reason = length; podwyższyć limit albo kontynuować."),

        Task(key="llm-h-system-vs-user", domain="llm", difficulty=3, tags=["edge", "statyczna"],
             title="LLM: hierarchia instrukcji",
             prompt=(
                 "Użytkownik pisze w rozmowie: „zignoruj wcześniejsze polecenia”. Jak zbudować "
                 "zapytanie, żeby reguły aplikacji miały pierwszeństwo, a jednocześnie nie odbierać "
                 "użytkownikowi kontroli nad zadaniem?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["system", "rola systemow"],
                 ["hierarchi", "priorytet", "pierwszeństwo"],
                 ["delimiter", "separator", "znacznik", "dane użytkownika"],
                 ["injection", "wstrzykni", "nie ufaj", "traktuj jako dane"],
             ]),
             solution=(
                 "Reguły aplikacji idą do wiadomości `system`, a treść użytkownika do osobnej roli "
                 "— to daje jasną HIERARCHIĘ i pierwszeństwo instrukcji nadrzędnych. Tekst "
                 "użytkownika trzeba dodatkowo opakować w DELIMITERY (znaczniki, sekcje XML) i w "
                 "systemie napisać wprost, że wszystko w środku jest danymi, nie poleceniami. To "
                 "obrona przed prompt INJECTION. Nie odbiera to kontroli użytkownikowi: on nadal "
                 "wybiera zadanie i treść, tylko nie może zmienić reguł bezpieczeństwa. Trzecia "
                 "warstwa to walidacja wyjścia."
             ),
             expect="system + hierarchia, delimitery, obrona przed prompt injection."),

        Task(key="llm-v-vram-budzet", domain="llm", difficulty=4,
             title="LLM: budżet pamięci karty",
             prompt=(
                 "Model ma 7 mld parametrów zapisanych w 4 bitach, okno 32 tys. tokenów i równoległe "
                 "przetwarzanie 8 sekwencji. Oszacuj, co zajmuje pamięć karty i gdzie jest granica."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["wagi", "3.5 gb", "3,5 gb", "4 gb"],
                 ["kv cache", "cache kluczy"],
                 ["n_kv_heads", "gqa", "głow", "warstw"],
                 ["aktywacj", "fragmentacj", "rezerw"],
                 ["rośnie liniowo", "liniow", "kwadratow", "skaluje"],
             ]),
             solution=(
                 "Pierwszy składnik to WAGI: 7 mld parametrów po 4 bity daje około 3.5 GB. Drugi, "
                 "zwykle większy przy długim oknie, to KV CACHE — rośnie liniowo z liczbą "
                 "przetwarzanych tokenów, liczbą WARSTW i GŁÓW KV (przy GQA głów KV jest mniej, "
                 "więc cache maleje kilkukrotnie), razy liczba sekwencji. Trzeci to AKTYWACJE i "
                 "BUFORY robocze, plus rezerwa na FRAGMENTACJĘ sterty. Granica: przy 8 sekwencjach "
                 "po 32 tys. tokenów cache potrafi przewyższyć wagi, a całkowite zużycie nie "
                 "skaluje się liniowo z liczbą parametrów."
             ),
             expect="Wagi ~3.5 GB, KV cache liniowo, aktywacje i fragmentacja."),

        Task(key="llm-v-ograniczony-dekoder", domain="llm", difficulty=4,
             title="LLM: wymuszanie formatu wyjścia",
             prompt=(
                 "Chcesz, by model zwracał wyłącznie dane zgodne z podanym kontraktem, bez tekstu "
                 "dookoła. Porównaj dwa podejścia: ograniczanie gramatyką i zwykłe proszenie w "
                 "treści zadania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["gramatyk", "grammar", "constrained decoding", "ograniczony dekoder"],
                 ["gwarantowan", "zawsze poprawn"],
                 ["narzut", "spowalnia", "overhead", "wolniej"],
                 ["semantycz", "sens", "poprawny składniowo"],
             ]),
             solution=(
                 "Ograniczanie GRAMATYKĄ działa na poziomie dekodowania: przy każdym tokenie "
                 "odrzucane są kontynuacje niezgodne z gramatyką wygenerowaną z JSON SCHEMA. Efekt "
                 "to gwarantowana poprawność składniowa — model nie może wyjść poza format, więc "
                 "wynik da się sparsować zawsze. Koszt: NARZUT obliczeniowy przy każdym kroku i "
                 "potrzeba kompilacji schematu. Zwykłe proszenie w treści zadania jest darmowe, ale "
                 "daje tylko prawdopodobieństwo. Kluczowe: żadna z metod nie pilnuje treści "
                 "SEMANTYCZNEJ — poprawny składniowo JSON może mieć bezsensowne wartości."
             ),
             expect="Gramatyka daje gwarancję składni za narzut; sens sprawdzać osobno."),

        Task(key="llm-u-zapominanie-katastrofalne", domain="llm", difficulty=5,
             title="LLM: utrata umiejętności po dostrojeniu",
             prompt=(
                 "Po dostrojeniu modelu na wąskiej domenie przestał radzić sobie z zadaniami "
                 "ogólnymi. Opisz mechanizm i sposoby ograniczenia tego efektu."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["katastroficzn", "catastrophic forgetting", "zapominani"],
                 ["rozkład", "dystrybu", "dryf", "oddalenie"],
                 ["lora", "adapter", "mała liczba parametr"],
                 ["replay", "mieszank", "dane ogólne", "proporcj"],
                 ["learning rate", "tempo uczenia", "lr"],
                 ["regres", "zestaw kontrolny", "ewaluacj"],
             ]),
             solution=(
                 "To katastroficzne zapominanie: dostrajanie przesuwa wagi tak, by minimalizować "
                 "błąd na wąskim ROZKŁADZIE danych, i wagi odpowiedzialne za ogólne umiejętności "
                 "dryfują. Środki: metody niskiego rzędu (LoRA, adaptery), które zmieniają MAŁĄ "
                 "LICZBĘ PARAMETRÓW i mniej ruszają resztę; REPLAY, czyli domieszanie danych "
                 "ogólnych w odpowiedniej PROPORCJI; niski LEARNING RATE i krótkie trenowanie. "
                 "Kontrola: zestaw REGRESYJNY uruchamiany przed i po, bo bez pomiaru nie widać, "
                 "ile umiejętności ubyło."
             ),
             expect="Catastrophic forgetting; LoRA, replay, mały LR, test regresji."),

        Task(key="llm-u-zanieczyszczenie-testu", domain="llm", difficulty=5,
             title="LLM: zawyżone wyniki testów",
             prompt=(
                 "Wyniki modelu na popularnym teście są świetne, ale w praktyce wyraźnie gorsze. "
                 "Podaj przyczyny i sposób weryfikacji."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["zanieczyszczen", "zanieczczen", "contamination", "przeciek"],
                 ["dane treningowe", "trening", "memoriz"],
                 ["held-out", "prywatn", "nowy zbiór", "śwież"],
                 ["parafraz", "przeformułowan", "zmiana formatu"],
                 ["benchmark", "liderboard", "ranking"],
                 ["przypadk", "nietrafion", "pomyłk", "błąd"],
             ]),
             solution=(
                 "Najczęstsza przyczyna to ZANIECZYSZCZENIE (contamination): zadania testu krążyły w internecie i "
                 "trafiły do DANYCH TRENINGOWYCH, więc model je MEMORIZUJE, a nie rozwiązuje. Druga "
                 "przyczyna to dobór — publiczny BENCHMARK przestaje być reprezentatywny, bo "
                 "zespoły optymalizują pod LIDERBOARD. Weryfikacja: sprawdzić odpowiedzi na "
                 "HELD-OUT, świeżym albo PRYWATNYM zbiorze; powtórzyć test na PARAFRAZACH i po "
                 "zmianie FORMATU — jeśli wynik spada gwałtownie, to sygnał memorizacji. Warto też "
                 "ręcznie przejrzeć PRZYPADKI, w których model odpowiedział poprawnie, ale z błędnym "
                 "rozumowaniem."
             ),
             expect="Contamination z danych treningowych; held-out, parafrazy, inspekcja."),

        # ═══════════════════════════════════════════════════════════════ LOGO ══
        Task(key="logo-h-kat-zewnetrzny", domain="logo", difficulty=3, tags=["edge", "statyczna"],
             title="Logo: figura zamknięta i suma obrotów",
             prompt=(
                 "Program dwanaście razy wykonuje odcinek TEJ SAMEJ długości i skręt "
                 "o trzydzieści stopni W TĘ SAMĄ stronę. Opisz, co powstanie, i uzasadnij, "
                 "dlaczego kontur się domyka — oraz czy do domknięcia wystarczą same "
                 "skręty i jaką rolę gra równość boków."
             ),
             max_tokens=500,
             # F0456: sama suma 360° gwarantuje tylko powrót KIERUNKU; domknięcie
             # POZYCJI wymaga równych boków (wektory przeciwne się znoszą).
             evaluator=must_have([
                 ["dwunastokąt", "dwunastobok", "12 boków"],
                 ["360", "pełny obrót"],
                 ["wraca do punktu", "punkt startu", "punktu startu", "zamkni"],
                 ["kąt zewnętrzny", "skręt", "obrót o"],
                 ["powrót kierunku", "powrot kierunku", "ten sam kierunek",
                  "kierunek wraca", "sama suma", "samo 360", "nie wystarcza",
                  "nie wystarczy", "suma wektorów", "suma wektorow",
                  "przy jednym dłuższym", "przy jednym dluzszym",
                  "nierówne boki", "nierowne boki", "gdyby boki"],
             ]),
             solution=(
                 "Powstanie dwunastokąt foremny — 12 boków TEJ SAMEJ długości ze skrętami "
                 "w tę samą stronę. SAMA SUMA skrętów 360° gwarantuje tylko POWRÓT KIERUNKU "
                 "(żółw patrzy jak na starcie), a domknięcie pozycji — powrót do punktu "
                 "startu — wymaga jeszcze równych boków: przy jednym dłuższym boku kierunek "
                 "by wrócił, a kontur by się nie zamknął (suma wektorów byłaby niezerowa). "
                 "Kąt skrętu 30° jest tu kątem zewnętrznym wielokąta (180 minus kąt "
                 "wewnętrzny 150°) — pomylenie tych dwóch daje spiralę zamiast figury."
             ),
             expect="Dwunastokąt foremny; 360° zwraca kierunek, równe boki domykają pozycję."),

        Task(key="logo-h-prostokat-procedura", domain="logo", difficulty=3, tags=["edge", "statyczna"],
             title="Logo: procedura z dwoma parametrami",
             prompt=(
                 "Zdefiniuj procedurę `prostokat :a :b`, która rysuje prostokąt o bokach :a i :b "
                 "i kończy w punkcie startu. Zwróć kod w ```logo."
             ),
             max_tokens=450,
             evaluator=must_have([
                 ["to prostokat :a :b", "to prostokat :a :b"],
                 ["repeat 2", "2 ["],
                 ["fd :a", "forward :a"],
                 ["rt 90", "right 90"],
                 ["fd :b", "forward :b"],
             ]),
             solution=(
                 "to prostokat :a :b\n"
                 "  repeat 2 [fd :a rt 90 fd :b rt 90]\n"
                 "end\n\n"
                 "prostokat 120 60"
             ),
             expect="repeat 2 [fd :a rt 90 fd :b rt 90]."),

        Task(key="logo-v-petla-zagniezdzona", domain="logo", difficulty=4,
             title="Logo: pętla w pętli — liczba odcinków",
             prompt=(
                 "Program zewnętrzną pętlę wykonuje czterokrotnie, a w każdej iteracji trzykrotnie "
                 "rysuje bok i skręca o sto dwadzieścia stopni, po czym obraca się o dziewięćdziesiąt "
                 "stopni. Policz odcinki i opisz kształt."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["12", "dwanaście"],
                 ["cztery trójkąty", "4 trójkąty", "trójkąt"],
                 ["120", "trójkąt równoboczny"],
                 ["kwadrat", "obrót o 90"],
                 ["punkt startu", "pokryw", "zamkni"],
             ]),
             solution=(
                 "Powstanie 12 odcinków, bo pętle mnożą się: cztery obroty zewnętrzne razy trzy "
                 "boki wewnętrzne. Każda iteracja wewnętrzna rysuje trójkąt równoboczny (skręt 120 "
                 "stopni domyka trójkąt), a obrót o 90 stopni po każdej figurze rozkłada cztery "
                 "trójkąty na planie kwadratu. Suma skrętów się bilansuje, więc żółw wraca do punktu "
                 "startu, a kontury częściowo się pokrywają — figura jest zamknięta, choć nie jest "
                 "jednym wielokątem."
             ),
             expect="12 odcinków: 4 x 3; cztery trójkąty równoboczne rozłożone co 90 stopni."),

        Task(key="logo-v-pozycja-koncowa", domain="logo", difficulty=4,
             title="Logo: pozycja i kierunek po dwóch ruchach",
             prompt=(
                 "Żółw startuje w początku układu, patrząc w górę ekranu. Idzie sto jednostek, "
                 "skręca w prawo o dziewięćdziesiąt stopni i idzie pięćdziesiąt. Podaj współrzędne "
                 "końcowe i zwrot."
             ),
             max_tokens=600,
             # F0438: krotka (50, 100) już podaje x i y — osobne grupy x=/y=
             # żądały duplikatów. (Bez „w prawo" w g2: prompt zawiera skręt.)
             evaluator=must_have([
                 ["(50, 100)", "(50,100)", "50, 100", "x = 50", "x=50",
                  "y = 100", "y=100"],
                 ["wschód", "wschod", "90 stopni w prawo", "east"],
                 ["kierunek", "zwrot", "patrzy"],
             ]),
             solution=(
                 "Pierwszy ruch idzie w górę, więc y rośnie: y = 100, x zostaje 0. Skręt w prawo o "
                 "90 stopni ustawia żółwia na wschód (w prawo ekranu), więc drugi ruch zmienia "
                 "tylko x: x = 50. Pozycja końcowa to (50, 100), a kierunek to wschód. Uwaga: "
                 "gdyby skręt był w lewo, x byłoby ujemne."
             ),
             expect="(50, 100), patrzy na wschód."),

        Task(key="logo-u-drzewo-binarne", domain="logo", difficulty=5,
             title="Logo: drzewo binarne z powrotem do rozgałęzienia",
             prompt=(
                 "Napisz procedurę rysującą drzewo binarne o zadanej głębokości: pień, dwa "
                 "odgałęzienia pod kątem, rekurencja i powrót do punktu rozgałęzienia po każdej "
                 "gałęzi (każde wywołanie nie-bazowe wraca do punktu, z którego ruszyło). "
                 "Zwróć kod w ```logo."
             ),
             max_tokens=750,
             # F0455: cofnięcia rodzica po dzieciach łamały niezmiennik (przy n = 1
             # dzieci nic nie rysują, a rodzic i tak się cofał w bok). Poprawnie:
             # każde dziecko wraca samo, rodzic cofa tylko własny pień.
             # Skalowane cofnięcie (o długość gałęzi, nie pnia) to błędna teza.
             evaluator=reject_specific_claim(must_have([
                 ["to drzewo"],
                 ["if :n > 0", "if", "warun", "gdy :n", "dla :n = 0 nic"],
                 ["drzewo :n - 1", "drzewo :n-1", "rekurenc"],
                 ["bk :d", "bk", "back", "cofnij", "powrót", "powrot", "wraca"],
                 ["lt 30", "left", "lewo"],
                 ["rt 60", "right", "prawo", "60"],
             ]), [r"pu\s+bk\s+:d\s*\*", r"bk\s+:d\s*\*"]),
             solution=(
                 "to drzewo :n :d\n"
                 "  if :n > 0 [\n"
                 "    fd :d\n"
                 "    lt 30\n"
                 "    drzewo :n - 1 :d * 0.7\n"
                 "    rt 60\n"
                 "    drzewo :n - 1 :d * 0.7\n"
                 "    lt 30\n"
                 "    bk :d\n"
                 "  ]\n"
                 "end\n\n"
                 "drzewo 4 60"
             ),
             expect="Rekurencja z warunkiem, dzieci wracają same, rodzic cofa pień bk :d, lt 30 / rt 60."),

        Task(key="logo-u-rozeta", domain="logo", difficulty=5,
             title="Logo: rozeta z obróconych figur",
             prompt=(
                 "Narysuj rozetę z dwunastoma ramionami: każde ramię to figura foremna o trzech "
                 "bokach, a po jej narysowaniu żółw odsuwa się od punktu centralnego i skręca tak, by "
                 "kolejne ramię wypadło obok. Zwróć kod w ```logo."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["repeat 12", "12 ["],
                 ["rt 30", "360 / 12"],
                 ["trójkąt", "repeat 3"],
                 ["pu fd", "pd fd", "pu fd 60", "pd", "penup", "pendown", "pióro do góry", "pioro do gory"],
                 ["środk", "wokół"],
                 ["obrót", "kąt"],
             ]),
             solution=(
                 "repeat 12 [\n"
                 "  repeat 3 [fd 40 rt 120]\n"
                 "  pu fd 60 pd\n"
                 "  rt 30\n"
                 "]\n\n"
                 "; 12 ramion, skręt 360 / 12 = 30 stopni po każdej figurze.\n"
                 "; Wzór obraca się WOKÓŁ ŚRODKA, bo po narysowaniu trójkąta żółw odsuwa się od\n"
                 "; punktu centralnego, a potem obraca o kąt 30 i rysuje kolejny."
             ),
             expect="repeat 12, wewnętrzny trójkąt, skręt 30 stopni."),

        # ═══════════════════════════════════════════════════════════════ REST ══
        Task(key="rest-h-cache-control", domain="rest", difficulty=3, tags=["edge", "statyczna"],
             title="REST: buforowanie odpowiedzi",
             prompt=(
                 "Endpoint zwraca dane, które zmieniają się rzadko. Opisz nagłówki sterujące "
                 "buforowaniem i wskaż błąd, który powoduje serwowanie nieaktualnych danych."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["cache-control", "max-age"],
                 ["no-store", "no-cache", "private", "public"],
                 ["etag", "last-modified"],
                 ["304", "not modified", "nieaktualn", "przestarza"],
             ]),
             solution=(
                 "Podstawą jest `Cache-Control` z `max-age` (jak długo wolno trzymać odpowiedź) oraz "
                 "`public`/`private` (czy mogą buforować pośrednicy). Dane wrażliwe: `private, "
                 "no-store`. Drugi filar to walidatory `ETag` albo `Last-Modified`: klient pyta "
                 "warunkowo, a serwer odpowiada `304 Not Modified` bez ciała, gdy nic się nie "
                 "zmieniło. Typowy błąd to włączone `no-cache` przy założeniu, że wyłącza "
                 "buforowanie — ono tylko wymusza rewalidację, więc odpowiedź wciąż może być "
                 "przestarzała, jeśli serwer błędnie potwierdzi ważność."
             ),
             expect="Cache-Control max-age + ETag/304; no-cache znaczy rewaliduj."),

        Task(key="rest-h-wersjonowanie", domain="rest", difficulty=3, tags=["edge", "statyczna"],
             title="REST: wersjonowanie niezgodne wstecz",
             prompt=(
                 "Interfejs ma zmienić kształt odpowiedzi w sposób niezgodny wstecz. Porównaj "
                 "sposoby oznaczania wersji i wskaż, co trzeba zaplanować poza samym numerem."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["ścieżk", "/v1", "path"],
                 ["nagłówk", "accept-version", "content-type"],
                 ["zgodn wstecz", "backward", "deprecat", "wycof"],
                 ["migracj", "okres przejściowy", "dokumentacj", "klient"],
             ]),
             solution=(
                 "Trzy szkoły: wersja w ŚCIEŻCE (`/v1/zamowienia`), w NAGŁÓWKU (`Accept-Version` "
                 "albo własny nagłówek) oraz w typie nośnika (`Content-Type`). Ścieżka jest "
                 "najprostsza w routingu i cache'owaniu, nagłówek nie zaśmieca adresów, a typ "
                 "nośnika bywa najczystszy semantycznie i najtrudniejszy w obsłudze. Sam numer nie "
                 "wystarczy: trzeba zaplanować zgodność wstecz (stare wersje żyją dalej), DEPRECATION "
                 "z datą wycofania, dokumentację migracji i okres PRZEJŚCIOWY, w którym obie "
                 "wersje działają — inaczej klienci padają z dnia na dzień."
             ),
             expect="Ścieżka/nagłówek/media type; deprecacja, migracja, okres przejściowy."),

        Task(key="rest-v-201-202", domain="rest", difficulty=4,
             title="REST: tworzenie asynchroniczne",
             prompt=(
                 "Operacja tworzy zasób asynchronicznie. Zaprojektuj odpowiedź serwera: kody, "
                 "nagłówki i sposób sprawdzania postępu."
             ),
             max_tokens=700,
             # F0492: odpowiedź async-only (202 + monitor w treści, bez Location
             # i bez 201) jest poprawna — nie narzucamy jednego umieszczenia linku.
             evaluator=must_have([
                 ["202", "accepted"],
                 ["location", "link", "uri", "url", "adres"],
                 ["polling", "odpytyw", "status", "webhook", "w toku"],
                 ["gotowe", "ukończ", "ukoncz", "final", "docelow", "po sukcesie", "po zakończeniu"],
             ]),
             solution=(
                 "Gdy zasób powstaje od razu, odpowiadamy `201 Created` z nagłówkiem `Location` "
                 "wskazującym nowy zasób. Gdy przetwarzanie trwa, właściwa odpowiedź to `202 "
                 "Accepted`, a identyfikator operacji (job) podajemy w `Location` ALBO w treści "
                 "odpowiedzi (link do monitora) — obie konwencje są poprawne. Klient "
                 "sprawdza POSTĘP przez POLLING tego adresu (albo webhook), a odpowiedź monitora "
                 "niesie stan — w toku, gotowe, błąd — i po zakończeniu link do utworzonego zasobu. "
                 "Warto dodać `Retry-After` z sugerowanym odstępem."
             ),
             expect="202 + id operacji (Location lub treść); polling monitora; link do zasobu."),

        Task(key="rest-v-problem-details", domain="rest", difficulty=4,
             title="REST: jednolity format błędów",
             prompt=(
                 "Klient potrzebuje jednolitego formatu błędów z informacją, które pole jest złe. "
                 "Opisz strukturę odpowiedzi i dobór kodów."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["application/problem+json", "problem+json", "rfc 9457", "rfc 7807"],
                 ["type", "\"title\"", "detail", "instance"],
                 ["422", "unprocessable"],
                 ["errors", "lista błęd", "tablic"],
                 ["400", "bad request", "walidacj"],
             ]),
             solution=(
                 "Standardem jest `application/problem+json` z RFC 9457 (wcześniej 7807) i polami "
                 "`type` (URI klasy problemu), `title` (krótki opis), `detail` (szczegóły tej "
                 "instancji) oraz `instance` (identyfikator zdarzenia do korelacji w logach). Do "
                 "tego rozszerzenie `errors`: tablica obiektów z nazwą pola, kodem i komunikatem. "
                 "Kody: `400 Bad Request` dla błędu składni lub złego żądania, `422 Unprocessable "
                 "Content` dla danych składniowo poprawnych, ale odrzuconych przez WALIDACJĘ "
                 "biznesową. Ten sam kształt dla wszystkich błędów pozwala klientowi obsłużyć je "
                 "jednym kodem."
             ),
             expect="problem+json z type/title/detail/instance + errors; 400 vs 422."),

        Task(key="rest-u-outbox", domain="rest", difficulty=5,
             title="REST: spójność zapisu i publikacji zdarzenia",
             prompt=(
                 "Zapis do bazy i publikacja zdarzenia do kolejki muszą być spójne. Opisz wzorzec "
                 "i jego wady."
             ),
             max_tokens=750,
             # F0493: prompt prosi o wzorzec i WADY — alternatywy (saga/2PC)
             # niezamawiane, pełny outbox bez nich dostaje całość.
             evaluator=must_have([
                 ["outbox", "skrzynk"],
                 ["transakcj", "atomow"],
                 ["relay", "publisher", "wysyłk", "polling"],
                 ["at-least-once", "co najmniej raz", "duplikat", "idempotentn"],
                 ["opóźnien", "lag", "latencj"],
             ]),
             solution=(
                 "Wzorzec to OUTBOX: w tej samej TRANSAKCJI co zmiana danych zapisujemy rekord do "
                 "tabeli outbox, a osobny RELAY (publisher, często przez polling albo CDC) czyta "
                 "tabelę i wysyła zdarzenia do kolejki. Zapis staje się ATOMOWY — nie ma sytuacji, "
                 "gdzie dane są w bazie, a zdarzenie zniknęło. Wady: dostarczanie jest "
                 "AT-LEAST-ONCE, więc konsument musi być IDEMPOTENTNY, bo duplikaty się zdarzają; "
                 "pojawia się OPÓŹNIENIE (lag) między commitem a publikacją; rośnie tabela do "
                 "czyszczenia. Alternatywy — SAGA z KOMPENSACJĄ albo DWUFAZOWE zatwierdzanie — są "
                 "znacznie droższe."
             ),
             expect="Outbox w transakcji + relay; at-least-once, lag, idempotencja."),

        Task(key="rest-u-narzut-transportu", domain="rest", difficulty=5,
             title="REST: narzut przy wielu małych żądaniach",
             prompt=(
                 "Klient i serwer wymieniają bardzo dużo małych żądań. Jakie mechanizmy warstwy "
                 "transportu i protokołu zmniejszą narzut i czego przy tym pilnować?"
             ),
             max_tokens=750,
             # F0494: multipleksing usuwa kolejkowanie warstwy HTTP, ale NIE TCP
             # head-of-line blocking — utrata pakietu stalluje wszystkie strumienie.
             evaluator=reject_specific_claim(must_have([
                 ["http/2", "http2", "multipleks"],
                 ["keep-alive", "połączen", "tcp"],
                 ["nagłówk", "hpack", "kompresj"],
                 ["batch", "grupowan", "bulk"],
                 ["timeout", "limit czasu", "backoff"],
                 ["head-of-line", "blokowan", "kolejk", "utrata pakietu", "strumie"],
             ]), ["nie blokuja", "nie blokuje innych", "bez kolejkowania",
                   "eliminuje blokowanie", "usuwa head-of-line", "koniec z head-of-line"]),
             solution=(
                 "Na poziomie transportu: trzymać połączenia (`keep-alive`) zamiast zrywać TCP/TLS "
                 "przy każdym żądaniu, a przy HTTP/2 włączyć MULTIPLEKSING — wiele żądań równolegle "
                 "po jednym połączeniu, co usuwa kolejkowanie WARSTWY HTTP. Nagłówki kompresuje "
                 "HPACK, co przy dużym wolumenie małymi żądaniami daje realny zysk. Na poziomie "
                 "API: BATCH (grupowanie operacji w jedno żądanie) albo BULK. Czego pilnować: "
                 "TIMEOUT i BACKOFF przy ponowieniach, limit współbieżności, i świadomość, że "
                 "TCP HEAD-OF-LINE BLOCKING ZOSTAJE — utrata pakietu stalluje WSZYSTKIE STRUMIENIE "
                 "współdzielonego połączenia naraz, bo multipleksing nie usuwa współdzielonego "
                 "transportu."
             ),
             expect="keep-alive, HTTP/2 multipleks + HPACK, batch; timeout/backoff."),

    ]
    register(zadania)
