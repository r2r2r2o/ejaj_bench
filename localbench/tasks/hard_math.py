"""Trudna matematyka: pułapki, w których naiwna ścieżka daje inną liczbę niż poprawna.

Każde zadanie ma konkretny wynik liczbowy policzony niezależnie (patrz `calculations.md`
w komentarzu przy zadaniu — liczby są sprawdzone skryptem podczas audytu).
Oceniamy przez `number_is`, więc model nie dostanie punktu za „ładne rozumowanie”
z błędnym wynikiem, ani nie straci punktu za inny zapis tej samej liczby.
"""
from __future__ import annotations

from . import Task, number_is, register
from ..static_eval import must_have
from ..util import numbers


def _two_numbers(a: float, b: float):
    """Dwie przypisane wielkości; krótka para bez etykiet jest w kolejności pytania."""
    import re
    from ..util import fold_diacritics
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = fold_diacritics((text or '').lower()).replace('−', '-').replace('**', '')
        first = re.compile(r'(?<!\w)(?:y_?w|wspolrzedn\w*\s+(?:y|wierzcholk\w*)|wierzcholek\w*\s+(?:ma\s+)?y)\s*(?:=|:|wynosi|to)\s*')
        second = re.compile(r'\bsum\w*(?:\s+(?:obu\s+)?miejsc\s+zerowych)?\s*(?:=|:|wynosi|to)\s*')
        def assigned(pattern):
            values = []
            for match in pattern.finditer(body):
                tail = re.split(r'[;\n]|,(?!\d)|\.(?!\d)', body[match.end():], maxsplit=1)[0]
                tail = re.split(r'\b(?:suma|natomiast|a\s+suma)\b', tail, maxsplit=1)[0]
                vals = numbers(tail)
                if vals:
                    values.append(vals[-1])
            return values
        vertex, total = assigned(first), assigned(second)
        if vertex and total:
            ok = all(abs(v-a) < .01 for v in vertex) and all(abs(v-b) < .01 for v in total)
            return (1.0, 'wartości przypisane do wielkości') if ok else (0.0, 'błędne przypisanie wartości')
        if not vertex and not total and re.fullmatch(r'\s*-?\d+(?:[.,]\d+)?\s*(?:,|;|\s+i\s+)\s*-?\d+(?:[.,]\d+)?\s*[.!]?\s*', body):
            vals = numbers(body)
            ok = len(vals) == 2 and abs(vals[0]-a) < .01 and abs(vals[1]-b) < .01
            return (1.0, 'para w kolejności pytania') if ok else (0.0, 'błędna para wyników')
        return 0.0, 'brak rozpoznawalnych dwóch przypisań'
    return _ev


