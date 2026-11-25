"""Etap 33 — część 1: trzecie zadanie H w dwudziestu dwóch dziedzinach.

Etap 30 domknął wymóg „co najmniej DWA zadania na każdym z poziomów H, V, U
w każdej dziedzinie”. Dwa zadania to nadal mało: przy dwóch próbkach jeden
przypadkowy sukces przesuwa wynik dziedziny o 50 punktów procentowych.
Etap 33 podnosi próg do TRZECH.

Poziom H = `difficulty=3` + tag `edge` (zob. `compute_level`). Tematy dobrane
tak, żeby nie powtarzały żadnego z 270 istniejących zadań H:

  rozumowanie      — ankieta: suma > 100% to nie „niemal wszyscy”
  matematyka       — pakowanie: zaokrąglanie w górę, nie w dół
  dane             — średnia ze średnich bez wag
  programowanie    — usuwanie z listy w trakcie iteracji
  fizyka           — kWh to nie kW: jednostki energii
  statystyka       — odchylenie z n i z n−1
  prawdopodob.     — niezależne vs rozłączne
  macierze         — det(A+B) ≠ det A + det B
  c                — sizeof tablicy w funkcji
  cpp              — obcinanie obiektu (object slicing)
  python           — `is` a `==`, interned ints
  azure            — replikacja geograficzna a odczyt po przełączeniu
  gcp              — alert budżetowy nie zatrzymuje ruchu
  grpc             — domyślny limit rozmiaru komunikatu
  postgres         — NOT IN z NULL daje pusty wynik
  entityframework  — AsEnumerable przed Where
  wnioskowanie     — warunek konieczny vs wystarczający
  bledy            — retry bez idempotencji dubluje operację
  anomalie         — uśrednianie w oknie maskuje krótki skok
  wzorce           — adapter ukrywający różnicę semantyki
  algorytmika      — koszt pamięciowy rekurencji
  probabilistyka   — paradoks dwóch kopert

Zasady wpisane w plik (wnioski z etapów 29–32):
  * grupa `must_have` NIE MOŻE trafiać w słowa promptu — inaczej przepisanie
    treści zadania daje punkt (`test_no_task_scored_by_its_own_prompt`),
  * rozwiązanie MUSI zawierać słowo z każdej grupy — inaczej wzorzec < 1,00,
  * zero słów z rozwiązania w treści pytania, gdy da się ich uniknąć.
"""
from __future__ import annotations

