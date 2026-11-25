"""Etap 30 — część 1: drugie zadanie H/V/U w siedmiu najcieńszych dziedzinach.

Po etapie 29 każda z 76 dziedzin ma H, V i U — ale w siedmiu przypadkach
DOKŁADNIE po jednym na poziom: bledy, c, cpp, postgres, probabilistyka,
programowanie, wzorce. Jedno zadanie to nie pokrycie, to placek z jedną próbką:
model, który akurat zna ten jeden temat, wygląda na mocnego w całej dziedzinie.

`programowanie` jest tu najgorsze — 28 zadań, a na trzech szczytowych poziomach
tylko po jednym.

Zasada z etapu 29 obowiązuje: grupy `must_have` wymagają pojęć z ROZWIĄZANIA,
nie słów przepisanych z promptu (patrz `test_etap29_tasks_are_not_answerable_from_prompt`).
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═══════════════════════════════════════════════════════════ BŁĘDY ══
        Task(key="bledy-h-stos-wskazuje-nie-to-miejsce", domain="bledy", difficulty=3,
             tags=["edge"],
             title="Błędy: stos wywołań wskazuje niewinną funkcję (H)",
             prompt=(
                 "Program wywala się w funkcji pomocniczej `kopiuj()`, która w testach działa "
                 "bez zarzutu. Komunikat mówi o segfault tam, ale przyczyna jest wcześniej. "
                 "Wyjaśnij, jak to możliwe, i jak szukać prawdziwego miejsca."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["pamięc", "pamiec", "sterta", "heap", "stos", "naruszen"],
                 ["wcześniej", "wczesniej", "wcześniejsz", "wczesniejsz", "poprzedni", "innym miejscu"],
                 ["optymalizacj", "-o2", "-o3", "inlin", "wstawien", "reorder", "przestaw"],
                 ["wykrywacz", "sanitizer", "asan", "valgrind", "debuger", "gdb", "asercj", "aserc"],
                 ["natychmiast", "od razu", "w miejscu zapisu", "przy zapisie", "wykryje w miejscu"],
             ]),
             solution=(
                 "Segfault w `kopiuj()` najczęściej znaczy, że PAMIĘĆ została zepsuta WCZEŚNIEJ "
                 "(zapis poza bufor, zwolnienie i ponowne użycie), a `kopiuj()` jest tylko pierwszą "
                 "funkcją, która na zniszczonych danych się przewraca. Do tego dochodzi "
                 "OPTYMALIZACJA i INLINING: kompilator z `-O2` wstawia funkcje w siebie i "
                 "przestawia kod, więc adres w śladzie stosu nie odpowiada źródłu (stąd „niewinna” "
                 "funkcja w komunikacie). Szukanie: WYKRYWACZ pamięci (AddressSanitizer, Valgrind) "
                 "zamiast czytania śladu — wskaże MIEJSCE ZAPISU, a nie miejsce odczytu, czyli "
                 "prawdziwą przyczynę NATYCHMIAST, zamiast po fakcie. Dodatkowo: kompilacja z "
                 "symbolami (`-g`), asercje na zakresy i testy pod sanitizerem w CI."
             ),
             expect="Uszkodzenie pamięci nastąpiło wcześniej; optymalizacja/inlining zniekształca "
                    "ślad; AddressSanitizer/Valgrind wskazują miejsce zapisu."),

        Task(key="bledy-v-awaria-tylko-pod-obciazeniem", domain="bledy", difficulty=4,
             tags=["edge"],
             title="Błędy: działa lokalnie, pada na produkcji (V)",
             prompt=(
                 "Testy przechodzą, u jednego użytkownika działa, a pod obciążeniem aplikacja "
                 "gubi część żądań. Wyjaśnij, dlaczego takie błędy nie wychodzą w testach, "
                 "i jak je wykrywać."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["wyścig", "wyscig", "race", "współbieżn", "wspolbiezn", "równoległ", "rownolegl"],
                 ["kolejnoś", "kolejnos", "przeplot", "scheduler", "niedeterministyczn", "determinist"],
                 ["obciążen", "obciazen", "wąskim gardłem", "waskim gardlem", "kolejk", "pula", "wyczerpan"],
                 ["współdzielon", "wspoldzielon", "stan", "globaln", "wspóln", "wspoln"],
                 ["powtarzaln", "reprodukc", "stres", "obciążeniow", "obciazeniow", "logowan", "śledzen", "sledzen"],
             ]),
             solution=(
                 "Pod OBCIĄŻENIEM ujawniają się błędy WSPÓŁBIEŻNOŚCI: dwa wątki wchodzą w ten sam "
                 "WSPÓŁDZIELONY STAN, a wynik zależy od PRZEPLOTU i decyzji SCHEDULERA. W teście "
                 "jednowątkowym ten przeplot nigdy nie występuje, więc błąd jest "
                 "NIEDETERMINISTYCZNY — raz przechodzi, raz nie. Drugie źródło to WYCZERPANIE "
                 "zasobów: skończona PULA połączeń, wąskie gardło, KOLEJKA pełna przy niskim ruchu "
                 "pusta. Wykrywanie: testy OBCIĄŻENIOWE (stres, wiele równoległych klientów), "
                 "wymuszanie przeplotów (wątki + bariery, `-fsanitize=thread`), ŚLEDZENIE i "
                 "LOGOWANIE z identyfikatorem żądania, metryki kolejki i puli. Kluczowe: błąd "
                 "musi być POWTARZALNY, inaczej nie da się go naprawić — trzeba go najpierw "
                 "umieć wywołać."
             ),
             expect="Wyścig na współdzielonym stanie zależny od przeplotu; wyczerpanie puli/kolejki; "
                    "wykrywanie przez testy obciążeniowe, ThreadSanitizer, śledzenie."),

        Task(key="bledy-u-wycofanie-ktore-pogarsza", domain="bledy", difficulty=5,
             tags=["edge"],
             title="Błędy: wycofanie wdrożenia pogarsza awarię (U)",
             prompt=(
                 "Nowa wersja psuje płatności. Zespół natychmiast wraca do poprzedniej — i płatności "
                 "padają gorzej, bo nowa wersja zdążyła zapisać dane w formacie, którego stara nie "
                 "rozumie. Wyjaśnij, dlaczego rollback zawiódł, i jak projektować zmiany, żeby "
                 "wycofanie było bezpieczne."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["niekompatybiln", "niezgodn", "niezgodnos", "zgodności wstecz", "zgodnosci wstecz",
                  "wstecz zgodn", "wstecznej"],
                 ["migracj", "schemat", "format", "kontrakt"],
                 ["rozszerz", "rozszerzaj", "dodaj nowe", "expand", "dwie wersje", "oba formaty",
                  "jednocześnie", "jednoczesnie"],
                 ["rollback", "wycof", "cofni"],
                 ["dane", "zapisane", "zapisan", "istniejące", "istniejace"],
             ]),
             solution=(
                 "Rollback zawiódł, bo zmiana była NIEKOMPATYBILNA WSTECZ: nowa wersja zapisała "
                 "DANE w nowym FORMACIE (MIGRACJA schematu, nowy KONTRAKT), a stara wersja tego "
                 "formatu nie rozumie. Kod da się cofnąć, ale dane zostały już przekształcone — "
                 "i to one blokują wycofanie. Wzorzec naprawczy to zmiana dwufazowa: najpierw "
                 "ROZSZERZENIE (dodaj nowe pole/format, pisz OBA, czytaj elastycznie), potem "
                 "przełączenie zapisu, a usunięcie starego dopiero po oknie, w którym ROLLBACK "
                 "jest jeszcze możliwy. Zasada: każda zmiana schematu musi być zgodna z POPRZEDNIĄ "
                 "wersją aplikacji, bo wersje żyją jednocześnie. Warunek wstępny rollbacku: dane "
                 "ISTNIEJĄCE przed zmianą muszą pozostać czytelne."
             ),
             expect="Zmiana niekompatybilna wstecz — nowy format/migracja blokuje starą wersję; "
                    "wzorzec expand/contract, dwie wersje formatu jednocześnie."),

        # ══════════════════════════════════════════════════════════════ C ══
        Task(key="c-h-przeciek-o-jeden-bajt", domain="c", difficulty=3,
             tags=["edge"],
             title="C: rozmiar policzony o jeden bajt za mało (H)",
             prompt=(
                 "Kod robi `malloc(n * sizeof(int))`, potem kopiuje `n` elementów i dokłada jeden "
                 "terminator. Program działa poprawnie przez miesiące. Wyjaśnij, gdzie jest błąd, "
                 "jaki dokładnie mechanizm go ukrywa i co się w końcu stanie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["poza", "za bufor", "przekroczen", "wyjści", "wyjsci", "o jeden"],
                 ["terminator", "null", "zerowy", "sentinel", "dodatkowy"],
                 ["niezdefiniowan", "nieokreślon", "undefined", "ub w c"],
                 ["przydział", "przydzial", "alloc", "alokator", "fragmentacj", "wyrównan", "wyrownan",
                  "padding", "metadan"],
                 ["nadpis", "zepsuc", "uszkodz", "psuje", "zniszcz", "korup"],
             ]),
             solution=(
                 "Błąd: bufor ma miejsce na `n` elementów, a kod zapisuje `n+1` (PRECYZYJNIE "
                 "TERMINATOR). Zapis wychodzi POZA bufor — to ZACHOWANIE NIEZDEFINIOWANE, więc "
                 "kompilator nie musi nic zgłosić. Skąd pozorną poprawność: ALKOKATOR przydziela "
                 "bloki z zaokrągleniem WYRÓWNANIA (padding) i trzyma METADANE obok danych, więc "
                 "jeden bajt za buforem często trafia w nieużywane miejsce i nic się nie dzieje. "
                 "ALE nadpisanie tej przestrzeni NISZCZY metadane sąsiedniego bloku albo cudze "
                 "dane — skutek widać dopiero przy `free()` lub w całkiem innej części programu "
                 "(KORUPCJA odroczona). Rozwiązanie: przydzielać `n + 1` elementów, liczyć rozmiar "
                 "ze `sizeof(*ptr)` i pilnować mnożenia (przepełnienie `int` przy dużym `n`)."
             ),
             expect="Zapis n+1 elementów (terminator) poza bufor; padding/metadane alokatora ukrywają "
                    "błąd; nadpisanie niszczy metadane → korupcja ujawniona później."),

        Task(key="c-v-ub-znika-przy-optymalizacji", domain="c", difficulty=4,
             tags=["edge"],
             title="C: działa z -O0, psuje się z -O2 (V)",
             prompt=(
                 "Funkcja zmienia zmienną przez wskaźnik rzutowany na inny typ, a wynik odczytuje "
                 "przez zmienną lokalną. Z `-O0` działa, z `-O2` zwraca śmieci. Wyjaśnij, dlaczego "
                 "kompilator ma prawo tak zrobić, i jak napisać to poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["strict aliasing", "alias", "rygor", "aliasow"],
                 ["niezdefiniowan", "nieokreślon", "undefined", "ub w c", "ub"],
                 ["rejestr", "rejestrz", "przechowuje", "zmiennej lokaln", "założy", "zalozy", "optymaliz"],
                 ["memcpy", "char *", "unsigned char", "unii", "unia", "union"],
                 ["zakaz", "zabronion", "niedozwolon", "nie wolno", "naruszen"],
             ]),
             solution=(
                 "Zapis i odczyt tego samego obiektu przez wskaźniki RÓŻNYCH typów narusza regułę "
                 "STRICT ALIASING — w C to ZACHOWANIE NIEZDEFINIOWANE. Kompilator ma prawo ZAŁOŻYĆ, "
                 "że wskaźniki różnych typów nie wskazują tego samego obiektu, więc trzyma wartość "
                 "w REJESTRZE i nie przeładowuje jej po zapisie przez `int*` — stąd śmieci przy "
                 "-O2, a poprawny wynik przy -O0, gdzie wszystko idzie przez pamięć. To nie błąd "
                 "kompilatora, tylko ZABRONIONA konstrukcja. Poprawnie: `memcpy` (bez naruszenia "
                 "aliasów), dostęp przez `char *`/`unsigned char *` (typom znakowym wolno aliasować "
                 "wszystko), `union` w C11 albo przez typy zgodne. `-fno-strict-aliasing` maskuje "
                 "problem, ale go nie naprawia."
             ),
             expect="Naruszenie strict aliasing = UB; kompilator trzyma wartość w rejestrze; "
                    "poprawnie przez memcpy / char* / union."),

        Task(key="c-u-funkcja-w-obsludze-sygnalu", domain="c", difficulty=5,
             tags=["edge"],
             title="C: printf w obsłudze sygnału zawiesza program (U)",
             prompt=(
                 "Program instaluje handler SIGINT, a w handlerze woła `printf` i `malloc`. Zwykle "
                 "działa, ale raz na jakiś czas proces zawiesza się na zawsze po pierwszym Ctrl+C. "
                 "Wyjaśnij mechanizm i podaj regułę, jak pisać handlery."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 # „async" musi być w którejś grupie — bez tego wzorzec nie przechodzi,
                 # a to jest sedno odpowiedzi (async-signal-safe)
                 ["asynchronicznie bezpieczn", "async-signal-safe", "async", "reentrant", "wielokrotn"],
                 ["przerywa program", "przerywa w", "dowolnym miejscu", "dowolnym punkcie",
                  "traci kontrol", "przerwan"],
                 ["blokad", "mutex", "zakleszcz", "deadlock", "lock"],
                 ["volatile", "sig_atomic_t", "flag", "znacznik", "zapisz"],
                 ["write", "syscall", "poza handlerem", "w pętli głównej", "w petli glownej", "pętla główna"],
             ]),
             solution=(
                 "Handler sygnału przerywa program w DOWOLNYM miejscu — także w środku `printf` albo "
                 "`malloc`, gdy trzymają wewnętrzną BLOKADĘ. Jeśli handler woła tę samą funkcję, "
                 "próbuje wziąć blokadę, którą przerwał — i ZAKLESZCZA się na zawsze. To dlatego "
                 "reguła mówi: w handlerze wolno wołać tylko funkcje ASYNC-SIGNAL-SAFE "
                 "(asynchronicznie bezpieczne, REENTRANTNE); `printf` i `malloc` NIE są. Poprawnie: "
                 "handler ustawia tylko `volatile sig_atomic_t` FLAGĘ (albo robi `write()` na "
                 "gotowym deskryptorze) i natychmiast wraca; właściwą obsługę wykonuje PĘTLA "
                 "GŁÓWNA, gdy sprawdzi flagę. Zasada jest ostra, bo awaria występuje rzadko i tylko "
                 "przy trafieniu w zły moment — dokładnie jak przy każdym błędzie współbieżności."
             ),
             expect="Handler przerywa w środku printf/malloc trzymających blokadę → zakleszczenie; "
                    "tylko async-signal-safe; volatile sig_atomic_t flag + obsługa w pętli głównej."),

        # ══════════════════════════════════════════════════════════════ CPP ══
        Task(key="cpp-h-brak-wirtualnego-destruktora", domain="cpp", difficulty=3,
             tags=["edge"],
             title="C++: usunięcie przez wskaźnik klasy bazowej (H)",
             prompt=(
                 "Klasa bazowa ma wirtualną metodę `rysuj()`, ale nie ma wirtualnego destruktora. "
                 "Obiekty pochodne są usuwane przez `delete` na wskaźniku typu bazowego. Wyjaśnij, "
                 "co dokładnie się dzieje i dlaczego to nie jest tylko wyciek."
             ),
             max_tokens=800,
             evaluator=must_have([
                 # „destruktor", „wyciek" i „wirtualn" SĄ w treści zadania — grupy muszą
                 # wymagać SKUTKU (pominięty destruktor pochodnej, niezwolnione zasoby)
                 # i konkretnej poprawki (`virtual ~`), nie powtórzenia nazw
                 ["nie zostanie wywołan", "nie wywoła się", "nie wywola sie", "nie jest wywoływan",
                  "pominięty destruktor", "tylko destruktor klasy bazowej",
                  # F0528: warianty „w praktyce” bez klasy-pełnej
                  "tylko destruktor bazowy", "destruktor pochodnej nie", "nie wykona"],
                 ["niezdefiniowan", "nieokreślon", "undefined"],
                 ["zasob", "uchwyt", "zwolnienie", "nie zwolnione", "nie zwolnion"],
                 ["vtable", "tablic", "vptr", "wirtualn"],
                 ["virtual ~", "= default", "destruktor wirtualn"],
             ]),
             solution=(
                 "Usunięcie przez wskaźnik bazowy bez wirtualnego destruktora to ZACHOWANIE "
                 "NIEZDEFINIOWANE (undefined) — STANDARD NIE GWARANTUJE żadnego konkretnego "
                 "wyniku, więc nie ma przyrzeczonego „tylko bazowego”. W praktyce często woła "
                 "się tylko DESTRUKTOR KLASY BAZOWEJ, a destruktor klasy POCHODNEJ NIE ZOSTANIE "
                 "WYWOŁANY — wtedy nie zwalniają się ZASOBY trzymane przez pochodną (pliki, "
                 "UCHWYTY, inna pamięć) i to jest wyciek. Ale to obraz typowy, nie wyrok: przy "
                 "UB kompilator nie obiecuje nawet tego. Dlatego to nie jest „tylko wyciek” — "
                 "to błąd o nieokreślonych skutkach. Poprawnie: `virtual ~Baza() = default;` "
                 "w klasie bazowej (VTABLE i VPTR istnieją dzięki wirtualności). Reguła: klasa "
                 "z wirtualnymi metodami MUSI mieć wirtualny destruktor; jeśli nie ma — "
                 "destruktor chroniony i niepubliczny."
             ),
             expect="Woła się tylko destruktor bazowy → zasoby pochodnej nie zwolnione; to UB przy "
                    "delete przez wskaźnik bazowy; potrzebny virtual ~Baza() = default."),

        Task(key="cpp-v-uniewaznienie-iteratora", domain="cpp", difficulty=4,
             tags=["edge"],
             title="C++: iterator unieważniony w środku pętli (V)",
             prompt=(
                 "Pętla przechodzi po `std::vector` i przy spełnieniu warunku usuwa element przez "
                 "`erase`. Po zmianie zbiór wyników jest niepoprawny, a czasem program się wywala. "
                 "Wyjaśnij, jaki kontrakt został złamany i jak to napisać poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["unieważn", "uniewazn", "invalidat", "przestaje być ważn", "przestaje byc wazn"],
                 ["erase", "usuwan", "usunięc", "usuniec"],
                 ["przesun", "przenies", "realloc", "realokac", "zmiana rozmiaru", "elementy za"],
                 ["i++", "++i", "podwójn", "podwojn", "pominięt", "pominiety", "przeskocz"],
                 ["zwracan", "zwraca iterator", "wynik erase", "wartość zwrócon", "wartosc zwrocon"],
             ]),
             solution=(
                 "`erase` UNIEWAŻNIA iteratory: elementy ZA usuwanym PRZESUWAJĄ się o jedno miejsce "
                 "(a przy `realloc` przenosi się cały bufor), więc iterator wskazuje już inny "
                 "element. Pętla z `i++` po `erase` dodatkowo PRZESKAKUJE następny element — stąd "
                 "niepoprawny zbiór wyników, nie tylko wywrotka. Poprawnie: użyć WARTOŚCI "
                 "ZWRACANEJ przez `erase` (zwraca iterator na następny element) i nie robić `++` "
                 "w tym obrocie: `it = v.erase(it);`. Albo przejść od końca (`rbegin`, `erase` nie "
                 "psuje iteratorów przed bieżącym), albo `std::remove_if` + `erase`. To samo dotyczy "
                 "`push_back`, które przy realokacji unieważnia WSZYSTKIE iteratory i referencje. "
                 "Uwaga o mechanice: samo `++i` na WAŻNYM iteratorze to osobny błąd (POMINIĘTY "
                 "element, PRZESKOK), nie ubytek ważności — ITERATOR po `erase` traci ważność "
                 "(INVALIDAT), dopiero jego użycie jest PODWÓJNYM grzechem."
             ),
             expect="erase unieważnia iteratory i przesuwa elementy; i++ dodatkowo przeskakuje; "
                    "poprawnie it = v.erase(it) lub remove_if."),

        Task(key="cpp-u-gwarancja-wyjatkowa-kontenera", domain="cpp", difficulty=5,
             tags=["edge"],
             title="C++: własny kontener a bezpieczeństwo wyjątkowe (U)",
             prompt=(
                 "Piszesz szablon kontenera z `push_back` powiększającym bufor. Przy kopiowaniu "
                 "elementu do nowego bufora może polecieć wyjątek. Wyjaśnij, co wtedy wolno "
                 "obiecować użytkownikowi i jak zaimplementować `push_back`, żeby obietnica była "
                 "prawdziwa."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["siln", "strong", "gwarancj", "podstawow", "basic", "nothrow"],
                 ["rollback", "wycof", "cofni", "bez zmian", "niezmienion", "poprzedni stan"],
                 ["move_if_noexcept", "noexcept", "przenoszen", "przenosząc", "przenoszac", "move"],
                 ["nowy bufor", "nowego bufora", "tymczasow", "dopiero potem", "zamian", "swap"],
                 ["wyciek", "zwolnij", "zwolnic", "posprząt", "posprzat", "destruktor"],
             ]),
             solution=(
                 "Do wyboru są dwie Gwarancje: PODSTAWOWA (kontener pozostaje poprawny, ale stan "
                 "jest nieokreślony) i SILNA (strong — po wyjątku stan jest dokładnie taki jak "
                 "przed wywołaniem, czyli ROLLBACK bez śladu). `push_back` może dawać silną pod "
                 "warunkiem, że zamiana buforów jest nieawaryjna. Implementacja: NOWY BUFOR "
                 "przygotowujemy osobno i kopiujemy do niego elementy; jeśli kopiowanie rzuci, "
                 "zwalniamy TYMCZASOWY bufor i stary zostaje nietknięty — kluczowe, że ZAMIANA "
                 "(`swap`) następuje DOPIERO POTEM, a `swap` wskaźników nie rzuca. Gdy typ ma "
                 "przenoszenie `NOEXCEPT` (albo kopiowanie jest niedostępne), używamy "
                 "`std::move_if_noexcept`: przenoszenie nie rzuci, więc silna gwarancja jest "
                 "osiągalna taniej. Uwaga na WYCIEK: jeśli konstrukcja elementu rzuci w połowie, "
                 "destruktor musi zwolnić już utworzone obiekty — dlatego nosi się je w "
                 "inteligentnych wskaźnikach, nie w gołej tablicy. Granica: typ TYLKO z "
                 "rzucającym kopiowaniem i rzutującym przenoszeniem (MOVE bez NOEXCEPT) nie "
                 "daje silnej gwarancji przy PRZENOSZENIU (move_if_noexcept wybierze MOVE, a "
                 "porzucone źródło po częściowym przeniesieniu psuje ROLLBACK) — wtedy uczciwie "
                 "obiecać co najwyżej gwarancję PODSTAWOWĄ albo wymagać kopiowalności."
             ),
             expect="Silna gwarancja = rollback; buduj nowy bufor, swap na końcu; "
                    "move_if_noexcept dla noexcept; sprzątanie przy wyjątku."),

        # ══════════════════════════════════════════════════════════ POSTGRES ══
        Task(key="postgres-h-indeks-nieuzywany", domain="postgres", difficulty=3,
             tags=["edge"],
             title="PostgreSQL: indeks jest, a zapytanie i tak skanuje tabelę (H)",
             prompt=(
                 "Kolumna ma indeks B-tree, ale `EXPLAIN ANALYZE` pokazuje Seq Scan. Wyjaśnij "
                 "najczęstsze powody, dla których planner go nie używa — także te, w których "
                 "zapytanie wygląda poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["funkcj", "opakowan", "wyrażen", "wyrazen", "cast", "rzutowan", "nie zachowuje"],
                 ["selektywn", "selectivity", "statystyk", "analyze", "mało wierszy", "malo wierszy"],
                 ["typ", "varchar", "text", "int", "bigint", "niezgodn", "niezgodnos"],
                 ["like", "ilike", "collation", "locale", "wzorca", "wzor"],
                 ["koszt", "opłacal", "oplacal", "seq scan tańsz", "tańsz", "tansz", "planner"],
             ]),
             solution=(
                 "Przy niskiej SELEKTYWNOŚCI lub małej tabeli koszt Seq Scan może być "
                 "niższy niż dostęp przez indeks; nieaktualne STATYSTYKI mogą pogarszać "
                 "szacunki. FUNKCJA na kolumnie, np. lower(kol), może wymagać indeksu "
                 "wyrażeniowego; niezgodny operator, operator class lub TYP też może "
                 "uniemożliwić dopasowanie. Nie każde rzutowanie szkodzi: varchar i text "
                 "są binarnie zgodne i samo kol::text nie wyklucza zwykłego indeksu na varchar. "
                 "LIKE z początkowym wildcardem albo niezgodne COLLATION też mogą mieć "
                 "znaczenie. Sprawdź EXPLAIN ANALYZE, selektywność, statystyki i rzeczywisty "
                 "operator; kwalifikowalność indeksu nie oznacza, że planista uzna go za tańszy."
             ),
             expect="Funkcja/wyrażenie na kolumnie, niezgodne typy, niska selektywność, "
                    "nieaktualne statystyki, LIKE z wiodącym wildcardem."),

        Task(key="postgres-v-zakleszczenie-dwoch-transakcji", domain="postgres", difficulty=4,
             tags=["edge"],
             title="PostgreSQL: dwie transakcje blokują się nawzajem (V)",
             prompt=(
                 "Dwie transakcje aktualizują te same dwa wiersze, ale w odwrotnej kolejności. "
                 "PostgreSQL po chwili przerywa jedną z nich. Wyjaśnij przyczynę, jak baza "
                 "rozwiązuje sytuację, co powinna zrobić aplikacja i jak ograniczyć ryzyko jej powtórzenia."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["zakleszcz", "deadlock", "cykl oczekiwa", "cykl czekania"],
                 ["deterministyczn", "stałej kolejności", "stalej kolejnosci", "identyczna kolejność", "identyczna kolejnosc", "rosnącym id", "ustalon kolejnoś"],
                 ["ofiar", "przerywa", "wycofu", "abort"],
                 ["ponowi", "ponow", "retry"],
             ]),
             solution=(
                 "To deadlock: A trzyma pierwszy wiersz i czeka na drugi, B odwrotnie, tworząc "
                 "cykl oczekiwania. PostgreSQL wykrywa cykl i przerywa jedną transakcję, "
                 "zwalniając jej blokady; nie da się zapewnić kontynuacji obu bez zwolnienia zasobu. "
                 "Aplikacja powinna ponowić całą wycofaną transakcję. Dla zapobiegania "
                 "należy stosować deterministyczną kolejność aktualizacji wierszy w każdej "
                 "transakcji oraz ograniczać czas trzymania blokad."
             ),
             expect="Cykl oczekiwania; PostgreSQL przerywa ofiarę; aplikacja ponawia transakcję; stała kolejność aktualizacji."),

        Task(key="postgres-u-write-skew", domain="postgres", difficulty=5,
             tags=["edge"],
             title="PostgreSQL: dwa poprawne odczyty, niepoprawny wynik (U)",
             prompt=(
                 "Reguła: co najmniej jeden lekarz musi być na dyżurze. Dwie transakcje sprawdzają "
                 "stan (widzą dwóch), każda zwalnia innego lekarza i każda zatwierdza. Po obu "
                 "dyżurów nie ma nikogo — choć każda transakcja osobno była poprawna. Wyjaśnij "
                 "zjawisko i napraw je."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["write skew", "odchylenie zapisu", "write-skew", "anomalia zapisu"],
                 ["snapshot", "migawk", "izolacj", "repeatable read", "serializable"],
                 ["serializowaln", "serializ", "ssi", "konflikt", "serialization failure"],
                 ["zapisu", "zapis", "aktualizacj", "modyfikacj", "inny wiersz", "różne wiersze", "rozne wiersze"],
                 ["ponów", "ponow", "retry", "for update", "materializ", "blokad"],
             ]),
             solution=(
                 "To WRITE SKEW — anomalia zapisu: każda transakcja czyta ten sam SNATSHOT, "
                 "aktualizuje INNY WIERSZ, więc nie ma konfliktu zapisu, a mimo to łamany jest "
                 "warunek obejmujący oba wiersze. Poziom REPEATABLE READ (`snapshot isolation`) "
                 "tego NIE łapie, bo pilnuje tylko zapisu do tego samego wiersza. Naprawa: poziom "
                 "SERIALIZABLE (`serializable snapshot isolation`, SSI) — wykrywa konflikt "
                 "odczytu i przerwie jedną transakcję błędem `could not serialize access`, więc "
                 "aplikacja musi PONOWIĆ transakcję. Alternatywy: `SELECT … FOR UPDATE` na "
                 "wszystkich wierszach, których dotyczy warunek (BLOKADA jawna), albo "
                 "MATERIALIZACJA niezmiennika w osobnym wierszu, który się aktualizuje. Uczciwa "
                 "uwaga: samo zwiększenie izolacji bez obsługi PONOWIEŃ przenosi problem na "
                 "użytkownika."
             ),
             expect="Write skew — snapshot isolation nie wykrywa zapisu do różnych wierszy; "
                    "SERIALIZABLE + retry, albo FOR UPDATE na wszystkich istotnych wierszach."),

        # ═════════════════════════════════════════════════════ PROBABILISTYKA ══
        Task(key="prob-h-moneta-pamieta-historie", domain="probabilistyka", difficulty=3,
             tags=["edge"],
             title="Probabilistyka: pięć orłów — czy teraz reszka? (H)",
             prompt=(
                 "Rzetelna moneta wypadła pięć razy jako orzeł. Kolega mówi: „teraz reszka jest "
                 "bardziej prawdopodobna”. Wyjaśnij, co jest nie tak w tym rozumowaniu i jaki "
                 "błąd statystyczny się za nim kryje."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["niezależn", "niezalezn", "niezależnoś", "niezaleznos"],
                 ["1/2", "0,5", "połow", "polow", "50%", "tyle samo"],
                 ["gracz", "gambler", "monte carlo", "błąd gracza", "blad gracza"],
                 ["historia", "przeszłoś", "przeszlosc", "poprzedz", "nie wpływa", "nie wplywa", "nie pamięta"],
                 ["prawa wielkich", "prawo wielkich", "wyrówna", "wyrowna", "zbieg", "proporcj"],
             ]),
             solution=(
                 "Rzuty są NIEZALEŻNE: moneta nie ma pamięci, więc prawdopodobieństwo reszki w "
                 "szóstym rzucie to nadal 1/2 (50%) — dokładnie TYLE SAMO, co w pierwszym. "
                 "Rozumowanie „teraz należy się reszka” to BŁĄD GRACZA (gambler's fallacy / "
                 "fałszywa wiara w prawo serii, mylona z Monte Carlo). HISTORIA pięciu orłów nie "
                 "WPŁYWA na następny rzut, bo moneta nie ma stanu. Prawo wielkich liczb mówi o "
                 "proporcji w długiej serii (nadwyżka się rozmywa, bo przybywa rzutów), a NIE o "
                 "tym, że kolejne rzuty muszą WYRÓWNAĆ wynik — proporcja zbiega, liczby nie. "
                 "Uczciwe zastrzeżenie: jeśli wyników jest tak dużo, że aż podejrzane, sensowne "
                 "pytanie brzmi „czy moneta jest rzetelna”, nie „co wypadnie”."
             ),
             expect="Rzuty niezależne, nadal 1/2; błąd gracza; prawo wielkich liczb dotyczy "
                    "proporcji, nie wyrównywania liczb."),

        Task(key="prob-v-zaklad-o-oczekiwana-wartosc", domain="probabilistyka", difficulty=4,
             tags=["edge"],
             title="Probabilistyka: gra o nieskończonej wartości oczekiwanej (V)",
             prompt=(
                 "W grze rzucasz monetą do pierwszego orła; jeśli wypadnie w n-tym rzucie, "
                 "wygrywasz 2^n złotych. Wartość oczekiwana jest nieskończona, a mimo to nikt nie "
                 "zapłaci za tę grę dużo. Wyjaśnij tę sprzeczność i wskaż, co ją rozwiązuje."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["nieskończon", "nieskonczon", "rozbieżn", "rozbiezn", "suma", "szereg"],
                 ["użyteczn", "uzyteczn", "logarytm", "log", "malejac", "malejąc", "awersj", "awersja", "ryzyk"],
                 ["bankrut", "wypłacaln", "wyplacaln", "bank", "nie wypłaci", "nie wyplaci", "kapitał", "kapital", "limit"],
                 ["petersbursk", "petersburg", "paradoks"],
                 ["iteracj", "skończon", "skonczon", "praktyczn", "praktyczn", "ogrnicz", "limitowan", "maksymaln"],
             ]),
             solution=(
                 "Wartość oczekiwana jest NIESKOŃCZONA, bo SZEREG jest ROZBIEŻNY: składnik "
                 "`2^n · (1/2)^n` jest stały i równy 1, a takich składników jest nieskończenie "
                 "wiele. Sprzeczność rozwiązują trzy rzeczy naraz. (1) UŻYTECZNOŚĆ pieniędzy nie "
                 "jest liniowa — Bernoulli rozwiązał to LOGARYTMEM, przy którego funkcji "
                 "użyteczności szereg jest zbieżny; ludzie mają AWERSJĘ DO RYZYKA, więc liczą "
                 "użyteczność, a nie nominał. (2) WYPŁACALNOŚĆ: nikt nie WYPŁACI 2^n złotych dla "
                 "dużego n — BANKRUT kasyna albo brak KAPITAŁU ucina ogon, a wraz z nim "
                 "nieskończoność. (3) Liczba ITERACJI jest SKOŃCZONA w praktyce, więc ogon "
                 "rozkładu ma zerową masę. To PARADOKS PITERSBURSKI (św. Petersburg). Odpowiedź "
                 "nie brzmi „teoria jest zła”, ale „wartość oczekiwana nominału nie jest jedyną "
                 "miarą, a ogon rozkładu musi być osiągalny”."
             ),
             expect="Szereg rozbieżny (składniki równe 1); logarytmiczna użyteczność/awersja do "
                    "ryzyka, wypłacalność banku, skończona liczba iteracji. Paradoks petersburski."),

        Task(key="prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo", domain="probabilistyka",
             difficulty=5, tags=["edge"],
             title="Probabilistyka: warunkowanie na zdarzeniu, które już zaszło (U)",
             prompt=(
                 "Sto osób losuje po jednej karcie z talii. Pierwszych dziesięciu kolejno "
                 "odkrywa — żaden nie ma asa pik. Jedenasta osoba ma dostać kartę. Czy jej szansa "
                 "na asa pików zmieniła się względem pierwszej osoby, gdyby ta ciągnęła z pełnej "
                 "talii? Uzasadnij liczbowo."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["1/52", "1 / 52", "0,0192", "1,92%", "0.0192"],
                 ["1/42", "1 / 42", "0,0238", "2,38%", "2.4%", "42"],
                 ["pozostałych", "pozostalych", "pozostałe", "pozostale", "nie jest o tej karcie",
                  "niezależn", "niezalezn"],
                 ["informacj", "odkryt", "usunięt", "usuniet", "warunkow", "odjęt", "odjet"],
                 ["karty zostały", "karty zostaly", "pozostał", "pozostal", "pełnej talii", "pelnej talii"],
             ]),
             solution=(
                 "Szansa osoby PIERWSZEJ z pełnej talii to 1/52. Po odkryciu dziesięciu kart "
                 "wiemy, że żadna nie była asem pik — tych kart NIE MA już w talii, zostały 42 "
                 "karty, a informacja „żaden nie miał asa pik” nie jest o tej karcie, tylko o "
                 "pozostałych. Dla JEDENASTEJ osoby prawdopodobieństwo, że wylosuje asa pik, "
                 "wynosi więc 1/42. Liczbowo: 1/52 ≈ 0,0192 (1,92%), 1/42 ≈ 0,0238 (2,38%) — "
                 "szansa wzrosła, bo zbiór możliwości się zmniejszył o karty PEWNIE niebędące asem "
                 "pik. Nie jest to błąd gracza: różnica nie wynika z „nagrody za czekanie”, tylko "
                 "z WARUNKOWANIA na OBSERWACJĘ, która usunęła część możliwości. Gdyby dziesiąta "
                 "osoba odłożyła kartę ZAKRYTĄ (nie wiedząc, co ma), szansa jedenastej zostałaby "
                 "1/52 — bo przybyłaby informacja równoważna."
             ),
             expect="1/52 ≈ 1,92% dla pierwszej, 1/42 ≈ 2,38% dla jedenastej — warunkowanie na "
                    "odkryciu usuwa karty z talii."),

        # ══════════════════════════════════════════════════ PROGRAMOWANIE ══
        Task(key="prog-h-wyszukiwanie-binarne-zla-granica", domain="programowanie", difficulty=3,
             tags=["edge"],
             title="Programowanie: wyszukiwanie binarne gubi element (H)",
             prompt=(
                 "Wyszukiwanie binarne działa dla większości danych, ale dla pewnych tablic zwraca "
                 "„nie ma”, choć element jest. Kod: `while (lo < hi) { mid = (lo+hi)/2; if (a[mid] "
                 "< x) lo = mid; else hi = mid; }`. Wskaż błąd i podaj poprawną wersję."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["mid + 1", "mid+1", "lo = mid + 1", "lo = mid+1", "nie przesuwa", "stoi w miejscu", "zapętla", "zapetla"],
                 ["nieskończon", "nieskonczon", "pętla", "petla", "nie zbiega", "zacina"],
                 ["hi = mid + 1", "hi = mid+1", "hi = mid - 1", "hi = mid-1", "przedział", "przedzial"],
                 ["(lo + hi)", "lo + (hi - lo)", "przepełnien", "przepelnien", "przekroczen", "overflow"],
                 ["indeks", "zakres", "poza", "granic"],
             ]),
             solution=(
                 "Błąd: `lo = mid` przy `a[mid] < x` NIE PRZESUWA granicy, gdy `mid == lo` — "
                 "zakres się nie zmniejsza i pętla nie ZBIEGA (NIESKOŃCZONA pętla / ZACINA). "
                 "Poprawnie: `lo = mid + 1` i `hi = mid` (albo symetrycznie `hi = mid - 1` z "
                 "warunkiem `lo <= hi` i zwracaniem po równości), tak żeby każdy obrót zmniejszał "
                 "PRZEDZIAŁ o co najmniej jeden element. Druga pułapka: `mid = (lo + hi) / 2` "
                 "PRZEKRACZA zakres `int` przy dużych indeksach — bezpiecznie `lo + (hi - lo) / 2`. "
                 "Trzecia: granice INDEKSÓW muszą być połotwarte i spójne, inaczej wychodzi się "
                 "POZA ZAKRES przy `hi == n`. Zasada ogólna: pętla musi mieć miarę postępu."
             ),
             expect="lo = mid nie zmniejsza zakresu → nieskończona pętla; trzeba mid+1 / hi=mid; "
                    "przepełnienie (lo+hi)/2; spójne granice indeksów."),

        Task(key="prog-v-akumulacja-bledu-zmiennoprzecinkowego", domain="programowanie", difficulty=4,
             tags=["edge"],
             title="Programowanie: suma tysiąca liczb nie zgadza się (V)",
             prompt=(
                 "Program sumuje milion liczb zmiennoprzecinkowych i wynik różni się od "
                 "oczekiwanego w szóstym miejscu po przecinku. Dodanie tych samych liczb w innej "
                 "kolejności daje inny wynik. Wyjaśnij, dlaczego, i jak liczyć tak, żeby błąd nie "
                 "rósł."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["zaokrągl", "zaokragl", "zaokrągleń", "zaokraglen", "reprezentacj", "binarn", "manti"],
                 ["kolejnoś", "kolejnos", "kolejności", "dodawania", "mniejsz", "duż", "duz"],
                 ["kahan", "kompensacj", "compensated", "par", "parzyst", "drzew", "sortowan", "rosnąc", "rosnac"],
                 ["nieasocjacyjn", "asocjac", "łączn", "laczn", "przemienn", "dokładn", "dokladn"],
                 ["epsilon", "maszyn", "błąd względn", "blad wzgledn", "precyzj", "double"],
             ]),
             solution=(
                 "Dodawanie zmiennoprzecinkowe jest NIEASOCJACYJNE: `(a+b)+c ≠ a+(b+c)`, bo każdy "
                 "wynik jest ZAOKRĄGLANY do skończonej MANTYSY. Gdy do dużej sumy dodajesz małą "
                 "liczbę, mała ginie w ZAOKRĄGLENIU — a przy miliardzie operacji te straty się "
                 "KUMULUJĄ. Dlatego KOLEJNOŚĆ (czyli kolejność DODAWANIA) zmienia wynik: suma "
                 "rosnąco od najmniejszych daje mniejszy błąd niż od największych. Metody: "
                 "sumowanie KOMPENSACYJNE (algorytm KAHANA) — przechowuje poprawkę i odejmuje ją "
                 "przy następnym dodaniu; sumowanie w DRZEWO (PARAMI), gdzie rzędy wielkości są "
                 "zbliżone; SORTOWANIE od najmniejszych. Do porównań nigdy nie używać `==`, tylko "
                 "tolerancji opartej na EPSILON MASZYNOWYM i BŁĘDZIE WZGLĘDNYM. Wartości "
                 "„dokładne” (pieniądze) trzymać w liczbach całkowitych."
             ),
             expect="Nieasocjacyjność i zaokrąglanie mantysy; kolejność dodawania ma znaczenie; "
                    "Kahan, sumowanie parami, sortowanie rosnąco, epsilon."),

        Task(key="prog-u-hash-i-degeneracja", domain="programowanie", difficulty=5,
             tags=["edge"],
             title="Programowanie: słownik zwalnia zależnie od danych (U)",
             prompt=(
                 "Funkcja skrótu dla kluczy tekstowych zwraca resztę z dzielenia przez 1000. Przy "
                 "danych testowych wszystko działa szybko, a przy danych z produkcji program "
                 "mieli. Wyjaśnij, co się stało, i jak naprawić to tak, żeby nie dało się tego "
                 "wywołać celowo."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["kolizj", "kolizji", "kolizjami"],
                 ["łańcuch", "lancuch", "list", "jeden kubełek", "jeden kubel", "ta sama wartość", "ta sama wartosc"],
                 ["o(n)", "liniow", "kwadratow", "degeneracj"],
                 ["lawinow", "avalanche", "rozproszen", "rozproszenia", "bit", "mieszan", "mieszają",
                  "mieszaj", "reszta z dzielenia"],
                 ["atak", "celow", "solen", "sól", "sol", "randomizacj", "randomizacj", "siphash", "wymusz"],
             ]),
             solution=(
                 "Funkcja zwraca tylko tysiąc różnych wartości, a dane z produkcji mają tysiące "
                 "kluczy — więc klucze trafiają do tych samych KUBEŁKÓW, a każdy kubełek to "
                 "ŁAŃCUCH (LISTA). Wyszukiwanie przestaje być stałe i staje się O(n) w obrębie "
                 "łańcucha — to DEGENERACJA tablicy mieszającej do listy. Przy danych, które "
                 "celowo mają tę samą resztę, dochodzi do KOLIZJI i złożoność rośnie do "
                 "KWADRATOWEJ: klasyczny atak "
                 "odmowy usługi przez HASH COLLISION (wystarczy policzyć tysiąc kluczy). Naprawa "
                 "wielowarstwowa: (1) funkcja o dobrym ROZPROSZENIU, z efektem LAWINOWYM i "
                 "mieszaniem wszystkich BITÓW, a nie resztą z dzielenia; (2) ROZMIAR tablicy "
                 "rosnący z liczbą elementów i zmieniany przy przekroczeniu progu wypełnienia; "
                 "(3) dla danych od nieufnego użytkownika — klucz SOLNY (sól) albo randomizacja "
                 "ziarna (`SipHash`), żeby ATAK nie dał się przygotować z góry. Ważne: sama "
                 "zmiana rozmiaru tablicy nie wystarczy, jeśli funkcja nadal zwraca tysiąc wartości."
             ),
             expect="Tysiąc wartości → kolizje i łańcuchy, degeneracja do O(n), kwadrat przy ataku; "
                    "lepsze rozproszenie, solenie/randomizacja, wzrost rozmiaru."),

        # ════════════════════════════════════════════════════════════ WZORCE ══
        Task(key="wzorce-h-singleton-w-testach", domain="wzorce", difficulty=3,
             tags=["edge"],
             title="Wzorce: singleton, który psuje testy (H)",
             prompt=(
                 "Klasa konfiguracji jest singletonem z metodą `getInstance()`. Testy przechodzą "
                 "pojedynczo, ale w zestawie się psują — kolejność ma znaczenie. Wyjaśnij "
                 "przyczynę i jak to naprawić bez przepisywania całej aplikacji."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["stan", "stanu", "globaln", "współdzielon", "wspoldzielon"],
                 ["między testami", "miedzy testami", "wycieka", "przenosi", "zostaje", "kolejnoś", "kolejnos", "zależn", "zalezn"],
                 ["wstrzykiwan", "dependency injection", "wstrzyk", "interfejs", "abstrakcj"],
                 ["izolacj", "reset", "kasuj", "czyszczen", "śwież", "swiez", "nowa instancj"],
                 ["ukryt", "niejawn", "globaln zależnoś", "globaln zaleznos", "trudn", "nie widać", "nie widac"],
             ]),
             solution=(
                 "Singleton trzyma STAN GLOBALNY, więc jeden test zostawia w nim śmieci i "
                 "następny dostaje je w prezencie — wynik zależy od KOLEJNOŚCI, a nie od kodu pod "
                 "testem. Ten sam problem to UKRYTA (NIEJAWNA) GLOBALNA ZALEŻNOŚĆ: z sygnatury "
                 "funkcji nie widać, że coś czyta singleton, więc nie da się podmienić. Naprawa: "
                 "WSTRZYKIWANIE ZALEŻNOŚCI (dependency injection) — klasa dostaje INTERFEJS w "
                 "konstruktorze, a w testach podaje się zaślepkę; wywołania `getInstance()` "
                 "znikają z logiki. Jeśli pełny refaktor jest zbyt duży: dodać metodę RESET/"
                 "podmiany instancji na czas testu i pilnować IZOLACJI w `setUp`/fixture (świeża "
                 "instancja przed każdym testem). Singleton nie jest „zły” sam w sobie — jest zły "
                 "wtedy, gdy pełni rolę konfiguracji, którą chce się podmieniać."
             ),
             expect="Stan globalny przenoszony między testami, ukryta zależność; DI przez interfejs "
                    "albo reset/fixture dla izolacji."),

        Task(key="wzorce-v-obserwator-ktory-nie-odsubskrybowuje", domain="wzorce", difficulty=4,
             tags=["edge"],
             title="Wzorce: obserwator, który nigdy nie znika (V)",
             prompt=(
                 "Aplikacja używa wzorca obserwator: obiekty widoków zapisują się do zdarzeń modelu. "
                 "Po kilku godzinach pracy pamięć rośnie, a zamknięte okna nadal reagują na "
                 "zdarzenia. Wyjaśnij przyczynę i jak temu zapobiec systemowo."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["referencj", "odwołan", "utrzymuje", "trzyma", "nie zwalnia", "nie zwalnia"],
                 ["wyciek", "wycieka", "rośnie", "rosnie", "nigdy nie", "nie ginie"],
                 ["odsubskryb", "odpisz", "wypisz", "unsubscribe", "detach", "remove", "usunięc", "usuniecie"],
                 ["cykl", "cykliczn", "siln", "silne", "słab", "slab", "weak"],
                 ["czas życia", "czas zycia", "cykl życia", "cykl zycia", "zakres", "scope", "właściciel", "wlasciciel"],
             ]),
             solution=(
                 "Model trzyma LISTĘ OBSERWATORÓW — czyli SILNE REFERENCJE do widoków — i "
                 "NIE ZWALNIA ich, dopóki sam żyje. Widok zamknięty znika z ekranu, ale obiekt "
                 "nadal wisi w rejestrze, więc (a) pamięć ROŚNIE w czasie (WYCIEK), (b) zamknięte "
                 "okna dalej dostają zdarzenia i reagują. Systemowe rozwiązania: (1) para "
                 "ODSUB SKRYBUJ/attach-detach wywoływana deterministycznie, najlepiej w miejscu "
                 "końca CZASU ŻYCIA obiektu (`dispose`, blok `using`/`with`); "
                 "(2) referencje SŁABE (`weak_ptr`, `WeakReference`) po stronie podmiotu — "
                 "obserwator znika sam, gdy nikt inny go nie trzyma; (3) jawny WŁAŚCICIEL "
                 "subskrypcji i zwalnianie w jego ZAKRESIE. Tracing GC może zebrać "
                 "nieosiągalny cykl silnych referencji; problemem jest ścieżka od korzenia "
                 "GC przez żyjący model do widoku. Samo liczenie referencji bez detekcji cykli "
                 "ma inne ograniczenia."
             ),
             expect="Podmiot trzyma silne referencje do obserwatorów → wyciek i martwe reakcje; "
                    "potrzebny detach/dispose, weak reference, jawny właściciel."),

        Task(key="wzorce-u-wzorzec-nie-w-tamtym-miejscu", domain="wzorce", difficulty=5,
             tags=["edge"],
             title="Wzorce: repozytorium na wierzchu ORM (U)",
             prompt=(
                 "Zespół owinął Entity Framework w warstwę repozytoriów i jednostkę pracy, żeby "
                 "„odizolować się od bazy”. Po roku mają trzy warstwy przekazywania wywołań, "
                 "zapytania i tak przeciekają, a testy są trudniejsze. Oceń ten projekt i wskaż, "
                 "kiedy taka warstwa ma sens."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 # treść zadania zawiera „repozytorium", „jednostkę pracy", „testy" — punkt
                 # musi wymagać NAZWY mechanizmu (IQueryable, SaveChanges) i oceny
                 ["iqueryable", "linq", "wyrażen", "wyrazen", "kompozyc"],
                 ["savechanges", "context", "kontekst", "unit of work"],
                 ["przekazywanie wywoła", "przekazywanie wywola", "dubluje", "dublowan",
                  "nie ukrywa nic", "przecieka", "nieszczeln"],
                 ["in-memory", "baza w pamięci", "bazy w pamieci", "nie zachowuje się", "zachowanie dostawcy"],
                 ["agregat", "wiele źródeł", "wiele zrodel", "granic", "kilka baz", "wtedy gdy naprawdę"],
             ]),
             solution=(
                 "Warstwa jest najczęściej PRZECIEKIEM, nie ABSTRAKCJĄ: `IQueryable` i LINQ "
                 "pozwalają budować ZAPYTANIA w warstwie wyżej, więc szczegóły dostawcy i tak "
                 "wychodzą na wierzch — albo repozytorium musi udawać ORM i rośnie w "
                 "przekazywanie wywołań (`GetAll`, `Where`, `Include`, `OrderBy`…). Jednostka "
                 "pracy dubluje `SaveChanges` i KONTEKST, które już są jednostką pracy. Testy "
                 "stają się TRUDNIEJSZE, bo trzeba zaślepiać własne repozytorium i dodatkowo "
                 "pilnować zachowania, którego ono nie odwzorowuje (baza IN-MEMORY nie zachowuje "
                 "się jak SQL). Zasada: abstrakcja ma sens, gdy UKRYWA coś, co da się podmienić "
                 "— a przy jednej bazie i jednym ORM nie ukrywa nic. KIEDY ma sens: gdy "
                 "naprawdę wiele źródeł danych, gdy granica agregatu/TRANSKCJI jest częścią "
                 "modelu domeny, gdy zespół chce ograniczyć powierzchnię dostępu do danych. "
                 "Wtedy repozytorium zwraca AGREGATY, nie obiekty zapytań."
             ),
             expect="Repozytorium nad ORM to przeciek (IQueryable/LINQ), dubluje kontekst i "
                    "jednostkę pracy, utrudnia testy; sensowne przy wielu źródłach lub "
                    "granicach agregatów."),
    ]
    register(zadania)
