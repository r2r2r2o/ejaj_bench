"""Etap 34 — część 3: czwarte zadanie U w dwudziestu jeden dziedzinach.

Poziom U = `difficulty=5`. Etap 33 zostawił po trzy zadania U; etap 34 podnosi
minimum do czterech. To najtrudniejsza partia — zadania wymagają rozumowania
wieloetapowego, a nie przypomnienia nazwy.

Tematy nie powtarzają 286 istniejących zadań U:

  rozumowanie      — trzej świadkowie i gwiazda, która nie może być winna
  logika           — rozumowanie o wiedzy (każdy wie, że każdy wie)
  kod              — dwa systemy i zegar, którego nie da się porównać
  dane             — wskaźnik liczony na osobach, a decyzja o sesjach
  programowanie    — współdzielony licznik bez atomowości w wielu wątkach
  fizyka           — dźwignia i praca: siła mniejsza, droga większa
  statystyka       — wielokrotne testowanie bez korekty
  prawdopodob.     — warunkowanie na sumie (dwa rzuty o tym samym wyniku)
  macierze         — wartości własne macierzy potęgowanej
  c                — wskaźnik na wskaźnik i modyfikacja w funkcji
  cpp              — wyjątek w destruktorze podczas odwracania stosu
  python           — rekurencja z pamięcią a limit głębokości
  ml               — niezbalansowane klasy i sama dokładność
  postgres         — dwa indeksy i zła kolejność kolumn
  entityframework  — projekcja z podzapytaniem i N+1 w pamięci
  wnioskowanie     — reguła, która jest prawdziwa, ale niespójna ze zbiorem
  bledy            — usunięcie „zbędnego” cache’u psuje wydajność
  anomalie         — anomaly detection na danych, których nikt nie zmierzył
  wzorce           — dekorator zmieniający semantykę wywołań
  algorytmika      — koszt amortyzowany a najgorszy przypadek
  probabilistyka   — oczekiwana liczba inwersji w permutacji

Reguły z etapów 29–34: grupa `must_have` nie może trafiać w słowa promptu
i nie może być pusta w rozwiązaniu.
"""
from __future__ import annotations

from ._partial_review import partial_review
from . import Task, register
from ._probability_notation import accept_latex_fraction
from ._probability_result import probability_result
from ..static_eval import must_have, reject_specific_claim
from ..util import fold_diacritics


