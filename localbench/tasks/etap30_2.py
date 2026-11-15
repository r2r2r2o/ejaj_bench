"""Etap 30 — część 2: drugie zadanie H w dziewięciu dziedzinach.

Po części 1 (siedem najcieńszych dziedzin) zostało dziewięć miejsc, gdzie poziom H
występuje DOKŁADNIE raz: statystyka, prawdopodobienstwo, macierze, azure, gcp,
grpc, wnioskowanie, anomalie, algorytmika.

Cel etapu: w każdej dziedzinie co najmniej DWA zadania na każdym z poziomów
H, V, U — jedno zadanie to pojedyncza próbka, nie pokrycie.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ══════════════════════════════════════════════════════════ STATYSTYKA ══
        Task(key="stat-h-pvalue-to-nie-szanse", domain="statystyka", difficulty=3,
             tags=["edge"],
             title="Statystyka: p = 0,03 nie znaczy „3% szans” (H)",
             prompt=(
                 "W badaniu porównano dwie metody leczenia i otrzymano p = 0,03. Autor pisze: "
                 "„jest 3% szans, że różnica wynika z przypadku”. Wyjaśnij, co naprawdę znaczy "
                 "ta liczba i jak błędna interpretacja zmienia wnioski."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["null", "zerow", "brak różnic", "brak roznic", "braku różnic", "braku roznic"],
                 ["gdyby", "zakładając", "przy założeniu", "przy zalozeniu", "jeżeli hipoteza",
                  "jezeli hipoteza"],
                 ["prawdopodobieństw", "prawdopodobienstw", "szans"],
                 ["zależy od liczebności", "zalezy od liczebnosci", "liczebnoś", "liczebnos",
                  "wielkość efektu", "wielkosc efektu", "korekt", "ile testów", "ile testow"],
                 ["wiarygodn", "nie mówi", "nie mowi", "nie jest prawdopodobieństwem",
                  "nie jest prawdopodobienstwem", "efekt", "wielkość", "wielkosc"],
             ]),
             solution=(
                 "p = 0,03 to prawdopodobieństwo uzyskania TAKIEJ lub bardziej skrajnej różnicy "
                 "PRZY ZAŁOŻENIU, że HIPOTEZA ZEROWA jest prawdziwa (czyli że naprawdę NIE MA "
                 "ŻADNYCH RÓŻNIC). Nie jest to prawdopodobieństwo, że hipoteza zerowa jest "
                 "prawdziwa — a już na pewno nie „szansa, że wynik jest dziełem przypadku”. "
                 "Interpretacja autora odwraca warunkowanie i dodatkowo sugeruje „3%”, czyli "
                 "liczbę, której ta wartość nie opisuje. Skutek: p-value zależy od liczebności i "
                 "przy ogromnej próbie nawet nieistotna różnica da p < 0,05, a przy małej — "
                 "prawdziwy efekt może go nie dać. Do wnioskowania potrzebne są: WIELKOŚĆ EFEKTU "
                 "z przedziałem ufności oraz wiedza o tym, ile testów wykonano (przy 20 testach "
                 "jedno p < 0,05 wychodzi przypadkiem). p-value odpowiada na wąskie pytanie o "
                 "zgodność danych z hipotezą zerową — nie na pytanie „czy metoda działa”."
             ),
             expect="p to prawdopodobieństwo danych przy założeniu hipotezy zerowej, nie "
                    "prawdopodobieństwo hipotezy; potrzebna wielkość efektu i korekta na liczne testy."),

        # ══════════════════════════════════════════════════ PRAWDOPODOBIEŃSTWO ══
        Task(key="prawd-h-warunkowanie-i-prawdopodobienstwo-odwrotne", domain="prawdopodobienstwo",
             difficulty=3, tags=["edge"],
             title="Prawdopodobieństwo: test trafny w 99%, a wynik mylący (H)",
             prompt=(
                 "Chorobę ma 1 osoba na 1000. Test wykrywa ją w 99% przypadków, ale daje też 5% "
                 "fałszywych alarmów u zdrowych. Badanie wyszło pozytywnie. Jakie jest "
                 "prawdopodobieństwo, że osoba naprawdę jest chora? Podaj liczbę i uzasadnienie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["0,019", "1,9%", "0,02", "≈2", "około 2", "okolo 2", "1,94"],
                 ["fałszyw", "falszyw", "zdrow", "50", "49,9", "49,95"],
                 ["bazow", "częstość", "czestosc", "rozpowszechnien", "populacj", "na 1000",
                  "1000"],
                 ["mianownik", "wszystkich pozytywn", "wszystkich pozytywn", "razem pozytywn"],
                 ["bayes", "twierdzen", "odwrotn", "warunkow"],
             ]),
             solution=(
                 "Na 1000 osób: 1 chora, test ją wykryje z prawdopodobieństwem 0,99 → około 0,99 "
                 "trafienia. Zdrowych jest 999, z nich 5% dostaje FAŁSZYWY alarm → około 49,95 "
                 "pozytywów. Wszystkich pozytywnych jest więc około 50,94, a chorych wśród nich "
                 "0,99. Prawdopodobieństwo = 0,99 / 50,94 ≈ 0,019, czyli około 1,9% (≈2%). "
                 "Decyduje BAZOWA CZĘSTOŚĆ choroby: przy rzadkiej chorobie zdrowych jest tak "
                 "wielu, że ich fałszywe alarmy ZATAPIAJĄ nieliczne prawdziwe trafienia — "
                 "MIANOWNIK to wszyscy pozytywni, nie tylko chorzy. To odwrócone warunkowanie "
                 "(TWIERDZENIE BAYESA): zamiana „test dodatni u chorego” na „chory przy teście "
                 "dodatnim” nie jest symetryczna. Wniosek praktyczny: po jednym teście dodatnim "
                 "potrzebny test potwierdzający — a nie diagnoza."
             ),
             expect="≈1,9% (0,99 / 50,94); decyduje niska częstość bazowa, fałszywe alarmy "
                    "przewyższają trafienia; twierdzenie Bayesa."),

        # ════════════════════════════════════════════════════════════ MACIERZE ══
        Task(key="mac-h-uklad-liniowo-zalezny", domain="macierze", difficulty=3,
             tags=["edge"],
             title="Macierze: wyznacznik zero i co z tego wynika (H)",
             prompt=(
                 "Układ trzech równań z trzema niewiadomymi ma macierz współczynników o "
                 "wyznaczniku zero, a wyrazów wolnych niezerowych. Student liczy dalej metodą "
                 "Cramera i dostaje konkretne liczby. Wyjaśnij, co poszło nie tak i jak opisać "
                 "zbiór rozwiązań."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["cramer", "wzór cramera", "wzor cramera", "dzielimy przez zero", "dzielenie przez zero",
                  "wyznacznik główn", "wyznacznika główn"],
                 ["sprzeczn", "brak rozwiązań", "brak rozwiazan", "nie ma rozwiązania", "nie ma rozwiazania"],
                 ["rząd", "rzed", "linearnie niezależn", "linearnie niezalezn", "zależn", "zalezn"],
                 ["elastyczn", "nieskończon", "nieskonczon", "parametr", "prosta", "płaszczyzn", "plaszczyzn"],
                 ["wyznacznik", "det", "zer"],
             ]),
             solution=(
                 "WZÓR CRAMERA dzieli przez WYZNACZNIK macierzy głównej — gdy ten jest ZERO, "
                 "wzór przestaje obowiązywać, a program dzieli przez zero albo (przy zaokrągleniach) "
                 "zwraca śmieci. Wyznacznik zero znaczy, że wiersze (równania) są LINEARNIE "
                 "ZALEŻNE — RZĄD macierzy jest mniejszy niż liczba niewiadomych. Trzeba porównać "
                 "rząd macierzy współczynników z rzędem macierzy uzupełnionej: jeśli rząd "
                 "uzupełnionej jest większy, układ jest SPRZECZNY (BRAK ROZWIĄZAŃ) — jedno równanie "
                 "mówi coś sprzecznego z pozostałymi. Jeśli rzędy są równe, rozwiązań jest "
                 "NIESKOŃCZENIE WIELE i tworzą one PROSTĄ albo PŁASZCZYZNĘ (zależną od liczby "
                 "parametrów = niewiadome − rząd). Odpowiedź musi więc być zbiorem z PARAMETREM, "
                 "nie trzema liczbami."
             ),
             expect="Cramer dzieli przez zero; rząd < liczba niewiadomych; rząd uzupełnionej "
                    "większy → sprzeczny; równe → nieskończenie wiele rozwiązań z parametrem."),

        # ══════════════════════════════════════════════════════════════ AZURE ══
        Task(key="azure-h-rola-a-zakres", domain="azure", difficulty=3,
             tags=["statyczna", "edge"],
             title="Azure: rola przyznana na złym zakresie (H)",
             prompt=(
                 "Użytkownik ma rolę „Contributor” na grupie zasobów, a mimo to nie widzi maszyny "
                 "wirtualnej w portalu. Administrator dodał mu rolę „Reader” na subskrypcji i "
                 "wtedy zobaczył… mniej. Wyjaśnij, jak działają zakresy i przypisania ról, i "
                 "dlaczego dodanie roli pogorszyło sytuację."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["dziedzicz", "odziedzicz", "spływa", "splywa", "w dół", "w dol", "hierarchi",
                  "nadrzędn", "nadrzedn"],
                 ["zakres", "scope", "grupy zasob", "subskrypcj", "poziom"],
                 ["przypisan", "role assignment", "przypisania ról", "przypisania rol"],
                 ["plan kontroli", "control plane", "płaszczyzn", "plaszczyzn", "operations",
                  "działań", "dzialan", "arm"],
                 ["ogniw", "łańcuch", "lancuch", "po drodze", "pośredni", "posredni"],
             ]),
             solution=(
                 "Uprawnienia w Azure DZIEDZICZĄ się w DÓŁ hierarchii: subskrypcja → GRUPA ZASOBÓW "
                 "→ zasób, więc rola na grupie obowiązuje w środku. Problem jest zwykle w tym, że "
                 "„nie widzi maszyny” to kwestia PŁASZCZYZNY KONTROLI (ARM — lista zasobów, "
                 "odczyt metadanych), a nie operacji na samym zasobie: rola CONTRIBUTOR nie zawiera "
                 "`*/read` na całej ścieżce (na przykład nie może czytać innych grup zasobów), a "
                 "portal, rysując listę, zagląda wyżej. Dodanie READER na SUBSKRYPCJI nie "
                 "pogarsza uprawnień — role są ADDYTYWNE — ale wskazuje na inny mechanizm: "
                 "wyszukanie zasobu wymaga uprawnień na KAŻDYM OGNIWIE ŁAŃCUCHA (subskrypcja → "
                 "grupa → zasób), a `Reader` na subskrypcji daje tylko odczyt; jeśli w międzyczasie "
                 "ktoś dopisał warunek, `deny assignment` albo `management group`, widoczność "
                 "spada. Diagnostyka: „Check access” i lista PRZYPISAŃ RÓL z ich ZAKRESEM, a nie "
                 "zgadywanie po nazwie roli."
             ),
             expect="Dziedziczenie w dół hierarchii; Contributor nie ma pełnego odczytu w ARM; "
                    "potrzebne uprawnienia na każdym ogniwie łańcucha; role addytywne."),

        # ════════════════════════════════════════════════════════════════ GCP ══
        Task(key="gcp-h-klucz-konta-serwisowego", domain="gcp", difficulty=3,
             tags=["statyczna", "edge"],
             title="GCP: aplikacja działa po utworzeniu klucza JSON (H)",
             prompt=(
                 "Aplikacja na Compute Engine nie mogła się uwierzytelnić do Cloud Storage, więc "
                 "zespół utworzył klucz konta serwisowego, wgrał JSON na maszynę i wszystko "
                 "zadziałało. Wyjaśnij, co poszło nie tak pierwotnie i dlaczego to rozwiązanie "
                 "jest gorsze."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["zakres", "scope", "ograniczon", "uprawnien", "uprawnień", "rol"],
                 ["konto serwisow", "service account", "domyśln", "domysln", "przypisan", "przypisane"],
                 ["klucz", "json", "sekret", "wyciek", "wycieka", "rotacj"],
                 ["tożsamoś", "tozsamosc", "workload identity", "federacj", "federac", "metadan",
                  "token", "bezkluczow"],
                 ["co najmniej", "zasad", "najmniejszych uprawnie", "least privilege", "nadmiarow"],
             ]),
             solution=(
                 "Przyczyną najczęściej nie jest brak tożsamości, tylko ZAKRES uprawnień: maszyna "
                 "ma DOMYŚLNE KONTO SERWISOWE z wąskim ZAKRESEM (scope) albo bez ROLI na bucketcie "
                 "— wystarczyło nadać `roles/storage.objectViewer` na właściwym zasobie. "
                 "Wygenerowanie KLUCZA JSON „naprawia” to przez obejście: klucz jest SEKRETEM, "
                 "który trzeba wgrać na maszynę, więc może WYCIEKAĆ, wymaga ROTACJI i nie ma "
                 "powiązania z tożsamością maszyny — każdy, kto go skopiuje, jest tą aplikacją. "
                 "Poprawne rozwiązanie jest BEZKLUCZOWE: użyć tożsamości przypisanej do instancji "
                 "(metadane + token) albo WORKLOAD IDENTITY FEDERATION dla klastrów i CI. Zasada "
                 "NAJMNIEJSZYCH UPRAWNIEŃ: dać rolę na konkretnym buckecie, nie `Editor` na "
                 "projekcie; klucze kont serwisowych traktować jak hasła — z rotacją i wykrywaniem "
                 "WYCIEKU."
             ),
             expect="Brak roli/zakresu, nie brak tożsamości; klucz JSON to sekret (wyciek, rotacja); "
                    "poprawnie Workload Identity / metadane, zasada najmniejszych uprawnień."),

        # ═══════════════════════════════════════════════════════════════ GRPC ══
        Task(key="grpc-h-deadline-rozpycha-sie", domain="grpc", difficulty=3,
             tags=["statyczna", "edge"],
             title="gRPC: termin przekraczany mimo szybkiego serwera (H)",
             prompt=(
                 "Klient ustawia deadline 2 s na wywołanie, a serwer odpowiada w 50 ms. Mimo to "
                 "część wywołań kończy się błędem DEADLINE_EXCEEDED. Wyjaśnij możliwe przyczyny "
                 "i jak je rozdzielić."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["deadline", "termin", "propagowan", "propaguje", "przekazywan", "przekazywany",
                  "dziedzicz"],
                 ["kolejk", "kolejce", "zator", "przeciążen", "przeciazen", "wąskim gardle",
                  "waskim gardle", "pula", "limit"],
                 ["retry", "ponowien", "ponowne", "backoff", "próby", "proby"],
                 ["połączen", "polaczen", "handshake", "tls", "dns", "sieci", "proxy", "balanser"],
                 ["zużyty", "zuzyty", "zmierz", "pomiar", "metryk", "śledzen", "sledzen", "trace", "log"],
             ]),
             solution=(
                 "DEADLINE_EXCEEDED nie znaczy „serwer liczył za długo” — znaczy „po stronie "
                 "klienta minął TERMIN”. Termin jest PROPAGOWANY w nagłówku `grpc-timeout`, więc "
                 "liczy się CAŁY czas: DNS, TLS HANDSHAKE, PRÓBY PONOWIENIA (RETRY z BACKOFF), "
                 "kolejka w PULI połączeń i dopiero na końcu praca serwera. Najczęstsze przyczyny: "
                 "(1) wyczerpana PULA połączeń i ŻĄDANIA CZEKAJĄ w KOLEJCE, (2) PRZEŁADOWANIE — "
                 "serwer szybki dla jednego żądania, ale zator przy wielu, (3) RETRY mnożą ruch i "
                 "POGARSZAJĄ zator (retry storm), (4) sieć i PROXY. Rozdzielenie wymaga POMIARU po "
                 "stronach: metryki i śledzenie pokazują, ile czasu zjadła kolejka, ile sieć, a "
                 "ile serwer — bez tego „szybki serwer” jest tylko założeniem. Praktyka: deadline "
                 "na najdłuższym dopuszczalnym czasie CAŁEGO łańcucha, budżet czasu na każdy etap, "
                 "retry z limitem i backoffem, alert na odrzucenia z kolejki."
             ),
             expect="Deadline obejmuje całą ścieżkę klienta (kolejka, retry, sieć), nie tylko pracę "
                    "serwera; potrzebne metryki/trace, limity retry, budżet czasu."),

        # ══════════════════════════════════════════════════════════ WNIOSKOWANIE ══
        Task(key="wniosk-h-kwantyfikatory-i-zaprzeczenie", domain="wnioskowanie", difficulty=3,
             tags=["edge"],
             title="Wnioskowanie: zaprzeczenie zdania z kwantyfikatorem (H)",
             prompt=(
                 "Ktoś twierdzi: „Każdy student zna Pythona”. Kolega odpowiada: „Nieprawda, "
                 "niektórzy studenci nie znają”. Trzecia osoba dodaje: „Nieprawda, żaden student "
                 "nie zna Pythona”. Oceń oba zaprzeczenia i wskaż, które jest poprawne."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["kontrprzykład", "kontrprzyklad", "jeden student", "jednego studenta", "wystarcz"],
                 ["wystarczy", "jeden kontrprzykład", "jeden kontrprzyklad", "co najmniej jeden",
                  "istnieje", "istnieją", "istnieja"],
                 ["za mocn", "zamocn", "silniejsz", "twierdzi więcej", "twierdzi wiecej", "nie wynika"],
                 ["∀", "dla każdego", "dla kazdego", "kwantyfikator", "ogólny", "ogolny"],
                 ["∃", "negacj", "zaprzeczen", "prawa de morgana", "de morgana"],
             ]),
             solution=(
                 "Zaprzeczenie zdania „∀x: student(x) → zna(x)” to „∃x: student(x) ∧ ¬zna(x)”, "
                 "czyli zdanie drugiej osoby: NIEKTÓRZY studenci nie znają Pythona. Wystarczy "
                 "JEDEN KONTRPRZYKŁAD (jeden student, który nie zna) i zdanie ogólne upada — "
                 "zdanie drugie jest więc poprawnym zaprzeczeniem. Zdanie trzecie („żaden nie "
                 "zna”) jest ZA MOCNE: negacja zdania OGÓLNEGO nie daje zdania ogólnego w drugą "
                 "stronę, a z tego, że nie każdy zna, NIE WYNIKA, że żaden nie zna. Reguła: "
                 "zaprzeczenie KWANTYFIKATORA OGÓLNEGO (∀) daje kwantyfikator SZCZEGÓŁOWY (∃) z "
                 "zaprzeczoną treścią — prawo de MORGANA dla kwantyfikatorów. Mylenie tych dwóch "
                 "zaprzeczeń to najczęstszy błąd w rozumowaniu potocznym."
             ),
             expect="Poprawne jest „niektórzy nie znają” (∃ + ¬); „żaden nie zna” jest za mocne; "
                    "zaprzeczenie ∀ daje ∃¬, nie ∀¬."),

        # ══════════════════════════════════════════════════════════════ ANOMALIE ══
        Task(key="anom-h-skoki-poziomu-a-pojedyncze-szczyty", domain="anomalie", difficulty=3,
             tags=["edge"],
             title="Anomalie: seria skoków to nie to samo co szum (H)",
             prompt=(
                 "W danych z czujnika jest zbiór wartości odstających: 20 pojedynczych punktów "
                 "rozrzuconych po całym okresie i jedno miejsce, gdzie 20 punktów pod rząd leży "
                 "wysoko. Ktoś usuwa wszystkie tak samo. Wyjaśnij, dlaczego to błąd."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["szum", "zakłóc", "zakloc", "artefakt", "błęd", "bled", "incydental"],
                 ["trwał", "trwale", "poziom", "przesunięc", "przesunieci", "zmian", "reżim", "rezim"],
                 ["kontekst", "otoczeni", "sąsiedz", "sasiedz", "sąsiedztw", "sasiedztw", "lokaln"],
                 ["zachować", "zachowac", "zbadać", "zbadac", "opisać", "opisac", "oznaczyć",
                  "oznaczyc", "adnotacj", "nie wolno usuwa"],
                 ["przyczyn", "usterk", "awari", "kalibracj", "otoczenia", "warunk"],
             ]),
             solution=(
                 "Pojedyncze punkty rozrzucone w czasie mają cechy SZUMU albo BŁĘDU POMIARU — "
                 "zwykle nie wnoszą informacji o stanie i usuwa się je filtrem odpornym. Ale 20 "
                 "punktów POD RZĄD w tym samym miejscu to nie szum, tylko TRWAŁE PRZESUNIĘCIE "
                 "POZIOMU (zmiana reżimu pracy, awaria czujnika, zmiana warunków otoczenia). "
                 "Odróżnia je KONTEKST i SĄSIEDZTWO: szum nie powtarza się w kolejnych próbkach, "
                 "a przesunięcie owszem. Usunięcie obu tym samym filtrem NISZCZY informację o "
                 "rzeczywistym zdarzeniu i maskuje PRZYCZYNĘ (usterkę, awarię, zmianę KALIBRACJI). "
                 "Właściwe postępowanie: punkty pojedyncze oznaczyć i odfiltrować jako artefakt, "
                 "a serię ZACHOWAĆ, ZBADAĆ i opisać jako zdarzenie — najlepiej przez detekcję "
                 "punktu zmiany, a nie filtr wartości odstających. Reguła: „odstający” nie znaczy "
                 "„błędny”."
             ),
             expect="Pojedyncze punkty = szum/artefakt; seria = trwałe przesunięcie poziomu; "
                    "filtry wartości odstających nie rozróżniają, seria wymaga zbadania przyczyny."),

        # ══════════════════════════════════════════════════════════ ALGORYTMIKA ══
        Task(key="algorytmika-h-zlozonosc-wewnetrznej-petli", domain="algorytmika", difficulty=3,
             tags=["edge"],
             title="Algorytmika: ile naprawdę kosztuje ta podwójna pętla (H)",
             prompt=(
                 "Funkcja ma pętlę `for i in range(n)` i w środku pętlę `for j in range(i)`. "
                 "Kolega mówi „to O(n²), więc dla n = 1 000 000 będzie za wolne”. Drugi mówi, że "
                 "to tylko pół miliona operacji. Kto ma rację — i jak to policzyć bez zgadywania?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["n(n-1)/2", "n(n − 1)/2", "n * (n-1) / 2", "n²/2", "n^2/2", "suma", "szereg arytmetyczn"],
                 ["rzędu", "rzedu", "ta sama klasa", "klasa złożoności", "klasa zlozonosci", "o(n²)", "o(n^2)"],
                 ["1000000000000", "10^12", "bilion", "500 miliard", "5·10^11", "5e11", "5 * 10^11"],
                 ["pół miliona", "pol miliona", "500 000", "500000", "milion"],
                 ["stał", "stal", "czynnik", "stała multiplikatywn", "stała multiplikatywn", "dwukrot", "nie zmienia rzędu"],
             ]),
             solution=(
                 "Liczba wykonanych obrotów to 0 + 1 + … + (n−1) = n(n−1)/2, czyli w przybliżeniu "
                 "n²/2. Dla n = 1 000 000 dostajemy około 5·10^11 (500 MILIARDÓW) operacji, a nie "
                 "pół MILIONA — to drugi kolega pomylił się o sześć rzędów wielkości. Oba zdania "
                 "są jednak częściowo prawdziwe: złożoność to O(n²), bo czynnik 1/2 to STAŁA "
                 "MULTIPLIKATYWNA, która nie zmienia KLASY ZŁOŻONOŚCI (o tym mówi notacja O), ale "
                 "zmienia realny czas — stała jest ważna, gdy porównujemy dwa algorytmy tej samej "
                 "klasy. Poprawna metoda: policzyć SUMĘ po wszystkich obrotach (szereg "
                 "arytmetyczny), a nie liczyć obrotów jednej pętli. Wniosek: dla miliona elementów "
                 "to 10^12/2 operacji — za wolno praktycznie, a powód jest ilościowy, nie "
                 "jakościowy."
             ),
             expect="n(n−1)/2 ≈ n²/2 = ~5·10^11 dla miliona; klasa O(n²) bez zmian, ale stała 1/2 "
                    "ma znaczenie praktyczne."),
    ]
    register(zadania)
