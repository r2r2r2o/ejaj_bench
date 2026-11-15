"""Etap 29 — dopełnienie poziomu U w dziewięciu dziedzinach, które go nie miały.

Po etapie 28 każda z 76 dziedzin miała zadania H i V, ale dziewięć nie miało
**ani jednego U**: kod, programowanie, fizyka, prawdopodobieństwo, python,
entityframework, wnioskowanie, anomalie, probabilistyka. Brak poziomu U oznacza,
że wynik tych dziedzin nie jest mierzony w najtrudniejszym zakresie — a właśnie
tam modele padają najczęściej.

Zasady (z §28 przewodnika):
  * U ma 5 grup `must_have` — pojedynczy przypadkowy fragment nie może dać punktu,
  * każde zadanie ma PUŁAPKĘ: naiwna, „rozsądna” odpowiedź musi być błędna,
  * `solution` (wzorzec) przechodzi wszystkie grupy; `expect` to zwięzła odpowiedź
    pokazywana w raporcie,
  * dziedziny statyczne (entityframework, probabilities) oceniamy po treści —
    tag `statyczna`, jak reszta tej dziedziny.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ══════════════════════════════════════════════════════════════════ KOD U ══
        Task(key="kod-u-atomowy-zapis-wielu-plikow", domain="kod", difficulty=5,
             title="Kod: atomowa zmiana wielu plików (U)",
             prompt=(
                 "Funkcja `zapisz_wszystko(pliki: dict[str, str])` ma zapisać kilka plików "
                 "tak, żeby po awarii w połowie albo były zapisane WSZYSTKIE, albo ŻADEN. "
                 "Napisana naiwnie pętla `for nazwa, treść in pliki.items(): open(nazwa, 'w')` "
                 "zostawia pliki w niepełnym stanie, gdy zabraknie miejsca na dysku. "
                 "Wyjaśnij, dlaczego sama obsługa wyjątku i kasowanie plików po błędzie "
                 "wciąż nie jest poprawna, i opisz wykonanie, które jest odporne na awarię "
                 "w dowolnym momencie. Wspomnij o roli katalogu na pliki tymczasowe."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 # „atomowo" i „wszystko albo nic" to POJĘCIA, których prompt nie używa —
                 # bez nich odpowiedź nie nazywa własności, o którą pytamy
                 ["atomow", "wszystko albo nic", "niepodzieln"],
                 ["fsync", "flush", "potwierdzen", "potwierdz zapis", "synchronizacj dysk"],
                 ["rename", "przemianowan", "przeniesien", "przenoszen"],
                 ["katalog tymczasow", "katalogu tymczasow", "staging", "osobny katalog",
                  "inne miejsce", "obok pliku"],
                 ["rollback", "wycof", "cofniec", "sprząt", "sprzat", "porządk", "porzadk"],
             ]),
             solution=(
                 "Naiwna pętla zapisuje pliki PO KOLEI, więc przerwanie w połowie zostawia stan "
                 "POŁOWICZNY: część plików nowa, część stara. Sama obsługa wyjątku nie wystarcza, "
                 "bo (1) nie każda awaria jest wyjątkiem — zabicie procesu i brak prądu nie wołają "
                 "`except`, (2) kasowanie po błędzie samo może się przerwać, (3) niszczy się stare "
                 "dane przed zapisaniem nowych, więc wycofanie nie ma do czego wrócić. "
                 "Poprawne wykonanie jest ATOMOWE (wszystko albo nic): zapisujemy każdy plik pod "
                 "nazwą tymczasową w KATALOGU TYMCZASOWYM na tym samym nośniku, czekamy na "
                 "potwierdzenie zapisu (flush + fsync), a dopiero potem PRZENOSIMY (rename) pliki "
                 "na miejsce — pojedyncze przeniesienie w obrębie systemu plików jest niepodzielne. "
                 "Rollback: przygotowane pliki tymczasowe usuwamy w `finally`, a stare wersje "
                 "trzymamy do chwili, gdy wszystkie nowe są na miejscu. To sekwencja "
                 "przygotuj → potwierdź → przemianuj, a nie nadpisz-po-kolei."
             ),
             expect="Zapis atomowy: pliki tymczasowe w katalogu roboczym, fsync, potem rename; "
                    "wyjątek nie wystarcza (zabicie procesu), rollback przez sprzątanie."),

        # ══════════════════════════════════════════════════════════ PROGRAMOWANIE U ══
        Task(key="prog-u-bariera-pamieci", domain="programowanie", difficulty=5,
             tags=["edge"],
             title="Programowanie: bariera pamięci, której nie widać w kodzie (U)",
             prompt=(
                 "W dwóch wątkach jeden ustawia `dane = 42`, potem `gotowe = True`; drugi czeka "
                 "`while not gotowe: pass`, a potem czyta `dane`. Na maszynie jednordzeniowej "
                 "działa, na wielordzeniowej potrafi zwrócić 0. Wyjaśnij, dlaczego kompilator i "
                 "procesor mogą zamienić te zapisy miejscami i dlaczego `volatile` tego nie "
                 "naprawia, a także co naprawdę trzeba zastosować."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["przestaw", "zamian", "reorder", "inna kolejn", "odwrotn kolejn", "nie zachow"],
                 ["optymalizacj", "poza kolejn", "out of order", "bufor zapisu", "bufory zapisu"],
                 ["volatile"],
                 ["acquire", "release", "barier", "memory barrier", "atomic", "atomi",
                  "mutex", "semafor", "semaphore"],
                 ["pamięci podręcznej", "pamieci podrecznej", "cache", "stara wartość",
                  "stara wartosc", "zerową wartość", "zerowa wartosc", "widoczn"],
             ]),
             solution=(
                 "Zapisy mogą zostać PRZESTAWIONE miejscami: KOMPILATOR (optymalizacja) i PROCESOR "
                 "(wykonanie poza kolejnością, bufor zapisu) nie mają obowiązku zachować kolejności, "
                 "bo pojedynczy wątek tego nie zauważa. `volatile` tego NIE naprawia: w C/C++ "
                 "oznacza tylko „nie trzymaj w rejestrze”, a nie ustanawia BARIERY PAMIĘCI ani "
                 "kolejności widoczności — nie jest to narzędzie synchronizacji. Potrzebna jest "
                 "ATOMOWA flaga ze znacznikiem ACQUIRE/RELEASE (albo MUTEX/SEMAFOR): zapis danych i "
                 "zapis flagi pod RELEASE, odczyt flagi pod ACQUIRE i dopiero potem odczyt danych. "
                 "Chodzi o WIDOCZNOŚĆ: bez bariery drugi wątek może zobaczyć nową flagę, a jeszcze "
                 "starą (zerową) wartość danych z PAMIĘCI PODRĘCZNEJ, bo nie ma gwarancji SPÓJNEGO "
                 "porządku. Dodatkowo `while not gotowe` bez atomowości to pętla bez gwarancji "
                 "postępu — kompilator może ją zamienić w nieskończoną."
             ),
             expect="Przestawienie przez kompilator/procesor; volatile nie daje bariery ani "
                    "widoczności; potrzebne atomic acquire/release lub mutex."),

        # ══════════════════════════════════════════════════════════════ FIZYKA U ══
        Task(key="fiz-u-rakieta-relatywistyczna", domain="fizyka", difficulty=5,
             title="Fizyka: rakieta o stałym ciągu a prędkość światła (U)",
             prompt=(
                 "Rakieta ma stałe przyspieszenie własne 1 g (odczuwane przez załogę) i leci "
                 "coraz szybciej. Naiwny rachunek „v = g·t” po roku daje około 100% prędkości "
                 "światła, a po dwóch latach 200%. Wyjaśnij, dlaczego tak być nie może, jaka "
                 "wielkość naprawdę rośnie liniowo, i jak obliczyć prędkość względem Ziemi po "
                 "czasie zmierzonym przez załogę."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["asymptot", "dąży", "dazy", "zbliża", "zbliza", "nigdy nie osi", "nie przekrocz"],
                 ["tanh", "hiperboliczn", "artanh", "rapidity", "pośpiech", "pospiech"],
                 ["dylatacj", "sinh", "cosh", "lorentz"],
                 ["0,77", "0.77", "77%", "0,76", "0,78"],
                 ["pęd", "ped", "parametr pośpiechu", "parametr pospiechu", "czas własny", "czas wlasny"],
             ]),
             solution=(
                 "Klasyczne `v = g·t` jest nierelatywistyczne — przy dużych prędkościach PRĘDKOŚĆ "
                 "NIE MOŻE osiągnąć ani przekroczyć `c`; wynik DĄŻY do `c` ASYMPTOTYCZNIE i nigdy "
                 "jej nie przegoni. Liniowo rośnie **pęd właściwy** (a właściwie parametr "
                 "pośpiechu, ang. rapidity), a nie prędkość. Poprawny rachunek: dla stałego "
                 "przyspieszenia własnego `a` i CZASU WŁASNEGO załogi `τ` prędkość względem Ziemi "
                 "to `v = c·tanh(a·τ/c)`. Stąd po roku czasu WŁASNEGO załogi: `a·τ/c ≈ 1,03`, "
                 "więc `v ≈ 0,77 c` — a nie 100%. Dylatacja czasu sprawia, że ZIEMIA mierzy inny, "
                 "dłuższy czas niż ZEGAR ZAŁOGI: `t = (c/a)·sinh(a·τ/c)`. Efekt LORENTZA: długość "
                 "kontraktuje, masa relatywistyczna rośnie — ale prędkość zawsze pozostaje poniżej c."
             ),
             expect="Prędkość dąży asymptotycznie do c i nigdy jej nie przekracza; liniowo rośnie "
                    "rapidity; v = c·tanh(a·τ/c), czas własny załogi vs czas Ziemi (dylatacja)."),

        # ══════════════════════════════════════════════ PRAWDOPODOBIEŃSTWO U ══
        Task(key="prawd-u-ruina-gracza", domain="prawdopodobienstwo", difficulty=5,
             tags=["edge"],
             title="Prawdopodobieństwo: ruina gracza z niesprawiedliwą monetą (U)",
             prompt=(
                 "Gracz zaczyna z 10 zł, gra do momentu, gdy wygra 20 zł albo wszystko straci. "
                 "W każdej rundzie wygrywa 1 zł z prawdopodobieństwem 0,45 albo przegrywa 1 zł "
                 "z prawdopodobieństwem 0,55. Naiwna odpowiedź „50%, bo stawka jest symetryczna” "
                 "jest błędna. Podaj prawdopodobieństwo wygranej i wyjaśnij, dlaczego wynik jest "
                 "wrażliwy na wysokość kapitału startowego."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["q/p", "0,55/0,45", "0,45/0,55", "1,22", "1.22", "(q/p)"],
                 ["potęg", "poteg", "wykładnicz", "wykladnicz", "1,222^", "do potęgi"],
                 ["0,118", "0,12", "11,8%", "≈11", "11%", "około 11", "okolo 11"],
                 ["kapitału startow", "kapitalu startow", "bufor", "rezerwa", "startowej kwoty"],
                 ["ruin", "błądzeni", "bladzeni", "pochłaniaj", "pochlaniaj", "absorb"],
             ]),
             solution=(
                 "To błądzenie losowe z pochłaniającymi BARIERAMI (0 i 20): klasyczny problem "
                 "RUINY gracza. Dla prawdopodobieństwa wygranej `p = 0,45` i przegranej "
                 "`q = 0,55` wzór to `P = (1 − (q/p)^i) / (1 − (q/p)^N)`, gdzie `i = 10` to "
                 "KAPITAŁ startowy, a `N = 20` cel. Stosunek `q/p = 0,55/0,45 ≈ 1,222`, więc "
                 "`P = (1 − 1,222^10) / (1 − 1,222^20) ≈ (1 − 7,45) / (1 − 55,5) ≈ 0,118`, czyli "
                 "około **11%**, a nie 50%. Widać POTĘGĘ (mnożnik rośnie WYKŁADNICZO z liczbą "
                 "kroków): przewaga kasyna kumuluje się, dlatego wynik jest tak wrażliwy na "
                 "wysokość KAPITAŁU startowego — z 10 zł gracz ma mały BUFOR i wypada szybko, "
                 "a przy większym kapitale względem celu szansa rośnie. Prawdopodobieństwo "
                 "przegranej to 89%; bariery są ABSORBUJĄCE (gra się kończy), więc nie da się "
                 "„odkuć” po spadku do zera."
             ),
             expect="P ≈ 11% ze wzoru ruiny gracza (q/p = 0,55/0,45); przewaga rośnie wykładniczo, "
                    "więc wynik zależy od kapitału startowego; bariery pochłaniające."),

        # ══════════════════════════════════════════════════════════════ PYTHON U ══
        Task(key="py-u-domkniecie-petla-pozniej", domain="python", difficulty=5,
             tags=["edge"],
             title="Python: domknięcie pamięta zmienną, nie wartość (U)",
             prompt=(
                 "Poniższy kod tworzy listę pięciu funkcji, a każda po wywołaniu zwraca 4:\n"
                 "`fs = [lambda: i for i in range(5)]`, `print([f() for f in fs])`.\n"
                 "Wyjaśnij dokładnie, dlaczego wszystkie zwracają 4, dlaczego dodanie `i = i` "
                 "w lambdzie to naprawia, i dlaczego domyślna lista `[]` jako argument jest "
                 "osobną pułapką. Podaj poprawne rozwiązania i ich wady."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["późne wiązanie", "pozne wiazanie", "late binding", "późnym wiązaniu",
                  "poznym wiazaniu", "domknięc", "domkniec"],
                 ["zakres", "scope", "komórk", "komork", "referencj", "wskazuj", "odwołuj", "odwoluj"],
                 ["obliczany od razu", "obliczana od razu", "przy tworzeniu", "w chwili tworzenia",
                  "wartość jest kopiowana", "wartosc jest kopiowana", "zamraża", "zamraza"],
                 ["mutable", "mutowal", "współdziel", "wspoldziel", "ta sama lista",
                  "między wywołaniami", "miedzy wywolaniami"],
                 ["partial", "defaultdict", "fabryk", "factory"],
             ]),
             solution=(
                 "Wszystkie lambdy dzielą JEDNĄ zmienną `i` z pętli — to PÓŹNE WIĄZANIE "
                 "(late binding): DOMKNIĘCIE zapamiętuje ZAKRES i zmienną, a nie jej wartość, "
                 "więc wszystkie widzą `i` po zakończeniu pętli, czyli 4. `lambda i=i: i` tworzy "
                 "DOMYŚLNY ARGUMENT, który jest obliczany od razu przy tworzeniu funkcji, więc "
                 "każda dostaje własną kopię wartości — dlatego działa. Osobna pułapka: `lambda "
                 "i=[], i=i: i` (albo domyślna lista w dowolnej funkcji) jest MUTOWALNA i "
                 "współdzielona między wywołaniami — zmiany przeżywają między wezwaniami, co "
                 "rzadko jest tym, czego się chce. Inne poprawne wyjścia: `functools.partial`, "
                 "FABRYKA funkcji (funkcja, która zwraca lambdę z parametrem `i`) albo "
                 "`defaultdict`/lista gotowych wyników. Wadą `i = i` jest zaszycie wartości w "
                 "sygnaturze (gorzej się testuje); fabryka jest czytelniejsza, ale dłuższa."
             ),
             expect="Późne wiązanie: lambda pamięta zmienną i ze wspólnego zakresu (4); i=i "
                    "zamraża wartość; domyślna lista jest mutowalna i współdzielona."),

        # ══════════════════════════════════════════════════ ENTITYFRAMEWORK U ══
        Task(key="ef-u-n-plus-jeden-projekcja", domain="entityframework", difficulty=5,
             tags=["statyczna"],
             title="EF Core: N+1 ukryte w rzutowaniu (U)",
             prompt=(
                 "Zapytanie `var x = db.Autory.Select(a => new { a.Nazwa, Ksiazki = a.Ksiazki.ToList() })` "
                 "wykonuje jedno zapytanie na autorów i dodatkowo jedno na każdego autora. "
                 "Zamiana na `.Include(a => a.Ksiazki)` też nie zawsze wystarcza. Wyjaśnij, "
                 "dlaczego rzutowanie na typ anonimowy psuje wczytywanie powiązanych danych, "
                 "czym różni się `Include` od projekcji, i co zrobić, gdy tabela ma tysiące "
                 "autorów po kilka tysięcy książek."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["n+1", "n + 1", "zapytanie na każd", "zapytania na każd", "osobne zapytani"],
                 ["ignorowan", "jest ignorowane", "nie działa", "nie dziala", "gubi",
                  "nie ma encj", "tylko dla encj"],
                 ["asSplitQuery", "split quer", "splitquery", "rozdziel", "kilka zapytań",
                  "kilka zapytan"],
                 ["asnotracking", "no tracking", "bez śledzen", "bez sledzen"],
                 ["paginac", "stronicow", "kartezjań", "kartezjan", "duplikat", "pamięc", "pamiec"],
             ]),
             solution=(
                 "Rzutowanie na TYP ANONIMOWY z `a.Ksiazki.ToList()` w środku `Select` całkowicie "
                 "gubi wczytywanie powiązanych danych: EF nie potrafi przełożyć takiego "
                 "wywołania na SQL, więc wykonuje zapytanie główne, a potem dla KAŻDEGO autora "
                 "osobne zapytanie o książki — klasyczny problem N+1. `Include` (EAGER loading) "
                 "działa tylko wtedy, gdy zapytanie ZWRACA encje; przy RZUTOWANIU/PROJEKCJI "
                 "`Include` jest ignorowane, bo nie ma już encji, do której można dołączyć. "
                 "Zamiast tego: projekcja, ale czysto SQL-owa (`Select(a => new { a.Nazwa, "
                 "Ksiazki = a.Ksiazki.Select(k => k.Tytul) })`), albo `Include` + rzutowanie "
                 "po stronie klienta. Przy tysiącach autorów po kilka tysięcy książek jedno "
                 "wielkie zapytanie z JOINem puchnie (efekt kartezjański i duplikaty), więc "
                 "stosujemy `AsSplitQuery()` — kilka ROZDZIELONYCH zapytań — oraz "
                 "`AsNoTracking()` (bez ŚLEDZENIA encji, mniej pamięci) i PAGINACJĘ/"
                 "STRONICOWANIE, żeby nie wciągać całości do pamięci."
             ),
             expect="Rzutowanie psuje Include (tylko dla encji) i daje N+1; projekcja SQL-owa, "
                    "AsSplitQuery, AsNoTracking, paginacja."),

        # ══════════════════════════════════════════════════ WNIOSKOWANIE U ══
        Task(key="wniosk-u-dowody-rozkladowe", domain="wnioskowanie", difficulty=5,
             tags=["edge"],
             title="Wnioskowanie: zbiór A podzbiorem B i C (U)",
             prompt=(
                 "Wiadomo, że zbiór A jest podzbiorem B, a zarazem podzbiorem C. Czy wynika z "
                 "tego, że B jest podzbiorem C? Odpowiedz „tak” albo „nie”, uzasadnij przez "
                 "kontrprzykład, jeżeli odpowiedź jest przecząca, i wskaż, jaki dodatkowy "
                 "warunek czyni zdanie prawdziwym."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["nie wynika", "nie musi", "nie jest prawdą", "nie jest prawda", "fałsz", "falsz"],
                 ["zbiór pust", "zbior pust", "zbiorem pustym", "pusty zbiór", "pusty zbior"],
                 ["przechodni", "transit", "symetryczn", "nie jest symetryczn"],
                 ["{1}", "{2}", "b = {", "c = {", "b={", "c={"],
                 ["dodatkow", "warunek", "założ", "zaloż", "przy założeniu", "przy zalozeniu"],
             ]),
             solution=(
                 "NIE WYNIKA — to błąd przechodniości, który łatwo popełnić. KONTRPRZYKŁAD: "
                 "A jest ZBIOREM PUSTYM, wtedy jest podzbiorem każdego zbioru, ale B i C mogą "
                 "być dowolne i wcale nie muszą być w relacji (np. B = {1}, C = {2}). Inny "
                 "kontrprzykład: A = {1}, B = {1, 2}, C = {1, 3} — A jest podzbiorem B i C, a B "
                 "nie jest podzbiorem C. Relacja PODZBIORU jest PRZECHODNIA tylko w jedną stronę: "
                 "jeśli B ⊆ C i A ⊆ B, to A ⊆ C — ale z „A ⊆ B i A ⊆ C” nie wynika nic o relacji "
                 "między B i C. Zdanie staje się prawdziwe przy dodatkowym warunku, np. gdy "
                 "A = B (albo gdy B ∪ C = C, czyli B ⊆ C założone z góry); sama PRZEMIENNOŚĆ "
                 "nie wystarcza, bo podzbiór nie jest relacją symetryczną."
             ),
             expect="Nie wynika: kontrprzykład A = zbiór pusty, B = {1}, C = {2}; potrzebny "
                    "dodatkowy warunek (np. A = B), bo podzbiór nie jest symetryczny."),

        # ══════════════════════════════════════════════════════════ ANOMALIE U ══
        Task(key="anom-u-szum-zygzak", domain="anomalie", difficulty=5,
             tags=["edge"],
             title="Anomalie: skok, którego nie ma w danych (U)",
             prompt=(
                 "Szereg pomiarów: 10,0; 10,1; 14,8; 10,2; 10,1; 10,3; 10,2. Jedna wartość "
                 "odstaje. Naiwne rozwiązanie wyrzuca ją jako błąd pomiaru. Wyjaśnij, dlaczego "
                 "to może być zła decyzja, jak odróżnić pojedynczy skok od prawdziwego zdarzenia, "
                 "i co zrobić, gdy takie wartości powtarzają się w seriach."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["szum", "zakłóc", "zakloc", "artefakt", "błędem pomiaru", "bledem pomiaru"],
                 ["prawdziw", "rzeczywist", "zdarzen", "impuls", "iskrzen", "przepięc", "przepiec"],
                 ["kontekst", "domen", "dziedzin", "sens fizyczn", "sens"] ,
                 ["hampel", "median", "odporn", "robust", "filtr"],
                 ["nie usuwa", "nie usuwaj", "nie wyrzuc", "zachowaj", "adnotacj", "zbadaj"],
             ]),
             solution=(
                 "Wyrzucenie wartości 14,8 „bo odstaje” jest ryzykowne: POJEDYNCZY skok może "
                 "być (a) SZUMEM czy ZAKŁÓCENIEM, ale też (b) prawdziwym, krótkim ZDARZENIEM "
                 "(iskrzenie, impuls, chwilowy przeciążenie). Same dane nie rozstrzygają tego "
                 "bez KONTEKSTU — liczby nie wiedzą, czy mierzą temperaturę pokoju, czy prąd "
                 "silnika. Rozróżnienie: skok izolowany, po którym seria wraca do poziomu, to "
                 "najczęściej artefakt; prawdziwe zdarzenie zostawia ślad w SENSIE domenowym "
                 "(kolejne pomiary też drgną) i bywa, że powtarza się w SERII kolejnych próbek "
                 "albo w innych kanałach. Postępowanie: NIE USUWAJ po cichu — ZBADaj, "
                 "SPRAWDŹ kontekst i ZACHOWAJ wartość z adnotacją; przy powtarzających się "
                 "skokach w seriach stosuje się model odporny (mediana, filtr Hampela) zamiast "
                 "obcinania punktów, bo usuwanie ich zmienia rozkład i zaniża wariancję."
             ),
             expect="Pojedynczy skok może być szumem albo prawdziwym zdarzeniem — decyduje "
                    "kontekst; nie usuwać po cichu, badać, przy seriach model odporny."),

        # ══════════════════════════════════════════════ PROBABILISTYKA U ══
        Task(key="prob-u-oczekiwanie-warunkowe", domain="probabilistyka", difficulty=5,
             tags=["edge"],
             title="Probabilistyka: wartość oczekiwana pod warunkiem (U)",
             prompt=(
                 "Zmienna losowa X przyjmuje wartości 0, 1, 2 z prawdopodobieństwami "
                 "odpowiednio 0,5; 0,3; 0,2. Naiwny rachunek „E[X | X ≥ 1] = E[X] = 0,7” jest "
                 "błędny. Policz poprawnie: warunkową wartość oczekiwaną, nowy rozkład i wyjaśnij, "
                 "dlaczego nie wolno po prostu podstawić średniej z całego rozkładu."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["normaliz", "unormow", "podzielic przez 0,5", "podziel przez 0,5",
                  "dzielimy przez 0,5", "przeskalow"],
                 ["0,6", "0,60", "60%"],
                 ["0,4", "0,40", "40%"],
                 ["1,4", "1.4", "1,40", "7/5"],
                 ["obcina", "obcina rozkład", "obcina rozklad", "przestrzega", "odrzuca",
                  "wyrzuca", "nie jest ta sama"],
             ]),
             solution=(
                 "Warunkowanie ZMIENIA rozkład: zdarzenie „X ≥ 1” wyrzuca wartość 0, więc stare "
                 "prawdopodobieństwa przestają się sumować do jedynki i trzeba je UNORMOWAĆ "
                 "(PODZIELIĆ przez 0,5 = 0,3 + 0,2). Nowy rozkład to P(1) = 0,3/0,5 = 0,6 oraz "
                 "P(2) = 0,2/0,5 = 0,4; MASY prawdopodobieństwa się ZMIENIŁY (z 0,3; 0,2 na 0,6; "
                 "0,4). Wtedy E[X | X ≥ 1] = 1·0,6 + 2·0,4 = **1,4**, a nie 0,7. Nie wolno "
                 "podstawić średniej z całego ROZKŁADU, bo warunkowanie PRZESTRZEGA zbiór wartości "
                 "do podzbioru (OBCINA rozkład) — to nie jest ta sama zmienna losowa. Średnia 0,7 "
                 "miesza przypadki z X = 0, których już nie ma. Wartość 1,4 jest wyższa od 0,7 "
                 "dokładnie dlatego, że ODRZUCILIŚMY zera: typowy błąd „średnia bez zer jest "
                 "taka sama” łamie normalizację."
             ),
             expect="Nowy rozkład: P(1)=0,6, P(2)=0,4 (normalizacja przez 0,5); E[X|X≥1] = 1,4, "
                    "nie 0,7 — warunkowanie obcina rozkład."),
    ]
    register(zadania)