def _conditional_dice(text: str, reference: str = '') -> tuple[float, str]:
    from fractions import Fraction
    import re

    body = fold_diacritics((text or '').casefold()).replace('**', '').replace('`', '')
    sum_eight = re.search(
        r'\bsum\w*\s*(?:(?:wynos\w*|oczek|rowna\w*|dajac\w*|=)\s*){0,3}8\b'
        r'|\bsum\w*[^.!?;\n]{0,45}\bpar\w*\s+(?:daj\w*|sumuj\w*)\s+(?:do\s+)?8\b', body,
    )
    five = re.search(r'\b(?:5|piec(?:iu|oma)?)\s+(?:(?:mozliw|rownoprawdopodobn|uporzadkowan)\w*\s+){0,3}'
                     r'(?:par\w*|wynik\w*|mozliwosc\w*|przypadk\w*)\b', body)
    one = re.search(r'\(\s*3\s*[,;]\s*5\s*\)|\b(?:jedna|1)\s+(?:z pieciu|(?:korzystn\w*\s+)?par\w*)\b', body)
    direct_ratio = re.search(r'(?<!\d)\(?\s*1\s*/\s*36\s*\)?\s*[/÷]\s*\(?\s*5\s*/\s*36\b', body)
    joint = re.search(r'\b(?:wspoln\w*|przecieci\w*|laczn\w*)[^.!?;\n]{0,40}\b1\s*/\s*36\b', body)
    event = re.search(r'\bsum\w*[^.!?;\n]{0,25}\b5\s*/\s*36\b', body)
    divide = re.search(r'\b(?:dziel\w*|iloraz\w*)\b', body)
    counting = bool(sum_eight and five and one)
    bayes = bool(direct_ratio or (joint and event and divide))

    # Ramka jest jawną odpowiedzią, a nie dowolnym tokenem w rachunku.
    outcome = re.sub(r'\\(?:boxed|fbox)\s*\{\s*([^{}\n]+)\s*\}', r'; Wynik: \1', body)
    result = probability_result(outcome, Fraction(1, 5))
    contradiction = re.search(
        r'\b(?:druga kostka|rzut druga kostka)\s+nie ma znaczenia\b|'
        r'\b(?:rzuty|kostki)\s+(?:pozostaja|nadal sa)\s+niezalezne\s+(?:po|przy)\s+warunkowaniu', body,
    )
    score = 0.5 * result + 0.5 * (counting or bayes)
    detail = f'wynik={result} | zliczanie={counting} | iloraz={bayes}'
    if contradiction:
        return min(score, 0.75), detail + ' | błędny wniosek o warunkowaniu'
    return score, detail


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════ ROZUMOWANIE ══
        Task(key="rozum-u-trzej-swiadkowie", domain="rozumowanie",
             difficulty=5,
             title="Rozumowanie: trzej świadkowie, jeden sprawca (U)",
             prompt=(
                 "Trzej świadkowie opisują sprawcę. A: „To był B albo C”. B: „To nie byłem ja”. "
                 "C: „To był A”. Wiadomo, że dokładnie JEDEN świadek kłamie, a sprawcą jest "
                 "jedna z tych trzech osób. Kto jest winny?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["nie da się rozstrzygn", "nie da sie rozstrzygn", "za mało danych", "za malo danych",
                  "niewystarczaj", "dwa przypadki", "dwóch przypadk", "dwoch przypadk"],
                 ["a i c", "a oraz c", "a albo c", "a lub c"],
                 ["b odpada", "b nie jest winny", "odrzucamy b", "b wyklucz", "kłamie dwóch",
                  "klamie dwoch", "dwóch kłamców", "dwoch klamcow"],
                 ["dwóch", "dwoch", "dwukrotn"],
                 ["przypadk", "podstawi", "sprawdź wszystkie", "sprawdz wszystkie", "wszystkich"],
             ]),
             solution=(
                 "Sprawdźmy każde założenie. Jeśli WINNY jest A: zdanie A („B albo C”) jest "
                 "FAŁSZYWE, zdanie B („nie ja”) PRAWDZIWE, zdanie C („to był A”) PRAWDZIWE — "
                 "kłamie dokładnie JEDEN, warunek spełniony. Jeśli winny jest B: A mówi prawdę, "
                 "B KŁAMIE, C kłamie — kłamie DWÓCH, odpada. Jeśli winny jest C: A mówi prawdę, "
                 "B mówi prawdę, C kłamie — kłamie jeden, warunek też spełniony! Mamy więc DWA "
                 "przypadki zgodne z warunkiem (A albo C), więc przy tych trzech zdaniach "
                 "odpowiedź nie jest jednoznaczna. To jest sedno zagadki: w większości wersji "
                 "zadań tego typu zapomina się o sprawdzeniu WSZYSTKICH podstawień i ogłasza "
                 "pierwsze, które „pasuje”. Poprawna odpowiedź brzmi więc: danych jest za mało, "
                 "żeby wskazać sprawcę jednoznacznie — A i C spełniają warunki, a różni je "
                 "dodatkowa informacja, której nie mamy: np. prawdomówność A wskazałaby C, "
                 "a jego kłamstwo wskazałoby A. Umiejętność powiedzenia „nie da się "
                 "rozstrzygnąć” jest tu ważniejsza niż szybkie wskazanie winnego."
             ),
             expect="Dwa przypadki zgodne z warunkiem (A i C) — dane nie wystarczają do "
                    "jednoznacznego wskazania; B odpada, bo kłamie dwóch."),

        # ═══════════════════════════════════════════════════════════════ LOGIKA ══
        Task(key="logika-u-wiedza-o-wiedzy", domain="logika",
             difficulty=5,
             title="Logika: kapelusze i wiedza o wiedzy (U)",
             prompt=(
                 "Trzej mędrcy mają kapelusze — wiadomo, że co najmniej jeden jest biały, a "
                 "każdy widzi kapelusze pozostałych, ale nie swój. Pytani po kolei, czy wiedzą, "
                 "jaki mają kolor, pierwszy mówi „nie wiem”, drugi mówi „nie wiem”, a trzeci "
                 "mówi „wiem”. Wyjaśnij, co dokładnie pozwoliło trzeciemu wywnioskować kolor."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["gdyby", "jeżeli", "jezeli", "założ"],
                 ["od razu", "natychmiast", "bez wahania", "od pierwsz"],
                 ["dwóch czerwonych", "dwoch czerwonych", "dwa czerwone", "oba czerwone", "dwa niebiałe", "dwa niebiale", "dwóch niebiałych", "dwoch niebialych"],
                 ["milczen", "cisz", "nie wiedzia", "jego odpowiedź", "jego odpowiedz"],
                 ["wiedza o wiedzy", "wspóln", "wspoln", "common knowledge", "każdy wie, że każdy",
                  "kazdy wie, ze kazdy"],
             ]),
             solution=(
                 "GDYBY pierwszy widział DWA NIEBIAŁE kapelusze, wiedziałby OD RAZU, "
                 "że sam ma biały. Jego odpowiedź „nie wiem” wyklucza taki układ. "
                 "Gdyby trzeci miał niebiały kapelusz, drugi wywnioskowałby z pierwszej "
                 "odpowiedzi, że jego własny jest biały. Skoro drugi NIE WIEDZIAŁ, "
                 "trzeci ma biały kapelusz. To wnioskowanie wykorzystuje WSPÓLNĄ wiedzę "
                 "i obserwowanie tego, co wiedzą pozostali."
             ),
             expect="Dwa publiczne komunikaty o niewiedzy wykluczają przypadki; trzeci ma biały kapelusz."),

        # ═══════════════════════════════════════════════════════════════════ KOD ══
        Task(key="kod-u-zegary-nieporownywalne", domain="kod",
             difficulty=5,
             title="Kod: dwie maszyny i zdarzenia, których nie da się uporządkować (U)",
             prompt=(
                 "Dwa serwery zapisują zdarzenia do wspólnego logu, każde z własnym czasem "
                 "lokalnym. Zegary są synchronizowane przez NTP z dokładnością do 50 ms, a "
                 "zdarzenia dzieli czasem 5 ms. Po incydencie zespół odtwarza kolejność i "
                 "dochodzi do błędnego wniosku o przyczynie. Co jest fundamentalnie "
                 "nierozwiązywalne i co można zrobić mimo to?"
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["50 ms", "50ms", "dokładnoś", "dokladnos", "niepewnoś", "niepewnos", "margines"],
                 ["5 ms", "5ms", "mniejsz", "mniejsza niż", "mniejszy niż", "bliżej"],
                 ["nie da się", "nie da sie", "nierozstrzygaln", "nierozstrzygal", "nie można",
                  "nie mozna", "nieuporządkow"],
                 ["relacj", "przyczynow", "happens-before", "przed", "częściow", "czesciow",
                  "porządek"],
                 ["identyfikator", "id", "licznik", "wektor", "vector clock", "lamport",
                  "seq", "sekwencj"],
             ]),
             solution=(
                 "Przy dokładności zegarów 50 ms zdarzenia odległe o 5 ms są NIEROZSTRZYGALNE: "
                 "różnica jest mniejsza niż NIEPEWNOŚĆ pomiaru, więc z samych znaczników NIE DA "
                 "SIĘ ustalić, które było pierwsze. To nie kwestia lepszej implementacji, a "
                 "granicy informacji: dwa zegary niezależne zawsze mają skończoną dokładność. Co "
                 "można zrobić: (1) ustalać tylko to, co jest pewne — jeśli różnica czasów "
                 "przekracza margines, kolejność jest wiarygodna; jeśli nie, zapisać „równoległe "
                 "lub nieuporządkowane” i nie wyciągać wniosków; (2) wprowadzić PORZĄDEK "
                 "PRZYCZYNOWY zamiast czasowego: IDENTYFIKATOR korelacji przekazywany między "
                 "usługami, LICZNIK SEKWENCJI w obrębie procesu albo ZEGAR WEKTOROWY (Lamport, "
                 "vector clock), który daje CZĘŚCIOWY porządek — mówi, co wydarzyło się PRZED "
                 "czym, bez odwołania do zegara ściennego; (3) w obrębie jednego procesu używać "
                 "zegara monotonicznego i licznika; (4) w logu zapisywać oba znaczniki (czas "
                 "ścienny i sekwencję) oraz identyfikator węzła, żeby dało się rozpoznać, kiedy "
                 "kolejność jest niepewna. Zasada: porządek zdarzeń w systemie rozproszonym jest "
                 "CZĘŚCIOWY z natury — system, który rekonstruuje pełny porządek z czasów "
                 "lokalnych, produkuje fikcję."
             ),
             expect="50 ms niepewności vs 5 ms różnicy = nierozstrzygalne; trzeba porządku "
                    "przyczynowego (id korelacji, sekwencja, zegar wektorowy)."),

        # ════════════════════════════════════════════════════════════════ DANE ══
        Task(key="dane-u-wskaznik-na-osobach-a-sesje", domain="dane",
             difficulty=5,
             title="Dane: konwersja liczona na sesjach, decyzja o osobach (U)",
             prompt=(
                 "Raport pokazuje, że konwersja wzrosła z 2% do 4%, więc firma zwiększa budżet "
                 "na kampanię. Po miesiącu przychód spadł. Dane: liczba sesji wzrosła trzykrotnie, "
                 "a użytkowników przybyło niewielu; konwersję liczy się jako zamówienia / sesje. "
                 "Co przeoczono?"
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["sesje", "sesjach", "sesja"],
                 ["na osob", "na osobę", "unikaln", "jedna osoba", "jednej osoby"],
                 ["mianownik", "inna jednostka", "różne mianownik", "rozne mianownik", "nie ta sama"],
                 ["wielokrotn", "kilka razy", "te same osoby", "powracaj", "ponownie"],
                 ["przychod", "wartosc zamow", "koszt klienta", "cac", "roas"],
             ]),
             solution=(
                 "Konwersja liczy się jako zamówienia / SESJE, a decyzję podjęto o LICZBIE "
                 "UŻYTKOWNIKÓW i pieniądzach — to INNA JEDNOSTKA. Wzrost sesji trzykrotny przy "
                 "niewielkim wzroście użytkowników oznacza, że TE SAME OSOBY generują WIELE "
                 "SESJI (powracają, kampania je „łapie” wielokrotnie), a konwersja na sesję może "
                 "wręcz wzrosnąć, gdy więcej sesji pochodzi od osób już zdecydowanych. "
                 "Zwiększanie budżetu na podstawie takiej miary prowadzi do kupowania "
                 "powtórnych odwiedzin, nie nowych klientów — stąd spadek PRZYCHODU przy rosnących "
                 "kosztach. Poprawne miary: konwersja na UŻYTKOWNIKA (zamówienia / unikalne "
                 "osoby), koszt pozyskania klienta, wartość zamówienia i przychód na sesję — "
                 "wszystkie w MIANOWNIKU zgodnym z decyzją, którą podejmujesz. Zasada ogólna: "
                 "MIANOWNIK decyduje o znaczeniu wskaźnika; jeśli mierzysz SESJE, a decydujesz o "
                 "OSOBACH, mierzysz coś innego niż myślisz. Dodatkowo: przed porównaniem "
                 "okresów trzeba sprawdzić, czy nie zmieniła się definicja sesji albo sposób "
                 "atrybucji — to najczęstsza przyczyna cudownych wzrostów konwersji."
             ),
             expect="Konwersja na sesje ≠ na osoby: te same osoby generowały wiele sesji. "
                    "Mierzyć na użytkowniku, przychód i koszt klienta."),

        # ═══════════════════════════════════════════════════════ PROGRAMOWANIE ══
        Task(key="prog-u-wspoldzielony-licznik-watki", domain="programowanie",
             difficulty=5,
             title="Programowanie: 1000 wątków i brakujące 300 zliczeń (U)",
             prompt=(
                 "Cztery wątki zwiększają ten sam licznik 100 000 razy każdy. Po zakończeniu "
                 "licznik pokazuje 399 700 zamiast 400 000. Każdy wątek ma własną pętlę i kod "
                 "wygląda poprawnie. Wyjaśnij, dlaczego wynik jest mniejszy, i podaj dwie "
                 "poprawki o różnym koszcie."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["odczyt", "przeczyt", "kopiuje", "do rejestru", "do pamieci", "do pamięci",
                  "pobiera"],
                 ["zapis", "zapisuje", "wpisuje", "odkłada", "odklada"],
                 ["między", "miedzy", "pomiędzy", "pomiedzy", "okno", "przeplot", "wywłaszcz"],
                 ["zgubion", "zgubion", "nadpis", "utrac", "utrac", "nie zapisa"],
                 ["atomow", "atomic", "compare-and-swap", "fetch_add", "mutex", "blokad",
                  "synchronizacj"],
             ]),
             solution=(
                 "Zwiększanie licznika to trzy KROKI, nie jeden: ODCZYT wartości, dodanie "
                 "jedynki i ZAPIS z powrotem. Jeśli wątek zostanie WYWŁASZCZONY MIĘDZY "
                 "ODCZYTEM a ZAPISEM, drugi wątek zrobi to samo na tej samej starej wartości i "
                 "jeden z ZAPISÓW NADPISZE drugi — ZGUBIONA aktualizacja. Przy 400 000 operacji "
                 "i czterech wątkach takich przeplotów jest kilkaset, stąd 399 700. Kod "
                 "wygląda poprawnie, bo `licznik += 1` jest jedną linijką — ale w JĘZYKU "
                 "źródłowym to nie jedna OPERACJA atomowa. Poprawki o różnym KOSZCIE: (1) "
                 "MUTEX / BLOKADA — poprawna i prosta, ale każdy wątek czeka, więc przy dużym "
                 "ruchu to wąskie gardło; (2) OPERACJA ATOMOWA — `std::atomic<int>::fetch_add`, "
                 "`Interlocked.Increment`, `atomic.AddInt64` — realizowana sprzętowo jako "
                 "COMPARE-AND-SWAP albo instrukcja add, bez blokady systemowej, znacznie "
                 "szybsza i odporna na przeplot. Wersja jeszcze lepsza, gdy to możliwe: każdy "
                 "wątek liczy lokalnie, a wyniki sumuje się raz na końcu — eliminuje "
                 "współzawodnictwo o cache. Warto też pamiętać o barierach pamięci i o tym, że "
                 "`volatile` NIE zapewnia atomowości — to najczęstsza błędna „poprawka”."
             ),
             expect="Odczyt–modyfikacja–zapis nie jest atomowy; przeplot gubi aktualizacje. "
                    "Mutex (wolniejszy) lub atomic fetch_add (szybszy)."),

        # ══════════════════════════════════════════════════════════════ FIZYKA ══
        Task(key="fiz-u-dzwignia-i-praca", domain="fizyka",
             difficulty=5,
             title="Fizyka: dźwignia zmniejsza siłę, ale nie pracę (U)",
             prompt=(
                 "Dźwignia ma ramię siły 1 m i ramię oporu 0,1 m. Student twierdzi, że „dźwignia "
                 "zmniejsza pracę potrzebną do podniesienia ciężaru, bo siła jest mniejsza”. "
                 "Policz siłę, drogę i pracę, i wyjaśnij, co dźwignia naprawdę daje."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["10 razy", "dziesięć razy", "dziesiec razy", "10×", "10 razy"],
                 ["taka sama", "taka sama", "tyle samo", "nie zmienia pracy", "nie zmniejsza pracy",
                  "równa"],
                 ["10 razy większ", "dziesięć razy większ", "dziesiec razy wieksz", "10 razy wieksz",
                  "dłuższ", "dlusz"],
                 ["złot", "zlot", "mnożnik", "mnoznik", "dźwigni", "dzwigni", "dźwignia", "dzwignia"],
             ]),
             solution=(
                 "Siła na ramieniu 1 m jest w stosunku 1 : 0,1 = 10 RAZY mniejsza niż ciężar — "
                 "to prawda. Ale punkt siły musi przejść DROGĘ 10 RAZY WIĘKSZĄ niż ciężar: gdy "
                 "opór podniesie się o 1 cm, ramię siły zakreśli 10 cm. Praca to siła razy droga, "
                 "więc 10 · (1/10) = 1 — PRACA jest TAKA SAMA jak bez dźwigni. To ZŁOTA REGUŁA "
                 "mechaniki: zysk na sile okupiony jest stratą na drodze (i odwrotnie), a iloczyn "
                 "siły i drogi pozostaje niezmieniony, jeśli pominąć tarcie. Dźwignia NIE "
                 "zmniejsza pracy — zmienia jej ROZKŁAD: pozwala działać mniejszą siłą, ale "
                 "dłużej i na większej drodze. Co naprawdę daje: (1) możliwość użycia siły, "
                 "którą dysponujemy (nie da się podnieść 1000 N, ale 100 N już tak), (2) wygodę "
                 "i KIERUNEK działania (ciągniemy w dół, a ciężar jedzie w górę), (3) precyzję "
                 "przy małych ruchach. Dlatego młot, nożyce i wiosło działają „łatwiej”, choć "
                 "energii nie ubywa — a przy tarciu trzeba jej nawet więcej. Uwaga na wariant "
                 "odwrotny: gdy ramię siły jest krótsze, zyskujemy na drodze (i szybkości), "
                 "tracąc na sile — tak działa wędka i szczypce."
             ),
             expect="Siła 10× mniejsza, droga 10× większa, praca taka sama; dźwignia zmienia "
                    "rozkład siły/drogi (złota reguła mechaniki)."),

        # ══════════════════════════════════════════════════════════ STATYSTYKA ══
        Task(key="stat-u-wielokrotne-testowanie", domain="statystyka",
             difficulty=5,
             title="Statystyka: 20 testów i dwa „istotne” wyniki (U)",
             prompt=(
                 "Zespół sprawdził 20 hipotez na tych samych danych przy poziomie istotności "
                 "0,05 i dostał dwa wyniki „istotne statystycznie”. Ogłoszono dwie ważne "
                 "zależności. Oceń to i policz, ile fałszywych trafień można oczekiwać przy "
                 "braku jakiegokolwiek efektu."
             ),
             max_tokens=1050,
             # F0447: E[V] = 1 działa ZAWSZE (liniowość), ale 64% = 1 − 0,95²⁰ wymaga
             # NIEZALEŻNYCH odrzuceń — na tych samych danych jest nieuzasadnione.
             # Bezwarunkowe „64%” (samo prawdopodobieństwo) nie dostaje już grupy 5.
             evaluator=must_have([
                 ["1", "jedno", "jednego", "jedną", "jedna",
                  "20 × 0,05", "20 * 0,05", "20·0,05"],
                 ["0,05", "5%", "pięć procent"],
                 ["korekt", "bonferroni", "holm", "fdr", "benjamini", "fałszyw", "falszyw",
                  "rodzin", "rodziny", "wielokrotn", "wielokrotnego", "liczba testów", "liczby testów"],
                 ["liniowoś", "liniowos", "suma prawdopodobieństw", "suma prawdopodobienstw",
                  "suma wartości oczekiwanych", "suma wartosci oczekiwanych",
                  "bez względu na", "bez wzgledu na", "nie wymaga",
                  "przy dowolnej", "nawet przy zależnych", "nawet przy zaleznych",
                  "też gdy zależne", "tez gdy zalezne", "zawsze wynosi 1", "zawsze 1"],
                 ["niezależn", "niezalezn", "przy założeniu", "przy zalozeniu",
                  "gdyby", "zakładając", "zakladajac", "warunki", "union bound",
                  "nierówność Boole", "nierownosc Boole", "nie wyznacza", "nie wynika",
                  "górne oszacowanie", "gorne oszacowanie", "ostrożnie", "ostroznie",
                  "zależne", "zalezne"],
             ]),
             solution=(
                 "Przy BRAKU jakiegokolwiek prawdziwego efektu każde z 20 testów ma 5% szans na "
                 "wynik „istotny” z czystego przypadku, więc OCZEKIWANA liczba fałszywych "
                 "trafień to 20 × 0,05 = 1 — z LINIOWOŚCI wartości oczekiwanej (suma "
                 "prawdopodobieństw), więc to 1 działa przy dowolnej zależności, także na tych "
                 "samych danych. Natomiast szansa na co najmniej jedno fałszywe trafienie "
                 "1 − 0,95²⁰ ≈ 0,64, czyli 64%, zachodzi TYLKO PRZY NIEZALEŻNYCH odrzuceniach; "
                 "na wspólnych danych odrzucenia są zależne i dokładne ryzyko rodzinne jest "
                 "nieznane (identyczne odrzucenia dałyby 5%, a nierówność Boole'a daje tylko "
                 "trywialne ograniczenie górne). "
                 "Dlatego dwa wyniki na dwadzieścia nie są dowodem dwóch zależności. Rozwiązanie: "
                 "KOREKTA na WIELOKROTNE testowanie — Bonferroni dzieli próg przez liczbę "
                 "testów (0,05 / 20 = 0,0025), HOLM robi to stopniowo i jest mniej konserwatywny, "
                 "FDR (Benjamini–Hochberg) kontroluje odsetek FAŁSZYWYCH odkryć i sprawdza się "
                 "przy wielu testach. KOREKTA musi objąć CAŁĄ RODZINĘ testów, czyli wszystkie "
                 "hipotezy sprawdzane na tym samym zbiorze — nie tylko te, które opisano w "
                 "raporcie. Dodatkowo: wyniki „istotne” trzeba zgłaszać wszystkie, nie tylko "
                 "udane, bo inaczej mamy publikowanie wybranych. Praktyczny wniosek: przy "
                 "eksploracji wielu hipotez wynik pojedynczy jest wskazówką do POTWIERDZENIA na "
                 "nowych danych, a nie odkryciem."
             ),
             expect="Oczekiwane 1 fałszywe trafienie (20 × 0,05, z liniowości — przy dowolnej "
                    "zależności); 64% szans na jakiekolwiek tylko przy niezależnych odrzuceniach; "
                    "potrzebna korekta (Bonferroni/Holm/FDR) dla całej rodziny testów."),

        # ═════════════════════════════════════════════════ PRAWDOPODOBIEŃSTWO ══
        Task(key="prawd-u-warunkowanie-na-sumie", domain="prawdopodobienstwo",
             difficulty=5,
             title="Prawdopodobieństwo: dwa rzuty i ta sama suma (U)",
             prompt=(
                 "Rzucasz niezależnie dwiema uczciwymi sześciennymi kostkami. Wiadomo, że suma oczek wynosi 8. "
                 "Student twierdzi, że prawdopodobieństwo trójki na pierwszej kostce wynosi 1/6, bo rzuty są "
                 "niezależne. Oceń twierdzenie, podaj prawdopodobieństwo i uzasadnij wynik."
             ),
             max_tokens=1050,
             evaluator=accept_latex_fraction(_conditional_dice),
             solution=(
                 "Poprawna odpowiedź to 1/5, a nie 1/6. Rzuty są niezależne, ale WARUNKOWANIE "
                 "na SUMIE wiąże je ze sobą: informacja „suma = 8” zmienia rozkład pierwszej "
                 "kostki. Par dających sumę 8 jest PIĘĆ: (2, 6), (3, 5), (4, 4), (5, 3), (6, 2). "
                 "Par z pierwszą kostką równą 3 jest tylko jedna: (3, 5). Stąd 1 / 5 = 0,2 — "
                 "uwaga, bo w rachunkach pojawiają się trzy różne liczby: 5/36 to "
                 "prawdopodobieństwo zdarzenia warunkującego (suma = 8) względem WSZYSTKICH 36 "
                 "par, 1/36 to P(pierwsza = 3 ORAZ suma = 8), a 1/5 to WARUNKOWE "
                 "prawdopodobieństwo przy założeniu sumy. Poprawnie: "
                 "P(pierwsza = 3 | suma = 8) = (1/36) / (5/36) = 1/5 = 0,2, czyli WIĘCEJ niż "
                 "1/6 ≈ 0,167. Intuicja: wiedząc, że suma jest 8, wiemy, że pierwsza kostka "
                 "nie może być 1 (bo wtedy druga musiałaby być 7), więc każdy z pięciu "
                 "pozostałych wyników jest „bardziej prawdopodobny”. Wniosek ogólny: "
                 "niezależność rzutów nie oznacza, że WARUNKOWANIE na zdarzeniu złożonym nic "
                 "nie zmienia — wzór P(A|B) = P(A) zachodzi tylko dla zdarzeń niezależnych, a "
                 "„suma = 8” zależy od obu rzutów naraz."
             ),
             expect="1/5 (pięć par dających 8), nie 1/6; warunkowanie na sumie wiąże rzuty mimo "
                    "niezależności."),

        # ══════════════════════════════════════════════════════════════ MACIERZE ══
        Task(key="mac-u-wartosci-wlasne-potegi", domain="macierze",
             difficulty=5,
             title="Macierze: wartości własne macierzy podniesionej do potęgi (U)",
             prompt=(
                 "Macierz A ma wartości własne 2 i 3. Student twierdzi, że wartości własne A⁵ "
                 "wynoszą 2⁵ i 3⁵, a jego kolega, że „trzeba policzyć A⁵ i dopiero wtedy”. "
                 "Rozstrzygnij i wyjaśnij, co dzieje się z wektorami własnymi."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["32", "243", "2^n", "λ^n", "lambda^n"],
                 ["ten sam", "te same", "nie zmieniaj", "nie zmieniają", "bez zmian", "pozostaj"],
                 ["nie trzeba liczyć", "nie trzeba liczyc", "bez liczenia", "p·d⁵", "p d5"],
                 ["a·v", "av", "λ", "lambda"],
                 ["diagonalizacj", "diagonaliz", "podob", "bazie własnej", "bazie wlasnej"],
             ]),
             solution=(
                 "Rację ma pierwszy: wartości własne A⁵ to 2⁵ = 32 i 3⁵ = 243. Wynika to wprost "
                 "z definicji: jeśli A·v = λ·v, to A²·v = A·(λ·v) = λ·(A·v) = λ²·v, i przez "
                 "indukcję A^n·v = λ^n·v. Wniosek: WEKTORY WŁASNE pozostają TE SAME, a wartości "
                 "własne podnoszą się do potęgi. Nie trzeba więc liczyć A⁵ — wystarczy "
                 "podnieść dwie liczby, oczywiście pod warunkiem, że macierz jest "
                 "DIAGONALIZOWALNA (ma pełny zestaw liniowo niezależnych wektorów własnych). "
                 "Wtedy A = P·D·P⁻¹, gdzie D jest diagonalna, i A⁵ = P·D⁵·P⁻¹ — potęgowanie "
                 "macierzy sprowadza się do potęgowania przekątnej, co jest tą samą sztuczką co "
                 "szybkie potęgowanie macierzy Fibonacciego. Uwaga na pułapkę: przy "
                 "wartościach wielokrotnych i macierzy NIE diagonalizowalnej (np. [[λ, 1], "
                 "[0, λ]]) wartości własne nadal podnoszą się do potęgi, ale wektory własne "
                 "przestają wystarczać do opisania macierzy — pojawia się postać Jordana i "
                 "dodatkowe składniki. Zasada: potęgi macierzy licz przez widmo, gdy macierz "
                 "jest diagonalizowalna; w przeciwnym razie trzeba rozkładu Jordana."
             ),
             expect="Wartości własne 32 i 243, wektory własne bez zmian (A^n·v = λ^n·v); działa "
                    "przy diagonalizowalnej macierzy."),

        # ═══════════════════════════════════════════════════════════════════ C ══
        Task(key="c-u-wskaznik-na-wskaznik", domain="c",
             difficulty=5,
             title="C: funkcja nie zmienia wskaźnika wołającego (U)",
             prompt=(
                 "Funkcja `void alokuj(char **p) { p = malloc(10); }` wywołana jako "
                 "`alokuj(&bufor)` nie zmienia `bufor` — zostaje NULL. Wersja z `*p = malloc(10)` "
                 "działa. Wyjaśnij różnicę i powiedz, w jakim przypadku nawet druga wersja "
                 "będzie miała ten sam problem."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["kopia", "kopię", "kopi", "lokaln", "własn", "wlasn"],
                 ["adres", "wartość wskaźnika", "wartosc wskaznika", "zmienna lokalna"],
                 ["dereferencj", "wyłuskan", "wyluskan", "gwiazdk"],
                 ["poziom", "pośrednictw", "posrednictw", "o poziom wyżej", "poziom wyżej"],
                 ["adres wskaźnika", "wskaźnik do wskaźnika", "wskaznik do wskaznika", "&bufor"],
             ]),
             solution=(
                 "Parametr `char **p` jest przekazywany PRZEZ WARTOŚĆ — funkcja dostaje KOPIĘ "
                 "wskaźnika. Przypisanie `p = malloc(10)` zmienia tylko tę LOKALNĄ KOPIĘ; "
                 "zmienna `bufor` w wołającym nadal wskazuje to, co wcześniej (NULL). Żeby "
                 "zmienić wartość WSKAŹNIKA wołającego, trzeba pisać POD ADRES, który przyszedł: "
                 "`*p = malloc(10)` — operator GWIAZDKI (dereferencja) sięga do zmiennej "
                 "wskazywanej przez `&bufor` i tam zapisuje nowy wskaźnik. Wersja działająca "
                 "poprawnie wymaga, by wołający przekazał `&bufor` (ADRES WSKAŹNIKA) — stąd dwa "
                 "POZIOMY pośrednictwa. Przypadek, w którym nawet `*p = malloc(10)` zawodzi: "
                 "gdy wołający przekaże wskaźnik do zmiennej, która już nie istnieje (np. adres "
                 "zmiennej lokalnej innej funkcji po jej powrocie) — to ta sama pułapka co "
                 "zwracanie adresu zmiennej lokalnej. Drugi przypadek: gdy `p` samo jest NULL "
                 "(nie sprawdzono), dereferencja `*p` to natychmiastowe naruszenie pamięci. "
                 "Trzeci, praktyczny: gdy użyje się `char *p` i alokacji wewnątrz, wołający nie "
                 "ma jak odebrać wskaźnika — stąd konwencja, że funkcja ZWRACA wskaźnik "
                 "(`char *alokuj(void)`), zamiast modyfikować parametr. Reguła: w C nie ma "
                 "przekazywania przez referencję — jest tylko wartość, więc każda zmiana "
                 "wymaga wskaźnika o poziom wyżej."
             ),
             expect="Parametr to kopia wskaźnika; zmieniać trzeba przez *p (dereferencja). "
                    "Zawodzi przy nieistniejącej zmiennej, NULL i braku drugiego poziomu."),

        # ═════════════════════════════════════════════════════════════════ C++ ══
        Task(key="cpp-u-wyjatek-w-destruktorze", domain="cpp",
             difficulty=5,
             title="C++: wyjątek w destruktorze podczas odwracania stosu (U)",
             prompt=(
                 "Klasa w destruktorze wykonuje operację, która może rzucić wyjątek. Program "
                 "działa, dopóki wyjątek leci z normalnego kodu; gdy jednak obiekt jest "
                 "niszczony W TRAKCIE odwracania stosu przy innym wyjątku, proces kończy się "
                 "natychmiast. Wyjaśnij, dlaczego tak się dzieje, i podaj poprawkę."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["terminate", "std::terminate", "abort", "zakończeniu", "zakonczeniu", "koniec procesu"],
                 ["dwa wyjątki", "dwóch wyjątków", "drugi wyjątek", "drugiego wyjątku", "podwójn",
                  "podwojn"],
                 ["odwracani", "odwracan", "unwinding", "stosu", "stos"],
                 ["noexcept", "nie rzuca", "nie rzucać", "nie rzucac", "zakaz", "nie wolno rzucać"],
                 ["try", "catch", "połyk", "polyk", "złap", "zlap", "swallow"],
             ]),
             solution=(
                 "Dwie ODRĘBNE reguły kończą się tak samo. (1) Destruktory są domyślnie "
                 "NOEXCEPT: UCIECZKA wyjątku z funkcji NOEXCEPT woła std::TERMINATE (natychmiastowe "
                 "ZAKOŃCZENIE procesu) — NAWET GDY żaden inny wyjątek nie leci. Błąd „działa w "
                 "testach” tylko wtedy, gdy rzucający destruktor nie jest oznaczony noexcept "
                 "albo wyjątek zostaje złapany wyżej PRZED ucieczką z destruktora. (2) Gdy obiekt "
                 "jest niszczony W TRAKCIE ODWRACANIA STOSU (unwinding) przy innym wyjątku, "
                 "DRUGI wyjątek (DRUGIEGO wyjątku) z destruktora daje programowi DWA WYJĄTKI "
                 "(DWÓCH WYJĄTKÓW, PODWÓJNY problem) naraz — standard wymaga wywołania "
                 "std::TERMINATE, bez szansy na obsługę. Poprawka: destruktor NIE MOŻE RZUCAĆ "
                 "(NIE WOLNO RZUCAĆ, ZAKAZ; destruktor NIE RZUCA) — wszystkie operacje w nim "
                 "muszą być NOEXCEPT albo owinięte w `try`/`catch` z ZŁAPANIEM i ZALOGOWANIEM "
                 "(„POŁKNIĘCIEM”) wyjątku. Jeśli operacja naprawdę może zawieść, jej miejsce nie "
                 "jest w destruktorze: trzeba wystawić jawną metodę `close()`/`commit()`, którą "
                 "wołający wywoła i obsłuży, a destruktor traktować jako zabezpieczenie "
                 "awaryjne. Wzorzec: zasoby zwalniane w destruktorze powinny być zwalniane "
                 "bezwarunkowo (RAII), a operacje biznesowe — jawnie. Dodatkowo warto oznaczać "
                 "destruktory `noexcept` świadomie, bo to dokumentuje kontrakt i pozwala "
                 "kompilatorowi wykryć naruszenie."
             ),
             expect="Dwa wyjątki naraz → std::terminate. Destruktor nie może rzucać: noexcept, "
                    "try/catch w środku, jawna metoda zamykająca."),

        # ══════════════════════════════════════════════════════════════ PYTHON ══
        Task(key="py-u-rekurencja-i-limit-glebokosci", domain="python",
             difficulty=5,
             title="Python: rekurencja z pamięcią i limit głębokości (U)",
             prompt=(
                 "Funkcja rekurencyjna z memoizacją liczy ciąg do n = 5000. Działa dla n = 900, "
                 "a dla 5000 kończy się `RecursionError`, choć liczba unikalnych podproblemów "
                 "jest mała (kilka tysięcy) i memoizacja działa. Wyjaśnij, dlaczego pamięć "
                 "wyników nie pomaga, i podaj dwie poprawki."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["głębokoś", "glebokos", "głębok", "glebok", "stosu", "stos"],
                 ["1000", "tysiąc", "tysiac", "set_sys", "setrecursionlimit"],
                 ["memoizacj", "memo", "pamięć wyników", "pamiec wynikow", "cache", "wynik"],
                 ["nie skraca", "nie zmniejsza", "nie zmienia", "nadal", "ta sama liczba wywołań",
                  "liczba wywołań", "liczbe wywolan"],
                 ["iteracyjn", "pętl", "petl", "while", "for ", "jawnego stosu", "jawnego stosu"],
             ]),
             solution=(
                 "MEMOIZACJA skraca CZAS — nie powtarza obliczeń — ale NIE skraca ŁAŃCUCHA "
                 "WYWOŁAŃ. Funkcja nadal wywołuje się rekurencyjnie w dół do przypadku "
                 "bazowego, więc GŁĘBOKOŚĆ stosu rośnie liniowo z n, niezależnie od tego, ile "
                 "wyników jest w CACHE. Python ma domyślny LIMIT około 1000 ramek "
                 "(RecursionError), stąd działa do 900 i pada przy 5000. Poprawki: (1) "
                 "przepisać na ITERACJĘ (pętla, `while`, `for`) — dla ciągów jednowymiarowych "
                 "to zwykle trywialne i eliminuje problem całkowicie; (2) jeśli rekurencja jest "
                 "naturalna (drzewa, graf), użyć WŁASNEGO JAWNEGO STOSU — lista zadań do "
                 "przetworzenia — która żyje na stercie, a nie na stosie wywołań; (3) "
                 "`sys.setrecursionlimit(...)` podnosi limit, ale to obejście: przy zbyt dużym "
                 "limicie proces może się wysypać na przepełnieniu stosu systemowego, bo ramki "
                 "Pythona i C nakładają się. Wersja (3) bywa potrzebna w algorytmach "
                 "rekurencyjnych w głąb, ale bezpieczniej połączyć ją z (2). Reguła: "
                 "memoizacja to optymalizacja CZASU, a głębokość stosu to osobny wymiar — "
                 "trzeba je leczyć osobno."
             ),
             expect="Memoizacja nie zmniejsza głębokości stosu; limit ~1000. Iteracja lub jawny "
                    "stos, setrecursionlimit tylko jako obejście."),

        # ══════════════════════════════════════════════════════════════════ ML ══
        Task(key="ml-u-niezbalansowane-klasy", domain="ml",
             difficulty=5, tags=["statyczna"],
             title="ML: 99% dokładności i bezużyteczny model (U)",
             prompt=(
                 "Model wykrywający oszustwa ma dokładność 99% na zbiorze, w którym 1% transakcji "
                 "to oszustwa. Zespół jest zadowolony. Oceń ten wynik, policz, ile daje model "
                 "„zawsze mów NIE”, i wyjaśnij, jakiej miary użyć zamiast dokładności."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["99%", "99%", "0,99", "taką samą", "taka sama", "tyle samo"],
                 ["nic nie robi", "nie robi nic", "zawsze", "wszystko na", "wszystkie jako",
                  "trywialn"],
                 ["precyzj", "precyzji", "czułoś", "czulos", "recall", "przywołani", "przywolani"],
                 ["fałszyw", "falszyw", "false positive", "błędnie oznacz", "blednie oznacz"],
                 ["auc", "pr", "krzywa", "f1", "macierz pomyłek", "macierz pomylek"],
             ]),
             solution=(
                 "Model o dokładności 99% jest tu BEZUŻYTECZNY albo niewiele lepszy: klasyczny "
                 "model „zawsze mów NIE” (niczego nie wykrywa) też ma 99% DOKŁADNOŚCI, bo 99% "
                 "transakcji jest legalnych. Dokładność miesza oba typy błędów i przy "
                 "niezbalansowaniu nagradza ignorowanie rzadkiej klasy. Potrzebne miary: "
                 "PREcyzja (ile z oznaczonych jest naprawdę oszustwami), CZUŁOŚĆ / RECALL (ile "
                 "oszustw złapano), ich kombinacja (F1), a przede wszystkim krzywa PRECYZJA–"
                 "CZUŁOŚĆ (PR) i macierz POMYŁEK z konkretnymi kosztami. Praktycznie: przy 1% "
                 "oszustw model oznaczający 100 transakcji, z których 50 to oszustwa, ma "
                 "precyzję 50% i czułość 50% — i to jest realna informacja. Trzeba też "
                 "zdecydować, który błąd jest droższy: FAŁSZYWY alarm blokuje uczciwego klienta, "
                 "a przeoczenie kosztuje stratę; próg decyzyjny wynika z KOSZTÓW, nie z "
                 "dokładności. Dodatkowo: przy takim niezbalansowaniu zbioru trzeba używać "
                 "straty ważonej, resamplingu albo modeli z hierarchią, a AUC ROC bywa "
                 "optymistyczne — lepsza jest AUC PR. Zasada: dokładność jest poprawną miarą "
                 "tylko przy zbalansowanych klasach i równych kosztach błędów."
             ),
             expect="Trywialny model „zawsze NIE” też ma 99%; trzeba precyzji, czułości, macierzy "
                    "pomyłek i krzywej PR, decyzja wg kosztów."),

        # ════════════════════════════════════════════════════════════ POSTGRESQL ══
        Task(key="postgres-u-kolejnosc-kolumn-w-indeksie", domain="postgres",
             difficulty=5,
             title="PostgreSQL: indeks jest, a zajętość tabeli rośnie (U)",
             prompt=(
                 "Tabela ma indeks złożony na (status, data_utworzenia). Zapytanie filtruje po "
                 "samej `data_utworzenia` z zakresem i nie używa indeksu; pełny skan trwa coraz "
                 "dłużej, bo tabela rośnie. Zespół chce dodać drugi, identyczny indeks, tylko z "
                 "odwróconą kolejnością kolumn. Oceń ten pomysł i podaj lepsze rozwiązanie."
             ),
             max_tokens=1050,
             evaluator=reject_specific_claim(must_have([
                 ["pierwsz", "lewa", "lewy", "prefiks"],
                 ["może filtrować", "moze filtrowac", "może korzystać", "moze korzystac", "możliw", "mozliw", "pełn", "peln", "skip scan"],
                 ["drzew", "b-tree", "btree", "posortowan"],
                 ["dwa indeks", "dwóch indeks", "drog", "koszt zapisu", "koszty zapisu", "kosztem zapisu"],
                 ["częściow", "czesciow", "jeden indeks", "przeprojekt", "kolejnoś", "explain"],
             ]), [r"nie moze skorzystac z indeksu", r"indeks dziala tylko po lewym prefiksie"]),
             solution=(
                 "B-tree jest uporządkowane najpierw po pierwszej kolumnie. Lewy prefiks "
                 "wpływa na wydajność, nie na samą możliwość użycia: indeks (status, data_utworzenia) "
                 "może filtrować po samej dacie, ale może wymagać pełnego skanu indeksu, "
                 "a planista może wybrać skan tabeli. W PostgreSQL 18 możliwy jest skip scan, "
                 "jeśli jest opłacalny. Drugi indeks zwiększa koszty zapisu i zajmuje miejsce; "
                 "warto rozważyć jeden indeks na dacie lub zmianę kolejności kolumn zależnie "
                 "od pozostałych zapytań. Sprawdź selektywność, statystyki i EXPLAIN."
             ),
             expect="Lewy prefiks wpływa na efektywność B-tree, nie na samą możliwość użycia; dobór indeksu sprawdzić przez EXPLAIN."),

        # ═════════════════════════════════════════════════ ENTITY FRAMEWORK ══
        Task(key="ef-u-projekcja-z-podzapytaniem", domain="entityframework",
             difficulty=5, tags=["statyczna"],
             title="EF Core: 1 zapytanie w kodzie, 5000 w logu (U)",
             prompt=(
                 "Kod pobiera listę zamówień z `Select` do DTO, w którym jedno pole liczy "
                 "`z.Pozycje.Count()`. W SQL Profiler widać jedno zapytanie na listę i POTEM "
                 "5000 osobnych zapytań o liczbę pozycji. Zespół twierdzi, że „projekcja "
                 "powinna wszystko załatwić”. Wyjaśnij mechanizm i podaj poprawkę."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["n+1", "n + 1", "n plus jeden", "n+ 1"],
                 ["wyliczan", "wyliczan", "materializ", "w pamięci", "w pamieci", "klient"],
                 ["count()", "count", "podzapytani", "podzapytanie", "skorelowan"],
                 ["nie da się przetłumacz", "nie da sie przetlumacz", "nie tłumaczy", "nie tlumaczy",
                  "nie może przetłumacz", "nie moze przetlumacz", "func", "metod"],
                 ["asnotracking", "include", "grupow", "join", "złączeni", "zlaczeni", "agregacj"],
             ]),
             solution=(
                 "To N+1 ukryte w środku projekcji. `z.Pozycje.Count()` w LINQ-to-Objects "
                 "wygląda niewinnie, ale jeśli EF nie potrafi PRZETŁUMACZYĆ tego wyrażenia na "
                 "SQL — bo trafiło na metodę, której nie zna, albo na kolekcję już "
                 "ZMATERIALIZOWANĄ — to projekcja wykonuje się W PAMIĘCI (po stronie KLIENTA) i "
                 "wtedy każde `Count()` na nawigacji ładuje kolekcję osobnym zapytaniem: 1 "
                 "zapytanie na listę + N zapytań o liczby = N+1. Projekcja nie gwarantuje "
                 "tłumaczenia na SQL; gwarantuje je tylko to, że całe wyrażenie jest "
                 "obsługiwane przez providera. Poprawki: (1) wymusić tłumaczenie — użyć "
                 "`z.Pozycje.Count` bez nawiasów (właściwość, nie metoda) albo jawnego "
                 "ZŁĄCZENIA z GRUPOWANIEM i agregacją, żeby liczba przyszła jako kolumna w "
                 "jednym zapytaniu; (2) zamiast liczenia na nawigacji zrobić podzapytanie "
                 "skorelowane w `Select` (EF potrafi je przetłumaczyć na `(SELECT COUNT(*) ...)`); "
                 "(3) sprawdzić, czy nie ma `AsEnumerable`/`ToList` w środku łańcucha — one "
                 "kończą tłumaczenie; (4) używać `Include` tylko tam, gdzie naprawdę potrzebne, "
                 "i `AsNoTracking` do odczytu. Diagnostyka: włączyć logowanie SQL i policzyć "
                 "zapytania; N+1 zawsze wygląda jak jedna instrukcja w kodzie i tysiące w logu."
             ),
             expect="Count() w projekcji wykonuje się w pamięci → N+1. Tłumaczalne wyrażenie, "
                    "grupowanie/join albo skorelowane podzapytanie."),

        # ═════════════════════════════════════════════════════════ WNIOSKOWANIE ══
        Task(key="wniosk-u-regula-prawdziwa-ale-niespojna", domain="wnioskowanie",
             difficulty=5,
             title="Wnioskowanie: reguła prawdziwa, która przeczy danym (U)",
             prompt=(
                 "Zbiór faktów: „Każdy pracownik ma przełożonego”. „Jeśli ktoś ma przełożonego, "
                 "to nie jest prezesem”. Z tego wynika, że „prezes nie jest pracownikiem”. "
                 "W firmie prezes JEST pracownikiem i nie ma przełożonego. Oceń, gdzie jest "
                 "błąd — w logice czy w założeniach."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["przesłank", "przeslank", "fakt", "zbiór faktów", "zbior faktow"],
                 ["logika poprawna", "wnioskowanie poprawne", "wnioskowanie jest poprawne",
                  "formalnie"],
                 ["sprzeczn", "sprzecznoś", "sprzeczny", "niespójn", "niespojn"],
                 ["prezes", "wyjątek", "wyjatek"],
                 ["odrzuc", "odrzuć", "odrzucenie", "zmieni", "popraw", "usun", "dodać wyjątek",
                  "dodac wyjatek"],
             ]),
             solution=(
                 "WNIOSKOWANIE jest poprawne, a problem jest w PRZESŁANKACH — zbiór FAKTÓW jest "
                 "SPRZECZNY. Z „każdy pracownik ma przełożonego” i „kto ma przełożonego, nie "
                 "jest prezesem” rzeczywiście WY-NI-KA, że prezes nie jest pracownikiem (modus "
                 "ponens na obu przesłankach). Ale firma mówi: prezes JEST pracownikiem i NIE MA "
                 "przełożonego. Zestaw: (a) każdy pracownik ma przełożonego, (b) prezes jest "
                 "pracownikiem → prezes ma przełożonego; (c) prezes nie ma przełożonego. (b) i "
                 "(c) są sprzeczne. Formalnie: ze sprzecznego zbioru przesłanek wynika "
                 "WSZYSTKO (ex falso quodlibet), więc „prezes nie jest pracownikiem” jest "
                 "prawdą wynikającą z fałszywych założeń — ale nie informacją o świecie. Co "
                 "zrobić: nie „naprawiać logiki”, tylko ODRZUCIĆ albo ZMIENIĆ przesłankę, która "
                 "nie odpowiada rzeczywistości. Zwykle jest to pierwsza: „każdy pracownik ma "
                 "przełożonego” nie jest regułą absolutną — wystarczy „każdy pracownik POZA "
                 "prezesem ma przełożonego” i cały zbiór staje się spójny, a wniosek znika. "
                 "Praktyczna reguła: gdy poprawny logicznie wniosek przeczy rzeczywistości, "
                 "błąd jest w założeniach — a nie w logice, której nie da się „poprawić”, żeby "
                 "uratować błędne dane."
             ),
             expect="Wnioskowanie poprawne, przesłanki sprzeczne; trzeba zmienić regułę (wyjątek "
                    "dla prezesa), nie logikę."),

        # ════════════════════════════════════════════════════════════════ BŁĘDY ══
        Task(key="bledy-u-usuniecie-cache-pogarsza", domain="bledy",
             difficulty=5,
             title="Błędy: „zbędny” cache wyłączony i serwer pada (U)",
             prompt=(
                 "Aby uprościć system, zespół wyłączył warstwę cache’u, uznając ją za zbędne "
                 "optymalizacje. Natychmiast po wdrożeniu baza osiągnęła 100% CPU, a czasy "
                 "odpowiedzi wzrosły stukrotnie. Na środowisku testowym wszystko działało. "
                 "Wyjaśnij oba zjawiska i podaj, jak należało to sprawdzić."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["cache", "pamięci podręcznej", "pamieci podrecznej", "bufor"],
                 ["chroni", "osłon", "oslon", "odbiorc", "odciąż", "filtr", "absor"],
                 ["trafien", "trafien", "hit", "współczynnik", "wspolczynnik"],
                 ["ruch", "obciążeni", "obciazeni", "skala", "wolumen", "produkcyjn"],
                 ["profil", "obserwowaln", "metryk", "monitorow", "eksperyment", "kanarkow",
                  "kanark"],
             ]),
             solution=(
                 "Dwa zjawiska naraz. (1) Cache nie był „zbędną optymalizacją”, tylko "
                 "OSŁONĄ bazy: przy wysokim WSPÓŁCZYNNIKU TRAFIEŃ (hit rate) 95% ruchu nie "
                 "docierał do bazy wcale. Po wyłączeniu CAŁY ruch spadł na bazę naraz — stąd "
                 "100% CPU i stukrotny wzrost czasów, bo kolejka zapytań rosła szybciej niż "
                 "baza mogła je obsłużyć. (2) Środowisko testowe niczego nie wykazało, bo miało "
                 "inny WOLUMEN i inny RUCH — na małych danych każde zapytanie jest szybkie, a "
                 "baza ma zapas mocy; dopiero PRODUKCYJNA SKALA odsłania, że cache robił pracę "
                 "za bazę. Jak należało sprawdzić: (1) zmierzyć WSPÓŁCZYNNIK TRAFIEŃ i koszt "
                 "bazy przy zerowym cache — to nie jest „zbędne”, jeśli chroni przed "
                 "przeciążeniem; (2) przeprowadzić eksperyment na PRODUKCJI w małej skali: "
                 "wyłączyć cache dla 1% ruchu (kanarkowe/eksperyment A/B) i porównać obciążenie "
                 "bazy; (3) zrobić test obciążeniowy w skali zbliżonej do produkcji; (4) "
                 "patrzeć na OBSERWOWALNOŚĆ i METRYKI przed i po, a nie na „działa lokalnie”. "
                 "Reguła: w systemach z pamięcią podręczną nie mierzy się „czy działa”, tylko "
                 "„ile ruchu dociera do źródła”; usuwanie warstwy, która chroni zasób o "
                 "skończonej przepustowości, zawsze kończy się przeciążeniem."
             ),
             expect="Cache chronił bazę (95% trafień); testy miały inny wolumen. Potrzebny "
                    "eksperyment kanarkowy, profil obciążenia i metryki trafień."),

        # ═════════════════════════════════════════════════════════════ ANOMALIE ══
        Task(key="anom-u-dane-ktorych-nikt-nie-zmierzyl", domain="anomalie",
             difficulty=5,
             title="Anomalie: awaria w danych, której nikt nie mierzył (U)",
             prompt=(
                 "Zespół monitoruje 40 metryk i żadna nie wyszła poza normę, a klienci masowo "
                 "zgłaszają, że nie widzą swoich zamówień. System nie ma metryki „zamówienie "
                 "widoczne dla klienta”. Jak podejść do problemu, żeby znaleźć przyczynę, i "
                 "dlaczego brak anomalii nie jest dowodem zdrowia?"
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["nie mierzy", "nie mierzony", "nie ma metryki", "brak metryki", "poza zasięgiem",
                  "ślepa plam", "slepa plam"],
                 ["z zewnątrz", "zewnętrzn", "zewnetrzn", "klienta", "użytkownika", "syntetyczn"],
                 ["end-to-end", "end to end", "cała ścieżk", "cala sciezk", "przepływ", "przeplyw"],
                 ["złot", "zlot", "canary", "sonda", "black box", "czarną skrzynk"],
                 ["uważ", "domysł", "hipotez", "najpierw", "zmierzyć", "zmierzyc", "dodać metrykę",
                  "dodac metryke"],
             ]),
             solution=(
                 "Brak anomalii oznacza tylko, że nic nie wyszło poza zasięg TEGO, co mierzysz "
                 "— a objaw dotyczy rzeczy, której NIE MA METRYKI (widoczność zamówienia u "
                 "klienta). Metryki wewnętrzne (CPU, baza, kolejki) patrzą na zasoby, nie na "
                 "PRZEPŁYW end-to-end z perspektywy klienta; awaria może być „cicha”: dane "
                 "zapisane, ale nie odczytane, filtr, uprawnienia, cache zwracający pustą listę. "
                 "Podejście: (1) zacząć od objawu i iść Z ZEWNĄTRZ do środka — sprawdzić to, co "
                 "widzi KLIENT (odpytać API jak klient, zalogować się jak użytkownik), a nie to, "
                 "co pokazują dashboardy; (2) odtworzyć ścieżkę end-to-end dla konkretnego, "
                 "zgłoszonego przypadku i zobaczyć, na którym etapie dane znikają (zapis, "
                 "odczyt, autoryzacja, odpowiedź); (3) dodać brakującą obserwację — test "
                 "SYNTETYCZNY (ZŁOTY SYGNAŁ, sonda, canary co minutę sprawdzająca, czy "
                 "zamówienie jest widoczne) — bo monitorowanie powinno mierzyć CEL, a nie tylko "
                 "składniki; (4) hipotezy stawiać po zebraniu danych, nie zamiast. Wniosek "
                 "ogólny: monitoring pokrywa to, co przewidzieliśmy, a awarie zdarzają się w "
                 "tym, czego nie przewidzieliśmy — dlatego potrzebne są testy z perspektywy "
                 "użytkownika i metryki celów (SLO), obok metryk zasobów."
             ),
             expect="Objaw poza zakresem metryk; badać z zewnątrz (jak klient), ścieżkę "
                    "end-to-end i dodać sondę syntetyczną; brak anomalii ≠ zdrowie."),

        # ═══════════════════════════════════════════════════════════════ WZORCE ══
        Task(key="wzorce-u-dekorator-zmienia-semantyke", domain="wzorce",
             difficulty=5,
             title="Wzorce: dekorator, który zmienił umowę (U)",
             prompt=(
                 "Do serwisu dodano dekorator cache’ujący wyniki. Testy jednostkowe przechodzą, "
                 "ale w produkcji pojawiły się błędy: część wywołań zwraca dane innego "
                 "użytkownika, a jedna metoda, która miała zwracać świeże dane, zwraca "
                 "nieaktualne. Wyjaśnij, jaki obowiązek dekoratora został złamany, i podaj dwie "
                 "poprawki."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["przezroczyst", "przezroczyst", "transparentn", "zachowuje umow", "ta sama umowa",
                  "kontrakt"],
                 ["argument", "klucz", "argumentów", "argumentow", "parametr"],
                 ["użytkownik", "uzytkownik", "kontekst", "tożsamoś", "tozsamos", "sesj"],
                 ["śwież", "swiez", "aktualn", "nie cache", "nie keszuj", "wyłącz", "wylacz"],
                 ["klucz", "klucz obejm", "kluczu", "rozszerz klucz", "rozszerz klucz"],
             ]),
             solution=(
                 "Dekorator MA BYĆ PRZEZROCZYSTY: ma dodawać zachowanie, nie zmieniać UMOWY "
                 "metody. Złamano to w dwóch miejscach. (1) KLUCZ cache pominął część "
                 "ARGUMENTÓW albo KONTEKST wywołania — typowo identyfikator UŻYTKOWNIKA albo "
                 "sesję — więc wywołanie z innymi danymi trafiło w cudzy wpis i zwróciło dane "
                 "innego użytkownika. To nie tylko błąd, ale i problem bezpieczeństwa. (2) Metoda "
                 "miała gwarantować ŚWIEŻE dane, a dekorator nałożył na nią cache bez wyjątku — "
                 "zmienił semantykę, której wołający mieli prawo oczekiwać. Poprawki: "
                 "(1) ROZSZERZYĆ KLUCZ o wszystko, co wpływa na wynik: wszystkie argumenty, "
                 "kontekst użytkownika, uprawnienia, wersję danych; (2) oznaczyć metody, które "
                 "NIE MOGĄ być cache’owane (atrybut, interfejs, osobny serwis), albo dać im "
                 "osobną ścieżkę omijającą dekorator; (3) dodać mechanizm unieważniania i TTL, "
                 "a przy danych wrażliwych — cache per użytkownik, nie globalny. Reguła ogólna: "
                 "dekorator (proxy, cache, log, retry) musi zachować UMOWĘ: te same wejścia → "
                 "ten sam wynik i te same efekty, chyba że umowa wprost mówi inaczej. Testy "
                 "przeszły, bo sprawdzały jedno wywołanie w jednym kontekście — cache zawsze "
                 "wygląda poprawnie, dopóki nie pojawi się drugi użytkownik."
             ),
             expect="Dekorator musi być przezroczysty: klucz pomijał użytkownika/kontekst i "
                    "cache’ował metodę wymagającą świeżości. Rozszerzyć klucz i wyłączyć cache."),

        # ════════════════════════════════════════════════════════ ALGORYTMIKA ══
        Task(key="algorytmika-u-koszt-amortyzowany", domain="algorytmika",
             difficulty=5,
             title="Algorytmika: O(1) średnio, O(n) w jednym wywołaniu (U)",
             prompt=(
                 "Dodawanie do tablicy dynamicznej jest „O(1)”, ale jedno z tysięcy dodań trwa "
                 "zauważalnie długo. Student twierdzi, że „złożoność jest stała, więc skok jest "
                 "niemożliwy”. Wyjaśnij, co znaczy koszt amortyzowany, i policz, ile pracy "
                 "przypada średnio na jedno dodanie przy podwajaniu pojemności."
             ),
             max_tokens=1050,
             evaluator=partial_review(must_have([
                 ["amortyzowan", "amortyzacj", "amortized", "uśrednion", "usrednion", "łącznie",
                  "lacznie"],
                 ["najgorsz", "najgorszy", "pesymistyczn", "pojedyncz", "jedno wywołanie"],
                 ["2", "dwóch operacj", "dwóch operacji", "dwa razy", "stał"],
                 ["kopiowan", "przepis", "przeniesien", "przenoszen", "realokacj", "realokacj"],
                 ["podwojen", "podwojen", "dwukrotn", "x2", "×2", "1,2", "współczynnik"],
             ]), 'copies'),
             solution=(
                 "Koszt amortyzowany to koszt łączny serii podzielony przez liczbę operacji, "
                 "a nie gwarancja stałego kosztu każdej z nich. Przy podwojeniu pojemności "
                 "jedno dodanie może wymagać realokacji i kopiowania O(n) elementów. "
                 "Przy pojemności początkowej 1 i n dodatnich dodaniach suma kopii jest "
                 "mniejsza niż 2n, a wraz z n zapisami całkowity koszt mniejszy niż 3n. "
                 "Dla n = 5 kopie wynoszą 1 + 2 + 4 = 7, czyli nie mniej niż n; "
                 "jeśli n jest potęgą dwóch, suma kopii wynosi n - 1. "
                 "Zatem w dowolnym takim prefiksie średni koszt amortyzowany jest stały O(1), "
                 "choć pojedyncze dodanie w najgorszym przypadku kosztuje O(n)."
             ),
             expect="Amortyzowane O(1) = uśrednienie serii; pojedyncze dodanie może być O(n) przy "
                    "realokacji. Suma kopii < 2n. Najgorszy przypadek nadal O(n)."),

        # ═══════════════════════════════════════════════════════ PROBABILISTYKA ══
        Task(key="prob-u-oczekiwana-liczba-inwersji", domain="probabilistyka",
             difficulty=5,
             title="Probabilistyka: ile par w złej kolejności (U)",
             prompt=(
                 "Losowa permutacja n elementów. Student twierdzi, że „skoro średnio połowa par "
                 "jest w dobrej kolejności, to inwersji jest około n²/4”. Policz wartość "
                 "oczekiwaną liczby inwersji i wyjaśnij, skąd bierze się wynik — oraz dlaczego "
                 "nie jest to n²/4."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["n(n-1)/4", "n(n−1)/4", "n(n - 1)/4", "n·(n-1)/4"],
                 ["1/2", "połow", "polow", "jedna druga"],
                 ["złej kolejnoś", "zlej kolejnos", "zła kolejn", "zla kolejn", "odwrócon",
                  "odwrocon"],
                 ["liniowoś", "liniowos", "liniowo", "wskazówk", "wskazowk",
                  "wartość oczekiwana sumy", "wartosc oczekiwana sumy"],
                 ["n(n-1)/2", "n(n−1)/2", "nie n²/4", "nie n^2/4", "około n²/4"],
             ]),
             solution=(
                 "Poprawna odpowiedź to n(n−1)/4, a nie n²/4. Rozumowanie: w permutacji jest "
                 "n(n−1)/2 PAR elementów, a w LOSOWEJ permutacji każda PARA jest w złej "
                 "kolejności z prawdopodobieństwem 1/2 — symetria, bo oba porządki są równie "
                 "prawdopodobne. Z LINIOWOŚCI WARTOŚCI OCZEKIWANEJ (która nie wymaga "
                 "niezależności!) suma oczekiwanych wartości po parach daje "
                 "(n(n−1)/2) · (1/2) = n(n−1)/4. Dla dużych n to około n²/4 minus poprawka "
                 "liniowa — stąd pokusa, żeby napisać n²/4; różnica jest rzędu n/4, co przy "
                 "n = 100 daje 2475 wobec 2500, a przy małych n jest znacząca. Uwaga na "
                 "drugą część rozumowania studenta: zdanie „średnio połowa par jest w dobrej "
                 "kolejności” jest POPRAWNE, ale nie prowadzi do n²/4, bo liczba par to "
                 "n(n−1)/2, a nie n²/2 — mylenie liczby par z kwadratem liczby elementów to "
                 "typowy błąd kombinatoryczny. Kluczowa technika: zamiast liczyć rozkład "
                 "inwersji (skomplikowany), rozłożyć zmienną na wskaźniki po parach i użyć "
                 "liniowości — działa nawet wtedy, gdy składniki są ZALEŻNE."
             ),
             expect="E[inwersji] = n(n−1)/4 z liniowości: n(n−1)/2 par × 1/2. To nie n²/4."),
    ]
    register(zadania)
