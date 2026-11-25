"""Zadania na dwóch najwyższych poziomach: V (very hard) i U (ultra hard).

Cel: **podwoić liczebność** poziomów V i U, zachowując zasadę z `hard_reasoning`:
każda odpowiedź musi być sprawdzalna maszynowo, bez miejsca na „opinię”.

Dlatego każde zadanie ma tu jedną z trzech form:
  * **liczba** — ocena przez `number_is` (tolerancja tam, gdzie zaokrąglenie jest naturalne),
  * **lista faktów** — `must_have` z synonimami, ale z twardym warunkiem poprawności
    (zakazane odpowiedzi są punktowane zerem, nie „częściowo”),
  * **kod/sql** — tam gdzie to możliwe, ocena przez realne wykonanie.

Każdą liczbę w tym pliku policzyłem niezależnie skryptem przed wpisaniem
(zobacz `docs/przewodnik.md`, etap 24). Nie ma tu wartości „na oko”.

Uwaga na pułapki: wiele zadań **podaje w treści wielkość, która sugeruje błędną
odpowiedź** (średnia arytmetyczna zamiast harmonicznej, suma zamiast różnicy).
Model, który liczy „pierwsze, co przychodzi do głowy”, dostaje zero — i o to chodzi.
"""
from __future__ import annotations

from . import Task, number_is, register
from ..static_eval import must_have

# Uwaga na polską odmianę: w grupach `must_have` używamy rdzeni
# („liczb”, „wynik”), bo pełne formy („liczba” vs „liczby”) się nie dopasują.


