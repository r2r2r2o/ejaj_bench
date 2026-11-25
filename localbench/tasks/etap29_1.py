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


def _subset_counterexample(text: str, reference: str = '') -> tuple[float, str]:
    """Weryfikuje jawne skończone zbiory i kilka wystarczających warunków."""
    import re
    body = text or ''
    found = re.findall(r'(?<![\w])([ABC])\s*=\s*(?:\{([^{}]*)\}|(∅))', body)
    sets = {}
    for name, contents, empty in found:
        if name in sets:
            return 0.0, 'wielokrotna definicja zbioru'
        parts = [] if empty or not contents.strip() else [x.strip() for x in contents.split(',')]
        if len(parts) > 50 or any(not re.fullmatch(r'[\w+-]+', x) for x in parts):
            return 0.0, 'nieobsługiwane elementy zbioru'
        sets[name] = set(parts)
    if set(sets) != {'A', 'B', 'C'}:
        return 0.0, 'potrzebne jawne skończone zbiory A, B, C'
    witness = sets['A'] <= sets['B'] and sets['A'] <= sets['C'] and not sets['B'] <= sets['C']
    no = bool(re.search(r'(?i)\bnie\s+(?:wynika|musi|jest)', body))
    condition = False
    # Dopuszczamy wybrane, logicznie wystarczające warunki; nie jest to parser dowodów.
    markers = r'(?i)(?:dodatkow\w*|warunek|wystarczy|przy\s+założeniu)'
    patterns = [r'\b(?:A\s*=\s*B|B\s*=\s*A|B\s*=\s*C|C\s*=\s*B)\b',
                r'\bB\s*(?:⊆|\\subseteq|\\subset)\s*(?:A|C)\b',
                r'\bB\s*∪\s*C\s*=\s*C\b']
    for marker in re.finditer(markers, body):
        clause = re.split(r'[.;\n]', body[marker.start():], maxsplit=1)[0][:180]
        if re.search(r'(?i)\b(?:nie\s+(?:wystarczy|wystarcza|gwarantuje|zapewnia|czyni|implikuje|jest\s+(?:warunk|wystarczaj))|niewystarczaj\w*|niewystarczaln\w*)', clause):
            continue
        if any(re.search(pat, clause) for pat in patterns):
            condition = True
            break
    return (1.0 if witness and no and condition else 0.0), f'kontrprzykład={witness} | odpowiedź nie={no} | wystarczający warunek={condition}'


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
                 ["atomow", "wszystko albo nic", "niepodzieln"],
                 ["fsync", "flush", "potwierdzen"],
                 ["rename", "przemianowan", "zamian"],
                 ["katalog tymczasow", "katalogu tymczasow", "staging", "osobny katalog"],
                 ["rollback", "wycof", "odzyskiwan", "recovery", "sprząt", "sprzat"],
                 ["manifest", "wskaźnik", "wskaznik", "generacj", "wersj katalog"],
             ]),
             solution=("Wyjątek i sprzątanie nie chronią przed utratą zasilania; kasowanie może "
                       "się przerwać i zniszczyć stare dane. Sekwencja rename poszczególnych "
                       "plików nie jest atomowa jako całość: awaria między nimi daje mieszankę. "
                       "Przy współpracujących czytelnikach przygotuj nową generację w katalogu "
                       "tymczasowym na tym samym systemie plików, zapisz dane, fsync plików "
                       "i katalogów zgodnie z gwarancjami platformy. Następnie atomowo zamień "
                       "jeden manifest lub wskaźnik aktywnej generacji i fsync katalogu po rename. "
                       "Czytelnicy muszą odczytywać tę samą generację według wskaźnika; starej "
                       "nie usuwa się przed końcem ich odczytów. Recovery po restarcie sprawdza "
                       "manifest i sprząta nieopublikowane generacje; rollback nie może zależeć "
                       "wyłącznie od finally. Bez takiego protokołu ani transakcyjnego systemu "
                       "plików nie ma ogólnej atomowości wielu niezależnych nazw."),
             expect="Przygotuj i utrwal generację; atomowo opublikuj jeden manifest/wskaźnik przy współpracujących czytelnikach, zapewnij recovery i sprzątanie."),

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
                 ["czas własny", "czas wlasny", "czasem własnym", "czasem wlasnym", "tau", "τ"],
             ]),
             solution=(
                 "Klasyczne `v = g·t` jest nierelatywistyczne — przy dużych prędkościach PRĘDKOŚĆ "
                 "NIE MOŻE osiągnąć ani przekroczyć `c`; wynik DĄŻY do `c` ASYMPTOTYCZNIE i nigdy "
                 "jej nie przegoni. Liniowo z czasem własnym rośnie parametr "
                 "pośpiechu (ang. rapidity), a nie prędkość. Poprawny rachunek: dla stałego "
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
                 "Gracz zaczyna z 10 zł i gra niezależnymi rundami do momentu, gdy jego "
                 "kapitał osiągnie 20 zł (górna bariera — stan końcowy, nie zysk netto) "
                 "albo spadnie do 0. W każdej rundzie wygrywa 1 zł z prawdopodobieństwem "
                 "0,45 albo przegrywa 1 zł z prawdopodobieństwem 0,55. Naiwna odpowiedź "
                 "„50%, bo stawka jest symetryczna” jest błędna. Podaj prawdopodobieństwo "
                 "wygranej i wyjaśnij, dlaczego wynik jest wrażliwy na wysokość kapitału "
                 "startowego."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["q/p", "0,55/0,45", "0,45/0,55", "1,22", "1.22", "(q/p)"],
                 ["potęg", "poteg", "wykładnicz", "wykladnicz", "1,222^", "do potęgi",
                  "rekurencj", "rekurenc", "równaniu różnicowym", "rownaniu roznicowym"],
                 # F0428: 0,1185 → 11,9% (12% w całości), nie 11%.
                 ["0,118", "0,12", "11,8%", "11.8%", "11,9%", "11.9%", "≈12", "12%",
                  "około 12", "okolo 12", "0,1185"],
                 ["kapitału startow", "kapitalu startow", "bufor", "rezerwa", "startowej kwoty"],
                 ["ruin", "błądzeni", "bladzeni", "pochłaniaj", "pochlaniaj", "absorb"],
             ]),
             solution=(
                 "To błądzenie losowe z pochłaniającymi BARIERAMI (0 i 20): klasyczny problem "
                 "RUINY gracza. Dla prawdopodobieństwa wygranej `p = 0,45` i przegranej "
                 "`q = 0,55` wzór to `P = (1 − (q/p)^i) / (1 − (q/p)^N)`, gdzie `i = 10` to "
                 "KAPITAŁ startowy, a `N = 20` cel. Stosunek `q/p = 0,55/0,45 ≈ 1,222`, więc "
                 "`P = (1 − 1,222^10) / (1 − 1,222^20) ≈ (1 − 7,44) / (1 − 55,4) ≈ 0,1185`, "
                 "czyli około **12%** (11,9%), a nie 50%. Widać POTĘGĘ (mnożnik rośnie "
                 "WYKŁADNICZO z liczbą "
                 "kroków): przewaga kasyna kumuluje się, dlatego wynik jest tak wrażliwy na "
                 "wysokość KAPITAŁU startowego — z 10 zł gracz ma mały BUFOR i wypada szybko, "
                 "a przy większym kapitale względem celu szansa rośnie. Prawdopodobieństwo "
                 "przegranej to 88%; bariery są ABSORBUJĄCE (gra się kończy), więc nie da się "
                 "„odkuć” po spadku do zera."
             ),
             expect="P ≈ 12% (0,1185) ze wzoru ruiny gracza (q/p = 0,55/0,45) przy barierach "
                    "0 i 20; przewaga rośnie wykładniczo, więc wynik zależy od kapitału "
                    "startowego; bariery pochłaniające."),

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
                 # F0414: domyślny argument WIĄŻE referencję do obiektu obliczonego
                 # przy definicji — nie kopiuje wartości; `defaultdict` nie jest
                 # naprawą domknięcia, więc nie punktuje jako alternatywa.
                 ["obliczany od razu", "obliczana od razu", "przy tworzeniu", "w chwili tworzenia",
                  "wiąże referencj", "wiaze referencj", "zapamiętuje referencj",
                  "zapamietuje referencj", "zamraża", "zamraza"],
                 ["mutable", "mutowal", "współdziel", "wspoldziel", "ta sama lista",
                  "między wywołaniami", "miedzy wywolaniami"],
                 ["partial", "fabryk", "factory"],
             ]),
             solution=(
                 "Wszystkie lambdy dzielą JEDNĄ zmienną `i` z pętli — to PÓŹNE WIĄZANIE "
                 "(late binding): DOMKNIĘCIE zapamiętuje ZAKRES i zmienną, a nie jej wartość, "
                 "więc wszystkie widzą `i` po zakończeniu pętli, czyli 4. `lambda i=i: i` tworzy "
                 "DOMYŚLNY ARGUMENT, który jest obliczany od razu przy tworzeniu funkcji — każda "
                 "lambda WIĄŻE referencję do obiektu obliczonego w chwili definicji (dla "
                 "niemutowalnych liczb działa to jak zamrożenie wartości), dlatego działa. "
                 "Osobna pułapka: domyślna lista w nagłówku funkcji, np. `def f(x=[])`, jest "
                 "MUTOWALNA i współdzielona między wywołaniami — to TEN SAM obiekt, nie kopia, "
                 "więc zmiany przeżywają między wezwaniami, co rzadko jest tym, czego się chce. "
                 "Inne poprawne wyjścia: `functools.partial`, FABRYKA funkcji (funkcja, która "
                 "zwraca lambdę z parametrem `i`) albo lista gotowych wyników. Wadą `i = i` jest "
                 "zaszycie wartości w sygnaturze (gorzej się testuje); fabryka jest czytelniejsza, "
                 "ale dłuższa."
             ),
             expect="Późne wiązanie: lambda pamięta zmienną i ze wspólnego zakresu (4); i=i "
                    "wiąże referencję obliczoną przy definicji; domyślna lista jest mutowalna "
                    "i współdzielona."),

        # ══════════════════════════════════════════════════ ENTITYFRAMEWORK U ══
        Task(key="ef-u-n-plus-jeden-projekcja", domain="entityframework", difficulty=5,
             tags=["statyczna"],
             title="EF Core: N+1 ukryte w rzutowaniu (U)",
             prompt=(
                 "Na EF Core 3.x zapytanie `var x = db.Autory.Select(a => new { a.Nazwa, Ksiazki = "
                 "a.Ksiazki.ToList() })` wykonuje jedno zapytanie na autorów i dodatkowo jedno na "
                 "każdego autora. Zamiana na `.Include(a => a.Ksiazki)` też nie zawsze wystarcza. Wyjaśnij, "
                 "dlaczego rzutowanie na typ anonimowy psuje wczytywanie powiązanych danych, "
                 "czym różni się `Include` od projekcji, czy to zachowanie zależy od wersji, "
                 "i co zrobić, gdy tabela ma tysiące autorów po kilka tysięcy książek."
             ),
             max_tokens=1000,
             # F0405: zachowanie zależy od wersji — na EF Core 3.x klient + N+1,
             # od EF Core 5 zwykle jeden LEFT JOIN (wtedy grozi kartezjan, nie N+1).
             evaluator=must_have([
                 ["n+1", "n + 1", "zapytanie na każd", "zapytania na każd", "osobne zapytani"],
                 ["ignorowan", "jest ignorowane", "nie działa", "nie dziala", "gubi",
                  "nie ma encj", "tylko dla encj"],
                 ["asSplitQuery", "split quer", "splitquery", "rozdziel", "kilka zapytań",
                  "kilka zapytan"],
                 ["asnotracking", "no tracking", "bez śledzen", "bez sledzen"],
                 ["paginac", "stronicow", "kartezjań", "kartezjan", "duplikat", "pamięc", "pamiec"],
                 ["ef core 5", "efcore 5", "od wersji 5", "wersji 5", "wersja 5", "ef core 3",
                  "wersji 3", "zależy od wersji", "zalezy od wersji", "left join",
                  "wygenerowany sql", "wygenerowane sql", "sprawdź sql", "sprawdz sql"],
             ]),
             solution=(
                 "Zachowanie zależy od WERSJI (i providera) — rozstrzyga wygenerowany SQL. Na "
                 "EF Core 3.x `a.Ksiazki.ToList()` w `Select` nie tłumaczy się na SQL: EF wykonuje "
                 "zapytanie główne, a potem dla KAŻDEGO autora osobne zapytanie o książki — "
                 "klasyczny problem N+1 (ewaluacja po stronie klienta). Od EF Core 5 ten sam "
                 "kształt zwykle tłumaczy się na JEDNO zapytanie z LEFT JOIN (SQL Server) — wtedy "
                 "grozi efekt KARTEZJAŃSKI i duplikaty, nie N+1. Niezależnie od wersji `Include` "
                 "(EAGER loading) działa tylko wtedy, gdy zapytanie ZWRACA encje; przy "
                 "RZUTOWANIU/PROJEKCJI `Include` jest IGNOROWANE, bo nie ma już encji, do której "
                 "można dołączyć. Zamiast tego: projekcja, ale czysto SQL-owa (`Select(a => new "
                 "{ a.Nazwa, Ksiazki = a.Ksiazki.Select(k => k.Tytul) })`), albo `Include` + "
                 "rzutowanie po stronie klienta. Przy tysiącach autorów stosujemy "
                 "`AsSplitQuery()` — kilka ROZDZIELONYCH zapytań — oraz `AsNoTracking()` "
                 "(bez ŚLEDZENIA encji, mniej pamięci) i PAGINACJĘ/STRONICOWANIE, żeby nie "
                 "wciągać całości do pamięci."
             ),
             expect="N+1 na EF Core 3.x (klient); od EF 5 zwykle jeden LEFT JOIN (kartezjan); "
                    "Include tylko dla encji; projekcja SQL-owa, AsSplitQuery, AsNoTracking, paginacja."),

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
             evaluator=_subset_counterexample,
             solution=("Nie wynika. A = {0}, B = {0,1}, C = {0,2}: A zawiera się w B i C, "
                       "ale 1 należy do B, nie do C. Dodatkowy warunek A = B wystarczy, "
                       "bo wówczas z A ⊆ C dostajemy B ⊆ C."),
             expect="Nie wynika: np. A={0}, B={0,1}, C={0,2}. Wystarczy dodatkowo A=B."),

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