from . import Task, register
from ._ext import has_num
from ..static_eval import must_have, reject_specific_claim


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════ ROZUMOWANIE ══
        Task(key="rozum-h-ankieta-sumuje-sie-do-105", domain="rozumowanie",
             difficulty=3, tags=["edge"],
             title="Rozumowanie: 60% + 45% = 105%, czyli „niemal wszyscy” (H)",
             prompt=(
                 "W ankiecie 60% respondentów zadeklarowało, że umie programować, a 45%, "
                 "że zna angielski. Autor raportu pisze: „razem 105%, czyli niemal wszyscy "
                 "umieją jedno albo drugie”. Co jest nie tak w tym rozumowaniu i ile "
                 "naprawdę wynosi odsetek osób z co najmniej jedną z tych umiejętności?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["część wspóln", "czesci wspoln", "nakład", "naklad", "iloczyn zbior"],
                 ["odejm", "odją", "odja"],
                 ["suma", "sumę", "sumy"],
                 ["nie da się", "nie da sie", "nie wiadomo", "brakuje", "nieznan", "trzeba znać",
                  "trzeba znac"],
                 ["między 60", "miedzy 60", "od 60 do 100", "60–100", "60-100"],
             ]),
             solution=(
                 "Błąd jest podwójny. Po pierwsze, odsetki się NIE dodają, bo te same osoby "
                 "mogą umieć obie rzeczy — ich NAKŁADANIE się liczy dwa razy. Poprawnie: "
                 "|A ∪ B| = |A| + |B| − |A ∩ B|, czyli od SUMY 60% + 45% trzeba ODJĄĆ CZĘŚĆ "
                 "WSPÓLNĄ. Po drugie — i to jest sedno — tej części wspólnej z danych NIE DA SIĘ "
                 "odczytać: raport jej nie podaje, więc nie wiadomo, ile wynosi wynik. "
                 "Wiemy tylko, że część wspólna nie może przekroczyć 45% (mniej licznego zbioru), "
                 "a przy populacji 100% musi wynosić co najmniej 5%. Stąd odsetek osób z co "
                 "najmniej jedną umiejętnością leży MIĘDZY 60 A 100 procent, i dopiero dodatkowe "
                 "pytanie w ankiecie („znasz obie?”) pozwala podać jedną liczbę. Liczba 105% "
                 "jest zresztą wewnętrznie sprzeczna: żaden odsetek osób nie przekracza 100%."
             ),
             expect="Trzeba odjąć część wspólną, a jej nie znamy: wynik leży między 60 a 100%, "
                    "105% jest niemożliwe."),

        # ═══════════════════════════════════════════════════════════ MATEMATYKA ══
        Task(key="mat-h-pakowanie-zaokraglenie-w-gore", domain="matematyka",
             difficulty=3, tags=["edge"],
             title="Matematyka: 100 osób i auta na 8 miejsc — ile aut (H)",
             prompt=(
                 "Na wyjazd jedzie 100 osób. Każde auto mieści kierowcę i 7 pasażerów, "
                 "czyli 8 osób. Kierowcy są wśród tych 100 osób. Ile aut trzeba wynająć, "
                 "żeby nikt nie został na miejscu?"
             ),
             max_tokens=700,
             evaluator=has_num(13, 0, require_leading=False),
             solution=(
                 "Poprawna odpowiedź to 13 aut. Dzielenie 100 / 8 = 12,5 daje liczbę aut "
                 "potrzebnych „statystycznie”, ale auta są całkowite: 12 aut mieści tylko 96 osób, "
                 "więc cztery osoby zostają. Zaokrąglenie musi iść W GÓRĘ (sufit, ceil), nie do "
                 "najbliższej liczby: 13 aut pomieści 104 osoby. To klasyczna pułapka ILORAZU — "
                 "dzielenie całkowite w dół (100 // 8 = 12) daje wynik, który wygląda poprawnie, "
                 "bo „mieści się” w obliczeniach, a nie w rzeczywistości. Odpowiedź 12,5 jest "
                 "błędna, bo nie można wynająć pół auta, a odpowiedź 12 oznacza, że NIE DA SIĘ "
                 "zabrać wszystkich. Uwaga na drugą pułapkę w treści: kierowcy są wśród tych 100 "
                 "osób, więc nie trzeba doliczać ich osobno — gdyby byli dodatkowi, aut byłoby 13."
             ),
             expect="13 aut — zaokrąglenie ilorazu 12,5 w górę."),

        # ════════════════════════════════════════════════════════════════ DANE ══
        Task(key="dane-h-srednia-ze-srednich-bez-wag", domain="dane",
             difficulty=3, tags=["edge"],
             title="Dane: średnia z dwóch działów liczona bez wag (H)",
             prompt=(
                 "Dział A ma 10 osób i średnią pensję 4000 zł. Dział B ma 30 osób i średnią "
                 "8000 zł. Prezes policzył średnią firmową jako (4000 + 8000) / 2 = 6000 zł. "
                 "O ile złotych się pomylił i jaka jest prawdziwa średnia?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["7000", "7 000"],
                 ["10 i 30", "10 oraz 30", "40 osób", "40 osob", "40 pracownik"],
                 ["wag", "ważon", "wazon", "liczebnoś", "liczebnos"],
                 ["zaniż", "zaniz", "niedoszac", "za mał", "za mal", "poniżej", "ponizej"],
                 ["1000", "1 000"],
             ]),
             solution=(
                 "Razem jest 40 osób. Średnia ważona to (10 × 4000 + 30 × 8000) / 40 = 7000 zł. "
                 "Prezes zaniżył wynik o 1000 zł: więcej osób pracuje w dziale "
                 "z wyższą średnią pensją."
             ),
             expect="7000 zł; wynik 6000 zł jest zaniżony o 1000 zł."),

        # ═══════════════════════════════════════════════════════ PROGRAMOWANIE ══
        Task(key="prog-h-usuwanie-z-listy-w-petli", domain="programowanie",
             difficulty=3, tags=["edge"],
             title="Programowanie: pętla po liście i usuwanie w trakcie (H)",
             prompt=(
                 "Funkcja ma usunąć z listy wszystkie liczby parzyste:\n\n"
                 "```python\n"
                 "def bez_parzystych(xs):\n"
                 "    for x in xs:\n"
                 "        if x % 2 == 0:\n"
                 "            xs.remove(x)\n"
                 "    return xs\n"
                 "```\n\n"
                 "Dla `[2, 4, 6]` wynik to `[4]`. Dla `[2, 4, 5]` wynik to `[4, 5]`. Wyjaśnij, "
                 "dlaczego element zostaje, i podaj poprawną wersję."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["indeks", "przesuwa", "przesunię", "przesuniecie", "przesunięcie"],
                 ["iterator", "iteracj"],
                 ["pomija", "pomin", "opuszcza", "przeskakuje"],
                 ["lista składana", "list comprehensions", "nową listę", "nowa liste",
                  "nowej listy", "kopia", "kopię", "kopie"],
                 ["x % 2 == 1", "x % 2", "niepodzieln", "x % 2 != 0"],
             ]),
             solution=(
                 "Element zostaje, bo usunięcie zmienia listę PODCZAS iteracji: ITERATOR trzyma "
                 "wewnętrzny INDEKS, a po `remove` wszystkie późniejsze elementy PRZESUWAJĄ się "
                 "o jedną pozycję w lewo. Iteracja przechodzi do następnego INDEKSU i w ten "
                 "sposób POMIJA element, który właśnie wskoczył na zwolnione miejsce. "
                 "Dla [2, 4, 5]: iterator stoi na 2 (indeks 0), usuwa je; 4 trafia na indeks 0, "
                 "iterator idzie na indeks 1 — czyli na 5 — i 4 nigdy nie zostaje sprawdzone. "
                 "Dla [2, 4, 6] także zostaje pominięte 4, więc wynikiem jest [4]. "
                 "Poprawka: nie modyfikuj listy, którą iterujesz — zbuduj NOWĄ LISTĘ, np. "
                 "`return [x for x in xs if x % 2 != 0]`, albo iteruj po kopii "
                 "(`for x in xs[:]`) i usuwaj z oryginału. Wersja z listą składaną jest "
                 "czystsza: nie zmienia argumentu wejściowego, co samo w sobie jest źródłem "
                 "niespodzianek dla wołającego."
             ),
             expect="remove() przesuwa indeksy, więc iterator pomija element; trzeba budować nową "
                    "listę składaną."),

        # ══════════════════════════════════════════════════════════════ FIZYKA ══
        Task(key="fiz-h-kwh-to-nie-kw", domain="fizyka",
             difficulty=3, tags=["edge"],
             title="Fizyka: grzejnik 2 kW przez 3 h — kWh czy kW (H)",
             prompt=(
                 "Grzejnik ma moc 2 kW i pracuje 3 godziny. Student zapisał zużycie energii jako "
                 "„6 kW” i policzył koszt, mnożąc tę liczbę przez cenę za kilowatogodzinę. "
                 "Co pomylił i ile energii naprawdę zużył grzejnik?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["6 kwh", "6 kwh", "sześć kwh", "szesc kwh"],
                 ["moc", "energi"],
                 ["kilowatogodzin", "kwh to", "jednostk"],
                 ["mnożenie", "mnozenie", "iloczyn", "pomnoż", "pomnoz", "razy czas"],
             ]),
             solution=(
                 "Student pomylił MOC z ENERGIĄ. Moc (2 kW) mówi, jak szybko energia płynie; "
                 "energia to moc razy czas, więc 2 kW × 3 h = 6 kWh. Zapis „6 kW” jest błędem "
                 "jednostki: kW to jednostka mocy, a nie ilości energii, i nie da się jej "
                 "pomnożyć przez cenę za kilowatogodzinę — cena dotyczy KILOWATOGODZINY. "
                 "Poprawne obliczenie: mnożenie mocy przez czas daje 6 kWh (czyli ILOCZYN 2 × 3, "
                 "tylko z inną jednostką), a koszt to 6 × cena za 1 kWh. W jednostkach układu SI "
                 "6 kWh = 6 × 3,6 MJ = 21,6 MJ, bo 1 kWh = 3,6 MJ — i dopiero DŻUL (J) jest "
                 "jednostką energii. Praktyczny wniosek: liczba 6 jest poprawna, ale etykieta "
                 "„kW” zamienia wynik w bezsens, tak samo jak napisanie „jadę 90 km” o prędkości."
             ),
             expect="Moc ≠ energia: 2 kW × 3 h = 6 kWh (= 21,6 MJ), nie 6 kW."),

        # ══════════════════════════════════════════════════════════ STATYSTYKA ══
        Task(key="stat-h-odchylenie-n-czy-n-minus-1", domain="statystyka",
             difficulty=3, tags=["edge"],
             title="Statystyka: odchylenie z n czy z n−1 (H)",
             prompt=(
                 "Z pięciu pomiarów: 2, 4, 4, 4, 6 — laborant policzył odchylenie standardowe, "
                 "dzieląc sumę kwadratów odchyleń przez 5, i dostał 1,26. Kierownik mówi, że "
                 "powinno wyjść 1,41. Kto ma rację i dlaczego obie liczby są poprawne?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["próby", "proby", "próbk", "probk"],
                 ["populacj"],
                 ["n-1", "n − 1", "n–1", "n - 1", "n−1"],
                 ["obciąż", "obciaz", "nieobciąż", "nieobciaz", "korekt"],
                 ["stopni swobody", "stopien swobody", "stopni"],
             ]),
             solution=(
                 "Obaj mają rację, bo liczą DWIE RÓŻNE rzeczy. Dzielenie przez n daje odchylenie "
                 "standardowe POPULACJI (gdy 2, 4, 4, 4, 6 to cała zbiorowość): wariancja "
                 "= (4+0+0+0+4)/5 = 1,6, a pierwiastek to 1,26. Dzielenie przez N−1 daje "
                 "odchylenie standardowe PRÓBY, czyli estymator dla większej zbiorowości: "
                 "8/4 = 2, pierwiastek 1,41. Różnica nie jest kaprysem: przy dzieleniu przez n "
                 "estymator jest OBCIĄŻONY — systematycznie zaniża wariancję populacji, bo "
                 "odchylenia liczy się od średniej z TEJ SAMEJ próby, a ta średnia zawsze leży "
                 "bliżej danych niż prawdziwa. Dzielenie przez N−1 (liczba STOPNI SWOBODY: "
                 "jedna informacja zużyta na średnią) koryguje to OBCIĄŻENIE. Praktyczna reguła: "
                 "opisujesz to, co masz — dziel przez n; wnioskujesz o czymś większym — dziel "
                 "przez n−1. Przy dużej próbie różnica znika, przy pięciu pomiarach to 12%."
             ),
             expect="Obie poprawne: /n to populacja, /(n−1) to nieobciążony estymator próby."),

        # ═════════════════════════════════════════════════ PRAWDOPODOBIEŃSTWO ══
        Task(key="prawd-h-niezalezne-nie-rozaczne", domain="prawdopodobienstwo",
             difficulty=3, tags=["edge"],
             title="Prawdopodobieństwo: niezależne czy rozłączne (H)",
             prompt=(
                 "Rzucamy kostką. Zdarzenie A: wypadła liczba parzysta (P = 1/2). "
                 "Zdarzenie B: wypadła liczba większa od 3 (P = 1/2). Student twierdzi, że skoro "
                 "P(A ∩ B) = 1/2 · 1/2, to zdarzenia są rozłączne, bo nie mogą zajść razem. "
                 "Gdzie jest błąd i czym różni się „rozłączne” od „niezależne”?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["{4, 6}", "4, 6", "4 i 6", "czwórk", "czwork"],
                 ["2/6", "1/3"],
                 ["rozłączn", "rozlaczn", "wykluczaj"],
                 ["jednocześnie", "jednoczesn", "naraz", "oba naraz", "łącznie", "lacznie"],
                 ["pustym", "zbiorem pustym", "pusty", "zero"],
             ]),
             solution=(
                 "Błąd jest w pierwszym kroku: P(A ∩ B) NIE wynosi 1/2 · 1/2 — ten wzór wolno "
                 "stosować tylko wtedy, gdy zdarzenia są NIEZALEŻNE, a student właśnie z niego "
                 "wnioskuje o niezależności (błędne koło). Część wspólna to liczby parzyste "
                 "większe od 3, czyli {4, 6} — dwa wyniki z sześciu, więc P(A ∩ B) = 2/6 = 1/3. "
                 "Skoro 1/3 ≠ 1/4, zdarzenia NIE SĄ niezależne (wiedza, że wypadło coś "
                 "większego od 3, podnosi szansę parzystości z 1/2 do 2/3). Za to z pewnością "
                 "nie są ROZŁĄCZNE: rozłączne znaczą, że nie mogą zajść JEDNOCZEŚNIE, czyli ich "
                 "część wspólna jest zbiorem PUSTYM i P(A ∩ B) = 0. Tutaj część wspólna jest "
                 "niepusta ({4, 6}), a prawdopodobieństwo wynosi 1/3 — największe możliwe. "
                 "Dwie własności są więc niemal przeciwne: rozłączność to brak wspólnych wyników, "
                 "niezależność to brak wpływu jednego zdarzenia na drugie. Dodatkowo przy "
                 "dodatnich prawdopodobieństwach zdarzenia rozłączne są zawsze ZALEŻNE: "
                 "zajście jednego wyklucza drugie, czyli informuje o nim wszystko."
             ),
             expect="Błąd: P(A∩B)=2/6=1/3, nie 1/4. Rozłączne = część wspólna pusta; "
                    "niezależne = brak wpływu."),

        # ══════════════════════════════════════════════════════════════ MACIERZE ══
        Task(key="mac-h-wyznacznik-sumy-nie-jest-suma", domain="macierze",
             difficulty=3, tags=["edge"],
             title="Macierze: wyznacznik sumy to nie suma wyznaczników (H)",
             prompt=(
                 "Student liczy wyznacznik macierzy A + B i korzysta z reguły „det(A + B) = "
                 "det A + det B”, bo tak samo działa przecież mnożenie przez skalar. "
                 "Dla A = [[1, 0], [0, 1]] i B = [[1, 0], [0, 1]] wychodzi mu 1 + 1 = 2. "
                 "Policz poprawnie i wyjaśnij, która operacja naprawdę jest liniowa."
             ),
             max_tokens=850,
             evaluator=must_have([
                 ["4"],
                 ["[[2, 0], [0, 2]]", "2 0", "macierz 2i", "2·i", "2i", "dwa razy"],
                 ["nie jest liniow", "nie jest liniowy", "nieliniow", "nie jest addytywn"],
                 ["mnożenie przez skalar", "mnozenie przez skalar", "skalar", "det(ka)", "det(ca)"],
                 ["wyznacznik", "det"],
             ]),
             solution=(
                 "Poprawna odpowiedź to 4. Suma macierzy to [[2, 0], [0, 2]], czyli 2 razy "
                 "macierz jednostkowa, a WYZNACZNIK takiej macierzy wynosi 2 × 2 = 4. Reguła "
                 "„det(A + B) = det A + det B” po prostu nie istnieje — wyznacznik NIE JEST "
                 "LINIOWY względem dodawania macierzy (nie jest addytywny). Jest natomiast "
                 "multiplikatywny: det(A·B) = det A · det B, i jednorodny względem MNOŻENIA PRZEZ "
                 "SKALAR, ale tylko w jednym wierszu lub jednej kolumnie: det(kA) = k^n · det A "
                 "dla macierzy n×n, bo skalar mnoży wszystkie n wierszy. Dla n = 2 i k = 2 daje "
                 "to 4, a nie 2. Stąd bierze się złudzenie: „mnożenie przez skalar jest liniowe, "
                 "więc dodawanie też” — a to dwie różne operacje. Wyznacznik jest funkcją "
                 "wieloliniową (liniową po każdym wierszu OSOBNO, przy ustalonych pozostałych), "
                 "nie liniową po całej macierzy. Kontrprzykład z I + (−I) = 0: det(I) + det(−I) "
                 "= 1 + 1 = 2, a det(0) = 0."
             ),
             expect="det(A+B) = 4, reguła addytywności nie istnieje; liniowy jest mnożnik skalara: "
                    "det(kA) = k^n det A."),

        # ═══════════════════════════════════════════════════════════════════ C ══
        Task(key="c-h-sizeof-tablicy-w-funkcji", domain="c",
             difficulty=3, tags=["edge"],
             title="C: sizeof tablicy wewnątrz funkcji (H)",
             prompt=(
                 "Program liczy liczbę elementów tablicy przez `sizeof(tab) / sizeof(tab[0])` "
                 "w funkcji `main` i dostaje 10. Ta sama linia przeniesiona do funkcji "
                 "`void f(int tab[])` daje 2. Na starszym kompilatorze przechodziło to przy "
                 "`-Wall` bez ostrzeżeń. Wyjaśnij wynik i podaj dwa poprawne sposoby "
                 "przekazania rozmiaru."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["wskaźnik", "wskaznik", "pointer"],
                 ["rozmiar wskaźnika", "rozmiar wskaznika", "8 bajt", "4 bajt", "sizeof(int *)",
                  "sizeof(int*)"],
                 ["argument", "parametr"],
                 ["sizeof", "rozmiar"],
                 ["makro", "#define", "rozmiar_tab", "sizeof(tab) / sizeof(tab[0])", "const size_t"],
                 # F0422: nowe GCC ostrzegają (-Wsizeof-array-argument w -Wall) —
                 # samo „ostrzega" by łapało też starą tezę „nie ostrzega",
                 # więc grupa wymaga nazwy diagnostyki albo zakresu (nowe GCC).
                 ["-wsizeof", "sizeof-array", "ostrzegają", "ostrzegaja",
                  "ostrzega, że", "ostrzega, ze", "nowe gcc", "nowy gcc",
                  "nowe kompilator", "nowsz", "gcc 1", "część -wall", "czesc -wall"],
             ]),
             solution=(
                 "W C tablica jako ARGUMENT funkcji ulega rozpadowi na WSKAŹNIK: `void f(int tab[])` "
                 "znaczy dokładnie `void f(int *tab)`. Wewnątrz funkcji `sizeof(tab)` daje więc "
                 "ROZMIAR WSKAŹNIKA (na maszynie 64-bitowej 8 bajtów, na 32-bitowej 4), a nie "
                 "rozmiar tablicy. Dla `int` na 64 bitach: 8 / 4 = 2 — i stąd wynik 2, niezależny "
                 "od tego, ile elementów naprawdę przekazano. W `main` tablica jest jeszcze "
                 "prawdziwą tablicą, więc `sizeof` zwraca 40 bajtów i wychodzi 10. Starsze "
                 "kompilatory nie ostrzegały przy `-Wall`, bo ten kod jest formalnie poprawny "
                 "— wyrażenie ma po prostu inny sens niż autor myślał; nowe GCC OSTRZEGAJĄ "
                 "(`-Wsizeof-array-argument`, część `-Wall`) wprost, że `sizeof` na parametrze "
                 "zwraca rozmiar wskaźnika. Poprawne rozwiązania: (1) przekazać "
                 "rozmiar osobnym PARAMETREM `size_t n` — najbardziej jawne, (2) zdefiniować "
                 "MAKRO `#define ROZMIAR_TAB(t) (sizeof(t) / sizeof((t)[0]))` i używać go TYLKO "
                 "w miejscu, gdzie tablica jest jeszcze tablicą, (3) opakować tablicę w strukturę "
                 "`struct { int dane[10]; }`, bo struktura przekazywana przez wskaźnik nadal zna "
                 "swój rozmiar. Częsty błąd wariantowy: `sizeof` w funkcji przyjmującej "
                 "`int tab[10]` — 10 w nawiasach nic nie znaczy, to komentarz."
             ),
             expect="Tablica rozpada się na wskaźnik; sizeof daje rozmiar wskaźnika. Przekazać "
                    "rozmiar parametrem lub makrem."),

        # ═════════════════════════════════════════════════════════════════ C++ ══
        Task(key="cpp-h-obciecie-obiektu", domain="cpp",
             difficulty=3, tags=["edge"],
             title="C++: obiekt obcięty przy przekazaniu przez wartość (H)",
             prompt=(
                 "Klasa `Figura` ma wirtualną metodę `pole()` i wirtualny destruktor. Funkcja "
                 "`void pokaz(Figura f)` dostaje `Kwadrat`, ale wypisuje pole figury bazowej. "
                 "Wersja z `void pokaz(Figura& f)` działa poprawnie. Wyjaśnij mechanizm "
                 "i powiedz, co się dzieje z destruktorem."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["obciec", "obcięci", "obcieci", "slicing", "kopia", "kopię", "kopie"],
                 ["typ statyczny", "typu statycznego", "statyczny typ", "Figura", "części bazowej",
                  "czesci bazowej"],
                 ["dynamiczn", "polimorfiz", "tablic", "vtable"],
                 ["referencj", "wskaźnik", "wskaznik"],
                 ["destruktor", "zniszcz"],
             ]),
             solution=(
                 "To klasyczne OBCIĘCIE OBIEKTU (object slicing). Parametr `Figura f` jest "
                 "przekazywany przez wartość, więc kompilator tworzy NOWY obiekt typu "
                 "statycznego `Figura` — z części bazowej — i kopiuje do niego tylko składowe "
                 "bazy. Część pochodna (pola `Kwadrat`) nie ma gdzie się zmieścić i znika. "
                 "Wywołanie `f.pole()` idzie przez vtable kopii — kopia MA TYP DYNAMICZNY "
                 "`Figura`, więc POLIMORFIZM działa poprawnie, tyle że na obciętym obiekcie: "
                 "wykonuje się wersja z bazy, bo DYNAMICZNY typ to `Figura` (a typ STATYCZNY "
                 "parametru też). To nie jest błąd kompilatora, tylko skutek kopiowania przez "
                 "wartość: polimorfizm wymaga pośrednictwa. Rozwiązanie: przekazać przez "
                 "REFERENCJĘ (`Figura&`) albo WSKAŹNIK, wtedy żadna kopia nie powstaje i vtable "
                 "pozostaje ten sam. Z DESTRUKTOREM: powstały dwa ODRĘBNE obiekty — kopia typu "
                 "`Figura` jest ZNISZCZONA swoim (wirtualnym, ale bazowym) destruktorem, "
                 "a ORYGINAŁ (`Kwadrat` wołającego) zostanie zniszczony osobno, własnym "
                 "destruktorem, gdy skończy się jego życie. To także powód, dla którego "
                 "nie wolno trzymać polimorficznych obiektów w kontenerze `std::vector<Figura>` — "
                 "trzeba `std::vector<std::unique_ptr<Figura>>`."
             ),
             expect="Obcięcie: kopia typu bazowego, brak vtable, destruktor pochodny się nie woła; "
                    "przekazać przez referencję."),

        # ══════════════════════════════════════════════════════════════ PYTHON ══
        Task(key="py-h-is-a-rowne", domain="python",
             difficulty=3, tags=["edge"],
             title="Python: `is` działa, dopóki liczby są małe (H)",
             prompt=(
                 "W konsoli `a = 256; b = 256; a is b` daje `True`. Dla 257 wpisane w OSOBNYCH "
                 "liniach (`>>> a = 257`, potem `>>> b = 257`) `a is b` daje `False` — ale "
                 "ta sama linia `a = 257; b = 257; a is b` może dać `True`. Ten sam program "
                 "w pliku `.py` może dać `True` w obu przypadkach. Wyjaśnij, co naprawdę "
                 "porównuje `is`, i dlaczego wynik zależy od miejsca uruchomienia."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["tożsamoś", "tozsamos", "identyczn", "ten sam obiekt", "tą samą instancj",
                  "ta sama instancj"],
                 ["obiektów", "obiekt", "adres", "id("],
                 ["[-5", "-5", "od -5 do 256", "małych liczb", "malych liczb", "internowa",
                  "intern"],
                 ["kompilator", "składni", "skladni", "bytecode", "stałych"],
                 ["==", "==", "wartość", "wartosc", "równość", "rownosc"],
                 # F0417: ponowne użycie literału 257 to łączenie stałych (pooling)
                 # w obrębie jednostki kompilacji — osobne wejścia dają osobne
                 # obiekty; to szczegół implementacji, nie gwarancja języka.
                 ["constant pooling", "pooling", "łączenie stałych",
                  "laczenie stalych", "jednostk", "osobne wejścia",
                  "osobne wejscia", "osobnych wejś", "osobnych wejs",
                  "szczegół implementacji", "szczegol implementacji",
                  "nie gwarancja", "implementacji cpython"],
             ]),
             solution=(
                 "`is` porównuje TOŻSAMOŚĆ, czyli adresy obiektów (`id(a) == id(b)`), a nie "
                 "wartości — do wartości służy `==`. W CPythonie małe liczby całkowite "
                 "od −5 DO 256 są tworzone raz przy starcie i współdzielone (INTERNOWANE), "
                 "więc dwie zmienne o tej wartości wskazują TEN SAM OBIEKT i `is` daje True. "
                 "Dla 257 gwarancji nie ma: wpisane w OSOBNYCH WEJŚCIACH (`>>> a = 257`, "
                 "potem `>>> b = 257`) to dwa osobne OBIEKTY, stąd False — ale JEDNA LINIA "
                 "ze średnikami kompiluje się jako całość i KOMPILATOR może przechować "
                 "literał 257 raz na JEDNOSTKĘ kompilacji (ŁĄCZENIE STAŁYCH, constant "
                 "pooling), więc obie zmienne dostają tę samą referencję i `is` daje True. "
                 "W pliku `.py` wynik może się zmienić z tego samego powodu: jeśli oba "
                 "literały trafią do tej samej STAŁEJ w BYTECODE, obie zmienne dostaną tę "
                 "samą referencję. To wyjaśnia, czemu `257 is 257` w jednej linii daje True, "
                 "a przez zmienne z osobnych wejść — False. Ponowne użycie stałych to szczegół "
                 "implementacji CPython, nie gwarancja języka. Wniosek "
                 "praktyczny: `is` wolno używać wyłącznie do `None`, `True`, `False` i do "
                 "celowego sprawdzenia tej samej instancji; do RÓWNOŚCI zawsze `==`. Liczby "
                 "zmiennoprzecinkowe i napisy nie podlegają żadnej gwarancji internizacji."
             ),
             expect="`is` to tożsamość obiektu; małe ints −5..256 internowane, w pliku działa "
                    "constant folding. Do wartości używać `==`."),

        # ═══════════════════════════════════════════════════════════════ AZURE ══
        Task(key="azure-h-replikacja-a-odczyt-po-przelaczeniu", domain="azure",
             difficulty=3, tags=["edge", "statyczna"],
             title="Azure: odzyskiwanie danych po awarii regionu (H)",
             prompt=("Aplikacja używa dysku zarządzanego Azure i konta Storage GRS. "
                     "Po awarii regionu przełączono ruch do innego regionu, lecz brakuje części plików. "
                     "Wyjaśnij osobno ograniczenia obu zasobów i wskaż plan odtworzenia."),
             max_tokens=950,
             evaluator=must_have([
                 ["lrs", "zrs"], ["asynchroniczn", "async", "opóźnien", "opoznien", "lag"],
                 ["failover", "przełączen", "przelaczen"],
                 ["kopia", "kopii", "backup", "site recovery", "snapshot"], ["rpo", "utrac", "brak ostatnich"]
             ]),
             solution=("Dyski zarządzane mają redundancję LRS lub ZRS, a nie tryb GRS; "
                       "odtworzenie w innym regionie wymaga osobnej usługi, np. Site Recovery "
                       "lub kopii zapasowej. Konto Storage GRS replikuje między regionami "
                       "asynchronicznie: failover może utracić ostatnie zapisy (RPO). "
                       "Replikacja nie zastępuje backupu; przetestuj odtworzenie i RPO/RTO."),
             expect="Managed disks: LRS/ZRS, nie GRS; odtworzenie przez kopię lub Site Recovery. "
                    "Storage GRS: asynchroniczne, failover i możliwa utrata danych (RPO); test backupu."),

        # ═════════════════════════════════════════════════════════════════ GCP ══
        Task(key="gcp-h-alert-budzetowy-nie-wylacza", domain="gcp",
             difficulty=3, tags=["edge", "statyczna"],
             title="GCP: alert budżetowy nie zatrzymał kosztów (H)",
             prompt=(
                 "W projekcie GCP ustawiono budżet 100 USD z alertem na 50% i 100%. Po miesiącu "
                 "rachunek wyniósł 4000 USD, choć oba alerty przyszły. Zespół uważa, że "
                 "„limit nie zadziałał”. Wyjaśnij, czym naprawdę jest budżet w GCP i co trzeba "
                 "dołożyć, żeby ograniczyć wydatki maszynowo."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["budżet", "budzet", "budget", "monitoruj", "powiadomi"],
                 ["nie zatrzymuje", "nie zatrzymuja", "nie wstrzymuje", "nie blokuje", "nie jest limit",
                  "nie limit"],
                 ["pub/sub", "pubsub", "cloud function", "funkcj", "skrypt"],
                 ["wyłącz", "wylacz", "zatrzyma", "zatrzymaj", "wyłączy", "wylaczy", "api"],
                 ["quota", "limit przydziału", "przydział", "przydzialu", "limity"],
             ]),
             solution=(
                 "Budżet w GCP to narzędzie MONITOROWANIA i powiadamiania: alert wysyła e-mail, "
                 "a gdy przekroczy progi, może też opublikować wiadomość, ale sam NIE ZATRZYMUJE "
                 "wydatków — nie jest limitem, mimo że w interfejsie wygląda jak suwak. Rachunek "
                 "urósł, bo nikt nie odebrał alertu: przyszły jak zamówione. Żeby zadziałało "
                 "maszynowo, trzeba dołożyć mechanizm egzekwujący: (1) budżet z powiadomieniem "
                 "PUB/SUB, (2) CLOUD FUNCTION (albo inny SKRYPT w Cloud Run) uruchamiana na ten "
                 "komunikat, która WYŁĄCZY zasoby przez API (wyłączenie rozliczeń na projekcie "
                 "albo zatrzymanie maszyn i klastrów), oraz (3) twarde LIMITY PRZYDZIAŁU "
                 "(QUOTA, quotas) na liczbę rdzeni, GPU i dysków — jedyne, co fizycznie "
                 "uniemożliwia przekroczenie, bo nowe zasoby po prostu nie powstaną. Sam alert "
                 "działa tylko wtedy, gdy ktoś go czyta; przy 4000 USD problemem było to, że "
                 "nikt nie miał procedury reakcji. Dodatkowo warto włączyć etykietowanie "
                 "i budżety per etykieta, żeby wiedzieć, CO te pieniądze wydawało."
             ),
             expect="Budżet tylko powiadamia; egzekwowanie wymaga Pub/Sub + Cloud Function i quot."),

        # ════════════════════════════════════════════════════════════════ GRPC ══
        Task(key="grpc-h-limit-rozmiaru-komunikatu", domain="grpc",
             difficulty=3, tags=["edge", "statyczna"],
             title="gRPC: 5 MB odpowiedzi i RESOURCE_EXHAUSTED (H)",
             prompt=(
                 "Metoda gRPC zwraca listę pozycji. Dla małego zestawu danych działa, przy "
                 "pełnym katalogu kończy się błędem `RESOURCE_EXHAUSTED`. Serwer nie raportuje "
                 "przekroczenia pamięci ani limitu czasu. Co blokuje odpowiedź i jak to naprawić?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["4 mib", "4mb", "4 mb", "4194304", "cztery megabajty", "domyśln", "domysln"],
                 ["max_receive_message_length", "maxreceive", "rozmiar komunikatu", "message size",
                  "rozmiar wiadomości", "rozmiar wiadomosci"],
                 ["strumieniow", "streaming", "stream", "paginacj", "chunk"],
                 ["serializ", "protobuf", "bajt"],
                 ["klient", "kanał", "kanal", "channel"],
             ]),
             solution=("Sprawdź szczegóły RESOURCE_EXHAUSTED: możliwy jest limit rozmiaru "
                       "pojedynczej odpowiedzi protobuf. W C-core 1.76 domyślny limit odbioru to 4 MiB, "
                       "a wysyłanie domyślnie nie ma określonego limitu. Dużą odpowiedź odbiera klient, "
                       "więc sprawdź jego grpc.max_receive_message_length i ewentualny jawny limit "
                       "wysyłania serwera; limit odbioru serwera dotyczy żądania. Opcje i wartości zależą "
                       "od implementacji. Zamiast jednego dużego komunikatu rozważ paginację lub "
                       "strumieniowanie mniejszych komunikatów i koszty pamięci."),
             expect="Zweryfikuj komunikat błędu; dla dużej odpowiedzi sprawdź limit odbioru klienta i ewentualny limit wysyłania serwera; paginacja lub streaming."),

        # ════════════════════════════════════════════════════════════ POSTGRESQL ══
        Task(key="postgres-h-not-in-z-null", domain="postgres",
             difficulty=3, tags=["edge"],
             title="PostgreSQL: NOT IN z NULL zwraca zero wierszy (H)",
             prompt=(
                 "Zapytanie `SELECT * FROM klienci WHERE id NOT IN (SELECT klient_id FROM zamowienia) "
                 "ma zwrócić klientów bez zamówień. Zwraca ZERO wierszy, choć tacy klienci "
                 "istnieją. W tabeli `zamowienia` kolumna `klient_id` dopuszcza NULL i jest "
                 "jeden taki wiersz. Wyjaśnij mechanizm i podaj dwie poprawki."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["trójwartościow", "trojwartosciow", "trzywartościow", "trzywartosciow", "unknown",
                  "nieznan"],
                 ["null"],
                 ["not in", "not in"],
                 ["not exists", "left join", "is not null", "antijoin", "anti-join"],
                 ["pusty", "none", "nie wiadomo", "nigdy nie jest prawdzi"],
             ]),
             solution=(
                 "To skutek logiki TRÓJWARTOŚCIOWEJ. Wyrażenie `id NOT IN (a, b, NULL)` rozwija się "
                 "do `id <> a AND id <> b AND id <> NULL`. Każde porównanie z NULL daje UNKNOWN, "
                 "a `TRUE AND UNKNOWN` to UNKNOWN — ani prawda, ani fałsz. W klauzuli WHERE "
                 "wiersz zostaje tylko wtedy, gdy warunek jest prawdziwy, więc UNKNOWN odrzuca "
                 "wszystkie wiersze: filtr staje się PUSTY i nie wiadomo dlaczego, bo predykat "
                 "wygląda niewinnie. Wystarczy JEDEN NULL w podzapytaniu, żeby `NOT IN` przestał "
                 "cokolwiek zwracać — przy dowolnej liczbie poprawnych wierszy. Poprawki: "
                 "(1) `NOT EXISTS (SELECT 1 FROM zamowienia z WHERE z.klient_id = k.id)` — "
                 "istnienie sprawdzane jest osobnym predykatem i NULL w porównaniu po prostu nie "
                 "znajduje dopasowania, co jest semantyką, której oczekujemy; (2) `LEFT JOIN ... "
                 "WHERE z.klient_id IS NULL` (antijoin), albo (3) dopisanie `WHERE klient_id IS "
                 "NOT NULL` w podzapytaniu, jeśli NULL-e nie mają znaczenia. Najczęstsza wersja "
                 "błędu to `NOT IN` z listą parametrów zawierającą NULL — np. z aplikacji, która "
                 "przekazała niezainicjalizowaną zmienną. `IN` (bez NOT) jest bezpieczniejszy: "
                 "NULL tylko nie dopasowuje, nie wywraca całego predykatu."
             ),
             expect="NULL daje UNKNOWN, a TRUE AND UNKNOWN = UNKNOWN → filtr pusty. Użyć NOT EXISTS "
                    "lub LEFT JOIN … IS NULL."),

        # ═════════════════════════════════════════════════ ENTITY FRAMEWORK ══
        Task(key="ef-h-asenumerable-przed-where", domain="entityframework",
             difficulty=3, tags=["edge", "statyczna"],
             title="EF Core: AsEnumerable przed Where ściąga całą tabelę (H)",
             prompt=(
                 "Zapytanie EF Core:\n\n"
                 "```csharp\n"
                 "var wynik = db.Klienci.AsEnumerable().Where(k => k.Miasto == \"Kraków\").ToList();\n"
                 "```\n\n"
                 "Działa poprawnie, ale przy 2 mln wierszy trwa 40 sekund i zużywa 3 GB pamięci. "
                 "Wersja z `AsQueryable()` jest natychmiastowa. Wyjaśnij różnicę i wskaż, "
                 "co jeszcze może spowodować ten sam efekt."
             ),
             max_tokens=950,
             # F0408: AsEnumerable NIE buforuje — zmienia WIĄZANIE operatorów na
             # LINQ-to-Objects (strumień, nadal śledzony); buforuje dopiero ToList.
             evaluator=must_have([
                 ["ienumerable", "ienumerable", "klient", "w pamięci", "w pamieci"],
                 ["iqueryable", "iqueryable", "drzewo wyrażeń", "drzewo wyrazen", "expression tree"],
                 ["sql", "tłumacz", "tlumacz", "przetłumacz", "przetlumacz", "server"],
                 ["tolist", "materializ", "ściąga", "sciaga", "pobiera", "pobranie"],
                 ["asnotracking", "tostring", "selektor", "projekcj", "podzapytanie", "func<"],
                 ["nie materializuje", "nie buforuje", "nie buforują", "strumieniowo",
                  "strumieniowe", "streaming", "wiązanie operatorów", "wiazanie operatorow",
                  "zmienia wiązanie", "buforuje dopiero", "dopiero tolist"],
             ]),
             solution=(
                 "`AsEnumerable()` zmienia typ na IEnumerable i kończy tłumaczenie: dalej pracuje "
                 "LINQ to Objects, więc `Where` wykonuje się W PAMIĘCI, na obiektach już "
                 "pobieranych. EF Core nie ma jak zobaczyć lambdy, bo to zwykły delegat, a nie "
                 "DRZEWO WYRAŻEŃ — nie da się jej PRZETŁUMACZYĆ na SQL. Efekt: `SELECT * FROM "
                 "Klienci` bez żadnego filtra, a filtr działa na koniec. `AsQueryable()`/"
                 "`IQueryable` zachowuje drzewo wyrażeń, więc `Where` ląduje w klauzuli WHERE "
                 "i SERVER zwraca kilkaset wierszy — stąd natychmiastowy wynik. Ważne: "
                 "`AsEnumerable` samo NIE MATERIALIZUJE (nie buforuje) — zmienia WIĄZANIE "
                 "operatorów na LINQ-to-Objects, a dane płyną STRUMIENIOWO; buforuje dopiero "
                 "`ToList()`/`ToArray`. Śledzenie nadal działa (enumerowane encje trafiają do "
                 "trackera). Ten sam efekt (filtr w pamięci) wywołuje też `ToList()` w środku "
                 "łańcucha, iterowanie `foreach` w połowie zapytania, wywołanie metody C#-owej "
                 "w predykacie (nie do przetłumaczenia → wyjątek albo ciche przejście do "
                 "pamięci) oraz `SELECT`-owanie całych encji zamiast PROJEKCJI (`Select` tylko "
                 "potrzebnych pól). Do tego brak `AsNoTracking()` w odczycie dokłada narzut "
                 "change trackera. Reguła: filtr i projekcja przed końcem łańcucha; "
                 "`AsEnumerable` ma sens wyłącznie na samym końcu."
             ),
             expect="AsEnumerable kończy tłumaczenie (filtr w pamięci); samo nie buforuje — "
                    "zmienia wiązanie, strumień; buforuje ToList. Filtrować na IQueryable."),

        # ═════════════════════════════════════════════════════════ WNIOSKOWANIE ══
        Task(key="wniosk-h-konieczny-czy-wystarczajacy", domain="wnioskowanie",
             difficulty=3, tags=["edge"],
             title="Wnioskowanie: „jeśli” a „tylko jeśli” (H)",
             prompt=(
                 "Zdanie: „Jeśli student zda egzamin, dostanie stypendium”. Student dostał "
                 "stypendium. Kolega wnioskuje: „czyli zdał egzamin”. Czy wniosek wynika? "
                 "A gdyby zdanie brzmiało „Student dostanie stypendium tylko jeśli zda egzamin”?"
             ),
             max_tokens=850,
             evaluator=reject_specific_claim(must_have([
                 ["nie wynika", "nie musi", "błąd", "nieuprawnion"],
                 ["wystarczaj", "wystarczajac"],
                 ["konieczn"],
                 ["afirmacja następnika", "afirmacja nastepnika", "następnik", "nastepnik",
                  "poprzednik"],
                 ["kontrapozycj", "odwrócen", "odwrocen"],
             ]), [r"to jest kontrapozycja pierwszej\s+wersji"]),
             solution=(
                 "Wniosek NIE WYNIka z pierwszego zdania: „jeśli P, to Q” mówi tylko, że zdanie "
                 "egzaminu jest warunkiem WYSTARCZAJĄCYM stypendium — gwarantuje stypendium, ale "
                 "go nie wymaga. Stypendium może zależeć od średniej, konkursu albo decyzji "
                 "rektora, więc afirmacja NASTĘPNIKA („ma Q”) nie uprawnia do twierdzenia "
                 "POPRZEDNIKA („ma P”). To błąd nazywany afirmacją następnika. Uprawnione "
                 "przekształcenia to KONTRAPOZYCJA („nie ma stypendium → nie zdał”) albo tryb "
                 "odrywania („zdał → ma stypendium”). Druga wersja zdania zmienia wszystko: "
                 "„stypendium tylko jeśli zda egzamin” znaczy „jeśli stypendium, to egzamin”, "
                 "czyli zdanie egzaminu jest warunkiem KONIECZNYM. Wtedy z faktu stypendium "
                 "poprawnie wynika, że egzamin został zdany — nowe zdanie jest odwrotnością "
                 "pierwszego, nie jego kontrapozycją. Różnica jednego słowa odwraca kierunek implikacji; w praktyce to "
                 "najczęstsze źródło błędów w regulaminach i umowach."
             ),
             expect="Nie wynika — to afirmacja następnika. „Tylko jeśli” odwraca warunek: "
                    "wtedy zdanie egzaminu jest konieczne."),

        # ════════════════════════════════════════════════════════════════ BŁĘDY ══
        Task(key="bledy-h-retry-bez-idempotencji", domain="bledy",
             difficulty=3, tags=["edge"],
             title="Błędy: ponawianie bez idempotencji dubluje płatności (H)",
             prompt=(
                 "Płatność przechodzi: serwer banku księguje obciążenie, ale odpowiedź ginie po "
                 "timeoucie. Aplikacja ponawia żądanie trzy razy i klient widzi cztery "
                 "obciążenia. Logi nie zawierają żadnego błędu — wszystkie żądania zwróciły 200. "
                 "Wyjaśnij, dlaczego ponowienie jest tu groźne, i co trzeba było zrobić inaczej."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["idempoten", "idempotentn", "idempotencji"],
                 ["klucz", "kluczem", "token"],
                 ["timeout", "nie wie", "niepewn", "nie wiadomo", "stracił odpowiedź", "stracil odpowiedź",
                  "brak odpowiedzi"],
                 ["powtórz", "powtorz", "ponow", "retry", "retry"],
                 ["deduplikacj", "dedup", "zduplikowan", "dwa razy", "wykona się raz", "wykona sie raz"],
             ]),
             solution=(
                 "Ponawianie jest groźne, bo TIMEOUT nie mówi, czy operacja się wykonała — mówi "
                 "tylko, że nie dotarła odpowiedź. Serwer NIE WIE, co się stało po drugiej "
                 "stronie, a klient zakłada najgorsze i wysyła żądanie ponownie. Bez mechanizmu "
                 "rozpoznawania duplikatów każde ponowienie wykonuje operację od nowa: cztery "
                 "obciążenia i zero błędów w logach, bo HTTP 200 to poprawna odpowiedź na "
                 "każde z czterech żądań. Rozwiązaniem jest IDEMPOTENCJA: klient nadaje żądaniu "
                 "unikalny KLUCZ (idempotency key, zwykle UUID generowany raz, przed pierwszym "
                 "wysiłkiem) i wysyła ten sam klucz przy każdym PONOWIENIU. Serwer zapisuje "
                 "klucz razem z wynikiem operacji i przy duplikacie zwraca ZAPISANY wynik "
                 "zamiast wykonywać przelew — DEDUPLIKACJA po kluczu. Dopiero wtedy retry jest "
                 "bezpieczne. Uzupełniająco: ponawiać należy tylko operacje idempotentne z "
                 "natury (GET, PUT ze stanem docelowym) lub te z kluczem, z rosnącym opóźnieniem "
                 "i limitem prób; logować każde ponowienie z tym samym identyfikatorem "
                 "korelacji, żeby dało się policzyć duplikaty. „Wszystkie żądania zwróciły 200” "
                 "to nie dowód poprawności — to dowód, że nikt nie sprawdził skutków."
             ),
             expect="Timeout nie przesądza, czy operacja się wykonała; potrzebny klucz "
                    "idempotencji i deduplikacja po nim."),

        # ═════════════════════════════════════════════════════════════ ANOMALIE ══
        Task(key="anom-h-okno-uszrednia-skok", domain="anomalie",
             difficulty=3, tags=["edge"],
             title="Anomalie: średnia z 15 minut ukrywa 40-sekundową awarię (H)",
             prompt=(
                 "Monitoring liczy średni czas odpowiedzi za 15-minutowe okno i alarmuje, gdy "
                 "przekroczy 500 ms. Awaria trwała 40 sekund, w tym czasie odpowiedzi trwały po "
                 "30 sekund, ale alert nie zadziałał. Średnia w oknie wyniosła 380 ms. Jak to "
                 "możliwe i co zmienić w metryce, żeby taki incydent wychwycić?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["żądań", "zadan", "request", "próbek", "probek"],
                 ["średnia", "srednia", "uśrednia", "usrednia"],
                 ["krótk", "krotk", "max", "szczyt"],
                 ["przekrocze", "powyżej", "powyzej", "liczb", "odsetek"],
             ]),
             solution=("Średnia jest ważona liczbą ukończonych żądań, nie samym czasem awarii. "
                       "Bez liczby żądań w obu okresach nie znamy przyczyny; mały udział wolnych "
                       "żądań może rozcieńczyć skok. Przykład: 9 żądań po 30000 ms i 1481 po "
                       "200 ms daje średnią 380 ms. Przy równym ruchu przez 40 s i 860 s "
                       "średnia wyniosłaby około 1524 ms, czyli ponad próg. Sprawdź też okna "
                       "ukończeń i żądania jeszcze niezakończone. Monitoruj liczbę i odsetek "
                       "przekroczeń w krótkich oknach, ewentualnie max z polityką szumu. "
                       "Percentyle p95 i p99 pomagają, ale rzadkie zdarzenia mogą nie zmienić obu."),
             expect="Średnia zależy od liczby żądań i okna ukończeń; monitoruj liczbę przekroczeń lub max w krótkich oknach. Percentyle mogą przeoczyć rzadkie zdarzenia."),

        # ═══════════════════════════════════════════════════════════════ WZORCE ══
        Task(key="wzorce-h-adapter-ukrywa-semantyke", domain="wzorce",
             difficulty=3, tags=["edge"],
             title="Wzorce: adapter, który ukrył różnicę indeksowania (H)",
             prompt=(
                 "Zespół opakował bibliotekę zewnętrzną we własny adapter, żeby „mieć jedno API”. "
                 "Biblioteka zwraca strony numerowane od 1, a reszta systemu liczy strony od 0. "
                 "Adapter przepisuje `offset` na `page` bez konwersji. Testy jednostkowe przechodzą, "
                 "w produkcji pierwsza strona wyników jest pusta, a ostatni rekord nigdy nie "
                 "wychodzi. Wyjaśnij, jaki obowiązek adaptera został złamany."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["semantyk", "znaczen", "kontrakt"],
                 ["konwersj", "przelicz", "tłumacz", "tlumacz", "mapuj", "mapowan"],
                 ["page = offset + 1", "offset + 1", "1-based", "od jedynki", "zero-based", "od zera"],
                 ["off-by-one", "przesunię", "przesuniecie", "o jeden"],
                 ["granic", "brzegow", "skrajn"],
             ]),
             solution=(
                 "Adapter ma jeden obowiązek: przetłumaczyć SEMANTYKĘ jednego świata na drugi, a "
                 "nie tylko nazwy metod. Tutaj świat zewnętrzny liczy strony OD 1, a wewnętrzny "
                 "OD 0, więc adapter musi wykonać KONWERSJĘ (page = offset + 1), a nie przepisać "
                 "wartość. Bez tego powstaje klasyczny błąd OFF-BY-ONE: `offset` 0 trafia jako "
                 "strona 0, której biblioteka nie zna i zwraca pustkę, a przy ostatniej stronie "
                 "adapter prosi o stronę o JEDEN za wcześnie — ostatnia strona nie jest żądana. "
                 "Testy przeszły, bo sprawdzały tylko to, co da się zaobserwować w środku "
                 "zakresu, i nie dotykały GRANIC (pierwsza i ostatnia strona) ani pustego "
                 "wyniku. To sedno problemu: adapter ukrywa różnicę, więc nikt już nie pamięta, "
                 "że ona istnieje — kontrakt wygląda identycznie, a znaczenie parametru jest "
                 "inne. Co powinno być w adapterze: jawna KONWERSJA indeksu, obsługa wartości "
                 "BRZEGOWYCH (offset 0, ostatnia strona, lista krótsza niż strona), udokumentowany "
                 "KONTRAKT („offset liczony od 0, `null` gdy brak danych”) i testy na granicach. "
                 "Reguła ogólna: adapter bez konwersji semantyki to nie adapter, a zmiana nazw — "
                 "i właśnie dlatego bywa groźniejszy niż brak adaptera."
             ),
             expect="Adapter musi przetłumaczyć semantykę (1-based vs 0-based), nie tylko nazwy; "
                    "błąd off-by-one na granicach."),

        # ════════════════════════════════════════════════════════ ALGORYTMIKA ══
        Task(key="algorytmika-h-pamiec-rekurencji", domain="algorytmika",
             difficulty=3, tags=["edge"],
             title="Algorytmika: rekurencja O(log n) zjada pamięć (H)",
             prompt=(
                 "Funkcja rekurencyjna dzieli zakres na pół i wywołuje się dwa razy. Czas pracy "
                 "rośnie jak O(n), ale przy n = 1 000 000 program kończy się przepełnieniem "
                 "stosu, a wersja iteracyjna o tym samym czasie działa. Wyjaśnij, gdzie znika "
                 "pamięć, i podaj dwie poprawki."
             ),
             max_tokens=900,
             evaluator=reject_specific_claim(must_have([
                 ["stos", "stack"],
                 ["głębokoś", "glebokos", "głębok", "glebok", "poziom"],
                 ["ramk", "stack frame"],
                 ["logarytmiczn", "o(log n)", "log n", "log₂", "log2"],
                 ["iteracyjn", "iteracj", "jawnym stosem", "bufor", "lokaln"],
             ]), [
                 r"glebokosc[^.!?\n]{0,35}(?:rosnie|jest|wynosi)[^.!?\n]{0,20}liniow",
                 r"milion(?:a|ow)?\s+(?:zywych\s+)?(?:poziomow|ramek)",
             ]),
             solution=(
                 "Przy rzeczywistym podziale obu zakresów na pół głębokość stosu jest "
                 "logarytmiczna, także gdy ramki rodziców zachowują wyniki pierwszej gałęzi. "
                 "Dla miliona elementów to około 21 poziomów, nie milion. Przepełnienie "
                 "mogą wyjaśniać duże lokalne bufory lub inna rzeczywista rekurencja; "
                 "bez kodu i rozmiaru ramek nie można wskazać jednej przyczyny. Należy "
                 "sprawdzić implementację. Poprawki: przenieść lub zmniejszyć duże dane "
                 "lokalne oraz zastąpić rekurencję iteracją z jawnym stosem."
             ),
             expect="Przy dzieleniu na pół głębokość to O(log n), także bez TCO; sprawdzić rozmiar ramek i kod. Możliwe poprawki: mniejsze bufory oraz iteracja z jawnym stosem."),

        # ═══════════════════════════════════════════════════════ PROBABILISTYKA ══
        Task(key="prob-h-paradoks-dwoch-kopert", domain="probabilistyka",
             difficulty=3, tags=["edge"],
             title="Probabilistyka: dwie koperty i „zawsze się opłaca zamienić” (H)",
             prompt=(
                 "W jednej kopercie jest X zł, w drugiej 2X. Wybierasz kopertę, zaglądasz do "
                 "środka: jest 100 zł. Rozumowanie: w drugiej jest albo 50, albo 200 zł, "
                 "średnio 125 — czyli więcej niż 100, więc warto się zamienić. Gdzie jest błąd?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["rozkład", "rozkładu", "rozkładu", "rozkład", "apriori", "prior", "założeni"],
                 ["nie wiadomo", "nie znamy", "nieznan", "nie jest znany", "nie istnieje"],
                 ["nieskończon", "nieskonczon", "niewłaściw", "niewlasciw", "nie ma takiego",
                  "nie może być jednostajn"],
                 ["50 i 200", "50 lub 200", "50 albo 200", "50, 200"],
                 ["1/2", "pół na pół", "pol na pol", "nie są równie prawdopodobne",
                  "nie sa rownie prawdopodobne", "równe prawdopodobieństw"],
             ]),
             solution=(
                 "Błąd polega na tym, że przypisuje się prawdopodobieństwo 1/2 (PÓŁ NA PÓŁ) "
                 "dwóm hipotezom — „50 albo 200” — bez żadnego ROZKŁADU apriori. Żeby policzyć "
                 "wartość oczekiwaną, trzeba wiedzieć, z jakiego rozkładu pochodzi X. Jeśli "
                 "przyjmiemy, że każda kwota jest równie prawdopodobna, to rozkład musi być "
                 "JEDNOSTAJNY na zbiorze NIESKOŃCZONYM — a taki rozkład NIE ISTNIEJE (nie da się "
                 "unormować prawdopodobieństw do 1). Zatem założenie „średnio 125” jest "
                 "nieuprawnione: 50 i 200 to nie są równie prawdopodobne przypadki, a ich "
                 "prawdopodobieństwa zależą od rozkładu, którego NIE ZNAMY. Gdy rozkład jest "
                 "znany i skończony, rachunek wychodzi inaczej i zamiana bywa opłacalna lub nie "
                 "— zależnie od tego, co wiemy o kwotach. Kluczowa obserwacja: to samo "
                 "rozumowanie działa dla KAŻDEJ zaobserwowanej kwoty („jest 7 zł → zamieniaj”, "
                 "„jest 7000 → zamieniaj”), więc prowadzi do wniosku, że zamiana zawsze się "
                 "opłaca — a skoro obie koperty są symetryczne, wniosek musi być fałszywy. "
                 "Symetria jest tu jedyną solidną informacją: bez wiedzy o rozkładzie żadna "
                 "strategia nie jest lepsza od rzutu monetą."
             ),
             expect="Błąd: prawdopodobieństwa 1/2 dla 50 i 200 wymagają rozkładu apriori, którego "
                    "nie ma (jednostajny na nieskończonym zbiorze nie istnieje)."),
    ]
    register(zadania)
