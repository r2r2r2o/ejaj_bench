"""Etap 34 — część 1: czwarte zadanie H w dwudziestu dwóch dziedzinach.

Etap 33 podniósł minimum do TRZECH zadań H/V/U w każdej dziedzinie. Przy trzech
jeden trafiony przypadek przesuwa wynik dziedziny o 33 punkty procentowe; przy
czterech — o 25. Etap 34 podnosi próg do czterech i dodaje po jednym zadaniu
w każdej dziedzinie, która miała ich dokładnie trzy.

Poziom H = `difficulty=3` + tag `edge`. Tematy NIE powtarzają 292 istniejących
zadań H (mapa: `rozum-h-ankieta…`, `mat-h-pakowanie…`, `c-h-sizeof…` itd.):

  rozumowanie      — trzy pudełka z podmienionymi etykietami
  matematyka       — spread walutowy nie jest odwrotnością kursu
  dane             — zaokrąglanie na pozycji vs na sumie
  programowanie    — porównywanie liczb zmiennoprzecinkowych
  fizyka           — masa (kg) a ciężar (N)
  statystyka       — korelacja nie jest przyczynowością
  prawdopodob.     — „co najmniej jedno” to 1 − P(żadne)
  macierze         — odwrotność iloczynu w odwrotnej kolejności
  c                — brak zakończenia NUL w buforze
  cpp              — referencja do obiektu tymczasowego
  python           — krotka „niezmienna”, a w środku lista
  azure            — private endpoint a publiczne DNS
  gcp              — rola podstawowa = właściciel w praktyce
  grpc             — strumieniowanie bez backpressure
  postgres         — jsonb bez indeksu wyrażeniowego
  entityframework  — nowa kolumna NOT NULL w migracji na istniejących wierszach
  wnioskowanie     — błąd podziału (ze zbioru na jednostkę)
  bledy            — cache bez unieważnienia po wdrożeniu
  anomalie         — stały próg przy danych sezonowych
  wzorce           — dziedziczenie zamiast kompozycji (krucha baza)
  algorytmika      — zła funkcja mieszająca degeneruje tablicę
  probabilistyka   — oczekiwana liczba prób do pierwszego sukcesu

Reguły z etapów 29–33: grupa `must_have` nie może trafiać w słowa promptu
(pilnuje `test_no_task_scored_by_its_own_prompt` i próg 0,5 z etapu 29),
a rozwiązanie musi zawierać słowo z każdej grupy.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════ ROZUMOWANIE ══
        Task(key="rozum-h-trzy-pudelka-etykiety", domain="rozumowanie",
             difficulty=3, tags=["edge"],
             title="Rozumowanie: trzy pudełka, wszystkie etykiety fałszywe (H)",
             prompt=(
                 "Na stole stoją trzy pudełka z etykietami „jabłka”, „gruszki” i „jabłka i "
                 "gruszki”. Wiadomo, że KAŻDA etykieta jest błędna. Wolno ci wyciągnąć JEDEN "
                 "owoc z JEDNEGO pudełka, nie zaglądając do środka. Jak rozpoznać zawartość "
                 "wszystkich trzech pudełek?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["mieszank"],
                 ["jednorodn", "same jabłka", "same jablka", "same gruszki"],
                 ["wyklucz", "odwrotnoś", "odwrotnos", "przeciwnie"],
                 ["nie wolno", "nie należy", "nie nalezy", "gorszy wybór", "gorszy wybor",
                  "nie rozstrzyga"],
                 ["zostaje", "zostają", "zostaja", "trzecie pudełk", "trzecie pudelk"],
             ]),
             solution=(
                 "Klucz to pudełko z etykietą „JABŁKA I GRUSZKI”: skoro KAŻDA etykieta jest "
                 "BŁĘDNA, w tym pudełku na pewno nie ma mieszanki — są tam wyłącznie jednego "
                 "gatunku owoce. Wyciągasz z niego JEDEN OWOC i to rozstrzyga wszystko: jeśli "
                 "wyszedł owoc jabłkowy, pudełko zawiera SAME JABŁKA. Wtedy etykieta „gruszki” "
                 "nie może zawierać gruszek (jest fałszywa) ani jabłek (te już są), więc musi "
                 "mieć MIESZANKĘ, a trzecie pudełko — same gruszki. Rozumowanie działa "
                 "symetrycznie dla gruszki. Dlaczego nie wolno losować z innego pudełka? Bo "
                 "pudełko „jabłka” przy fałszywej etykiecie może zawierać albo same gruszki, "
                 "albo mieszankę — jeden owoc nie rozstrzyga, który to przypadek; dopiero "
                 "pudełko mieszanki jest z góry JEDNORODNE, więc próbka jest rozstrzygająca. "
                 "To zasada ogólna: szukaj zbioru, którego etykieta wyklucza najwięcej "
                 "możliwości — informacja jest w WYKLUCZENIU, nie w samym owocu."
             ),
             expect="Losować z pudełka „jabłka i gruszki”: jest jednorodne, więc jeden owoc "
                    "rozstrzyga wszystkie trzy."),

        # ═══════════════════════════════════════════════════════════ MATEMATYKA ══
        Task(key="mat-h-spread-walutowy", domain="matematyka",
             difficulty=3, tags=["edge"],
             title="Matematyka: kantor skupuje po 3,90, sprzedaje po 4,10 (H)",
             prompt=(
                 "Kantor skupuje euro po 3,90 zł i sprzedaje po 4,10 zł. Klient wymienia 1000 zł "
                 "na euro, a chwilę później wymienia je z powrotem na złote. Student liczy, że "
                 "„kurs się znosi, bo 4,10 / 3,90 to prawie 1, więc strata jest minimalna”. "
                 "Ile złotych naprawdę stracił klient i jaki to procent?"
             ),
             max_tokens=850,
             evaluator=must_have([
                 ["243,90", "243.90", "243,9", "243 euro", "243,90 euro"],
                 ["951,22", "951.22", "951,2", "951 zł"],
                 ["48,78", "48.78", "48,8", "około 49", "okolo 49", "49 zł"],
                 ["4,88", "4.88", "4,9", "4,87", "ponad 4"],
                 ["nie jest odwrotnoś", "nie jest odwrotnos", "odwrotnoś", "odwrotnos", "spread",
                  "różnica kurs", "roznica kurs"],
             ]),
             solution=(
                 "Klient dostaje 1000 / 4,10 = 243,90 euro. Przy wymianie z powrotem kantor "
                 "kupuje po 3,90, więc dostaje 243,90 · 3,90 = 951,22 zł. Strata wynosi "
                 "48,78 zł, czyli 4,88%. Uwaga na drugą wersję rachunku — gdyby klient wymieniał "
                 "w odwrotnej kolejności (najpierw kupno euro, potem sprzedaż), wynik zależy od "
                 "kierunku, a nie od „odwrotności kursu”. Sedno: SPREAD to RÓŻNICA KURSÓW, a nie "
                 "ich iloraz, i właśnie dlatego dwie transakcje po różnych cenach NIE znoszą "
                 "się. Iloraz 4,10 / 3,90 = 1,051 mówi, że kantor zarabia 5,1% na KAŻDYM "
                 "pełnym obrocie — ale strata klienta nie jest równa temu procentowi, bo "
                 "procenty liczy się od różnych podstaw (od złotówek przy kupnie, od euro przy "
                 "sprzedaży). To typowy błąd: „kurs kupna i sprzedaży są prawie równe, więc "
                 "nic nie tracę”. W praktyce spread jest kosztem STAŁYM na obrót, a nie "
                 "odwrotnością kursu; przy wymianie w obie strony traci się zawsze, choćby kurs "
                 "wrócił do punktu wyjścia."
             ),
             expect="243,90 EUR, potem 951,22 zł — strata 48,78 zł (4,88%); spread to różnica "
                    "kursów, nie odwrotność."),

        # ════════════════════════════════════════════════════════════════ DANE ══
        Task(key="dane-h-zaokraglanie-na-sumie", domain="dane",
             difficulty=3, tags=["edge"],
             title="Dane: faktura zaokrąglona raz czy sto razy (H)",
             prompt=(
                 "Faktura ma 100 pozycji po 0,035 zł netto każda. System liczy VAT 23% od każdej "
                 "pozycji osobno, zaokrągla do groszy i sumuje. Klient twierdzi, że suma jest "
                 "zawyżona, bo „VAT liczy się od sumy”. Kto ma rację i jaka jest różnica?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["0,81", "0.81", "81 groszy", "0,805"],
                 ["3,50", "3.50", "3,5", "4,31", "4.31"],
                 ["0,19", "0.19", "19 groszy", "zawyż", "zawyzz", "zawyzenie"],
                 ["100 razy", "sto razy", "na każd",
                  "zaokrąglanie kumuluje", "kumuluj"],
                 ["błąd", "blad", "kumulacj", "narast"],
             ]),
             solution=(
                 "Rację ma klient. Correct jest liczenie VAT OD SUMY, a nie od każdej pozycji "
                 "osobno: 100 · 0,035 = 3,50 zł netto, VAT 23% = 0,805 zł → 0,81 zł, brutto "
                 "4,31 zł. System liczący osobno robi ZAOKRĄGLANIE 100 RAZY: VAT od jednej "
                 "pozycji to 0,00805 zł, a po zaokrągleniu do groszy — 0,01 zł. Suma daje więc "
                 "100 · 0,01 = 1,00 zł VAT zamiast 0,81 zł, czyli 0,19 zł różnicy (około 23%) — "
                 "i to przy pozycji wartej trzy grosze. To BŁĄD ZAOKRĄGLEŃ, który KUMULUJE się "
                 "wraz z liczbą pozycji: każda zaokrąglana wartość to +/−0,005 zł, a przy "
                 "stu pozycjach KUMULACJA może sięgnąć groszy, przy tysiącach — złotówek. "
                 "Reguła podatkowa i księgowa jest jednoznaczna: podstawą opodatkowania jest "
                 "SUMA netto dokumentu, VAT liczy się raz i raz się go zaokrągla; zaokrąglanie "
                 "pozycji dopuszczalne tylko jako wartość pomocnicza, nigdy jako podstawa sumy. "
                 "Wniosek ogólny: zaokrąglaj na końcu, nie w środku — i nie licz sumy z liczb, "
                 "które już zostały zaokrąglone."
             ),
             expect="VAT liczy się od sumy: 3,50 zł netto → 0,81 zł VAT. Zaokrąglanie pozycji "
                    "kumuluje błąd (0,01 × 100)."),

        # ═══════════════════════════════════════════════════════ PROGRAMOWANIE ══
        Task(key="prog-h-porownanie-float", domain="programowanie",
             difficulty=3, tags=["edge"],
             title="Programowanie: 0,1 + 0,2 nie równa się 0,3 (H)",
             prompt=(
                 "W Pythonie `0.1 + 0.2 == 0.3` daje `False`. W C `0.1f + 0.2f == 0.3f` też "
                 "daje fałsz, a w niektórych językach prawdę — zależnie od typu. Wyjaśnij, "
                 "skąd bierze się różnica i jak poprawnie porównywać liczby zmiennoprzecinkowe."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["dwójkow", "dwojkow", "binarn", "bit"],
                 ["nieskończon", "nieskonczon", "nie ma skończonego", "okresow", "przybliżeni",
                  "przyblizenie"],
                 ["epsilon", "tolerancj", "margines", "nie dokładnie", "nie dokladnie"],
                 ["isclose", "math.isclose", "abs(", "fabs(", "wartość bezwzględn", "wartosc bezwzgledn"],
                 ["dziesiętn", "dziesietn", "decimal", "grosz", "ustalonym przecinku",
                  "staloprzecinkow"],
             ]),
             solution=(
                 "Wszystko bierze się z reprezentacji DWÓJKOWEJ: liczba 0,1 nie ma skończonego "
                 "rozwinięcia w systemie o podstawie 2, tak samo jak 1/3 nie ma skończonego "
                 "rozwinięcia dziesiętnie. Typ `double` zapisuje więc przybliżenie, a wynik "
                 "dodawania to 0,30000000000000004 — różnica jest w ostatnich BITACH, nie w "
                 "arytmetyce. Porównanie `==` sprawdza równość dokładną, więc musi zawieść. "
                 "Poprawne porównanie: sprawdzać, czy RÓŻNICA mieści się w TOLERANCJI "
                 "(marginesie), np. `math.isclose(a, b, rel_tol=1e-9)` w Pythonie, `abs(a - b) "
                 "< eps` ręcznie, `fabs` w C. Wartość EPSILON musi być dobrana do skali — "
                 "bezwzględne 1e-9 nie ma sensu dla liczb rzędu 1e12, dlatego lepsze są "
                 "tolerancje względne. Gdy liczy się PIENIĄDZE albo potrzebna jest dokładność "
                 "dziesiętna, nie wolno używać `float` w ogóle: bierzemy `Decimal` (Python), "
                 "typ DZIESIĘTNY (decimal) albo kwoty w GROSZACH jako liczby całkowite — "
                 "ARYTMETYKA STAŁOPRZECINKOWA nie wprowadza błędu reprezentacji. Uwaga na "
                 "szczegół z treści: wersje z `float` i `double` różnią się, bo inna jest "
                 "precyzja (32 vs 64 bity) — dla `float` błąd jest większy i czasem wynik "
                 "„trafia” dokładnie w 0,3, co jest przypadkiem, nie poprawnością."
             ),
             expect="0,1 nie ma skończonego zapisu dwójkowego; porównywać przez epsilon / "
                    "isclose, a pieniądze trzymać w Decimal lub groszach."),

        # ══════════════════════════════════════════════════════════════ FIZYKA ══
        Task(key="fiz-h-masa-a-ciezar", domain="fizyka",
             difficulty=3, tags=["edge"],
             title="Fizyka: „ważę 70 kg” — a na Księżycu? (H)",
             prompt=(
                 "Kosmonauta o masie 70 kg staje na wadze łazienkowej na Księżycu, gdzie "
                 "przyspieszenie grawitacyjne to około 1,6 m/s². Student twierdzi, że waga "
                 "pokaże 112 kg, bo „siła się zmniejszyła, a kilogramy to siła”. Co jest "
                 "nie tak w tym rozumowaniu i co naprawdę pokaże waga sprężynowa, a co "
                 "waga szalkowa?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["112 n", "112 niuton", "112", "około 112", "okolo 112"],
                 ["kilogram", "kg", "masa"],
                 ["niuton", "n)", " ciężar", " ciezar"],
                 ["11,4", "11.4", "11,43", "około 11", "okolo 11"],
                 ["niezmienn", "nie ulega zmianie", "taka sama", "tyle samo", "nie zmienia"],
             ]),
             solution=(
                 "Waga łazienkowa (sprężynowa) mierzy SIŁĘ nacisku i przelicza ją na kilogramy "
                 "przy założeniu ziemskiego przyspieszenia. Na Księżycu nacisk wynosi "
                 "F = m · g = 70 · 1,6 = 112 N, a nie 112 kg — to dwie różne jednostki. Waga "
                 "wyskalowana po ziemsku pokaże 112 / 9,81 ≈ 11,4 „kg”, czyli jedną szóstą "
                 "zwykłego wskazania. MASA kosmonauty wynosi nadal 70 kg i NIE ULEGA ZMIANIE — "
                 "to miara ilości materii (bezwładności), a nie siły. Ciężar to siła i wyraża "
                 "się w NIUTONACH; kilogram to jednostka masy, nie ciężaru, mimo że potocznie "
                 "mówimy „ważę 70 kg”. Waga SZALKOWA z odważnikami pokaże poprawnie 70 kg "
                 "także na Księżycu, bo porównuje masy po obu stronach — siła działająca na "
                 "obie szalki zmniejsza się tyle samo i się skraca. Stąd wniosek: przy zmianie "
                 "grawitacji masy się nie zmieniają, ciężary — tak; waga sprężynowa mierzy "
                 "ciężar i dlatego trzeba ją przeskalować, a waga szalkowa mierzy masę i nie "
                 "trzeba."
             ),
             expect="Ciężar 112 N na Księżycu; masa 70 kg bez zmian; waga sprężynowa pokaże "
                    "~11,4 kg, szalkowa 70 kg."),

        # ══════════════════════════════════════════════════════════ STATYSTYKA ══
        Task(key="stat-h-korelacja-nie-przyczynowosc", domain="statystyka",
             difficulty=3, tags=["edge"],
             title="Statystyka: lody i utonięcia (H)",
             prompt=(
                 "Dane z 10 lat pokazują korelację 0,9 między sprzedażą lodów a liczbą utonięć. "
                 "Gazeta pisze: „lody zwiększają ryzyko utonięcia”. Podaj prawdziwe wyjaśnienie "
                 "i dwa inne mechanizmy, które mogą dawać wysoką korelację bez związku "
                 "przyczynowego."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["temperatur", "temperatura", "upal", "gorąc", "gorac", "ciepł"],
                 ["wspóln", "wspoln", "trzeci", "zmienna zakłócaj", "zmienna zaktocaj",
                  "confounder", "zakłócaj", "zaktocaj"],
                 ["odwrotn", "przyczynowość w drugą", "przyczynowosc w druga", "skutek powoduje"],
                 ["przypadk", "przypadkow", "zbieg", "koincydencj", "próba", "proba"],
                 ["korelacj", "korelacji", "współzmienn", "wspolzmienn"],
             ]),
             solution=(
                 "Prawdziwe wyjaśnienie: jest nim TEMPERATURA — trzecia zmienna, która wpływa i "
                 "na jedno, i na drugie. W upały ludzie kupują lody i chodzą się kąpać, więc oba "
                 "zjawiska rosną razem, choć jedno nie powoduje drugiego. Taka zmienna to "
                 "ZAKŁÓCAJĄCY czynnik (confounder) i właśnie ona odpowiada za KORELACJĘ. Trzy "
                 "inne mechanizmy, które dają wysoką korelację bez przyczynowości: (1) związek "
                 "ODWROTNY — to skutek powoduje domniemaną przyczynę, a nie odwrotnie; (2) "
                 "zmienna pośrednicząca albo łańcuch A → C → B, gdzie korelacja A–B jest "
                 "prawdziwa, ale nie bezpośrednia; (3) PRZYPADEK i zbieg okoliczności, zwłaszcza "
                 "przy małej PRÓBIE albo przy przeszukaniu wielu par zmiennych — wtedy znajdzie "
                 "się coś „istotnego” samo z siebie. Do tego dochodzi selekcja danych: jeśli "
                 "patrzymy tylko na dni z wysoką sprzedażą, widzimy zawężony wycinek. Wniosek: "
                 "KORELACJA mierzy współzmienność, a nie mechanizm; żeby mówić o przyczynie, "
                 "potrzebny jest eksperyment (losowy przydział), a nie obserwacja. Wysoka "
                 "korelacja jest wskazówką, gdzie szukać, nigdy dowodem."
             ),
             expect="Wspólna przyczyna: temperatura (confounder). Także związek odwrotny, "
                    "łańcuch, przypadek i selekcja — korelacja ≠ przyczynowość."),

        # ═════════════════════════════════════════════════ PRAWDOPODOBIEŃSTWO ══
        Task(key="prawd-h-co-najmniej-jedno", domain="prawdopodobienstwo",
             difficulty=3, tags=["edge"],
             title="Prawdopodobieństwo: „co najmniej jedna szóstka” w trzech rzutach (H)",
             prompt=(
                 "Rzucamy kostką trzy razy. Student liczy prawdopodobieństwo, że wypadnie co "
                 "najmniej jedna szóstka, jako 1/6 + 1/6 + 1/6 = 1/2. Wyjaśnij błąd i podaj "
                 "poprawną wartość."
             ),
             max_tokens=850,
             evaluator=must_have([
                 ["91/216", "91/216", "0,421", "0.421", "42,1", "42.1"],
                 ["dodaj", "dodać", "dodac", "sumowan", "suma"],
                 ["żadn", "zadn", "ani jednej", "ani jednej"],
                 ["niezależn", "niezalezn", "iloczyn", "mnoż", "mnoz"],
                 ["zdarzenia rozłączn", "rozlaczn", "rozłączn", "wykluczaj", "nakład", "naklad"],
             ]),
             solution=(
                 "Błąd to DODAWANIE prawdopodobieństw zdarzeń, które nie są ROZŁĄCZNE: „szóstka "
                 "w pierwszym rzucie” i „szóstka w drugim” mogą wystąpić naraz, więc ich "
                 "prawdopodobieństwa się NAKŁADAJĄ i prosta SUMA liczy wspólne przypadki "
                 "wielokrotnie. Poprawna droga to zdarzenie przeciwne: policzyć, że w żadnym z "
                 "trzech rzutów nie ma szóstki — prawdopodobieństwo wynosi (5/6)³ = 125/216, bo "
                 "rzuty są NIEZALEŻNE i prawdopodobieństwa się MNOŻĄ. Wynik: 1 − 125/216 = "
                 "91/216 ≈ 0,421, czyli 42,1%, a nie 50%. Wzór ogólny: P(co najmniej jedno) = "
                 "1 − P(ani jednego) — jest to jedyna wygodna droga przy „co najmniej”, bo "
                 "warianty (dokładnie jedna, dwie, trzy) trzeba by zliczać osobno. Droga "
                 "wprost: dokładnie jedna to 3 · (1/6)(5/6)² = 75/216, dokładnie dwie to "
                 "3 · (1/6)²(5/6) = 15/216, trzy to 1/216; razem 75 + 15 + 1 = 91/216. Zasada: "
                 "przy „co najmniej jedno” zawsze licz dopełnienie, a sumować wolno tylko "
                 "zdarzenia rozłączne."
             ),
             expect="1 − (5/6)³ = 91/216 ≈ 0,421; dodawanie 1/6 trzykrotnie liczy część "
                    "wspólną podwójnie."),

        # ══════════════════════════════════════════════════════════════ MACIERZE ══
        Task(key="mac-h-odwrotnosc-iloczynu", domain="macierze",
             difficulty=3, tags=["edge"],
             title="Macierze: odwrotność iloczynu w odwrotnej kolejności (H)",
             prompt=(
                 "Student szuka odwrotności macierzy C = A·B i liczy A⁻¹·B⁻¹. Iloczyn nie daje "
                 "macierzy jednostkowej. Kolega twierdzi, że trzeba odwrócić kolejność. "
                 "Sprawdź na macierzach 2×2 i wyjaśnij, dlaczego tak być musi."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["b⁻¹·a⁻¹", "b⁻¹a⁻¹", "b-1a-1"],
                 ["odwrócon", "odwrocon", "od końca", "od konca", "odwrotnej"],
                 ["nie są przemienne", "nie sa przemienne", "nieprzemienn"],
                 ["daje i.", "= i.", "jednostkowej", "tożsamoś", "tozsamos"],
                 ["redukuje", "cofa", "zdejmowaniu", "ubra", "skarpet"],
             ]),
             solution=(
                 "Poprawnie: (A·B)⁻¹ = B⁻¹·A⁻¹ — KOLEJNOŚĆ jest ODWROTNA. Sprawdzenie: "
                 "(A·B)(B⁻¹·A⁻¹) = A·(B·B⁻¹)·A⁻¹ = A·I·A⁻¹ = A·A⁻¹ = I. Gdybyśmy użyli A⁻¹·B⁻¹, "
                 "dostalibyśmy A⁻¹·B⁻¹·A·B, a to nie redukuje się do JEDNOSTKOWEJ, bo macierze "
                 "nie są PRZEMIENNE — nie wolno przestawić A i B⁻¹. Wystarczy kontrprzykład "
                 "2×2: A = [[1,2],[0,1]] i B = [[1,0],[3,1]]. Wtedy A⁻¹·B⁻¹ ≠ B⁻¹·A⁻¹, a "
                 "sprawdzenie iloczynu od razu pokazuje, który wariant daje I. Intuicja: "
                 "odwrotność „rozbiera” operację w odwrotnej kolejności — najpierw cofnij to, "
                 "co było zrobione ostatnie. To ta sama zasada, co przy odwracaniu funkcji "
                 "złożonej: (g ∘ f)⁻¹ = f⁻¹ ∘ g⁻¹, oraz przy zdejmowaniu ubrań — buty przed "
                 "skarpetkami. Wniosek praktyczny: przy transpozycji i odwracaniu iloczynów "
                 "zawsze sprawdzaj porządek; błąd jest niewidoczny przy macierzach "
                 "komutujących (np. diagonalnych), więc testy na takich danych go nie złapią."
             ),
             expect="(AB)⁻¹ = B⁻¹A⁻¹; macierze nie są przemienne, więc A⁻¹B⁻¹ nie redukuje do I."),

        # ═══════════════════════════════════════════════════════════════════ C ══
        Task(key="c-h-brak-zakonczenia-nul", domain="c",
             difficulty=3, tags=["edge"],
             title="C: napis bez zakończenia NUL wypisuje śmieci (H)",
             prompt=(
                 "Program: `char buf[5]; memcpy(buf, \"hello\", 5); printf(\"%s\", buf);` "
                 "wypisuje „hello” i jeszcze kilka przypadkowych znaków. Rozmiar jest przecież "
                 "poprawny — pięć liter i pięć bajtów. Wyjaśnij, co poszło nie tak i jak to "
                 "naprawić."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["zakończeni", "zakonczeni", "terminator", "null", "nul", "\\0"],
                 ["6 bajt", "6 bajtów", "5 + 1", "pięć bajtów plus", "o jeden większ"],
                 ["poza bufor", "za bufor", "poza granic", "czyta dalej", "nie wie, gdzie",
                  "nie zna końca", "nie zna konca"],
                 ["strncpy", "snprintf", "buf[4]", "buf\\[4\\]", "= 0", "= '\\\\0'"],
                 ["długoś", "dlugos", "strlen", "liczbę znak", "liczbe znak"],
             ]),
             solution=(
                 "W C napis to ciąg znaków ZAKOŃCZONY bajtem zerowym, a nie tylko ciąg znaków. "
                 "Tablica `char buf[5]` pomieści pięć znaków, ale na TERMINATOR (NUL, bajt "
                 "`\\0`) nie ma już miejsca — `memcpy` skopiował 5 bajtów i tyle, bez zera. "
                 "`printf` z `%s` nie zna DŁUGOŚCI bufora: wypisuje kolejne znaki, dopóki nie "
                 "trafi na bajt zerowy, więc CZYTA DALEJ POZA BUFOR, dopóki takiego bajtu nie "
                 "znajdzie (albo nie zginie). Stąd ogon „przypadkowych znaków” i możliwy "
                 "crash. Poprawki: (1) zarezerwować miejsce na terminator — `char buf[6]` i "
                 "kopiować napis z zerem, (2) użyć `snprintf(buf, sizeof buf, \"%.4s\", źródło)`, "
                 "które zawsze kończy napis i nie przepełnia bufora, albo `strncpy` z jawnym "
                 "`buf[sizeof buf - 1] = 0;`, (3) jeśli bufor ma nie być napisem, tylko blokiem "
                 "bajtów, to wypisywać go przez `fwrite` z jawną LICZBĄ ZNAKÓW, a nie `%s`. "
                 "Zasada: rozmiar tablicy musi być o jeden większy niż najdłuższy napis; "
                 "`sizeof` liczy bajty, a nie znaki napisu — i to jest źródło pomyłki."
             ),
             expect="Brak terminatora NUL: printf czyta poza bufor. Potrzeba miejsca na \\0 lub "
                    "snprintf z jawną długością."),

        # ═════════════════════════════════════════════════════════════════ C++ ══
        Task(key="cpp-h-referencja-do-obiektu-tymczasowego", domain="cpp",
             difficulty=3, tags=["edge"],
             title="C++: referencja do obiektu, który już nie istnieje (H)",
             prompt=(
                 "Funkcja `const std::string& nazwa()` zwraca referencję utworzoną z wyrażenia "
                 "`std::string(\"abc\") + sufiks`. Kompilator przyjmuje kod bez ostrzeżeń, a "
                 "program wypisuje krzaki albo się wysypuje. Wyjaśnij, dlaczego zwracanie "
                 "samej stałej działa, a złożenie nie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["wydłuż", "wydluz", "przedłuż", "przedluz", "lifetime", "czas życia", "czas zycia"],
                 ["tymczasow", "temporary", "obiekt przejściow", "obiekt przejsciow"],
                 ["koniec pełnego wyrażen", "koniec pelnego wyrazen", "średnik", "srednik",
                  "koniec instrukcj", "koniec instrukcj"],
                 ["wisząc", "wisząc", "wiszacy", "dangling", "nie istnieje", "nie istnieje"],
                 ["zwracaj przez wartość", "przez wartość", "przez wartosc", "zwracaj wartość",
                  "zwracaj wartosc", "std::string nazwa"],
             ]),
             solution=(
                 "Reguła wiązania referencji do obiektu TYMCZASOWEGO WYDŁUŻA jego CZAS ŻYCIA, "
                 "ale tylko do KOŃCA PEŁNEGO WYRAŻENIA — czyli do ŚREDNIKA. Przypisanie "
                 "referencji do literału (const std::string& r = z literałem) faktycznie żyje dłużej, "
                 "bo kompilator tworzy obiekt w miejscu "
                 "zmiennej. Jednak w `return std::string(\"abc\") + sufiks;` tymczasowy napis "
                 "powstaje jako wynik operatora, a referencja do niego wraca do wołającego "
                 "już po zakończeniu wyrażenia — obiekt zostaje zniszczony, a wołający dostaje "
                 "referencję WISZĄCĄ. Kompilator milczy, bo kod jest formalnie poprawny: "
                 "wiąże referencję, tylko obiekt przestaje istnieć (a przy zwracaniu referencji "
                 "nie ma obowiązku ostrzegać). Zwrócenie `const std::string&` do zmiennej "
                 "statycznej albo składowej obiektu, który żyje dłużej, działa poprawnie — i "
                 "dlatego ten błąd bywa niezauważany, dopóki nie pojawi się wyrażenie złożone. "
                 "Poprawka: ZWRACAJ PRZEZ WARTOŚĆ (`std::string nazwa()`), bo wtedy "
                 "kompilator stosuje elizję kopii i nie ma kosztu, a bezpieczeństwo jest "
                 "pełne; ewentualnie zwracaj `std::string_view` tylko na dane, które żyją "
                 "dłużej niż wynik. Zasada: referencja w wyniku jest dopuszczalna wyłącznie do "
                 "obiektu, który wołający ma podstawy uważać za trwały."
             ),
             expect="Wydłużenie życia tymczasowego działa tylko do końca pełnego wyrażenia; "
                    "zwracać przez wartość, nie przez referencję."),

        # ══════════════════════════════════════════════════════════════ PYTHON ══
        Task(key="py-h-krotka-z-lista-w-srodku", domain="python",
             difficulty=3, tags=["edge"],
             title="Python: krotka jest niezmienna, a jednak się zmieniła (H)",
             prompt=(
                 "`t = (1, [2, 3])` — krotka. Potem `t[1].append(4)` przechodzi bez błędu i "
                 "`t` wygląda teraz na `(1, [2, 3, 4])`. Student twierdzi, że „krotki są "
                 "niezmienne, więc to niemożliwe”. Co dokładnie jest niezmienne i jakie to ma "
                 "konsekwencje dla kluczy słownika?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["referencj", "wskaźnik", "wskaznik", "odniesien"],
                 ["elementów", "elementu", "składow", "sklad"],
                 ["lista w środku", "lista w srodku", "lista jest mutowaln", "obiekt mutowaln",
                  "wewnętrzn"],
                 ["unhashable", "niehashowaln", "nie jest hashowaln", "nienashowaln"],
                 ["hash", "hasz", "klucz", "kluczem"],
             ]),
             solution=(
                 "Niezmienność krotki dotyczy ZBIORU REFERENCJI, a nie obiektów, na które te "
                 "referencje wskazują. Krotka obiecuje, że nie zmieni się lista jej ELEMENTÓW — "
                 "nie da się podmienić `t[1]` na inny obiekt ani skrócić krotki. Ale `t[1]` to "
                 "referencja do LISTY, a lista jest mutowalna, więc `append` zmienia obiekt, nie "
                 "krotkę: adresy elementów i ich liczba zostają te same. Stąd „niezmienna, a "
                 "się zmieniła” — zmieniło się TO, NA CO wskazuje. Konsekwencja dla słowników "
                 "jest poważna: klucz musi być HASHOWALNY, a hash liczy się z wartości "
                 "elementów; krotka zawierająca LISTĘ jest NIEHASHOWALNA (`unhashable type: "
                 "'list'`), więc nie może być KLUCZEM. Krotka złożona z samych niemutowalnych "
                 "elementów jest bezpiecznym KLUCZEM, bo jej hash się nie zmieni. Gdyby jednak "
                 "w środku znalazł się mutowalny obiekt z własnym `__hash__` (np. klasa, która "
                 "go definiuje), a potem zmieniłaby się jego wartość, hash krotki przestałby "
                 "odpowiadać wcześniej zapisanemu — i obiekt „zniknąłby” ze słownika. Wniosek: "
                 "niezmienność jest płytka; do kluczy bierz tylko struktury niemutowalne do "
                 "sameGO DNA."
             ),
             expect="Niezmienny jest zestaw referencji, nie obiekty w środku; krotka z listą jest "
                    "niehashowalna, więc nie może być kluczem."),

        # ═══════════════════════════════════════════════════════════════ AZURE ══
        Task(key="azure-h-private-endpoint-a-dns", domain="azure",
             difficulty=3, tags=["edge", "statyczna"],
             title="Azure: private endpoint jest, a ruch idzie publicznie (H)",
             prompt=(
                 "Zespół utworzył prywatny punkt końcowy do konta Storage i wyłączył dostęp "
                 "publiczny. Aplikacja w tej samej sieci wirtualnej nadal łączy się z adresem "
                 "publicznym i dostaje odmowę dostępu. Test z maszyny w podsieci pokazuje, że "
                 "nazwa rozwiązuje się na adres publiczny. Co jest niekompletne?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["stref", "stre", "zone", "dns"],
                 ["prywatn", "private", "link privat"],
                 ["rozwiąz", "rozwiaz", "resolve", "nazw", "rekord"],
                 ["nie ma wpisu", "brak wpisu", "nie dodano", "nie podłączon", "nie podlaczon",
                  "nie jest podłączon"],
                 ["przechodz", "przekierow", "przekieruj", "wewnętrzn", "wewnetrzn"],
             ]),
             solution=(
                 "Brakuje części DNS-owej. Prywatny punkt końcowy tworzy kartę sieciową w "
                 "podsieci, ale sam z siebie NIE zmienia tego, na jaki adres rozwiązuje się "
                 "nazwa usługi. Potrzebna jest STREFA DNS (prywatna strefa `privatelink.*`) "
                 "podłączona do sieci wirtualnej, w której znajduje się wpis typu A/AAAA dla "
                 "nazwy konta — bez niej nazwa nadal ROZWIĄZUJE się na adres publiczny, a "
                 "takie połączenie jest odrzucane, bo dostęp publiczny wyłączono. Poprawne "
                 "warianty: (1) strefa PRYWATNA zarządzana przez Azure z REKORDEM wskazującym "
                 "adres punktu końcowego i podłączona (link) do każdej sieci, z której "
                 "aplikacja się łączy — także do sieci huba i sieci lokalnej przez DNS "
                 "przekazywany (forwarder); (2) własny serwer DNS z wpisem warunkowym "
                 "PRZEKIEROWUJĄCYM zapytania do usługi. Typowe przeoczenia: strefa istnieje, "
                 "ale nie jest PODŁĄCZONA do sieci aplikacji; strefa jest, ale wpisu NIE "
                 "DODANO; albo aplikacja używa nazwy z sufiksem, którego strefa nie obejmuje "
                 "(np. `blob.core.windows.net` vs punkt końcowy w innym regionie). Sprawdzenie: "
                 "`nslookup` z maszyny w podsieci musi zwracać adres 10.x z puli prywatnej, a "
                 "nie publiczny."
             ),
             expect="Prywatny punkt końcowy wymaga strefy DNS z rekordem i podłączenia (link) do "
                    "sieci; bez tego nazwa rozwiązuje się publicznie."),

        # ═════════════════════════════════════════════════════════════════ GCP ══
        Task(key="gcp-h-rola-podstawowa", domain="gcp",
             difficulty=3, tags=["edge", "statyczna"],
             title="GCP: „tylko edytor”, a konto może wszystko (H)",
             prompt=(
                 "Administrator nadał kontu usługowemu rolę Edytor (Editor), żeby „nie dać mu za "
                 "dużo”. Po audycie wyszło, że konto może też zmieniać uprawnienia innym i "
                 "przeglądać dane, do których nie powinno mieć dostępu. Administrator twierdzi, "
                 "że Edytor nie jest rolą właściciela, więc wszystko jest w porządku. Oceń."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["podstawow", "basic", "prymitywn", "szerok", "szerok"],
                 ["właściciel", "wlasciciel", "owner", "uprawnieniami", "uprawnien"],
                 ["iam", "polityk", "polityki", "setiampolicy", "getiampolicy"],
                 ["najmniejsz", "najmniejszych", "least privilege", "wąsk", "wask", "konkretn"],
                 ["przegląd", "przeglad", "odczyt wszystk", "odczyt wszystk", "danych"],
             ]),
             solution=(
                 "Administrator się myli, choć formalnie Edytor to nie Właściciel. Edytor (i "
                 "Przeglądający) to role PODSTAWOWE (basic) z epoki sprzed IAM szczegółowego: "
                 "obejmują tysiące uprawnień we wszystkich usługach naraz. Edytor pozwala "
                 "tworzyć, zmieniać i usuwać zasoby oraz MODYFIKOWAĆ POLITYKI IAM w obrębie "
                 "projektu — czyli konto może podnieść sobie uprawnienia, nadając rolę "
                 "Właściciela sobie albo innemu kontu, a potem robić już wszystko. Do tego daje "
                 "ODCZYT WSZYSTKICH DANYCH, w tym tych, których konto nie powinno widzieć. "
                 "Różnica wobec Właściciela jest więc wąska: Właściciel może dodatkowo zmieniać "
                 "rozliczenia i zarządzać dostępem do całego projektu. Zasada NAJMNIEJSZYCH "
                 "UPRAWNIEŃ wymaga czegoś innego: ról WĄSKICH, przypisanych do KONKRETNYCH "
                 "zasobów — np. `roles/storage.objectViewer` na jednym bucketcie, "
                 "`roles/pubsub.publisher` na jednym temacie. Do tego należało: nadać rolę na "
                 "poziomie zasobu, a nie projektu; nie dawać możliwości zmiany IAM; włączyć "
                 "log audytu i alert na zmianę polityki. Role podstawowe są wygodne w "
                 "prototypie i niebezpieczne w produkcji — nie mają zastosowania, w którym były "
                 "„bezpiecznym kompromisem”."
             ),
             expect="Role podstawowe (Editor/Viewer/Owner) są szerokie: Editor zmienia polityki IAM "
                    "i czyta wszystkie dane; potrzebne role wąskie na zasobach."),

        # ════════════════════════════════════════════════════════════════ GRPC ══
        Task(key="grpc-h-streaming-bez-backpressure", domain="grpc",
             difficulty=3, tags=["edge", "statyczna"],
             title="gRPC: strumień, który zapchał serwer (H)",
             prompt=(
                 "Metoda serwerowa strumieniuje 2 mln rekordów po kilkaset bajtów. Klient "
                 "przetwarza je wolno — po kilka tysięcy na sekundę. Po kilku minutach serwer "
                 "kończy się pamięcią, a klient nie zgłasza błędu. Limit rozmiaru komunikatu "
                 "jest podniesiony. Co poszło nie tak?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["backpressure", "back-pressure", "napływ", "naplyw", "tempo", "wolniejsz"],
                 ["bufor", "kolejk", "kolejkow", "kolejkowan", "ramk"],
                 ["flow control", "flow-control", "okno", "window", "http/2", "http2"],
                 ["producent", "wysyła", "wysyla", "nie czeka", "bez czekania", "nie pyt"],
                 ["paginacj", "paginacja", "partiami", "porcj", "pull", "żąda", "zada"],
             ]),
             solution=(
                 "Serwer wysyła szybciej, niż klient odbiera, i gromadzi różnicę w BUFORZE "
                 "(KOLEJCE) po swojej stronie. HTTP/2 ma mechanizm FLOW CONTROL na poziomie "
                 "strumienia i połączenia, ale jego OKNO bywa duże, a biblioteki domyślnie "
                 "kolejkują wiadomości w pamięci aplikacji — więc zanim zadziała ograniczenie "
                 "transportu, serwer zdąży nazbierać miliony rekordów. To brak BACKPRESSURE: "
                 "nadawca (PRODUCENT) nie dostosowuje tempa do odbiorcy, bo nikt go o to nie "
                 "poprosił. Rozwiązania: (1) komunikacja typu PULL — klient ŻĄDA kolejnych "
                 "PARTII (PAGINACJA albo strumień dwukierunkowy, w którym klient wysyła "
                 "potwierdzenie „dawaj następne”), (2) zmniejszyć okno flow control i rozmiar "
                 "kolejki w bibliotece tak, by ograniczenie działało realnie, (3) przetwarzanie "
                 "PO STRONIE SERWERA strumieniowo z ograniczonym buforem (kanał o pojemności "
                 "kilkudziesięciu elementów) i blokowanie producenta, gdy bufor pełny, "
                 "(4) wysyłać PORCJAMI z jawnym rozmiarem i czekać na ACK. Podstawowa zasada: "
                 "strumieniowanie nie zwalnia z myślenia o TEMPIE; jeśli odbiorca bywa "
                 "WOLNIEJSZY, nadawca musi mieć sposób, żeby to zauważyć. Sam podniesiony limit "
                 "rozmiaru komunikatu nie ma z tym nic wspólnego — każda pojedyncza wiadomość "
                 "mieściła się w limicie."
             ),
             expect="Brak backpressure: serwer kolejkuje w pamięci. Potrzebny pull/paginacja lub "
                    "ograniczony bufor i blokowanie producenta."),

        # ════════════════════════════════════════════════════════════ POSTGRESQL ══
        Task(key="postgres-h-jsonb-bez-indeksu", domain="postgres",
             difficulty=3, tags=["edge"],
             title="PostgreSQL: jsonb jest, indeks jest, a zapytanie skanuje (H)",
             prompt=(
                 "Tabela ma kolumnę `jsonb` i indeks GIN na całej kolumnie. Zapytanie "
                 "`WHERE dane->>'status' = 'nowe'` i tak robi pełny skan tabeli. Zespół twierdzi, "
                 "że „indeks GIN obsługuje jsonb”. Wyjaśnij, dlaczego nie jest używany, i podaj "
                 "poprawkę."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["wyrażeniow", "wyrazeniow", "expression", "na wyrażeniu", "na wyrazeniu"],
                 # "tekst" USUNIĘTE: trafiało w kon-**tekst**-u (B.2n). Operator `->>`
                # sam zwraca tekst, więc `operator` i `->>` wystarczają.
                ["->>", "operator", "text"],
                 ["jsonb_path_ops", "ścieżk", "sciezk", "ścieżk", "path"],
                 ["dodaj indeks", "utwórz indeks", "utworz indeks", "create index",
                  "indeks na kolumnie", "indeks ie"],
                 ["selektywnoś", "selektywnos", "statystyk", "analyze", "planista", "planner"],
             ]),
             solution=(
                 "Indeks GIN na całej kolumnie jsonb obsługuje operatory ZAWIERANIA (`@>`, `?`, "
                 "`?|`) oraz ścieżki (`@?`), a NIE zwykłe porównanie tekstu wyciągniętego "
                 "operatorem `->>`. `dane->>'status'` zwraca TEKST, a porównanie z literałem "
                 "nie jest operatorem obsługiwanym przez ten indeks — PLANISTA nie ma więc jak "
                 "go użyć i wybiera sekwencyjny skan. Poprawki: (1) dodać indeks WYRAŻENIOWY na "
                 "dokładnie tym wyrażeniu, którego używa zapytanie: `CREATE INDEX ON tabela "
                 "((dane->>'status'))` — wtedy porównanie tekstu trafia w indeks; (2) jeśli "
                 "zapytań o różne klucze jest dużo, użyć indeksu GIN z klasą `jsonb_path_ops` i "
                 "pisać zapytania operatorem zawierania `dane @> '{\"status\": \"nowe\"}'`, bo "
                 "ten operator jest obsługiwany; (3) rozważyć kolumnę generowaną "
                 "(`GENERATED ALWAYS AS (dane->>'status') STORED`) z indeksem — wtedy "
                 "zapytania i indeks są jednoznacznie powiązane. Dodatkowo sprawdzić "
                 "SELEKTYWNOŚĆ i statystyki: indeks nie pomoże, gdy warunek zwraca większość "
                 "wierszy, a po dużej migracji warto uruchomić `ANALYZE`. Zasada: indeks działa "
                 "tylko dla wyrażeń i operatorów, które sam obsługuje — „indeks jest na tej "
                 "kolumnie” nie znaczy „indeks obsługuje każde zapytanie o tę kolumnę”."
             ),
             expect="GIN obsługuje @> i ścieżki, nie ->> = tekst. Indeks wyrażeniowy lub "
                    "jsonb_path_ops i @>, plus ANALYZE."),

        # ═════════════════════════════════════════════════ ENTITY FRAMEWORK ══
        Task(key="ef-h-kolumna-not-null-w-migracji", domain="entityframework",
             difficulty=3, tags=["edge", "statyczna"],
             title="EF Core: migracja nowej kolumny wywala się na istniejących wierszach (H)",
             prompt=(
                 "Do encji dodano pole `string Kod` (wymagane, NOT NULL) i wygenerowano migrację. "
                 "Na pustej bazie testowej migracja przechodzi, na produkcyjnej kończy się "
                 "błędem o wartości NULL. Zespół chce dodać `Nullable = true`. Wyjaśnij "
                 "przyczynę i podaj lepsze rozwiązanie."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["istniejąc", "istniejac", "wiersze", "rekord"],
                 ["wartość domyśln", "wartosc domysln", "default", "domyśln", "domysln"],
                 ["trzy etap", "trzech etap", "etapami", "kilku migracj", "kilku kroków",
                  "kilku krokow"],
                 ["backfill", "uzupełnij dane", "uzupelnij dane", "wypełnij", "wypelnij"],
                 ["nullable", "null", "dopuszcz", "przechodni", "przejściow", "przejsciow"],
             ]),
             solution=(
                 "Migracja dodaje kolumnę DO TABELI Z DANYMI: każdy ISTNIEJĄCY wiersz dostaje "
                 "pustą wartość, a ograniczenie NOT NULL nie pozwala jej zapisać — stąd błąd. Na "
                 "pustej bazie problemu nie ma, bo nie ma wierszy. `Nullable = true` to "
                 "obejście, które psuje model: pole jest wymagane w logice, a baza pozwala na "
                 "NULL, więc nie sprawdzi tego, co miała sprawdzać. Właściwe podejście "
                 "przechodzi przez TRZY ETAPY (wzorzec zmian kompatybilnych): (1) dodać kolumnę "
                 "jako NULL-owalną, (2) wykonać BACKFILL — uzupełnić dane sensowną WARTOŚCIĄ "
                 "DOMYŚLNĄ albo wyliczoną (w migracji SQL albo osobnym skrypcie, partiami, "
                 "żeby nie zamknąć tabeli), (3) dopiero potem zmienić kolumnę na NOT NULL. "
                 "Alternatywa dla nowych kolumn: `DEFAULT` w definicji (wtedy baza wypełni "
                 "istniejące wiersze w jednej operacji) — ale uwaga, w niektórych bazach "
                 "dodanie DEFAULT z NOT NULL nadal przepisuje tabelę, więc trzeba to sprawdzić. "
                 "Zasada: migracja musi być PRZEJŚCIOWO zgodna z danymi, które już są; model "
                 "docelowy ustala się na końcu, a nie od razu."
             ),
             expect="Istniejące wiersze dostają NULL; potrzebny default/backfill i trzy etapy, "
                    "nie Nullable na stałe."),

        # ═════════════════════════════════════════════════════════ WNIOSKOWANIE ══
        Task(key="wniosk-h-blad-podzialu", domain="wnioskowanie",
             difficulty=3, tags=["edge"],
             title="Wnioskowanie: zespół jest szybki, więc każdy jest szybki (H)",
             prompt=(
                 "Zespół developerski dostarcza zadania średnio w 2 dni. Menedżer wnioskuje: "
                 "„każde zadanie zajmuje 2 dni, więc przydzielę zadania pojedynczo i policzę "
                 "czas tak samo”. Gdzie jest błąd i jak nazywa się to rozumowanie?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["podział", "podzialu", "podzial", "ze zbioru na", "całości na część",
                  "calosci na czesc"],
                 ["średni", "sredni", "średnia", "przeciętn", "przecietn"],
                 ["rozrzut", "zróżnicowan", "zroznicowan", "wahani", "odchylen", "różn", "rozna"],
                 ["ekologiczn", "ekologiczny", "uśrednien", "usrednien", "agregacj"],
                 ["pojedyncz", "jednostk", "konkretn", "indywidualn"],
             ]),
             solution=(
                 "To BŁĄD PODZIAŁU — przenoszenie własności ZE ZBIORU NA JEGO CZĘŚĆ (odwrotność "
                 "błędu złożenia). ŚREDNIA zespołu 2 dni nie mówi, ile trwa POJEDYNCZE zadanie: "
                 "średnia może wynikać z tego, że jedno zadanie trwało 3 tygodnie, a dziesięć "
                 "skończyło się w kilka godzin. Rozkład czasu zadań jest zwykle silnie "
                 "asymetryczny, więc wartość ŚREDNIA jest zawyżona przez ogon, a mediana i "
                 "typowanie po JEDNOSTCE dają zupełnie inne liczby. Dodatkowo czas zespołu zależy "
                 "od liczby osób i pracy równoległej: dziesięć zadań w 2 dni to nie to samo co "
                 "każde zadanie po 2 dni. W statystyce ten sam błąd nazywa się błędem "
                 "EKOLOGICZNYM (wnioskowanie o jednostkach z AGREGACJI) i jest źródłem "
                 "największych pomyłek w analizach grupowych — np. „średnia krajowa pensja” nie "
                 "opisuje żadnej KONKRETNEJ osoby. Poprawna odpowiedź: policzyć rozkład czasów "
                 "pojedynczych zadań (medianę, percentyle), a nie ŚREDNIĄ zespołu, i sprawdzić "
                 "ZRÓŻNICOWANIE oraz ROZRZUT, zanim wyciągnie się wniosek o jednostce."
             ),
             expect="Błąd podziału / ekologiczny: średnia zespołu nie opisuje pojedynczego zadania; "
                    "potrzebny rozkład, mediana i rozrzut."),

        # ════════════════════════════════════════════════════════════════ BŁĘDY ══
        Task(key="bledy-h-cache-bez-uniewaznienia", domain="bledy",
             difficulty=3, tags=["edge"],
             title="Błędy: wdrożenie na 20 minut cofa dane (H)",
             prompt=(
                 "Po wdrożeniu nowej wersji użytkownicy przez około 20 minut widzą stare ceny, "
                 "mimo że w bazie są nowe. Po tym czasie wszystko wraca do normy. Kolejne "
                 "wdrożenia zachowują się identycznie. Nikt nie zmieniał kodu cache’u — "
                 "analizował go kilka razy. Co się dzieje?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["unieważnien", "uniewaznien", "inwalidacj", "klucz cache", "klucz", "wersj"],
                 ["ttl", "czas życia", "czas zycia", "wygasa", "wygasn", "wygaśni", "wygasni"],
                 ["nowe instancj", "nowy proces", "restart", "nowej instancji", "nowych instancj"],
                 ["wersj", "deploy", "wdrożeni", "wdrozeni", "build"],
                 ["pusty", "zimn", "rozgrzan", "wypełnia", "wypelnia"],
             ]),
             solution=(
                 "Problem jest w KLUCZU CACHE, a nie w kodzie unieważniania: klucze nie zawierają "
                 "WERSJI aplikacji, więc nowe INSTANCJE po Wdrożeniu czytają wpisy zapisane przez "
                 "stare procesy. Dopóki nie minie TTL, użytkownicy widzą stare wartości; po "
                 "WYGAŚNIĘCIU wpisów wszystko wraca do normy — i dokładnie to widać w objawach. "
                 "Kod cache’u był przeglądany kilka razy, bo wygląda poprawnie: unieważnia to, o "
                 "czym wie. Nie wie natomiast, że przy wdrożeniu powstały NOWE INSTANCJE z innym "
                 "rozumieniem klucza (albo inne współdzielone źródło), a STARE wpisy zostały w "
                 "wspólnym cache’u. Poprawki: (1) włączyć do klucza numer WERSJI/BUILDA — przy "
                 "wdrożeniu zmienia się przestrzeń nazw, więc stare wpisy nie są już czytane; "
                 "(2) unieważniać cache jawnie w procesie wdrożenia (usunięcie kluczy albo "
                 "podniesienie prefiksu), zamiast czekać na TTL; (3) skrócić TTL dla danych, "
                 "które mogą się zmienić przy deployu; (4) przy wdrożeniach stopniowych — "
                 "sprawdzić, czy PUSTY/zimny cache nowej instancji nie przeciąży bazy (to "
                 "osobny problem: nagłe opróżnienie cache’u przy starcie). Zasada: cache jest "
                 "poprawny tylko wtedy, gdy jego KLUCZ obejmuje wszystko, co zmienia znaczenie "
                 "danych — w tym wersję kodu i schemat."
             ),
             expect="Klucze bez wersji wdrożenia: nowe instancje czytają stare wpisy do wygaśnięcia "
                    "TTL; dodać wersję do klucza i czyścić przy deployu."),

        # ═════════════════════════════════════════════════════════════ ANOMALIE ══
        Task(key="anom-h-staly-prog-przy-sezonowosci", domain="anomalie",
             difficulty=3, tags=["edge"],
             title="Anomalie: ten sam próg na zimę i na lato (H)",
             prompt=(
                 "Alert ustawiono na „więcej niż 1000 zamówień na godzinę”. Zimą wyje prawie "
                 "codziennie wieczorem, latem milczy całkowicie — nawet gdy sprzedaż spada o "
                 "połowę. Zespół twierdzi, że „progi są przecież stałe i obiektywne”. Co jest "
                 "źródłem problemu i co zmienić?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["sezonow", "sezonow", "sezon", "cykl", "okresow"],
                 ["profil", "wzorca dobow", "wzorca tygodniow", "krzyw", "bazow", "baseline",
                  "odniesienia"],
                 ["odchylen", "odchylenie", "dziesiąt", "procent", "procentow", "względn", "wzgledn"],
                 ["oknie", "okna", "godzin", "dzień tygodnia", "dzien tygodnia"],
                 ["próg stały", "progu stałego", "stała wartość", "stała wartosc", "jeden próg",
                  "jeden prog"],
             ]),
             solution=(
                 "Problemem jest PRÓG STAŁY przy danych, które mają silną SEZONOWOŚĆ (CYCL — "
                 "dobowy, tygodniowy i roczny), więc ten sam limit znaczy co innego w różnych "
                 "PORACH DNIA i porach roku. Zimą wieczorny szczyt przekracza 1000, bo o tej "
                 "porze zawsze jest ruch — alarm jest poprawny matematycznie i bezużyteczny "
                 "praktycznie. Latem cały poziom jest niższy, więc spadek o połowę nadal mieści "
                 "się pod 1000 i nic nie wyje, choć to właśnie anomalia. Rozwiązanie: progować "
                 "względem ODNIESIENIA (baseline) liczonego dla tej samej PORY DNIA i DNIA "
                 "TYGODNIA — np. mediana z ostatnich czterech tygodni w tym samym oknie — i "
                 "alarmować na ODCHYLENIE procentowe od tej wartości, a nie na wartość "
                 "bezwzględną. Wtedy 1200 w środę o 20:00 przy typowych 1150 nie jest alarmem, "
                 "a 600 latem przy typowych 900 jest. Dodatkowo warto modelować PROFILE dobowe "
                 "(seria czasowa z komponentem sezonowym) i porównywać resztę, a nie poziom. "
                 "Zdanie „progi są stałe i obiektywne” jest prawdziwe i właśnie dlatego błędne: "
                 "stały próg mierzy porę roku, a nie awarię."
             ),
             expect="Stały próg przy sezonowości: potrzebny profil dobowy/tygodniowy i odchylenie "
                    "względem baseline w tej samej porze."),

        # ═══════════════════════════════════════════════════════════════ WZORCE ══
        Task(key="wzorce-h-dziedziczenie-zamiast-kompozycji", domain="wzorce",
             difficulty=3, tags=["edge"],
             title="Wzorce: klasa dziedziczy po liście i psuje wszystko (H)",
             prompt=(
                 "Klasa `Koszyk extends ArrayList<Produkt>` dodała metodę `dodaj(Produkt)`, która "
                 "sprawdza limit i woła `super.add`. Po pewnym czasie okazało się, że limit da "
                 "się obejść przez `addAll` i `set`, a inna klasa w projekcie zaczęła traktować "
                 "koszyk jak zwykłą listę i psuć jego niezmienniki. Jak nazywa się ten problem "
                 "i jak go rozwiązać?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["krucha baz", "kruchej baz", "fragile base", "kruchoś", "kruch"],
                 ["kompozycj", "kompozycji", "zawier", "opakow", "delegacj", "składnik", "skladnik"],
                 ["niezmiennik", "gwarantow", "inwariant"],
                 ["odziedziczon", "wystawion", "omija"],
                 ["interfejs", "delegacj", "zawier"],
             ]),
             solution=(
                 "To KRUCHE BAZY (fragile base class): dziedzicząc po `ArrayList`, klasa "
                 "odziedziczyła CAŁE PUBLICZNE API listy — `addAll`, `set`, `remove`, iterator — "
                 "i każda z tych METOD omija sprawdzenie limitu. Nie da się tego naprawić "
                 "nadpisując jedną metodę, bo niezmiennik musi być pilnowany w KAŻDEJ drodze "
                 "zmiany stanu, a kontrakt kolekcji jest szeroki i może się zmieniać wraz z "
                 "wersją biblioteki. Dodatkowo inne klasy traktują obiekt jako LISTĘ, bo "
                 "dziedziczenie mówi „koszyk JEST listą”, i zaczynają używać go tam, gdzie "
                 "potrzebna jest zwykła kolekcja — a wtedy gwarancje koszyka przestają "
                 "obowiązywać. Rozwiązanie: KOMPOZYCJA zamiast dziedziczenia — klasa ZAWIERA "
                 "prywatną listę (SKŁADNIK) i wystawia tylko własne, wąskie API (dodawanie, "
                 "`usun`, `rozmiar`), a jeśli musi być używana jako kolekcja, to przez "
                 "INTERFEJS i DELEGACJĘ z jawnym pilnowaniem limitów. Wtedy nie ma "
                 "odziedziczonych metod, nie ma obietnicy „JEST listą”, a niezmiennik jest "
                 "pilnowany w jednym miejscu. Zasada: dziedzicz, gdy naprawdę zachodzi relacja "
                 "typu (i gdy klasa bazowa jest projektowana do dziedziczenia); w przeciwnym "
                 "razie zawieraj."
             ),
             expect="Krucha baza: odziedziczone API omija niezmiennik. Kompozycja + delegacja "
                    "i wąskie API."),

        # ════════════════════════════════════════════════════════ ALGORYTMIKA ══
        Task(key="algorytmika-h-zla-funkcja-hashujaca", domain="algorytmika",
             difficulty=3, tags=["edge"],
             title="Algorytmika: słownik działa jak lista (H)",
             prompt=(
                 "Struktura z haszowaniem ma 10 000 elementów, a operacja wyszukiwania trwa "
                 "dłużej niż w zwykłej liście. Funkcja mieszająca to `hash = długość_klucza`, "
                 "a rozmiar tablicy to 97 kubełków. Wyjaśnij, co się dzieje, i policz, ile "
                 "średnio elementów trafia do jednego kubełka."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["103", "10 000 / 97", "10000/97", "około 103", "okolo 103", "średnio 103",
                  "srednio 103"],
                 ["kolizj", "kolizji", "kolizj", "zderzen"],
                 ["ta sama długoś", "tej samej długoś", "tyle samo znak", "rozmiar klucza",
                  "liczba znakow", "liczba znaków"],
                 ["o(n)", "liniow", "list", "łańcuch", "lancuch", "sekwencyjn"],
                 ["równomiern", "rownomiern", "rozproszen", "rozproszenie", "rozkład", "rozklad"],
             ]),
             solution=(
                 "Funkcja mieszająca zwraca DŁUGOŚĆ KLUCZA, więc wszystkie klucze o tej samej "
                 "długości lądują w JEDNYM kubełku — nie ma żadnego ROZPROSZENIA. Przy 10 000 "
                 "elementach i 97 kubełkach średnio wypada 10 000 / 97 ≈ 103 elementy na "
                 "kubełek, a w praktyce całe grupy kluczy (np. wszystkie 8-znakowe) siedzą w "
                 "jednym — więc przeszukiwanie kubełka staje się przeszukiwaniem LISTY "
                 "(łańcucha kolizji) o długości setek, czyli koszt rośnie do O(n). Do tego "
                 "dochodzi porównywanie kluczy przy każdej KOLIZJI, co tylko pogarsza wynik. "
                 "Poprawna funkcja musi mieć dwie cechy: (1) RÓWNOMIERNY rozkład wartości na "
                 "przestrzeń kubełków — każdy kubełek dostaje podobną liczbę elementów, (2) "
                 "lawinowość — mała zmiana klucza zmienia wiele bitów wyniku (mieszanie). "
                 "Dobre praktyki: brać pod uwagę wszystkie znaki (np. `h = 31·h + znak`, jak w "
                 "Javie), a nie tylko długość; używać funkcji z rodziny Murmur/FNV albo gotowej "
                 "z biblioteki. Jeśli klucze są z góry znane i mogą być złośliwe, dodać "
                 "losową sól (hash randomization), inaczej atakujący poda klucze z tą samą "
                 "wartością i wymusi degenerację (hash flooding)."
             ),
             expect="103 elementy na kubełek, kolizje grupują klucze o tej samej długości → O(n); "
                    "potrzebna równomierna, mieszająca funkcja."),

        # ═══════════════════════════════════════════════════════ PROBABILISTYKA ══
        Task(key="prob-h-oczekiwana-liczba-prob", domain="probabilistyka",
             difficulty=3, tags=["edge"],
             title="Probabilistyka: ile rzutów do pierwszej szóstki (H)",
             prompt=(
                 "Rzucasz kostką do momentu, aż wypadnie szóstka. Student twierdzi, że "
                 "„szóstka wypada raz na sześć rzutów, więc trzeba czekać sześć”. Kolega mówi, "
                 "że to średnia, a w praktyce bywa różnie. Policz wartość oczekiwaną i wyjaśnij, "
                 "dlaczego połowa graczy czeka KRÓCEJ niż średnia."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["6", "sześć", "szesc"],
                 ["ogoniast", "ogon", "ogon", "ogona", "asymetr", "skośn", "skosn"],
                 ["(1-p)", "(1 - p)", "1-p", "p·", "powyżej k", "suma", "szereg", "geometryczn"],
                 ["mediana", "median", "połowa", "polowa", "przeciętn"],
                 ["4", "czwartym", "czterech", "cztery"],
             ]),
             solution=(
                 "Wartość oczekiwana liczby prób do pierwszego sukcesu w schemacie Bernoulliego "
                 "wynosi 1/p, czyli 1/(1/6) = 6 rzutów. Ale rozkład jest O GONIASTYM (SKOŚNY): "
                 "połowa graczy (MEDIANA) kończy W CZWARTYM rzucie albo wcześniej, bo "
                 "P(X ≤ 4) = 1 − (5/6)⁴ ≈ 0,518. To nie sprzeczność — tak wygląda rozkład "
                 "geometryczny: krótkie serie są częste, a rzadkie bardzo długie serie ciągną "
                 "ŚREDNIĄ w górę. Wyprowadzenie: P(X = k) = (1−p)^(k−1) · p, a suma "
                 "SUMA k·P(X=k) po wszystkich k daje 1/p. Inaczej: E[X] = 1 + (1−p)·E[X] → "
                 "E[X] = 1/p (po pierwszej próbie wracamy do stanu wyjścia z prawdopodobieństwem "
                 "porażki). Wniosek praktyczny: „średnio sześć” nie znaczy „sześć za każdym "
                 "razem” — typowy (medianowy) przypadek jest o połowę krótszy, a co dziesiąty "
                 "gracz czeka ponad 13 rzutów. To samo dotyczy czasu oczekiwania na połączenie, "
                 "na zdarzenie w kolejce i na pierwszy błąd w systemie: średni czas bywa "
                 "bezużyteczny, jeśli rozkład jest ogoniasty — trzeba patrzeć na percentyle."
             ),
             expect="E[X] = 1/p = 6; rozkład ogoniasty, mediana 4 rzuty (P(X≤4) ≈ 0,52)."),
    ]
    register(zadania)