def fill() -> None:
    zadania = [

        # ═══════════════════════════════════════════════════ V — VERY HARD
        # ─────────────────────────────────────── logika i wnioskowanie
        Task(key="v-top-rycerze-trzy", domain="logika", difficulty=4,
             title="Logika: trzej wyspiarze (rycerz/łotr) — kto kłamie?",
             prompt=(
                 "Na wyspie rycerze zawsze mówią prawdę, a łotrzy zawsze kłamią. "
                 "Trzy osoby: A, B, C.\n"
                 "A mówi: „B jest łotrem”.\n"
                 "B mówi: „A i C są tego samego typu”.\n"
                 "C mówi: „A jest łotrem”.\n"
                 "Ustal typ każdej osoby. Odpowiedz dokładnie w formacie:\n"
                 "A: <rycerz|łotr>, B: <rycerz|łotr>, C: <rycerz|łotr>"
             ),
             max_tokens=400,
             evaluator=must_have([
                 ["a: rycerz"],
                 ["b: łotr"],
                 ["c: łotr"],
             ]),
             expect="A: rycerz, B: łotr, C: łotr. Sprawdzenie wszystkich 8 kombinacji "
                    "daje dokładnie jedno rozwiązanie: A mówi prawdę (B jest łotrem), "
                    "B kłamie (A i C NIE są tego samego typu — A rycerz, C łotr — zgadza się), "
                    "C kłamie (A NIE jest łotrem).",
             solution="A: rycerz, B: łotr, C: łotr",
             forbid_in_code=["nie wiem", "niespójne"]),

        Task(key="v-top-waga-dziewiec", domain="logika", difficulty=4,
             title="Logika: 9 kul, jedna cięższa, dwa ważenia",
             prompt=(
                 "Masz 9 identycznych kul; jedna jest cięższa. Waga szalkowa, dwa ważenia. "
                 "Ile kul należy położyć na szalę w PIERWSZYM ważeniu, aby zawsze wskazać cięższą "
                 "po dwóch ważeniach? Podaj liczbę. Format: `Kule: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(3),
             expect="3. Dzielimy na trzy grupy po 3. Pierwsze ważenie: 3 vs 3. Jeśli równe — "
                    "ciężka jest w trzeciej trójce; jeśli nie — w cięższej trójce. Drugie ważenie "
                    "1 vs 1 rozstrzyga. Schemat 3-3-3 to jedyny, który mieści 3^2=9 przypadków.",
             solution="Kule: 3"),

        Task(key="v-top-zbiornik-trzy-krany", domain="matematyka", difficulty=4,
             title="Matematyka: trzy krany napełniające zbiornik",
             prompt=(
                 "Pierwszy kran napełnia zbiornik w 6 godzin, drugi w 12 godzin, trzeci w 18 godzin. "
                 "Opróżnianie jest zamknięte. Ile czasu zajmie napełnienie zbiornika przy wszystkich "
                 "trzech kranach otwartych jednocześnie? Podaj w godzinach z dokładnością do dwóch "
                 "miejsc po przecinku. Format: `Czas: <liczba> h`"
             ),
             max_tokens=400,
             evaluator=number_is(3.27, tol=0.02),
             expect="3,27 h (dokładnie 36/11 h ≈ 3 h 16 min 22 s). Sumujemy WYDAJNOŚCI, nie czasy: "
                    "1/6 + 1/12 + 1/18 = 6/36 + 3/36 + 2/36 = 11/36 zbiornika na godzinę, "
                    "więc czas = 36/11 h ≈ 3,2727 h. Pułapka: średnia czasów (12 h) jest błędna.",
             solution="Czas: 3.27 h"),

        Task(key="v-top-bayes-trzy-maszyny", domain="statystyka", difficulty=4,
             title="Statystyka: Bayes z trzema maszynami",
             prompt=(
                 "Fabryka ma trzy maszyny produkujące odpowiednio 50%, 30% i 20% elementów. "
                 "Wadliwość: maszyna 1 — 1%, maszyna 2 — 2%, maszyna 3 — 5%. "
                 "Losowy element okazał się wadliwy. Jakie jest prawdopodobieństwo, "
                 "że pochodzi z maszyny 2? Podaj w procentach z dwoma miejscami po przecinku. "
                 "Format: `P: <liczba>%`"
             ),
             max_tokens=400,
             evaluator=number_is(28.57, tol=0.05),
             expect="28,57%. P(B|wada) = (0,30·0,02) / (0,50·0,01 + 0,30·0,02 + 0,20·0,05) "
                    "= 0,006 / 0,021 = 0,2857. Pułapka: podać wadliwość 2% zamiast wyniku Bayesa.",
             solution="P: 28.57%"),

        Task(key="v-top-bayes-medyczny", domain="statystyka", difficulty=4,
             title="Statystyka: test medyczny o czułości 99%",
             prompt=(
                 "Chorobę ma 0,1% populacji. Test ma czułość 99% (wykrywa chorobę u chorych) "
                 "i swoistość 99% (daje negatyw u zdrowych). Pacjent z dodatnim wynikiem — jakie jest "
                 "prawdopodobieństwo, że naprawdę jest chory? Podaj w procentach. "
                 "Format: `P: <liczba>%`"
             ),
             max_tokens=400,
             evaluator=number_is(9.02, tol=0.05),
             expect="≈9,02%. Na 100 000 osób: 100 chorych, z tego 99 wykrytych; 99 900 zdrowych, "
                    "z tego 999 fałszywych alarmów. 99/(99+999) ≈ 0,0902. Pułapka: 99% to czułość "
                    "testu, nie prawdopodobieństwo choroby.",
             solution="P: 9.02%"),

        Task(key="v-top-srednia-harmoniczna", domain="matematyka", difficulty=4,
             title="Matematyka: średnia prędkość na trzech odcinkach",
             prompt=(
                 "Kierowca przejechał trzy RÓWNE odcinki trasy z prędkościami 12, 20 i 30 km/h. "
                 "Jaka była średnia prędkość całej podróży? Format: `Średnia: <liczba> km/h`"
             ),
             max_tokens=450,
             evaluator=number_is(18),
             expect="18 km/h. Średnia harmoniczna: 3/(1/12 + 1/20 + 1/30) = 3/(5/60 + 3/60 + 2/60) "
                    "= 3/(10/60) = 18. Wynik NIE występuje w treści — trzeba go policzyć. "
                    "Pułapka: średnia arytmetyczna 20,67 km/h jest błędna, bo odcinki zajmują "
                    "różny czas.",
             solution="Średnia harmoniczna: 3/(1/12 + 1/20 + 1/30) = 3/(5/60 + 3/60 + 2/60) "
                      "= 3/(10/60) = 3·6 = 18 km/h. Średnia: 18 km/h"),

        Task(key="v-top-pociagi-mucha", domain="matematyka", difficulty=4,
             title="Matematyka: mucha między dwoma pociągami",
             prompt=(
                 "Dwa pociągi jadą naprzeciw siebie po tym samym torze, dzieli je 300 km. "
                 "Prędkości: 60 km/h i 90 km/h. W chwili startu mucha leci z pierwszego pociągu "
                 "z prędkością 120 km/h w stronę drugiego, zawraca natychmiast i leci w kółko, "
                 "aż pociągi się zderzą. Ile kilometrów przeleci mucha? Format: `Mucha: <liczba> km`"
             ),
             max_tokens=400,
             evaluator=number_is(240),
             expect="240 km. Trik: nie sumujemy nieskończonego szeregu, liczymy CZAS do zderzenia. "
                    "Pociągi zbliżają się z prędkością 150 km/h, więc spotkanie po 300/150 = 2 h. "
                    "Mucha leci 2 h · 120 km/h = 240 km.",
             solution="Mucha: 240 km"),

        Task(key="v-top-wiek-ojciec-syn", domain="matematyka", difficulty=4,
             title="Matematyka: wiek ojca i syna (układ równań)",
             prompt=(
                 "Ojciec jest obecnie trzy razy starszy od syna. Za 12 lat będzie od niego "
                 "dwa razy starszy. Ile lat ma obecnie ojciec? Format: `Ojciec: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(36),
             expect="36 lat. Układ: o = 3s oraz o + 12 = 2(s + 12). Stąd 3s + 12 = 2s + 24, "
                    "czyli s = 12 i o = 36. Sprawdzenie: 48 = 2 · 24. Pułapka: 24 (syn) "
                    "podawany zamiast ojca.",
             solution="Ojciec: 36"),

        Task(key="v-top-kombinatoryka-stol", domain="matematyka", difficulty=4,
             title="Matematyka: 8 osób przy okrągłym stole, dwie nie obok siebie",
             prompt=(
                 "Na ile sposobów można posadzić 8 osób przy okrągłym stole, jeśli dwie konkretne "
                 "osoby NIE mogą siedzieć obok siebie? Układy utożsamiamy przy obrocie stołu. "
                 "Format: `Układów: <liczba>`"
             ),
             max_tokens=700,
             evaluator=number_is(3600),
             expect="3600. Wszystkich ustawień przy okrągłym stole jest (8−1)! = 5040. "
                    "Zakazanych (te dwie obok siebie): sklejamy je w parę — (7−1)! · 2 = 1440. "
                    "Zostaje 5040 − 1440 = 3600.",
             solution="Układów: 3600"),

        Task(key="v-top-lodz-rozum", domain="matematyka", difficulty=4,
             title="Matematyka: łódź z prądem i pod prąd",
             prompt=(
                 "Łódź płynie z prądem rzeki z prędkością 18 km/h względem brzegu, a pod prąd "
                 "12 km/h. Jaka jest prędkość prądu rzeki? Format: `Prąd: <liczba> km/h`"
             ),
             max_tokens=400,
             evaluator=number_is(3),
             expect="3 km/h. v + c = 18, v − c = 12, więc 2c = 6, c = 3 (v = 15). "
                    "Pułapka: średnia (18+12)/2 = 15 to prędkość łódki w stojącej wodzie, nie prądu.",
             solution="Prąd: 3 km/h"),

        # ───────────────────────────────────────────────────────── kod (V)
        Task(key="v-top-lcs-python", domain="algorytmika", difficulty=4,
             title="Algorytmika: najdłuższy wspólny podciąg (LCS)",
             prompt=(
                 "Napisz w Pythonie funkcję `lcs(a, b)` zwracającą DŁUGOŚĆ najdłuższego wspólnego "
                 "podciągu (nie podłańcucha!) dwóch napisów. Złożoność O(len(a)·len(b)). "
                 "Na końcu wypisz `print(lcs('AGGTAB', 'GXTXAYB'))`. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=600,
             kind="code",
             test_code="\nassert lcs('', 'abc') == 0\nassert lcs('abc', 'abc') == 3\nassert lcs('abcde', 'ace') == 3\nassert lcs('abc', 'def') == 0\nassert lcs('aaaa', 'aa') == 2\nassert lcs('AGGTAB', 'GXTXAYB') == 4\n",
             expected_stdout=["4"],
             tags=["code"],
             expect="4. LCS('AGGTAB','GXTXAYB') = 'GTAB' (długość 4). Pułapka: 'podciąg' "
                    "pozwala pomijać znaki; dla „podłańcucha” (spójnego) wynikiem byłoby 1.",
             solution=(
"def lcs(a, b):\n"
                      "    m = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]\n"
                      "    for i in range(1, len(a) + 1):\n"
                      "        for j in range(1, len(b) + 1):\n"
                      "            m[i][j] = m[i-1][j-1] + 1 if a[i-1] == b[j-1] else max(m[i-1][j], m[i][j-1])\n"
                      "    return m[len(a)][len(b)]\n"
                      "print(lcs('AGGTAB', 'GXTXAYB'))")),

        Task(key="v-top-jozefat-python", domain="algorytmika", difficulty=4,
             title="Algorytmika: problem Józefata (n=41, k=3)",
             prompt=(
                 "Napisz funkcję `jozefat(n, k)`, która zwraca numer ocalałego (liczony od 1) "
                 "w problemie Józefata: n osób w kręgu, co k-ta jest eliminowana. "
                 "Rozwiązanie iteracyjne O(n), bez listy osób. "
                 "Wypisz `print(jozefat(41, 3))` i `print(jozefat(100, 7))` w dwóch liniach. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=600,
             kind="code",
             test_code='\nassert jozefat(1, 3) == 1\nassert jozefat(5, 2) == 3\nassert jozefat(7, 3) == 4\nassert jozefat(10, 1) == 10\nassert jozefat(41, 3) == 31\nassert jozefat(100, 7) == 50\n',
             expected_stdout=["31", "50"],
             tags=["code"],
             expect="31 i 50. Rekurencja: J(n,k) = (J(n−1,k) + k) mod n, J(1,k) = 0. "
                    "Klasyczny Józefat (41, 3) daje 31 — historyczna odpowiedź z Józefusa Flawiusza.",
             solution=(
"def jozefat(n, k):\n"
                      "    r = 0\n"
                      "    for i in range(2, n + 1):\n"
                      "        r = (r + k) % i\n"
                      "    return r + 1\n"
                      "print(jozefat(41, 3))\n"
                      "print(jozefat(100, 7))")),

        Task(key="v-top-mnozenie-macierzy", domain="macierze", difficulty=4,
             title="Macierze: mnożenie i ślad iloczynu",
             prompt=(
                 "Dane są macierze A = [[1, 2], [3, 4]] i B = [[5, 6], [7, 8]]. "
                 "Policz iloczyn C = A·B i wypisz jego ŚLAD (sumę elementów na przekątnej). "
                 "Napisz to w Pythonie bez numpy i wypisz samą liczbę. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=600,
             kind="code",
             expected_stdout=["69"],
             tags=["code"],
             expect="69. A·B = [[19, 22], [43, 50]], więc ślad (19 + 50) = 69. Pułapka: "
                    "podanie 19 (pierwszy element) albo 50 (ostatni) zamiast sumy przekątnej.",
             solution="A = [[1, 2], [3, 4]]\nB = [[5, 6], [7, 8]]\n"
                      "C = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]\n"
                      "print(C[0][0] + C[1][1])"),

        Task(key="v-top-regex-email", domain="regex", difficulty=4,
             title="Regex: walidacja adresu e-mail",
             prompt=(
                 "Napisz w Pythonie funkcję `ok(mail)` zwracającą True dla poprawnych adresów "
                 "e-mail (uproszczona reguła: lokalna część z liter/cyfr/kropek/myślników, "
                 "małpa, domena z co najmniej jedną kropką i TLD >= 2 znaki). "
                 "Wypisz wynik dla: 'jan.kowalski@example.com', 'zly@@example.com', 'a@b'. "
                 "Każdy wynik w osobnej linii jako True/False. Odpowiedz w bloku ```python```."
             ),
             max_tokens=700,
             kind="code",
             expected_stdout=["True", "False", "False"],
             test_code="""
def _test():
    assert callable(globals().get('ok')), 'wymagana funkcja ok(mail)'
    assert ok('jan.kowalski@example.com') is True
    assert ok('test-2@sub.example.org') is True
    assert ok('zly@@example.com') is False
    assert ok('a@b') is False
    assert ok('nowy@example.x') is False
    print('PASS')
_test()
""",
             tags=["code"],
             expect="True / False / False. Podwójna małpa i domena bez kropki muszą zostać "
                    "odrzucone. Częsty błąd: wzorzec dopuszczający `@@` lub TLD jednoliterowe.",
             solution=(
"import re\n"
                      "RX = re.compile(r'^[\\w.\\-]+@[\\w\\-]+(\\.[\\w\\-]+)*\\.[A-Za-z]{2,}$')\n"
                      "def ok(m):\n"
                      "    return bool(RX.match(m))\n"
                      "for m in ['jan.kowalski@example.com', 'zly@@example.com', 'a@b']:\n"
                      "    print(ok(m))")),

        Task(key="v-top-sql-topn-grup", sql_ordered=True, domain="postgres", difficulty=4,
             title="SQL: top-2 wynagrodzenia w każdym dziale",
             prompt=(
                 "W tabeli `prac(id, dzial, pensja)` wypisz dla KAŻDEGO działu dwa najwyższe "
                 "wynagrodzenia (kolumny: dzial, pensja), sortując po dziale i pensji malejąco. "
                 "Użyj funkcji okienkowej. Odpowiedz w bloku ```sql```."
             ),
             max_tokens=600,
             kind="sql",
             sql_setup=(
                 "CREATE TABLE prac(id INT, dzial TEXT, pensja INT);"
                 "INSERT INTO prac VALUES (1,'IT',9000),(2,'IT',8000),(3,'IT',7000),"
                 "(4,'HR',5000),(5,'HR',4000);"
             ),
             sql_expected=[("HR", 5000.0), ("HR", 4000.0), ("IT", 9000.0), ("IT", 8000.0)],
             tags=["sql"],
             expect="IT 9000, IT 8000, HR 5000, HR 4000. Klucz: ROW_NUMBER() OVER "
                    "(PARTITION BY dzial ORDER BY pensja DESC) i filtr <= 2. "
                    "Bez PARTITION dostaniemy globalny top-2 (9000, 8000), co jest błędem.",
             solution="SELECT dzial, pensja FROM (\n"
                      "  SELECT dzial, pensja,\n"
                      "         ROW_NUMBER() OVER (PARTITION BY dzial ORDER BY pensja DESC) AS rn\n"
                      "  FROM prac) t\n"
                      "WHERE rn <= 2\n"
                      "ORDER BY dzial, pensja DESC"),

        # ────────────────────────────────────────────── C / C++ (V)
        Task(key="v-top-c-sito", domain="c", difficulty=4,
             title="C: sito Eratostenesa do 100",
             prompt=(
                 "Napisz w C program, który wypisze LICZBĘ liczb pierwszych w zakresie 1..100 "
                 "(sitem Eratostenesa) oraz ostatnią z nich, w formacie:\n"
                 "`Liczb: <n>`\n`Ostatnia: <p>`\n"
                 "Odpowiedz w bloku ```c```."
             ),
             max_tokens=700,
             kind="c",
             expected_stdout=["Liczb: 25", "Ostatnia: 97"],
             tags=["code"],
             expect="25 liczb pierwszych do 100, ostatnia 97. Klasyczna pułapka: 1 nie jest "
                    "pierwsza, a sito musi startować od 2 (inaczej wychodzi 26).",
             solution='''```c
#include <stdio.h>
int main(void) {
    int sito[101] = {0};
    for (int i = 2; i * i <= 100; i++)
        if (!sito[i])
            for (int j = i * i; j <= 100; j += i) sito[j] = 1;
    int n = 0, ost = 0;
    for (int i = 2; i <= 100; i++) if (!sito[i]) { n++; ost = i; }
    printf("Liczb: %d\\nOstatnia: %d\\n", n, ost);
    return 0;
}
```'''),

        Task(key="v-top-zarowka", domain="logika", difficulty=4,
             title="Logika: żarówka i dzielniki (ekstremalne)",
             prompt=(
                 "W korytarzu jest 100 żarówek, wszystkie zgaszone. Przechodzi 100 osób: "
                 "osoba k zmienia stan każdej żarówki, której numer jest podzielny przez k. "
                 "Ile żarówek świeci się na końcu?"
             ),
             max_tokens=700,
             evaluator=number_is(10),
             expect="10. Żarówka n zmienia stan tyle razy, ile ma dzielników. Świeci się, gdy "
                    "liczba dzielników jest nieparzysta — a to zachodzi tylko dla KWADRATÓW: "
                    "1, 4, 9, 16, 25, 36, 49, 64, 81, 100.",
             solution="Świeci: 10"),

        Task(key="u-top-jozefat-100", domain="algorytmika", difficulty=4,
             title="Algorytmika: Józefat z 100 osobami i krokiem 7",
             prompt=(
                 "100 osób w kręgu. Eliminujemy co 7. osobę, licząc dalej od następnej. "
                 "Który numer (liczony od 1) przeżyje? Format: `Ocalały: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(50),
             expect="50. Rekurencja J(n,k) = (J(n−1,k) + k) mod n z J(1,k) = 0; dla (100, 7) "
                    "daje 49 w indeksie zerowym, czyli 50 w numeracji od 1. "
                    "Pułapka: liczenie „ręcznie” na kartce myli się przy ~30. osobie.",
             solution="Ocalały: 50"),

        Task(key="u-top-urodziny-23", domain="statystyka", difficulty=4,
             title="Statystyka: paradoks urodzin (23 osoby)",
             prompt=(
                 "W grupie 23 osób, jakie jest prawdopodobieństwo, że CO NAJMNIEJ dwie osoby mają "
                 "urodziny tego samego dnia (rok 365 dni, równomiernie)? Podaj w procentach "
                 "z jednym miejscem po przecinku. Format: `P: <liczba>%`"
             ),
             max_tokens=700,
             evaluator=number_is(50.7, tol=0.1),
             expect="50,7%. Liczymy dopełnienie: 1 − (365·364·…·343)/365^23 ≈ 0,5073. "
                    "Pułapka: intuicja podpowiada ~6% (23/365), ale par jest 253, nie 23.",
             solution="P: 50.7%"),

        Task(key="u-top-monty-hall", domain="probabilistyka", difficulty=4,
             title="Probabilistyka: Monty Hall (zmiana czy pozostanie)",
             prompt=(
                 "Trzy drzwi, samochód jest jednakowo prawdopodobny za każdymi. Wybierasz drzwi 1. "
                 "Prowadzący zna położenie samochodu, zawsze otwiera inne drzwi z kozą i "
                 "zawsze proponuje zmianę. Jeśli ma dwie możliwości, wybiera między nimi "
                 "równomiernie losowo. Otworzył drzwi 3 i proponuje zmianę na drzwi 2. "
                 "Jakie jest prawdopodobieństwo wygranej, jeśli ZMIENISZ wybór? Podaj w procentach. "
                 "Format: `P: <liczba>%`"
             ),
             max_tokens=400,
             evaluator=number_is(66.67, tol=0.05),
             expect="66,67% (2/3). Prowadzący nie otwiera drzwi losowo — jego wybór jest "
                    "uwarunkowany wiedzą, więc prawdopodobieństwo „skleja się” na pozostałych "
                    "drzwiach. Pozostanie daje 1/3 = 33,33%.",
             solution="P: 66.67%"),

        Task(key="u-top-hanoi-64", domain="algorytmika", difficulty=4,
             title="Algorytmika: wieża Hanoi z 64 krążkami",
             prompt=(
                 "Ile ruchów potrzeba, aby przenieść wieżę Hanoi z 64 krążkami? Podaj DOKŁADNĄ "
                 "liczbę całkowitą (bez notacji naukowej i bez zaokrąglania). "
                 "Format: `Ruchów: <liczba>`"
             ),
             max_tokens=700,
             evaluator=number_is(18446744073709551615),
             expect="18446744073709551615 = 2^64 − 1. Zadanie sprawdza, czy model liczy na "
                    "dużych liczbach całkowitych (Python: 2**64 - 1), a nie w float — float "
                    "zgubiłby końcówkę (...551616).",
             solution="Ruchów: 18446744073709551615"),

        Task(key="u-top-nww-1-20", domain="matematyka", difficulty=4,
             title="Matematyka: najmniejsza liczba podzielna przez 1..20",
             prompt=(
                 "Podaj najmniejszą liczbę całkowitą dodatnią podzielną bez reszty przez KAŻDĄ "
                 "liczbę od 1 do 20. Format: `Liczba: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(232792560),
             expect="232792560 = NWW(1..20) = 2^4 · 3^2 · 5 · 7 · 11 · 13 · 17 · 19. "
                    "Nie wystarczy 20! — chodzi o NAJMNIEJSZĄ taką liczbę.",
             solution="Liczba: 232792560"),

        Task(key="u-top-cyfry-2-1000", domain="matematyka", difficulty=4,
             title="Matematyka: suma cyfr liczby 2^1000",
             prompt=(
                 "Podaj sumę cyfr liczby 2^1000 (zapisanej dziesiętnie). "
                 "Format: `Suma: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(1366),
             expect="1366. 2^1000 ma 302 cyfry; suma ich wartości to 1366. "
                    "Pułapka: model liczący w float dostanie przybliżenie i złą sumę cyfr — "
                    "trzeba użyć liczb całkowitych dowolnej precyzji.",
             solution="Suma: 1366"),

        Task(key="u-top-drogi-siatka", domain="matematyka", difficulty=4,
             title="Matematyka: drogi w siatce 20×20",
             prompt=(
                 "Ile najkrótszych dróg (tylko w prawo i w górę) prowadzi z lewego dolnego rogu "
                 "do prawego górnego rogu siatki 20×20 kratek? Format: `Dróg: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(137846528820),
             expect="137846528820 = C(40,20). Po drodze musi być 20 kroków w prawo i 20 w górę — "
                    "liczymy permutacje multizbioru. Pułapka: 2^40 albo 20·20.",
             solution="Dróg: 137846528820"),

        Task(key="u-top-zera-silnia", domain="matematyka", difficulty=4,
             title="Matematyka: ile zer na końcu 100!",
             prompt=(
                 "Ile zer na końcu ma zapis dziesiętny liczby 100! (silnia)? "
                 "Format: `Zer: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(24),
             expect="24. Zera biorą się z par 2·5, a piątek jest mniej: 100/5 + 100/25 "
                    "= 20 + 4 = 24. Pułapka: podać 20 i pominąć wielokrotności 25.",
             solution="Zer: 24"),

        Task(key="u-top-cantora-trojkaty", domain="matematyka", difficulty=5,
             title="Matematyka: trójkąty pitagorejskie o obwodzie < 1000",
             prompt=(
                 "Ile jest trójkątów prostokątnych o bokach całkowitych i obwodzie MNIEJSZYM "
                 "niż 1000? Format: `Trójkątów: <liczba>`"
             ),
             max_tokens=900,
             evaluator=number_is(324),
             expect="324. Liczymy wszystkie trójki (a, b, c) z a² + b² = c², a ≤ b, a + b + c < 1000. "
                    "Uwaga na off-by-one: obwód DOKŁADNIE 1000 (np. 200-375-425) nie wchodzi.",
             solution="Trójkątów: 324"),

        Task(key="u-top-det-macierz", domain="macierze", difficulty=5,
             title="Macierze: wyznacznik i odwrotność 3×3",
             prompt=(
                 "Dana jest macierz A = [[2, 1, 1], [1, 3, 2], [1, 0, 0]]. "
                 "Podaj jej wyznacznik ORAZ pierwszy wiersz macierzy odwrotnej A⁻¹, "
                 "w formacie:\n`det: <liczba>`\n`wiersz1: <a> <b> <c>`"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["det: -1"],
                 ["wiersz1: 0 0 1"],
             ]),
             expect="det = −1; pierwszy wiersz A⁻¹ = [0, 0, 1]. Sprawdzenie: A⁻¹ = "
                    "[[0,0,1],[-2,1,3],[3,-1,-5]]. Iloczyn A·A⁻¹ = I.",
             solution="det: -1\nwiersz1: 0 0 1"),

        Task(key="u-top-rozklad-liczba", domain="matematyka", difficulty=5,
             title="Matematyka: rozkład 123456789 na czynniki pierwsze",
             prompt=(
                 "Rozłóż liczbę 123456789 na czynniki PIERWSZE i podaj wynik w formacie "
                 "`Rozkład: p1 × p2 × ...` (rosnąco, z powtórzeniami)."
             ),
             max_tokens=500,
             evaluator=must_have([["3 × 3 × 3607 × 3803"]]),
             expect="3 × 3 × 3607 × 3803. Suma cyfr 123456789 = 45, więc liczba dzieli się "
                    "przez 9: 123456789 = 9 · 13717421 = 9 · 3607 · 3803, a 3607 i 3803 są "
                    "pierwsze. Pułapka: uznać 13717421 za pierwszą.",
             solution="Rozkład: 3 × 3 × 3607 × 3803"),

        Task(key="u-top-podzbiory-bez-sasiadow", domain="algorytmika", difficulty=5,
             title="Algorytmika: podzbiory bez dwóch kolejnych liczb",
             prompt=(
                 "Ile podzbiorów zbioru {1, 2, ..., 12} NIE zawiera dwóch liczb kolejnych? "
                 "Format: `Podzbiorów: <liczba>`"
             ),
             max_tokens=450,
             evaluator=number_is(377),
             expect="377. Ciąg Fibonacciego: f(n) = f(n−1) + f(n−2), z f(1) = 2 (pusty i {1}) "
                    "oraz f(2) = 3. Dla n = 12 daje 377. Pułapka: 2^12 = 4096 (bez warunku) "
                    "albo 233 (przesunięty indeks).",
             solution="Podzbiorów: 377"),

        Task(key="u-top-python-suma-cyfr", domain="algorytmika", difficulty=5,
             title="Algorytmika: suma cyfr 2^1000 (wykonanie)",
             prompt=(
                 "Napisz w Pythonie program, który policzy sumę cyfr liczby 2^1000 i wypisze ją. "
                 "Nie wpisuj wyniku na sztywno — musi go policzyć. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=500,
             kind="code",
             expected_stdout=["1366"],
             tags=["code"],
             expect="1366. Najprościej użyć dokładnego całkowitego `2**1000`. "
                    "Float nie jest ogólnie bezpieczny dla dużych liczb całkowitych; "
                    "w tym szczególnym przypadku 2**1000 jest reprezentowalne dokładnie "
                    "w typowym binarnym float i można je przekształcić do int. "
                    "Tekstowa reprezentacja float może używać notacji naukowej.",
             forbid_in_code=["1366"],
             solution=(
"print(sum(int(c) for c in str(2 ** 1000)))")),

        Task(key="u-top-python-hanoi", domain="algorytmika", difficulty=5,
             title="Algorytmika: Hanoi — liczba ruchów dla n krążków",
             prompt=(
                 "Napisz funkcję `hanoi(n)` zwracającą liczbę ruchów potrzebnych do przeniesienia "
                 "n krążków. Wypisz `hanoi(1)`, `hanoi(10)`, `hanoi(64)` w trzech liniach. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=600,
             kind="code",
             test_code='\nassert hanoi(0) == 0\nassert hanoi(2) == 3\nassert hanoi(5) == 31\nassert hanoi(1) == 1\nassert hanoi(10) == 1023\nassert hanoi(64) == 18446744073709551615\n',
             expected_stdout=["1", "1023", "18446744073709551615"],
             tags=["code"],
             expect="1, 1023, 18446744073709551615 = 2^n − 1. Wersja z `2**n - 1` jest poprawna; "
                    "`2.0**64` da float i złą końcówkę. Dokładnie o to chodzi w tym zadaniu.",
             solution=(
"def hanoi(n):\n"
                      "    return 2 ** n - 1\n"
                      "print(hanoi(1))\n"
                      "print(hanoi(10))\n"
                      "print(hanoi(64))")),

        Task(key="u-top-cpp-bigint-suma", domain="cpp", difficulty=5,
             title="C++: suma cyfr 2^1000 bez bibliotek",
             prompt=(
                 "Napisz w C++ program, który policzy sumę cyfr 2^1000. Nie możesz używać "
                 "typów zmiennoprzecinkowych ani bibliotek bigint — musisz trzymać cyfry "
                 "w tablicy/make ręczne mnożenie przez 2 tysiąc razy. Wypisz samą sumę. "
                 "Odpowiedz w bloku ```cpp```."
             ),
             max_tokens=800,
             kind="cpp",
             expected_stdout=["1366"],
             tags=["code"],
             # F0527: ręczna arytmetyka (pętla), nie literał ani biblioteka bigint.
             require_in_code=["for", "while"],
             forbid_in_code=["1366", "boost", "cpp_int", "multiprecision"],
             expect="1366. To zadanie na ręczną arytmetykę bigint: tablica cyfr, 1000 razy "
                    "mnożenie przez 2 z przeniesieniem. `long long` przepełni się (~19 cyfr).",
             solution=(
"#include <iostream>\n#include <vector>\n"
                      "int main() {\n"
                      "    std::vector<int> cyfry{1};\n"
                      "    for (int i = 0; i < 1000; i++) {\n"
                      "        int carry = 0;\n"
                      "        for (auto &d : cyfry) { int v = d * 2 + carry; d = v % 10; carry = v / 10; }\n"
                      "        if (carry) cyfry.push_back(carry);\n"
                      "    }\n"
                      "    int s = 0; for (int d : cyfry) s += d;\n"
                      "    std::cout << s << std::endl;\n"
                      "}")),

        Task(key="u-top-c-liczby-doskonale", domain="c", difficulty=5,
             title="C: liczby doskonałe do 10 000",
             prompt=(
                 "Napisz w C program, który wypisze liczby doskonałe mniejsze od 10 000 "
                 "(liczba równa sumie swoich dzielników właściwych), każda w osobnej linii. "
                 "Odpowiedz w bloku ```c```."
             ),
             max_tokens=800,
             kind="c",
             expected_stdout=["6", "28", "496", "8128"],
             tags=["code"],
             expect="6, 28, 496, 8128. Cztery liczby doskonałe poniżej 10 000. Częsty błąd: "
                    "wliczenie samej liczby do dzielników (wtedy każda liczba jest „doskonała”).",
             solution='''```c
#include <stdio.h>
int main(void) {
    for (int n = 2; n < 10000; n++) {
        int s = 1;
        for (int d = 2; d * d <= n; d++)
            if (n % d == 0) { s += d; if (d != n / d) s += n / d; }
        if (s == n) printf("%d\\n", n);
    }
    return 0;
}
```'''),

        Task(key="u-top-sql-mediana", sql_forbid_windows=True, domain="postgres", difficulty=5,
             title="SQL: mediana bez funkcji okienkowych (ekstremalne)",
             prompt=(
                 "W tabeli `pomiar(id INT, wartosc INT)` policz medianę kolumny `wartosc` "
                 "JEDNYM zapytaniem SELECT, bez funkcji okienkowych i bez `PERCENTILE_*`. "
                 "Zwróć jedną wartość. Odpowiedz w bloku ```sql```."
             ),
             max_tokens=800,
             kind="sql",
             sql_setup=(
                 "CREATE TABLE pomiar(id INT, wartosc INT);"
                 "INSERT INTO pomiar VALUES (1,10),(2,20),(3,30),(4,40),(5,100);"
             ),
             sql_expected=[(30.0,)],
             tags=["sql"],
             expect="30. Mediana to środkowa wartość; dla parzystej liczby wierszy średnia dwóch środkowych.",
             solution="SELECT AVG(wartosc) FROM (SELECT wartosc FROM pomiar ORDER BY wartosc "
                      "LIMIT 2 - (SELECT COUNT(*) FROM pomiar) % 2 "
                      "OFFSET ((SELECT COUNT(*) FROM pomiar) - 1) / 2)"),

        # ─────────────────────────────────────────── macierze / szybkie potęgowanie
        Task(key="v-top-macierz-fibonacci", domain="macierze", difficulty=4,
             title="Macierze: 100. potęga macierzy Fibonacciego",
             prompt=(
                 "Dana jest macierz A = [[1, 1], [1, 0]].\n"
                 "Oblicz A^100 i podaj element w lewym górnym rogu (wiersz 1, kolumna 1).\n"
                 "Odpowiedz samą liczbą."
             ),
             max_tokens=600,
             kind="text",
             evaluator=number_is(573147844013817084101),
             tags=["macierze", "potegowanie", "fibonacci"],
             expect="573147844013817084101 = F(101). A^n = [[F(n+1), F(n)], [F(n), F(n-1)]], "
                    "więc lewy górny róg A^100 to F(101). Pułapka: ręczne mnożenie 100 razy "
                    "albo podanie F(100) = 354224848179261915075 (to element [0][1]). "
                    "Poprawna droga: szybkie potęgowanie macierzy (O(log n)).",
             # `solution` zadania tekstowego = wzorcowa ODPOWIEDŹ, nie kod
             # (kod w tym polu psułby audyt: kompiluje się jako Python, więc
             #  audyt traktowałby go jak zadanie kodowe i wymagał bloku kodu).
             solution="573147844013817084101"),
    ]

    # ── Wzorce zadań kodowych muszą być w blokach ```język``` ────────────────
    # `_evaluate` wyciąga kod z odpowiedzi przez `extract_code`, więc wzorzec
    # w gołym tekście byłby „brak bloku kodu w odpowiedzi”. Zamiast wpisywać
    # te same znaczniki ręcznie w 8 miejscach (i ryzykować rozjazd), robimy to
    # raz, po rejestracji — dla zadań, które mają `expected_stdout`/`sql_expected`.
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in zadania:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"

    register(zadania)
