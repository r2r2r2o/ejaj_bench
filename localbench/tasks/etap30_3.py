"""Etap 30 — część 3: drugie zadanie V w sześciu dziedzinach.

Zostały miejsca, gdzie poziom V występuje dokładnie raz: rozumowanie, kod, dane,
fizyka, python, entityframework.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════ ROZUMOWANIE ══
        Task(key="rozum-v-wniosek-ktory-nie-wynika", domain="rozumowanie", difficulty=4,
             tags=["edge"],
             title="Rozumowanie: wniosek, który pasuje do świata (V)",
             prompt=(
                 "„Wszyscy, którzy zdali egzamin, uczyli się z notatek. Ala zdała egzamin, więc "
                 "uczyła się z notatek.” Zdanie brzmi poprawnie, a jest w nim ukryty błąd — "
                 "albo go nie ma. Rozstrzygnij i uzasadnij, a potem oceń odwrotność: „Kto uczył "
                 "się z notatek, ten zdał”."
             ),
             max_tokens=900,
             evaluator=must_have([
                 # treść zadania zawiera „wynika", „błąd" i „warunek" — punkt musi wymagać
                 # NAZWY reguły i odwrócenia implikacji, nie powtórzenia słów z promptu
                 ["modus ponens", "poprzednik", "podstawia poprzednik", "zachodzi implikacj"],
                 ["afirmacja następnika", "afirmacj nastepnika", "afirmacja nastepnika",
                  "odwrócenie implikacji", "odwrocenie implikacji", "konwers"],
                 ["warunkiem koniecznym", "warunek konieczn", "nie wystarczaj", "nie jest wystarczaj"],
                 ["jeśli b, to a", "jezeli b, to a", "b → a", "b -> a", "nie wynika „jeśli b"],
                 ["jeśli nie b", "jezeli nie b", "nie b, to nie a", "kontrapozycj"],
             ]),
             solution=(
                 "Pierwsze rozumowanie jest POPRAWNE i nie ma w nim błędu: to MODUS PONENS. "
                 "Przesłanka „wszyscy, którzy zdali, uczyli się z notatek” ma postać „jeśli zdał, "
                 "to się uczył”, a „Ala zdała” podstawia POPRZEDNIK, więc wniosek wynika "
                 "nieuchronnie. Inaczej jest z ODWROTNOŚCIĄ: „kto uczył się z notatek, ten zdał” "
                 "NIE WYNIKA — to błąd AFIRMACJI NASTĘPNIKA (odwrócenie implikacji). Zdanie "
                 "wyjściowe mówi, że notatki są WARUNKIEM KONIECZNYM (bez nich nie ma zdania), "
                 "a nie WYSTARCZAJĄCYM (z nich samo zdanie nie wynika). Ktoś, kto się uczył z "
                 "notatek, mógł nie zdać z innego powodu. Kluczowa różnica: z „jeśli A to B” "
                 "wynika „jeśli nie B, to nie A”, ale NIE wynika „jeśli B, to A”."
             ),
             expect="Pierwsze zdanie poprawne (modus ponens); odwrotność to błąd afirmacji "
                    "następnika; notatki są warunkiem koniecznym, nie wystarczającym."),

        # ═════════════════════════════════════════════════════════════════ KOD ══
        Task(key="kod-v-serializacja-nie-zgodna-miedzy-wersjami", domain="kod", difficulty=4,
             tags=["edge"],
             title="Kod: nowa wersja czyta dane starej i gubi pola (V)",
             prompt=(
                 "Usługa zapisuje dane jako JSON do kolejki. Nowa wersja dodała pole wymagane i "
                 "zaczęła odrzucać komunikaty ze starej wersji, choć obie działają jednocześnie "
                 "podczas wdrożenia. Wyjaśnij, na czym polega błąd w projekcie kontraktu, i jak "
                 "go naprawić."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["kompatybiln wstecz", "kompatybiln", "zgodnoś wstecz", "zgodnos wstecz",
                  "zgodn w obie stron", "zgodn w dwie stron"],
                 ["opcjonaln", "wartością domyśln", "wartoscia domysln", "domyśln", "domysln", "null"],
                 ["ignoruj", "nieznane pola", "nieznan", "toleranc", "dodatkowe pola", "dodatkow"],
                 ["schemaVersion", "numer wersji", "nazwa tematu", "v2", "wersjonowan", "wersjonowanie"],
                 ["okres przejściow", "okres przejsciow", "zaostrz", "dopiero po", "wszyscy producenci",
                  "wdrożeniu zatrzymującym", "wdrozeniu zatrzymujacym"],
             ]),
             solution=(
                 "Błąd: nowe pole zostało oznaczone jako WYMAGANE, więc kontrakt przestał być "
                 "KOMPATYBILNY WSTECZ — stara wersja go nie wysyła, a nowa odrzuca komunikat. "
                 "Podczas wdrożenia obie WERSJE działają JEDNOCZEŚNIE (ruch idzie na oba pule), "
                 "więc kontrakt musi być zgodny w obie strony. Poprawki: pole musi być "
                 "OPCJONALNE z WARTOŚCIĄ DOMYŚLNĄ (albo `NULL` obsłużonym jawnie), a nie "
                 "wymagane; nieznane pola trzeba IGNOROWAĆ, nie odrzucać (tolerancja na "
                 "rozszerzenia); WALIDACJĘ stawiać na tym, co naprawdę konieczne, i dopiero po "
                 "okresie przejściowym zaostrzać. WERSJONOWANIE: nazwa tematu/kontraktu z "
                 "wersją (`...v2`) albo pole `schemaVersion`; reguła — nowe pole najpierw "
                 "opcjonalne, po przejściu wszystkich producentów można je uczynić wymaganym. "
                 "Nigdy odwrotnie: „dodam wymagane pole i wszyscy się dostosują” działa tylko "
                 "przy wdrożeniu zatrzymującym cały ruch."
             ),
             expect="Pole wymagane łamie zgodność wstecz; powinno być opcjonalne z domyślną "
                    "wartością, nieznane pola ignorowane, kontrakt wersjonowany."),

        # ════════════════════════════════════════════════════════════════ DANE ══
        Task(key="dane-v-przyrostowe-ladowanie-i-duplikaty", domain="dane", difficulty=4,
             tags=["edge"],
             title="Dane: ładowanie przyrostowe dubluje wiersze (V)",
             prompt=(
                 "Hurtownia ładuje dane co godzinę, pobierając wiersze „zmienione od ostatniego "
                 "uruchomienia” po znaczniku czasu. Po miesiącu raporty pokazują zawyżone sumy, "
                 "a po ponownym uruchomieniu tego samego ładunku liczby się nie zmieniają. "
                 "Wyjaśnij mechanizm i napraw."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["idempotentn", "idempotencj", "powtórzen", "powtorzen", "wielokrotn", "wielokrotne"],
                 ["klucz", "klucza", "naturalny", "biznesow", "identyfikator", "id"],
                 ["wstaw", "insert", "aktualizuj", "update", "upsert", "merge", "nadpisz", "nadpisuj"],
                 ["znacznik", "timestamp", "czas", "granic", "opóźnien", "opoznien", "spóźnion", "spoznion"],
                 ["wtórn", "wtorn", "duplikat", "sum", "agregacj"],
             ]),
             solution=(
                 "Ładowanie nie jest IDEMPOTENTNE: każde uruchomienie robi `INSERT` wierszy "
                 "wybranych po ZNACZNIKU CZASU, więc ten sam wiersz trafia do tabeli wielokrotnie "
                 "i SUMY w raportach rosną. Że ponowne uruchomienie nic nie zmienia, potwierdza "
                 "to wprost — dobry ładunek przy powtórzeniu daje identyczny wynik. Poprawki: "
                 "(1) `UPSERT`/`MERGE` po KLUCZU BIZNESOWYM (naturalnym) — wstawiaj albo "
                 "AKTUALIZUJ, nigdy nie dubluj; (2) granica pobierania musi być ODPORNA na "
                 "opóźnienia: znacznik czasu z zapasem (`>=` z oknem) albo numer zmiany (LSN, "
                 "wersja) zamiast zegara, bo transakcje zatwierdzone po odczycie wypadają z "
                 "zakresu i gubią się; (3) warstwa raportowa powinna deduplikować po kluczu, jeśli "
                 "dane historyczne są już zdublowane; (4) kontrola jakości: liczba wierszy i sumy "
                 "kontrolne przed i po. Sama zmiana `INSERT` na `UPDATE` nie wystarczy, bo nowe "
                 "wiersze też muszą się pojawiać."
             ),
             expect="Brak idempotencji — INSERT bez klucza dubluje; potrzebny upsert po kluczu "
                    "biznesowym i granica odporna na opóźnienia (LSN/okno), kontrola sum."),

        # ══════════════════════════════════════════════════════════════ FIZYKA ══
        Task(key="fiz-v-dwuznaczny-uklad-sil", domain="fizyka", difficulty=4, tags=["edge"],
             title="Fizyka: siła tarcia w kierunku ruchu (V)",
             prompt=(
                 "Skrzynia leży na nieruchomej platformie, która zaczyna przyspieszać poziomo. "
                 "Skrzynia jedzie razem z nią, nie ślizgając się. Wyjaśnij, jaka siła nadaje "
                 "skrzyni przyspieszenie, w którą stronę działa i od czego zależy jej maksymalna "
                 "wartość."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["tarcie", "tarcia", "tarcie statyczn", "tarcie statyczne", "siła tarcia", "sila tarcia"],
                 ["statyczn", "statyczne", "statycznego", "spoczynk"],
                 ["współczynnik", "wspolczynnik", "mu", "μ", "nacisk", "nacisk"],
                 ["m·g", "m g", "mg", "grawitacj", "ciężar", "ciezar", "normaln"],
                 ["stronę przyspieszenia", "strone przyspieszenia", "kierunku przyspieszenia",
                  "zgodnie z przyspieszeniem", "do przodu", "naprzód", "naprzod"],
             ]),
             solution=(
                 "Skrzynię przyspiesza TARCIE STATYCZNE między nią a platformą — jedyna pozioma "
                 "siła, jaka na nią działa. Działa w STRONĘ PRZYSPIESZENIA (do przodu, w kierunku "
                 "ruchu platformy), bo bez niego skrzynia zostałaby w tyle. Mylące jest to, że "
                 "tarcie kojarzy się z hamowaniem — tutaj jest siłą napędową, bo to platforma "
                 "„ucieka” spod skrzyni. Wartość tarcia dobiera się sama do potrzeb, aż do "
                 "GRANICY: maksimum to `μ · N`, gdzie N to NACISK (przy poziomej platformie "
                 "`N = m·g`), więc maksymalne przyspieszenie to `μ·g`. Jeśli platforma "
                 "przyspiesza mocniej, tarcie STATYCZNE nie wystarcza i skrzynia zaczyna się "
                 "ŚLIZGAĆ — wtedy działa tarcie kinetyczne, zwykle mniejsze (`μk < μs`). "
                 "Kluczowe: tarcie statyczne nie ma stałej wartości, tylko górną granicę."
             ),
             expect="Siłą jest tarcie statyczne, działa w kierunku przyspieszenia; maksimum μ·N = μ·m·g, "
                    "czyli limit przyspieszenia μ·g; potem poślizg."),

        # ══════════════════════════════════════════════════════════════ PYTHON ══
        Task(key="py-v-obiekt-mutowalny-w-kluczu", domain="python", difficulty=4, tags=["edge"],
             title="Python: klucz słownika, który przestał być znajdowany (V)",
             prompt=(
                 "Obiekt klasy własnej jest kluczem w słowniku. Po zmianie jednego z pól "
                 "`dict[obj]` zgłasza `KeyError`, choć ten sam obiekt nadal tam jest. Wyjaśnij "
                 "mechanizm i podaj dwie poprawne strategie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["hash", "hasz", "skrót", "skrot", "wartość skrótu", "wartosc skrotu"],
                 ["mutowaln", "mutowal", "zmian", "zmienił", "zmienil", "przestał", "przestal"],
                 ["kubełek", "kubel", "koszyk", "bucket", "pozycj", "pozycję", "pozycje"],
                 ["__hash__", "hash__", "hash("],
                 ["__eq__", "eq__", "równoś", "rownos", "tuple", "krotk", "frozen", "niemutowaln", "niemutowal"],
             ]),
             solution=(
                 "Słownik trzyma klucz w KUBEŁKU wyliczonym z jego WARTOŚCI SKRÓTU (`hash()`), a "
                 "`__eq__` służy tylko do rozstrzygania kolizji. Jeśli `__hash__` liczy się z "
                 "MUTOWALNEGO pola, to po ZMIANIE pola zmienia się skrót — obiekt nadal leży w "
                 "starym KUBEŁKU, ale szukanie idzie pod nowy adres i nic nie znajduje. `KeyError` "
                 "jest więc poprawną reakcją, nie awarią: obiekt jest, ale nie tam, gdzie słownik go "
                 "szuka. Dwie poprawne strategie: (1) klucz NIEMUTOWALNY — `tuple`/`frozen "
                 "dataclass`/`namedtuple`, albo `__hash__` liczony wyłącznie z pól, które nigdy się "
                 "nie zmieniają (np. z identyfikatora), a pola zmienne wyłączone z `__eq__`; "
                 "(2) trzymać w słowniku identyfikator (int/str), a obiekt w osobnym miejscu. "
                 "Reguła: klucz musi mieć stały skrót przez całe życie w słowniku. Uwaga: "
                 "`dataclass(frozen=False)` z domyślnym `__eq__` jest NIEHASZOWALNY — i to jest "
                 "właściwy sygnał ostrzegawczy."
             ),
             expect="hash liczony z mutowalnego pola zmienia się → obiekt w innym kubełku; "
                    "rozwiązanie: niemutowalny klucz/krotka/frozen albo id zamiast obiektu."),

        # ══════════════════════════════════════════════ ENTITYFRAMEWORK ══
        Task(key="ef-v-rekurencja-i-cykl-nawigacji", domain="entityframework", difficulty=4,
             tags=["statyczna"],
             title="EF Core: serializacja encji z relacją zwrotną (V)",
             prompt=(
                 "Encja `Autor` ma listę `Ksiazki`, a `Ksiazka` ma `Autor`. Endpoint zwraca autora "
                 "i kończy się wyjątkiem o cyklu albo zwraca ogromny dokument. Wyjaśnij przyczynę "
                 "i wskaż właściwe rozwiązania — nie tylko obejście."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["cykl", "cykliczn", "pętli", "petli", "zapętlen", "zapetlen", "nieskończon", "nieskonczon"],
                 ["serializ", "json", "nawigacyjn", "obiekt", "graf"],
                 ["dto", "model widoku", "oddzieln", "projekcj", "select", "kontrakt"],
                 ["ignore", "cyc", "referencjehandling", "bezpośredni", "nie zwracaj encj", "nie zwracaj encji"],
                 ["lazy", "leniw", "eager", "include", "ładuj", "laduj", "wczyt"],
             ]),
             solution=(
                 "Przyczyna: SERIALIZATOR idzie po właściwościach NAWIGACYJNYCH i wchodzi w "
                 "PĘTLĘ `Autor → Książki → Autor → …`, aż do przepełnienia stosu lub do "
                 "nieskończenie długiego dokumentu (a przy LAZY LOADING dodatkowo dobija do bazy "
                 "raz na każdy węzeł — N+1). Obejście `ReferenceHandler.IgnoreCycles` ucina "
                 "pętlę, ale nie naprawia projektu: nadal wystawiasz encje i ich wewnętrzny "
                 "kształt. Właściwe rozwiązanie: DTO (model widoku / PROJEKCJA przez `Select`) — "
                 "kontrakt API jest osobnym typem z jawnie wybranymi polami, bez nawigacji "
                 "zwrotnej. Dodatkowo: `Include` dopiero tam, gdzie dane są potrzebne (EAGER), "
                 "a nie globalnie. Zasada: encja to model bazy, DTO to model odpowiedzi — "
                 "mieszanie tych dwóch światów zawsze kończy się cyklem, wyciekiem pól "
                 "wewnętrznych albo dokumentem wielkości bazy."
             ),
             expect="Serializator wchodzi w pętlę nawigacji; IgnoreCycles to obejście; właściwie "
                    "DTO/projekcja Select, świadomy Include, bez zwracania encji."),
    ]
    register(zadania)