def fill() -> None:
    register([
        # ------------------------------------------------ trudne (d3)
        Task(key="mat-hard-1-zakup", domain="matematyka", difficulty=3,
             title="Matematyka: dwa rabaty to nie ich suma",
             prompt=("Cena katalogowa to 240 zł. Klient dostaje rabat 20%, a potem na już obniżoną "
                     "cenę kolejne 15%. Ile zapłaci? Uwaga: 35% rabatu da inną kwotę — policz "
                     "poprawnie i podaj wynik w złotych."),
             max_tokens=350,
             evaluator=number_is(163.2, tol=0.05),
             expect="163,20 zł. 240 × 0,8 = 192; 192 × 0,85 = 163,20. Rabat „35%” dałby 156 zł — "
                    "i to jest pułapka: dwa rabaty składają się mnożnikowo, nie addytywnie.",
             solution="240 × 0,80 = 192 zł po pierwszym rabacie. 192 × 0,85 = 163,20 zł po drugim. "
                      "Składanie rabatów jest mnożeniem (0,8 × 0,85 = 0,68, czyli efektywnie 32%, "
                      "a nie 35%)."),

        Task(key="mat-hard-2-sklada-sie", domain="matematyka", difficulty=3,
             title="Matematyka: wzrost i spadek o ten sam procent",
             prompt=("Cena akcji wzrosła o 25%, a potem spadła o 25%. O ile procent zmieniła się "
                     "cena względem początkowej? Podaj wynik ze znakiem (np. -10 dla spadku o 10%)."),
             max_tokens=400,
             evaluator=number_is(-6.25, tol=0.05),
             expect="−6,25%. 100 × 1,25 = 125; 125 × 0,75 = 93,75. Spadek o 6,25%, nie powrót "
                    "do 100 — bo 25% liczone jest od większej podstawy.",
             solution="Start 100. Po wzroście 125. Spadek 25% od 125 to 31,25, więc zostaje 93,75. "
                      "Zmiana: (93,75 − 100)/100 = −6,25%. Procenty nie są symetryczne, bo mają "
                      "różne podstawy."),

        Task(key="mat-hard-3-zbiornik", domain="matematyka", difficulty=3,
             title="Matematyka: napełnianie i opróżnianie",
             prompt=("Pierwszy kran napełnia zbiornik w 5 h, drugi w 15 h, odpływ opróżnia go "
                     "w 10 h. Wszystkie trzy otwarte jednocześnie — po ilu godzinach zbiornik "
                     "się napełni? Pamiętaj, że strumienie się sumują (odpływ działa przeciwnie). "
                     "Podaj liczbę godzin."),
             max_tokens=700,
             evaluator=number_is(6.0, tol=0.02),
             expect="6 godzin. Wydajność netto: 1/5 + 1/15 − 1/10 = 6/30 + 2/30 − 3/30 = 5/30 "
                    "= 1/6 zbiornika na godzinę, więc pełny zbiornik to 6 h. Wynik 6 NIE "
                    "występuje w treści — trzeba go policzyć. Pułapka: pominięcie odpływu daje "
                    "3,75 h (1/5 + 1/15 = 4/15).",
             solution="Wydajności: kran 1 = 1/5, kran 2 = 1/15, odpływ = −1/10 (na godzinę). "
                      "Suma: 6/30 + 2/30 − 3/30 = 5/30 = 1/6 zbiornika na godzinę. "
                      "Pełny zbiornik: 6 godzin."),

        Task(key="mat-hard-4-srednia-harmoniczna", domain="matematyka", difficulty=4,
             title="Matematyka: średnia prędkość na dwóch odcinkach",
             prompt=("Samochód przejechał 60 km z prędkością 30 km/h, a potem 60 km z prędkością "
                     "60 km/h. Jaka była średnia prędkość na całej trasie (w km/h)? "
                     "Uwaga: średnia arytmetyczna 45 km/h jest błędna."),
             max_tokens=450,
             evaluator=number_is(40.0, tol=0.05),
             expect="40 km/h. Czas: 60/30 = 2 h i 60/60 = 1 h, razem 3 h na 120 km → 40 km/h. "
                    "To średnia harmoniczna, nie arytmetyczna — przy równych dystansach waży czas.",
             solution="Czas pierwszego odcinka 60/30 = 2 h, drugiego 60/60 = 1 h. Razem 120 km "
                      "w 3 h → 40 km/h. Średnia arytmetyczna (30+60)/2 = 45 zawyża wynik, bo "
                      "wolniejszy odcinek trwał dłużej."),

        Task(key="mat-hard-5-procent-skladowany", domain="matematyka", difficulty=4,
             title="Matematyka: procent składany i logarytm (bardzo trudne)",
             prompt=("Lokata 5000 zł na 8% rocznie, kapitalizacja roczna. Po ilu PEŁNYCH latach "
                     "saldo przekroczy 7500 zł? Podaj liczbę lat (całkowitą)."),
             max_tokens=450,
             evaluator=number_is(6.0, tol=0.01),
             expect="Po 6 latach. 5000 × 1,08^5 = 7346,64 (za mało), 5000 × 1,08^6 = 7934,37 "
                    "(przekracza 7500). Logarytm: ln(1,5)/ln(1,08) ≈ 5,27 → trzeba 6 PEŁNYCH "
                    "lat. Wynik 6 NIE występuje w treści — żadna podana liczba nim nie jest.",
             solution="Warunek: 5000 × 1,08^n > 7500, czyli 1,08^n > 1,5. n > ln(1,5)/ln(1,08) ≈ 5,27. "
                      "Po 5 latach 7346,64 zł (za mało), po 6 latach 7934,37 zł. Odpowiedź: 6 lat."),

        Task(key="mat-hard-6-prawdopodobienstwo-urodzin", domain="matematyka", difficulty=4,
             title="Matematyka: ile osób, by szansa na wspólną datę > 50%",
             prompt=("W grupie osób szukamy pary z tą samą datą urodzin (zakładamy 365 dni i "
                     "równomierny rozkład). Ile osób wystarczy, by prawdopodobieństwo takiej "
                     "pary przekroczyło 50%? Podaj najmniejszą liczbę osób."),
             max_tokens=800,
             evaluator=number_is(23.0, tol=0.01),
             expect="23 osoby. P(para) = 1 − 365!/[(365−n)!·365^n]. Dla n=22 to 47,6%, dla n=23 — "
                    "50,7%. Pułapka polega na myśleniu o liczbie par (253), a nie o iloczynie "
                    "prawdopodobieństw braku kolizji.",
             solution="Liczba par C(n,2) = n(n−1)/2 i prawdopodobieństwo braku kolizji jako iloczyn. "
                      "Dla n=22: 47,6%; dla n=23: 50,73%. Najmniejsze n, przy którym przekracza "
                      "50%, to 23 osoby."),

        # ------------------------------------------ bardzo trudne (d4)
        Task(key="mat-vhard-1-mieszanie", domain="matematyka", difficulty=5,
             title="Matematyka: mieszanie roztworów (ekstremalne)",
             prompt=("Masz 6 litrów roztworu 40%. Ile litrów czystej wody trzeba dolać, żeby "
                     "otrzymać roztwór 15%? Podaj liczbę litrów."),
             max_tokens=500,
             evaluator=number_is(10.0, tol=0.05),
             expect="10 litrów. Substancji jest 0,40 × 6 = 2,4 l (bez zmian). Ma to być 15% nowej "
                    "objętości: 2,4 / 0,15 = 16 l, więc dolać 16 − 6 = 10 l. Wynik 10 NIE "
                    "występuje w treści — nie da się go odczytać. Pułapka: liczenie procentu "
                    "od 6 l zamiast od nowej objętości (wtedy wychodzi 10,4 — błędnie).",
             solution="Ilość substancji: 0,40 × 6 = 2,4 l — nie zmienia się po dolaniu wody. "
                      "Nowa objętość V spełnia 2,4/V = 0,15, więc V = 16 l. Dolać 16 − 6 = 10 l."),

        Task(key="mat-vhard-2-trojkat-herona", domain="matematyka", difficulty=4,
             title="Matematyka: pole trójkąta bez wysokości",
             prompt=("Trójkąt ma boki 13, 14 i 15 cm. Oblicz jego pole (cm²). "
                     "Podaj wynik bez jednostek."),
             max_tokens=450,
             evaluator=number_is(84.0, tol=0.05),
             expect="84 cm². p = (13+14+15)/2 = 21; pole = √(21·8·7·6) = √7056 = 84. "
                    "Pułapka: szukanie wysokości na siłę albo pomylenie wzoru Herona "
                    "(p zamiast połowy obwodu).",
             solution="Połowa obwodu p = (13+14+15)/2 = 21. Wzór Herona: √(21·(21−13)·(21−14)·(21−15)) "
                      "= √(21·8·7·6) = √7056 = 84 cm²."),

        Task(key="mat-vhard-3-szeregi", domain="matematyka", difficulty=4,
             title="Matematyka: suma szeregu geometrycznego",
             prompt=("Oblicz sumę nieskończonego szeregu: 3/4 + 3/16 + 3/64 + 3/256 + ... Podaj "
                     "wynik jako ułamek dziesiętny."),
             max_tokens=450,
             evaluator=number_is(1.0, tol=0.001),
             expect="1. Szereg geometryczny o a = 3/4 i q = 1/4, suma = a/(1−q) = (3/4)/(3/4) = 1. "
                    "Uwaga: żaden wyraz ani iloraz nie jest równy wynikowi — nie da się go odczytać "
                    "z treści. Częsty błąd: „prawie 1, ale nie 1” albo 0,999.",
             solution="Szereg geometryczny: a = 3/4, q = 1/4, więc S = a/(1−q) = (3/4)/(3/4) = 1. "
                      "Suma jest dokładnie 1, choć żaden wyraz szeregu nie jest równy 1."),

        Task(key="mat-vhard-4-funkcja-kwadratowa", domain="matematyka", difficulty=4,
             title="Matematyka: wierzchołek i miejsca zerowe",
             prompt=("Dana jest funkcja f(x) = 2x² − 12x + 10. Podaj y-ową współrzędną wierzchołka "
                     "paraboli (y_w) oraz sumę obu miejsc zerowych. Napisz obie liczby."),
             max_tokens=800,
             evaluator=_two_numbers(-8.0, 6.0),
             expect="y_w = −8, suma miejsc zerowych = 6. Wierzchołek: x_w = 12/4 = 3, "
                    "f(3) = 18 − 36 + 10 = −8. Miejsca zerowe: x² − 6x + 5 = 0 → x=1, x=5, suma 6.",
             solution="x_w = −b/(2a) = 12/4 = 3, więc y_w = f(3) = 2·9 − 36 + 10 = −8. "
                      "Miejsca zerowe: 2x² − 12x + 10 = 0 → x² − 6x + 5 = 0 → (x−1)(x−5) = 0, "
                      "więc x = 1 i x = 5. Suma = 6."),

        Task(key="mat-vhard-5-logika-liczba", domain="matematyka", difficulty=5,
             title="Matematyka: liczba, która nie istnieje (ekstremalne)",
             prompt=("Czy istnieje liczba naturalna n, dla której n! kończy się dokładnie 5 zerami? "
                     "Rozstrzygnij i uzasadnij rachunkiem. W uzasadnieniu odnieś się do tego, "
                     "jak zmienia się liczba zer przy kolejnych n i dlaczego pewna wartość jest "
                     "przeskakiwana. Jeśli taka liczba istnieje — podaj ją."),
             max_tokens=1000,
             evaluator=must_have([
                 # "NIE" jako WNIOSEK, nie fragment promptu (usunięte TAK/NIE z treści)
                 [["nie istnieje", "nie ma takiej", "nie ma liczby", "odpowiedź nie",
                   "nie, ", "nie.", "nie istnieje taka"]],
                 # mechanizm: silnia i dzielniki 5 (prompt nie zawiera już "wykładnik")
                 [["⌊n/5⌋", "n/5", "przez 5", "piątek", "piatek", "czynnik", "dzielnik 5",
                   "potęg 5", "poteg 5", "liczbie zer"]],
                 # kluczowy przeskok: 25 dokłada DWA czynniki
                 [["dwa czynniki", "podwójn", "podwojn", "24", "przeskok", "pomija", " kwadrat"]],
             ]),
             expect="NIE. Liczba zer to wykładnik 5 w n!: ⌊n/5⌋ + ⌊n/25⌋ + … Dla n=20 są 4 zera, "
                    "dla n=24 też 4, a dla n=25 aż 6 — bo 25 dokłada dwa czynniki 5. Wartość 5 "
                    "nigdy nie występuje, bo przeskok jest z 4 na 6. Odpowiedź: NIE.",
             solution="NIE. Liczba zer = wykładnik 5 w rozkładzie n! (suma ⌊n/5⌋ + ⌊n/25⌋ + …). "
                      "Dla n=20 są 4 zera, dla n=24 nadal 4, a dla n=25 już 6 — bo kwadrat 25 "
                      "dokłada dwa czynniki 5 i powstaje przeskok, który pomija wartość 5. "
                      "Zatem taka liczba naturalna nie istnieje."),
    ])
