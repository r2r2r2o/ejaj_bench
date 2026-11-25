"""Etap 28 — partia 10a: algorytmy, android, androidsdk (dopełnienie do 4/4/4)."""
from __future__ import annotations

from ._partial_review import partial_review
from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [

        # ═══════════════════════════════════════════════════════ ALGORYTMY H ══
        Task(key="alg-h-sortowanie-stabilne", domain="algorytmy", difficulty=3,
             tags=["edge", "statyczna"],
             title="Algorytmy: stabilność sortowania w praktyce",
             prompt=(
                 "Sortujesz listę rekordów po jednym polu, a potem wynik sortujesz po drugim. "
                 "Okazuje się, że pierwsze sortowanie przestało mieć znaczenie. Wyjaśnij dlaczego "
                 "i wskaż, którego algorytmu użyć, by zachować oba porządki. Podaj nazwy."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["stabiln", "stabilność"],
                 ["zachowuje kolejność", "zachowana", "remis", "równych", "rownych"],
                 ["merge", "scalanie", "timsort", "insertion", "wstawianie"],
                 ["quick", "szybkie", "heapsort", "kopcowanie", "niestabiln"],
             ]),
             solution=(
                 "To kwestia STABILNOŚCI sortowania. Algorytm stabilny zachowuje pierwotną "
                 "kolejność elementów o RÓWNYCH kluczach, więc drugie sortowanie nie niszczy "
                 "pierwszego porządku. SORTOWANIE PRZEZ SCALANIE (merge sort), wstawianie "
                 "(insertion sort) i Timsort są stabilne. QUICKSORT i HEAPSORT są NIESTABILNE — "
                 "przy równych kluczach mogą przestawić elementy dowolnie."
             ),
             expect="Stabilność rozstrzyga; merge sort/Timsort stabilne, quicksort niestabilny."),

        Task(key="alg-h-pamiec-quicksort", domain="algorytmy", difficulty=3,
             tags=["edge", "statyczna"],
             title="Algorytmy: quicksort bez rekurencji ogonowej",
             prompt=(
                 "Implementacja sortowania szybkiego na tablicy 10 mln elementów kończy się "
                 "przepełnieniem stosu, choć teoretycznie głębokość rekurencji powinna być "
                 "logarytmiczna. Wyjaśnij, kiedy głębokość wymyka się spod kontroli i jak to "
                 "naprawić, nie zmieniając algorytmu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["najgorszym", "pesymistyczn", "zły pivot", "zly pivot", "niezbalansowan"],
                 ["n-1", "liniow", "O(n)", "posortowan"],
                 ["rekurencj", "ogonow", "tail"],
                 ["mniejsz", "krótsz", "krotsz", "pierwsz", "od ogona"],
                 ["stos", "stack", "log(n)", "logarytm"],
             ]),
             solution=(
                 "Głębokość jest logarytmiczna tylko PRZY ZBALANSOWANYM podziale. Przy ZŁYM "
                 "wyborze pivota (np. pierwszy element w danych POSORTOWANYCH) podział jest "
                 "skrajnie NIEZBALANSOWANY: rekurencja schodzi N-1 poziomów, czyli LI NIOWO — "
                 "i to zapełnia STOS. Naprawa bez zmiany algorytmu: rekurencja OGONOWA na "
                 "MNIEJSZEJ części, a większą obsłużyć iteracyjnie — wtedy głębokość jest "
                 "ograniczona przez LOG(N) niezależnie od jakości podziału."
             ),
             expect="Niezbalansowany podział daje N-1 poziomów; rekurencja na mniejszej części."),

        # ════════════════════════════════════════════════════════ ALGORYTMY V ══
        Task(key="alg-v-dijkstra-ujemne", domain="algorytmy", difficulty=4,
             tags=["statyczna"],
             title="Algorytmy: najkrótsza ścieżka z ujemną krawędzią",
             prompt=(
                 "Graf ma jedną krawędź o ujemnej wadze i nie zawiera cykli ujemnych. Wyjaśnij, "
                 "dlaczego klasyczny algorytm najkrótszej ścieżki może dać błędny wynik i który "
                 "algorytm jest tu poprawny. Podaj nazwy obu."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["dijkstr", "dijkstry"],
                 ["zachłann", "zachlan", "greedy", "zakłada", "nie ujemn"],
                 ["bellman", "ford"],
                 ["relaksacj", "v-1", "powtórz", "wielokrotn"],
                 ["ujemn", "negative"],
                 ["cykl", "cycle", "wykry"],
             ]),
             solution=(
                 "DIJKSTRA zakłada, że wagi są NIEUJEMNE: gdy zdejmie wierzchołek z kolejki, "
                 "traktuje jego dystans jako ostateczny — a UJEMNA krawędź może ten dystans "
                 "jeszcze poprawić, więc wynik jest błędny. Poprawny jest BELLMAN-FORD: wykonuje "
                 "V−1 rund RELAKSACJI wszystkich krawędzi, więc ujemna waga zostanie uwzględniona. "
                 "Dodatkowo po tych rundach jedna extra relaksacja wykrywa CYKL UJEMNY."
             ),
             expect="Dijkstra zakłada nieujemne wagi; Bellman-Ford z relaksacją V-1 i detekcją cyklu."),

        Task(key="alg-v-hash-kolizje", domain="algorytmy", difficulty=4,
             tags=["statyczna"],
             title="Algorytmy: tablica mieszająca pod atakiem",
             prompt=(
                 "Serwer przyjmuje klucze od użytkowników i chowa je w tablicy mieszającej. "
                 "Przy dobrym haszowaniu i ograniczonym zapełnieniu oczekiwany koszt operacji jest stały; "
                 "przy spreparowanych danych rośnie do liniowego. "
                 "Wyjaśnij mechanizm i podaj dwa sposoby obrony."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kolizj", "kolizje", "kolizji"],
                 ["jedn", "tej samej", "jeden kubełek", "jeden kubelek", "lista", "łańcuch"],
                 ["liniow", "O(n)", "kwadrat", "O(n²)", "O(n2)"],
                 ["losow", "sól", "sol", "seed", "ziarno", "klucz tajny", "hmac"],
                 ["drzew", "tree", "rbtree", "uporządkowan", "drugi poziom"],
             ]),
             solution=(
                 "Atakujący dobrał klucze tak, że wszystkie trafiają do JEDNEGO kubełka — "
                 "wtedy lista KOLIZJI rośnie liniowo i operacja staje się O(N), a cała seria "
                 "O(N²). Obrona: (1) LOSOWA SÓL/ZIARNO w funkcji mieszającej, nieznana "
                 "atakującemu — nie da się z góry dobrać kolizji; (2) zamiana kubełka na "
                 "DRZEWO (np. czerwono-czarne) po przekroczeniu progu, co daje O(log N) nawet "
                 "przy celowych kolizjach."
             ),
             expect="Celowe kolizje w jednym kubełku; losowa sól i drzewo zamiast listy."),

        Task(key="alg-v-lcs-pamiec", domain="algorytmy", difficulty=4,
             tags=["statyczna"],
             title="Algorytmy: najdłuższy wspólny podciąg na dużych danych",
             prompt=(
                 "Porównujesz dwa ciągi po milion znaków i potrzebujesz jedynie DŁUGOŚCI "
                 "najdłuższego wspólnego podciągu — pełna macierz nie mieści się w pamięci. "
                 "Wyjaśnij, jak zredukować pamięć i czego wtedy nie odtworzysz."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["dwa wiersze", "dwa rzędy", "dwu wiersz", "poprzedni wiersz", "O(min"],
                 ["mniejsz", "krótsz", "krotsz", "min(n,m)", "krótszy ciąg"],
                 ["pamięć", "pamiec", "O(n)", "O(m)"],
                 ["nie odtworz", "nie zrekonstruuj", "bez rekonstrukcj", "trzeba zapisać",
                  "histori", "wstecz"],
                 ["hirschberg", "dziel i zwycięż", "rekurencyjn", "połow"],
             ]),
             solution=(
                 "Wystarczą DWA WIERSZE macierzy: bieżący i POPRZEDNI, bo przejście zależy tylko "
                 "od nich — pamięć spada z O(N·M) do O(MIN(N,M)), jeśli argumenty zamienimy tak, "
                 "by wymiar wiersza był KRÓTSZY. Cena: nie da się ODTWORZYĆ samego podciągu, bo "
                 "NIE ZAPISALIŚMY historii decyzji. Gdy potrzebna i długość, i treść — dzielimy "
                 "problem na połowy (HIRSCHBERG), licząc długości z obu stron i wybierając punkt "
                 "podziału; pamięć zostaje liniowa, a złożoność czasowa bez zmian."
             ),
             expect="Dwa wiersze i O(min(n,m)) pamięci; rekonstrukcja wymaga Hirschberga."),

        Task(key="alg-v-heap-k-ty", domain="algorytmy", difficulty=4,
             tags=["statyczna"],
             title="Algorytmy: k-ty największy element w strumieniu",
             prompt=(
                 "Dane przychodzą strumieniem i nie mieszczą się w pamięci, a po każdej porcji "
                 "trzeba znać k-ty największy element. Opisz strukturę danych, która to "
                 "rozwiązuje, i podaj jej złożoności."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kopiec", "heap", "sterta"],
                 ["min", "najmniejsz", "odwrócon", "odwrocon"],
                 ["k element", "rozmiar k", "rozmiaru k", "k-element"],
                 ["log", "logarytm", "O(k)"],
                 ["odrzuc", "wyrzuc", "usuń korzeń", "usun korzen", "porównaj z korzeniem"],
             ]),
             solution=(
                 "KOPIEC MINIMALNY o ROZMIARZE K (K ELEMENTÓW): korzeń trzyma najmniejszy z "
                 "dotychczasowych k największych, czyli dokładnie k-ty największy. Nowy element porównujemy z "
                 "KORZENIEM — jeśli jest mniejszy, ODRZUCAMY go; jeśli większy, USUWAMY KORZEŃ "
                 "i wstawiamy nowy. Złożoność: O(LOG K) na element i O(K) pamięci, niezależnie "
                 "od długości strumienia."
             ),
             expect="Kopiec minimalny rozmiaru k; korzeń to k-ty największy, O(log k)."),

        Task(key="alg-v-planowanie-przerwania", domain="algorytmy", difficulty=4,
             tags=["statyczna"],
             title="Algorytmy: najwięcej zadań bez kolizji",
             prompt=(
                 "Masz listę zadań z dwoma znacznikami czasu; trzeba wybrać jak najwięcej zadań, "
                 "które się nie nakładają. Wyjaśnij, po jakim kryterium sortować i dlaczego dwa "
                 "inne naturalne kryteria zawodzą."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zakończen", "zakonczen", "końca", "konca", "finish"],
                 ["rosnąco", "rosnaco", "po zakończeniu", "po zakonczeniu", "finish"],
                 ["najkrótsz", "najkrotsz", "czas trwania", "długości", "dlugosci"],
                 ["najwcześniej zaczyna", "najwczesniej zaczyna", "startu", "rozpoczęcia"],
                 ["kontrprzykład", "kontrprzyklad", "gorszy", "nie optymaln", "zawodzi"],
             ]),
             solution=(
                 "Sortujemy ROSNĄCO po CZASIE ZAKOŃCZENIA i bierzemy zachłannie każde zadanie, "
                 "które STARTUje nie wcześniej niż koniec poprzedniego. Kryterium NAJKRÓTSZY CZAS "
                 "TRWANIA zawodzi, bo krótkie zadanie może blokować kilka dłuższych; kryterium "
                 "NAJWCZEŚNIEJSZY START też zawodzi — wcześnie zaczęte zadanie potrafi zajmować "
                 "cały horyzont. Kontrprzykłady pokazują, że tylko kolejność po zakończeniu daje "
                 "optimum."
             ),
             expect="Sortowanie po czasie zakończenia; start i czas trwania dają gorszy wynik."),

        # ═══════════════════════════════════════════════════════════ ALGORYTMY U ══
        Task(key="alg-u-union-find", domain="algorytmy", difficulty=5,
             tags=["statyczna"],
             title="Algorytmy: spójność zbiorów przy milionach operacji",
             prompt=(
                 "Potrzebujesz szybko łączyć zbiory i sprawdzać, czy dwa elementy są w tym samym. "
                 "Opisz strukturę, obie optymalizacje i uzyskaną amortyzowaną złożoność. Podaj jej "
                 "nazwę funkcyjną."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["find", "union", "rozłączne", "rozlaczne", "disjoint"],
                 ["kompresj", "kompresja ścieżek", "spłaszcz", "splaszcz", "path compression"],
                 ["rang", "rank", "rozmiar", "union by size", "mniejsz do większ"],
                 ["odwrotn", "inverse ackermann", "alfa", "α(n)", "prawie stał"],
                 ["amortyz", "amortyzowan", "łącznie", "lacznie"],
             ]),
             solution=(
                 "Struktura to zbiory ROZŁĄCZNE z operacjami FIND i UNION. Optymalizacja pierwsza: "
                 "KOMPRESJA ŚCIEŻEK — po znalezieniu korzenia przepinamy po drodze wszystkie "
                 "węzły bezpośrednio do niego. Druga: UNION BY RANK (albo ROZMIAR) — mniejsze "
                 "drzewo podpinamy pod większe, więc wysokość nie rośnie liniowo. Razem dają "
                 "amortyzowaną złożoność O(α(N)) — ODWROTNA FUNKCJA ACKERMANNA, w praktyce "
                 "PRAWIE STAŁA (poniżej 5 dla dowolnych realnych danych)."
             ),
             expect="Find/union, kompresja ścieżek i union by rank; O(α(n)) amortyzowane."),

        Task(key="alg-u-znajdowanie-wzorcow", domain="algorytmy", difficulty=5,
             tags=["statyczna"],
             title="Algorytmy: wyszukiwanie wzorca bez cofania",
             prompt=(
                 "Szukasz wzorca w tekście i nie chcesz, by w najgorszym przypadku czas rósł "
                 "kwadratowo. Opisz metodę, która tego unika, wyjaśnij rolę tablicy przesunięć "
                 "i podaj złożoność."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["kmp", "knuth", "morris", "pratt"],
                 ["prefiks", "prefiksowo", "pi", "funkcja prefiksu", "najdłuższy właściwy"],
                 ["cofni", "backtrack", "nie przesuwa wskaźnika tekstu", "bez cofania"],
                 ["liniow", "O(n+m)", "O(n + m)"],
                 ["najgorsz", "pesymistyczn"],
             ]),
             solution=(
                 "Algorytm KMP (KNUTH-MORRIS-PRATT) NIE COFA wskaźnika tekstu (BEZ COFANIA): po niezgodności "
                 "przesuwa wzorzec, korzystając z TABLICY PREFIKSÓW (funkcji PI). Tablica mówi, "
                 "jaki NAJ DŁUŻSZY WŁAŚCIWY prefiks wzorca jest jednocześnie jego sufiksem na "
                 "pozycji niezgodności. Dzięki temu każdy znak tekstu czytamy raz — złożoność "
                 "LINIOWA O(N+M) również w NAJGORSZYM przypadku, w odróżnieniu od naiwnego "
                 "dopasowania, które cofa i daje O(N·M)."
             ),
             expect="KMP z tablicą prefiksów; brak cofania, O(n+m) w najgorszym przypadku."),

        Task(key="alg-u-plecak-ulamkowy-calkowity", domain="algorytmy", difficulty=5,
             tags=["statyczna"],
             title="Algorytmy: dwa plecaki, dwa różne światy",
             prompt=(
                 "Ten sam problem plecakowy: jeden wariant rozwiązuje się zachłannie w czasie "
                 "sortowania, drugi wymaga programowania dynamicznego, a w wersji decyzyjnej jest "
                 "NP-zupełny. Wyjaśnij różnicę i podaj złożoności obu podejść."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["ulamkow", "ułamkow", "podzieln", "frakcyjn", "fractional"],
                 ["0-1", "całkowit", "calkowit", "niepodzieln", "bierz albo nie"],
                 ["stosunek", "wartość do wagi", "wartosc do wagi", "gęstość", "gestosc", "opłacaln"],
                 ["pseudowielomian", "O(nW)", "O(n·W)", "pojemnoś"],
                 ["NP", "niedeterministycz", "decyzyjn"],
             ]),
             solution=(
                 "W wersji UŁAMKOWEJ (podzielnej) przedmioty można kroić, więc zachłannie bierzemy "
                 "je po NAJLEPSZYM STOSUNKU WARTOŚCI DO WAGI, czyli po GĘSTOŚCI wartości — "
                 "złożoność O(N LOG N). W wersji 0-1 "
                 "przedmiot bierzemy w całości albo wcale, więc zachłanność ZAWODZI i potrzebne "
                 "jest programowanie dynamiczne o złożoności PSEUDOWIELOMIANOWEJ O(N·W) od "
                 "POJEMNOŚCI. Wersja DECYZYJNA („czy da się osiągnąć min. wartość”) jest "
                 "NP-ZUPEŁNA."
             ),
             expect="Ułamkowy: zachłannie po stosunku O(n log n); 0-1: DP O(nW), decyzyjny NP."),

        Task(key="alg-u-sparametryzowany", domain="algorytmy", difficulty=5,
             tags=["statyczna"],
             title="Algorytmy: parametr, który czyni problem łatwym",
             prompt=(
                 "Problem jest NP-trudny, ale interesują cię przypadki o małym parametrze "
                 "strukturalnym. Wyjaśnij ideę parametryzacji, podaj dwa przykłady "
                 "parametrów i porównaj klasy FPT i XP pod względem zależności czasu "
                 "od rozmiaru wejścia n oraz parametru k."
             ),
             max_tokens=800,
             evaluator=partial_review(must_have([
                 ["fpt", "fixed-parameter"],
                 ["xp"],
                 ["f(k)", "f (k)"],
                 ["n^c", "n^{c}", "nᶜ", "wykładnik niezależny", "wykladnik niezalezny", "stały wykładnik", "stalym wykladnik"],
                 ["n^{f(k)}", "n^f(k)", "wykładnik zależny od k", "wykladnik zalezn", "parametr w wykładniku", "parametr w wykladniku"],
                 ["treewidth", "szerokoś", "szerokosc", "vertex cover", "pokrycia wierzchołk", "pokrycia wierzcholk", "stopień", "stopien"],
             ]), 'fpt_xp'),
             solution=(
                 "Złożoność parametryzowana bada czas w zależności od rozmiaru n i parametru k. "
                 "FPT dopuszcza czas O(f(k)·n^c), gdzie c jest stałe niezależnie od k; "
                 "XP dopuszcza czas n^{f(k)}, a więc wykładnik może zależeć od k. "
                 "Przykładowe parametry to szerokość drzewowa (treewidth) oraz rozmiar "
                 "pokrycia wierzchołkowego (vertex cover). Małe k może pozwolić na szybkie "
                 "rozwiązanie, choć zależy to także od funkcji f i stałych."
             ),
             expect="FPT: f(k)·n^c, c niezależne od k; XP: n^{f(k)}. Np. treewidth i rozmiar vertex cover."),

        # ═════════════════════════════════════════════════════════════ ANDROID H ══
        Task(key="android-h-obrot-ekranu", domain="android", difficulty=3,
             tags=["edge", "statyczna"],
             title="Android: obrót ekranu gubi stan",
             prompt=(
                 "Po obróceniu telefonu formularz jest pusty, choć użytkownik wpisał dane. "
                 "Wyjaśnij mechanizm i podaj dwa sposoby zachowania stanu."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["odtworz", "odtworzenie", "recreate", "rekreacj", "zniszcz"],
                 ["saveinstancestate", "onsaveinstancestate", "bundle"],
                 ["viewmodel", "view model", "przetrwa", "przetrwanie"],
                 ["configchanges", "konfiguracj", "orientation", "zablokow"],
             ]),
             solution=(
                 "Obrót to zmiana KONFIGURACJI, więc system ZNISZCZA i ODTWARZA Activity — pola "
                 "widoków startują od zera. Sposób pierwszy: zapisać stan w ONSAVEINSTANCESTATE "
                 "(BUNDLE) i odtworzyć w onCreate/onRestoreInstanceState; nadaje się do małych "
                 "danych. Sposób drugi: trzymać dane w VIEWMODEL, który PRZETRWA rekreację, i "
                 "obserwować je w widoku. Obejściem (nie zalecanym) jest CONFIGCHANGES w "
                 "manifeście, które w ogóle blokuje odtworzenie."
             ),
             expect="Activity jest odtwarzana; Bundle albo ViewModel zachowują stan."),

        Task(key="android-h-glowne-watki", domain="android", difficulty=3,
             tags=["edge", "statyczna"],
             title="Android: praca w tle po wyjściu z aplikacji",
             prompt=(
                 "Aplikacja ma pobierać dane co godzinę, także gdy użytkownik jej nie otwiera. "
                 "Wyjaśnij, dlaczego zwykły wątek w tle przestaje działać i jakie mechanizmy są "
                 "przewidziane do takiej pracy."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["proces", "zabij", "ubij", "kill", "doze", "uśpien"],
                 ["workmanager", "work manager", "jobschduler", "jobscheduler", "job service"],
                 ["ograniczen", "constraint", "warunek", "sieć", "siec", "ładowanie"],
                 ["gwarancj", "gwarantuje", "niezawodn", "przetrwa restart", "po restarcie"],
                 ["period", "co godzin", "interwał", "interwal", "minimum"],
             ]),
             solution=(
                 "Zwykły WĄTEK żyje tylko w obrębie PROCESU, a system może go ZABIĆ w dowolnej "
                 "chwili — dodatkowo DOZE i App Standby ograniczają aktywność w tle. Do takiej "
                 "pracy służy WORKMANAGER (nad JobScheduler): deklaruje się OGRANICZENIA "
                 "(np. sieć, ładowanie) i daje GWARANCJĘ wykonania, bo zadanie PRZETRWA restart "
                 "urządzenia. Praca okresowa ma minimalny INTERWAŁ 15 minut, więc „co godzinę” jest "
                 "realne, ale dokładny moment nie jest gwarantowany."
             ),
             expect="Proces bywa ubijany; WorkManager z ograniczeniami przetrwa restart."),

        # ════════════════════════════════════════════════════════════ ANDROID V ══
        Task(key="android-v-nawigacja-backstack", domain="android", difficulty=4,
             tags=["statyczna"],
             title="Android: stos nawigacji po powiadomieniu",
             prompt=(
                 "Po kliknięciu powiadomienia otwiera się ekran szczegółów, a przycisk wstecz "
                 "zamyka całą aplikację zamiast wrócić do listy. Wyjaśnij przyczynę i podaj dwa "
                 "poprawne rozwiązania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["stos", "back stack", "backstack", "stos nawigacj"],
                 ["pusty", "brak wpis", "nie ma listy", "nie zbudowan"],
                 ["taskstackbuilder", "task stack", "syntetyczn", "synthetic", "parent activity"],
                 ["deeplink", "deep link", "nawigacj", "nav graph", "graph"],
                 ["flag", "clear_task", "reorder", "nowe zadanie"],
             ]),
             solution=(
                 "Powiadomienie startuje ekran bezpośrednio, więc BACK STACK jest PUSTY — nie ma "
                 "na nim listy, do której można wrócić, a wstecz zamyka zadanie. Rozwiązanie "
                 "pierwsze: TASKSTACKBUILDER (albo atrybut PARENT ACTIVITY z syntetycznym stosem) "
                 "buduje STOS nadrzędny, więc wstecz prowadzi przez listę. Drugie: DEEP LINK w "
                 "NAV GRAPH z zadeklarowanym stosem — nawigacja odtwarza ścieżkę. Można też użyć "
                 "FLAG typu CLEAR_TASK, ale sam FLAG nie zbuduje brakujących ekranów."
             ),
             expect="Pusty back stack; TaskStackBuilder, parent activity albo deep link z grafem."),

        Task(key="android-v-pamiec-obrazow", domain="android", difficulty=4,
             tags=["statyczna"],
             title="Android: galeria zdjęć wywraca aplikację",
             prompt=(
                 "Lista miniaturek działa, ale po przewinięciu kilkudziesięciu zdjęć aplikacja "
                 "kończy się błędem braku pamięci. Wyjaśnij, co pochłania pamięć i jak temu zaradzić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["bitmap", "mapa bitow", "bitmapa"],
                 ["pełn", "pełnej rozdzielczo", "oryginaln", "oryginaln", "nie skalow"],
                 ["recykl", "recyclerview", "ponown", "reuse", "viewholder"],
                 ["skal", "próbkow", "probkow", "inssample", "podpróbkow", "inSampleSize"],
                 ["cache", "lru", "bufor", "pamięć podręczn"],
             ]),
             solution=(
                 "Każde zdjęcie jest dekodowane do PEŁNEJ rozdzielczości jako BITMAP, a kilka "
                 "takich map bitowych wyczerpuje stertę — zwłaszcza że widoki są PRZEWIJANE, ale "
                 "bitmapy zostają. Poprawnie: (1) SKALOWAĆ przy dekodowaniu przez próbkowanie "
                 "(INSAMPLESIZE), licząc rozmiar docelowy z wymiarów widoku; (2) odzyskiwać "
                 "widoki przez RECYCLING/VIEWHOLDER, żeby nie trzymać bitmap dla niewidocznych "
                 "elementów; (3) trzymać obrazy w CACHE typu LRU o ograniczonym rozmiarze."
             ),
             expect="Pełne bitmapy bez próbkowania; inSampleSize, recykling widoków, cache LRU."),

        Task(key="android-v-uprawnienia-odmowa", domain="android", difficulty=4,
             tags=["statyczna"],
             title="Android: użytkownik odmówił uprawnienia na stałe",
             prompt=(
                 "Aplikacja prosi o dostęp do aparatu; po odmowie kolejne żądanie nie pokazuje "
                 "nawet okna dialogowego. Wyjaśnij, jak rozpoznać ten stan i co pokazać użytkownikowi."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["shouldshowrequestpermissionrationale", "rationale", "uzasadnien"],
                 ["nie pyta", "nie pokazuj", "trwale", "na stałe", "don't ask", "system nie"],
                 ["ustawien", "settings", "action_application", "ekran aplikacji"],
                 ["uzasadnien", "wyjaśnij", "po co", "celu"],
                 ["pierwsz", "przed", "przed prosb", "przed prośb", "kontekst"],
             ]),
             solution=(
                 "Po trwałej odmowie system NIE POKAZUJE już okna — żądanie wraca natychmiast z "
                 "odmową. Rozpoznanie: SHOULD SHOW REQUEST PERMISSION RATIONALE zwraca FALSE "
                 "mimo wcześniejszej prośby, co oznacza „don't ask again”. Wtedy nie ponawiamy "
                 "żądania, tylko pokazujemy UZASADNIENIE i kierujemy do USTAWIEŃ (ACTION_APPLICATION_"
                 "DETAILS_SETTINGS). Najlepsza praktyka: RATIONALe PRZED pierwszą prośbą, w "
                 "kontekście akcji, którą użytkownik właśnie wykonał."
             ),
             expect="Rationale zwraca false; uzasadnienie i przekierowanie do ustawień."),

        Task(key="android-v-pulapka-kontekst", domain="android", difficulty=4,
             tags=["statyczna"],
             title="Android: wyciek kontekstu przez długo żyjący obiekt",
             prompt=(
                 "Singleton trzyma referencję do kontekstu i po kilkudziesięciu obrotach ekranu "
                 "pamięć rośnie. Wyjaśnij mechanizm i podaj poprawny kontekst do użycia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wyciek", "leak", "nie zwaln", "trzyma referencj"],
                 ["activity", "kontekst activity", "activity context"],
                 ["aplikacj", "application context", "getapplicationcontext"],
                 ["cykl", "lifecycle", "dłużej niż", "dluzej niz", "przeżywa"],
                 # „obrócenie" to ta sama czynność co „obrót" — bez tego wariantu
                 # poprawny wzorzec dostawał 0,80 (kara za odmianę słowa)
                 ["obrót", "obrot", "obróceni", "obroceni", "rekreacj", "recreate"],
             ]),
             solution=(
                 "Singleton żyje DŁUŻEJ niż Activity, więc trzymając jej kontekst, utrzymuje całą "
                 "Activity w pamięci — to WYCIEK: każde obrócenie zostawia kolejną instancję, bo "
                 "wcześniejsza nie może zostać zwolniona. Poprawnie: do obiektów o długim cyklu "
                 "życia używać KONTEKSTU APLIKACJI (getApplicationContext), który jest jeden i "
                 "żyje tyle, co proces. Kontekst ACTIVITY wolno trzymać tylko w obiektach o "
                 "równie krótkim cyklu życia."
             ),
             expect="Singleton trzyma Activity; użyć application context."),

        # ═════════════════════════════════════════════════════════════ ANDROID U ══
        Task(key="android-u-narzedzia-async", domain="android", difficulty=5,
             tags=["statyczna"],
             title="Android: anulowanie pracy przy zniszczeniu ekranu",
             prompt=(
                 "Ekran startuje długie pobieranie danych; użytkownik wychodzi, a odpowiedź wraca "
                 "i próbuje odświeżyć widok, który już nie istnieje. Opisz trzy różne mechanizmy "
                 "rozwiązania i ich konsekwencje dla cyklu życia."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["lifecyclescope", "repeatonlifecycle", "lifecycle", "zakres cyklu"],
                 ["viewmodel", "view model", "przetrwa", "poza widokiem"],
                 ["anulow", "cancel", "przerw", "job.cancel"],
                 ["flus", "conflate", "kolejk", "backpressure", "odrzuc"],
                 ["stan", "stateflow", "livedata", "obserw", "subskryb"],
             ]),
             solution=(
                 "Trzy podejścia. (1) LIFECYCLESCOPE/REPEATONLIFECYCLE: praca startuje w zakresie "
                 "widoku i jest AUTOMATYCZNIE ANULOWANA przy zniszczeniu — proste, ale traci "
                 "wynik przy obrocie. (2) VIEWMODEL: praca żyje w modelu, który PRZETRWA rekreację; "
                 "widok tylko OBSERWUJE wynik przez STATEFLOW/LIVEDATA, więc spóźniona odpowiedź "
                 "nikogo nie dotyka. (3) Ręczne ANULOWANIE zadania w onDestroy — działa, ale "
                 "łatwo o wyciek i o wyścig. Dla strumieni dochodzi FLUS/CONFLATE, gdy wyniki "
                 "przychodzą szybciej, niż widok je konsumuje."
             ),
             expect="LifecycleScope, ViewModel ze StateFlow, ręczne anulowanie; backpressure."),

        Task(key="android-u-baza-offline-sync", domain="android", difficulty=5,
             tags=["statyczna"],
             title="Android: synchronizacja offline bez konfliktów",
             prompt=(
                 "Aplikacja działa offline i synchronizuje dane po powrocie sieci. Opisz, jak "
                 "uniknąć nadpisania cudzych zmian, jak rozpoznać duplikaty i jak rozwiązać konflikt. "
                 "Podaj nazwy technik."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wersj", "version", "rewizj", "revision", "etag", "updated_at"],
                 ["idempot", "idempotentn", "klucz idempotentn", "client id", "uuid"],
                 ["konflikt", "conflict", "kolizj"],
                 ["last write", "ostatni zapis", "wektor", "vector clock", "scalanie", "scal", "merge", "ręczn", "reczn", "użytkownik", "uzytkownik"],
             ]),
             solution=(
                 "Trzy filary. (1) WERSJONOWANIE: każdy rekord ma WERSJĘ/ETAG; zapis z nieaktualną "
                 "wersją jest odrzucany, więc nie nadpisujemy cudzych zmian po cichu. (2) "
                 "IDEMPOTENCJA: operacje mają KLUCZ IDEMPOTENTNY (UUID nadany na kliencie), więc "
                 "ponowna wysyłka po zerwaniu sieci nie tworzy DUPLIKATÓW. (3) ROZWIĄZANIE "
                 "KONFLIKTÓW: jawna strategia — LAST WRITE WINS wg znacznika czasu, WEKTORY "
                 "ZEGAROWE do wykrycia równoległych zmian albo scalanie po polach. Zmiany czekają "
                 "lokalnie w KOLEJCE/OUTBOX i są wypychane w kolejności."
             ),
             expect="Wersje/ETag, klucze idempotentne, jawne rozwiązywanie konfliktów, outbox."),

        Task(key="android-u-hybryda-renderowania", domain="android", difficulty=5,
             tags=["statyczna"],
             title="Android: płynność listy z ciężkimi elementami",
             prompt=(
                 "Lista przewija się z zacięciami, choć dane są w pamięci. Opisz, gdzie powstaje "
                 "opóźnienie i jak je usunąć — od pomiaru po architekturę."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["główn", "glown", "main", "ui thread", "watku ui"],
                 ["16", "60 fps", "frame", "klatk", "jank", "budżet"],
                 ["profil", "trace", "perfetto", "systrace", "pomiar"],
                 ["diffutil", "diff", "paylod", "payload", "zmian"],
                 ["prefetch", "prekompilacj", "asynchroniczn", "poza wątkiem", "poza watkiem",
                  "glide", "coil"],
             ]),
             solution=(
                 "Zacięcia biorą się z pracy na WĄTKU GŁÓWNYM: dekodowanie, pomiar tekstu, "
                 "inflacja widoków muszą zmieścić się w BUDŻECIE KLATKI (~16 ms przy 60 FPS). "
                 "Najpierw POMIAR: Perfetto/Systrace pokazuje, która faza przekracza budżet. "
                 "Potem: (1) liczyć różnice przez DIFFUTIL z PAYLOADAMI, żeby nie odtwarzać "
                 "całych elementów; (2) ciężkie operacje poza WĄTKIEM (PREFETCH, dekodowanie "
                 "asynchroniczne, biblioteki obrazów typu Glide/Coil); (3) cache pomiarów tekstu "
                 "i unikać zagnieżdżonych układów, które wymuszają wielokrotny pomiar."
             ),
             expect="Praca na wątku głównym ponad 16 ms; profil, DiffUtil z payloadami, prefetch."),

        Task(key="android-u-migracja-bazy", domain="android", difficulty=5,
             tags=["statyczna"],
             title="Android: migracja bazy bez utraty danych użytkownika",
             prompt=(
                 "Wydajesz nową wersję z dwiema zmianami schematu bazy lokalnej. Opisz procedurę "
                 "migracji, zabezpieczenie przed utratą danych i strategię wycofania."
             ),
             max_tokens=800,
             evaluator=must_have([
                 # treść zawiera „wersję", „migrację" i „wycofanie" — punkt musi wymagać
                 # KONKRETU: numeru wersji, jawnego SQL, testu, kopii, migracji odwrotnej
                 ["numer wersji", "podniesc wersj", "podnieść wersję", "room", "version = ",
                  "sqlliteopenhelper", "onupgrade", "user_version"],
                 ["alter", "przebudow", "kopiowan", "jawny sql", "create table", "sql"],
                 ["test migracj", "migrationtest", "testach", "testy migracji", "test jednostkowy"],
                 ["kopia", "kopię", "backup", "eksport", "przed migracj", "export"],
                 ["migracja odwrotn", "migrację odwrotn", "rollback", "przywroc", "przywróć",
                  "fallback", "downgrade"],
             ]),
             solution=(
                 "Procedura: podnieść WERSJĘ bazy i dodać MIGRACJĘ z jawnym SQL (ALTER albo "
                 "PRZEBUDOWA tabeli z KOPIOWANIEM danych). Bezpieczeństwo: (1) TEST MIGRACJI w "
                 "testach — schemat po migracji musi się zgadzać z oczekiwanym; (2) KOPIA/EXPORT "
                 "bazy przed migracją, żeby móc odtworzyć dane; (3) migracje rób przyrostowo i "
                 "idempotentnie. Wycofanie: nowa migracja odwrotna (ROLLBACK) plus mechanizm "
                 "PRZYWRÓCENIA z kopii, gdy migracja padnie w połowie — transakcja nie zawsze "
                 "wystarcza przy przebudowie tabeli."
             ),
             expect="Wersja schematu i migracje, testy migracji, kopia przed, rollback."),

        # ═══════════════════════════════════════════════════════ ANDROIDSDK H ══
        Task(key="androidsdk-h-adb-urzadzenie", domain="androidsdk", difficulty=3,
             tags=["edge", "statyczna"],
             title="Android SDK: urządzenie niewidoczne dla adb",
             prompt=(
                 "Po podłączeniu telefonu narzędzie adb nie widzi urządzenia, choć system je "
                 "rozpoznaje. Opisz typowe przyczyny i kolejność sprawdzeń."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["debugowani", "usb debugging", "tryb develop", "opcje programist"],
                 ["autoryzacj", "klucz", "rsa", "odcisk", "zezwol", "zaufaj"],
                 ["sterownik", "driver", "windows", "zainstaluj"],
                 ["restart", "kill-server", "serwer", "usb"],
                 ["ptp", "mtp", "tryb plik", "tryb połączenia"],
             ]),
             solution=(
                 "Kolejność: (1) DEBUGOWANIE USB włączone w OPCJACH PROGRAMISTY; (2) na ekranie "
                 "telefonu musi pojawić się prośba o AUTORYZACJĘ KLUCZA RSA — jej brak to "
                 "najczęstsza przyczyna; (3) STEROWNIK urządzenia w systemie (na Windows); "
                 "(4) restart SERWERA adb (kill-server) i inny port USB; (5) tryb połączenia — "
                 "PTP zamiast MTP bywa konieczny na starszych urządzeniach."
             ),
             expect="Debugowanie USB, autoryzacja RSA, sterownik, kill-server, tryb PTP."),

        Task(key="androidsdk-h-build-wolny", domain="androidsdk", difficulty=3,
             tags=["edge", "statyczna"],
             title="Android SDK: build trwa coraz dłużej",
             prompt=(
                 "Czas budowania projektu rósł z każdym miesiącem. Podaj, co sprawdzić i jakie "
                 "mechanizmy mają to skrócić."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["cache", "podręczn", "podreczn", "bufor"],
                 ["konfiguracj", "configuration", "cache konfiguracj", "cache budowania"],
                 ["daemon", "demon", "jvm", "heap", "pamięć dla"],
                 ["inkrementaln", "incrementaln", "przyrostow"],
                 ["profil", "scan", "build scan", "raport", "pomiar"],
             ]),
             solution=(
                 "Najpierw POMIAR — BUILD SCAN/raport pokazuje, które zadania dominują. Typowe "
                 "przyczyny i naprawy: CACHE KONFIGURACJI i CACHE BUDOWANIA (configuration cache, "
                 "build cache) zamiast przeliczania wszystkiego; poprawnie ustawiony DAEMON JVM z "
                 "odpowiednim HEAP; pełne wykorzystanie kompilacji INKREMENTALNEJ (stałe "
                 "adnotacje, unikanie tasków, które zawsze są nieaktualne); ograniczenie liczby "
                 "wariantów produktu, bo każdy mnoży pracę."
             ),
             expect="Build scan, cache konfiguracji i budowania, daemon/heap, inkrementalność."),

        # ═════════════════════════════════════════════════════ ANDROIDSDK V ══
        Task(key="androidsdk-v-emulator-wolny", domain="androidsdk", difficulty=4,
             tags=["statyczna"],
             title="Android SDK: emulator startuje minutami",
             prompt=(
                 "Emulator włącza się bardzo długo i zjada procesor. Wyjaśnij, od czego zależy "
                 "wydajność i co zmienić w konfiguracji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["akceleracj", "haxm", "hyper-v", "kvm", "wirtualizacj"],
                 ["architektur", "x86", "arm", "abi", "obraz systemu"],
                 ["snapshot", "migawk", "quick boot", "zapisan stan"],
                 ["gpu", "grafika", "sprzętow", "hardware", "renderow"],
                 ["pamięć", "pamiec", "ram", "heap", "przydzial"],
             ]),
             solution=(
                 "Wydajność zależy przede wszystkim od AKCELERACJI SPRZĘTOWEJ (KVM na Linux, "
                 "WHPX na Windows) — bez niej emulator działa wolno. HAXM jest historyczny: "
                 "Android Emulator 36.2 i nowszy go nie używa. "
                 "Druga rzecz: ARCHITEKTURA obrazu systemu — X86_64 zamiast ARM na komputerze x86. "
                 "Trzecia: SNAPSHOT/QUICK BOOT zamiast zimnego startu. Czwarta: tryb GPU "
                 "(sprzętowy rendering). Piąta: rozsądny PRZYDZIAŁ RAM i heap, bo zbyt mały "
                 "wymusza ciągłe odśmiecanie."
             ),
             expect="Akceleracja (KVM/WHPX), odpowiedni obraz systemu, snapshoty, GPU i RAM."),

        Task(key="androidsdk-v-rozmiar-apk", domain="androidsdk", difficulty=4,
             tags=["statyczna"],
             title="Android SDK: aplikacja waży za dużo",
             prompt=(
                 "Plik instalacyjny urósł do 120 MB i sklep ostrzega. Opisz, jak zdiagnozować, "
                 "co go wypełnia, i jak zmniejszyć rozmiar bez utraty funkcji."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["analiz", "analyzer", "raport rozmiar", "apk analyzer", "inspekcj"],
                 ["app bundle", "aab", "split", "podział", "podzial", "dynamiczn"],
                 ["shrinker", "r8", "proguard", "minify", "obfuskacj"],
                 ["zasob", "resource", "nieużywan", "nieuzywan", "obraz", "webp"],
                 ["abi", "architektur", "ndk", "bibliotek", "natywn"],
             ]),
             solution=(
                 "Najpierw DIAGNOZA: APK ANALYZER pokazuje, co zajmuje miejsce — kod, zasoby, "
                 "biblioteki natywne. Redukcja: (1) publikować w formacie APP BUNDLE z PODZIAŁEM, "
                 "żeby użytkownik pobierał tylko potrzebne części (w tym ABI); (2) włączyć SHRINKER "
                 "R8 (MINIFY) — usuwa nieużyty kod i zasoby; (3) odchudzić ZASOBY: usunąć "
                 "NIEUŻYWANE, kompresować obrazy (WebP), ograniczyć gęstości; (4) sprawdzić "
                 "BIBLIOTEKI NATYWNE dla niepotrzebnych ARCHITEKTUR."
             ),
             expect="APK Analyzer, App Bundle ze splitami, R8, zasoby i ABI."),

        Task(key="androidsdk-v-pulapka-flavor", domain="androidsdk", difficulty=4,
             tags=["statyczna"],
             title="Android SDK: wariant produktu miesza zasoby",
             prompt=(
                 "Dwa warianty produktu mają różne pliki konfiguracyjne, ale po zbudowaniu oba "
                 "zawierają ten sam. Wyjaśnij, jak działa rozstrzyganie zasobów i jak wymusić "
                 "poprawny zestaw."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["katalog", "folder", "src", "zestaw źródł", "zestaw zrodl"],
                 ["priorytet", "pierwszeństw", "pierwszenstw", "kolejność", "kolejnosc"],
                 ["merg", "scal", "łączen", "laczen", "nadpis"],
                 ["buildtype", "wariant", "flavor", "produkt"],
                 ["czyszczen", "clean", "rebuild", "cache", "przebudow"],
             ]),
             solution=(
                 "Zasoby są rozstrzygane po KATALOGACH źródłowych — każdy wariant ma własny "
                 "katalog (src/<flavor>/res) i obowiązuje PRIORYTET: wariant produktu bije główny "
                 "zestaw, a wynik jest MERGOWANY. Ten sam plik w dwóch miejscach nie powoduje "
                 "błędu — wygrywa wyższy priorytet, więc identyczna nazwa w zestawie głównym może "
                 "przesłonić wariant, jeśli ścieżka lub nazwa się nie zgadzają. Gdy obraz jest "
                 "nieaktualny, pomaga CZYSZCZENIE i przebudowa bez CACHE."
             ),
             expect="Katalogi per wariant, priorytet i merging; clean/rebuild przy cache."),

        Task(key="androidsdk-v-pulapka-zaleznosci", domain="androidsdk", difficulty=4,
             tags=["statyczna"],
             title="Android SDK: konflikt wersji bibliotek",
             prompt=(
                 "Po dodaniu biblioteki build przestaje się kompilować z błędem o niekompatybilnej "
                 "klasie, choć każda zależność osobno działa. Wyjaśnij mechanizm i dwa sposoby "
                 "naprawy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["tranzytywn", "tranzytyw", "przechodn", "pośredni", "posredni"],
                 ["wersj", "version", "konflikt", "podmian", "nadpis"],
                 ["bom", "platform", "constraint", "resolutionstrategy", "force"],
                 ["drzew", "dependencies", "dependencyinsight", "raport zależn"],
                 ["api", "abi", "binarn", "niekompatybiln"],
             ]),
             solution=(
                 "Biblioteki ciągną ZALEŻNOŚCI TRANZYTYWNE, więc dwie różne wersje tej samej "
                 "biblioteki trafiają na classpath i Gradle wybiera najwyższą — co nie zawsze jest "
                 "kompatybilne BINARNIE. Diagnoza: DRZEWO ZALEŻNOŚCI (dependencies, dependencyInsight). "
                 "Naprawa pierwsza: BOM/platforma albo CONSTRAINT wymuszający wspólną wersję. "
                 "Druga: RESOLUTIONSTRATEGY/FORCE na konkretną wersję, gdy biblioteka wymaga "
                 "dokładnie jej. Trzecia: wykluczenie kolidującej zależności TRANZYTYWNEJ."
             ),
             expect="Zależności tranzytywne i wybór najwyższej wersji; BOM/constraint albo force."),

        # ═════════════════════════════════════════════════════ ANDROIDSDK U ══
        Task(key="androidsdk-u-cicd-podpis", domain="androidsdk", difficulty=5,
             tags=["statyczna"],
             title="Android SDK: podpisywanie w potoku CI",
             prompt=(
                 "Budowanie w chmurze wymaga podpisania artefaktu kluczem, którego nie wolno "
                 "wpisać do repozytorium. Opisz bezpieczny sposób i konsekwencje dla odtwarzalności."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["keystore", "magazyn klucz", "klucz podpisuj", "signingconfig"],
                 ["sekret", "secret", "zmienn", "environment", "vault", "sejf"],
                 ["wersjowanie", "przechowywanie", "backup klucza", "kopi", "utrat"],
                 ["hash", "sha", "odcisk", "fingerprint", "weryfikacj"],
                 ["odtwarzaln", "reproducib", "ten sam artefakt", "determinist", "cache"],
             ]),
             solution=(
                 "Klucz (KEYSTORE + hasła) trzyma się w SEKRETACH potoku (zmienne środowiskowe, "
                 "Vault), nigdy w repozytorium; plik keystore wstrzykuje się do builda i podaje "
                 "przez SIGNINGCONFIG z wartości z sekretów. Konsekwencje: (1) trzeba WERSJONOWAĆ "
                 "i BACKUPOWAĆ keystore. Przy Play App Signing utracony klucz upload można "
                 "zresetować, bo Google zarządza kluczem podpisującym aplikację; bez takiego "
                 "zarządzania utrata jedynego klucza podpisującego może uniemożliwić aktualizacje; "
                 "(2) artefakt ma stały ODCISK (SHA/ FINGERPRINT) klucza, więc weryfikacja "
                 "podpisu jest częścią potoku; (3) ODTWARZALNOŚĆ wymaga przypięcia wersji "
                 "narzędzi i CACHE, bo inaczej ten sam commit daje inny plik."
             ),
             expect="Keystore w sekretach, wersjonowanie i backup, weryfikacja odcisku, odtwarzalność."),

        Task(key="androidsdk-u-macierz-mac", domain="androidsdk", difficulty=5,
             tags=["statyczna"],
             title="Android SDK: macierz wariantów w CI",
             prompt=(
                 "Potok ma budować cztery warianty produktu na trzech poziomach API. Opisz, jak "
                 "zorganizować macierz zadań, by nie budować wszystkiego wszędzie i nie utracić "
                 "pokrycia."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["macierz", "matrix", "równoleg", "rownoleg", "parallel"],
                 ["zależnoś", "zaleznos", "graf", "dag", "etap"],
                 ["cache", "podręczn", "podreczn", "artefakt", "współdziel"],
                 ["smoke", "test dymny", "krytyczn", "priorytet", "pełn", "pelen"],
                 ["emulator", "urządzen", "urządzen", "device", "api poziom"],
             ]),
             solution=(
                 "Nie budujemy pełnego iloczynu: dzielimy pracę na DAG ETAPÓW, gdzie kompilacja i "
                 "testy jednostkowe idą raz (na jednym poziomie API), a macierz EMULATORÓW dostaje "
                 "tylko warianty KRYTYCZNE i SMOKE-testy; pełna macierz uruchamiana nocą lub przed "
                 "wydaniem. Współdzielony CACHE ARTEFAKTÓW eliminuje powieloną kompilację, a wyniki "
                 "są RÓWNOLEGŁE z limitem współbieżności. Efekt: POKRYCIE zostaje, a liczba "
                 "zbędnych przebiegów spada."
             ),
             expect="DAG etapów, cache artefaktów, smoke na macierzy emulatorów, pełne nocą."),

        Task(key="androidsdk-u-aktualizacja-sdk", domain="androidsdk", difficulty=5,
             tags=["statyczna"],
             title="Android SDK: awaria po aktualizacji narzędzi",
             prompt=(
                 "Po aktualizacji narzędzi budowania projekt przestał się budować, choć kod nie "
                 "zmienił się. Opisz procedurę diagnozy i zabezpieczenie na przyszłość."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wersj", "version", "pin", "przypie", "kompatybiln"],
                 ["agp", "gradle plugin", "wtyczk", "wtyczka gradle"],
                 ["wrapp", "wrapper", "gradle wrapper", "dystrybucj"],
                 ["matrix", "macierz", "zakres wersji", "kompatybilnoś"],
                 ["wycof", "rollback", "przywró", "przywroc", "poprzedni"],
             ]),
             solution=(
                 "Winowajcą zwykle jest niezgodność WERSJI: wtyczka GRADLE (AGP) wymaga konkretnego "
                 "zakresu wersji GRADLE. Diagnoza: odczytać wymaganą macierz KOMPATYBILNOŚCI "
                 "(AGP ↔ Gradle ↔ JDK ↔ narzędzia budowania) i porównać z projektem. Naprawa: "
                 "PRZYPIĄĆ wersje (WRAPPER z konkretną DYSTRYBUCJĄ, nie „latest”), a w razie "
                 "potrzeby WYCOFAĆ się do poprzedniego zestawu. Zabezpieczenie: WRAPPER w "
                 "repozytorium, zablokowane wersje zależności i MAKIERZ w CI, który sprawdza "
                 "kompatybilność PRZED mergem."
             ),
             expect="Niezgodność AGP↔Gradle↔JDK; wrapper z przypiętą wersją, rollback, macierz."),

        # ══════════════════════════════════════ DOPEŁNIENIE BRAKÓW (partia 10a) ══
        Task(key="alg-h-tablica-mieszajaca-pamiec", domain="algorytmy", difficulty=3,
             tags=["edge", "statyczna"],
             title="Algorytmy: tablica mieszająca zajmuje więcej, niż powinna",
             prompt=(
                 "Tablica mieszająca z 50 mln wpisów zajmuje w pamięci trzy razy więcej, niż "
                 "wynika z rozmiaru samych kluczy i wartości. Wyjaśnij, gdzie ginie pamięć "
                 "i jak zmniejszyć narzut, nie tracąc stałego czasu dostępu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["współczynnik", "wspolczynnik", "load factor", "obłożen", "oblozen"],
                 ["wskaźnik", "wskaznik", "pointer", "referencj", "obiekt"],
                 ["kubełek", "kubelek", "bucket", "łańcuch", "lancuch", "lista"],
                 ["otwarte adresowanie", "adresowani", "open addressing", "sondowan"],
             ]),
             solution=(
                 "Pamięć ginie na NARZUT STRUKTURY. Po pierwsze KAŻDY WPIS to osobny OBIEKT "
                 "alokowany na stercie, a wraz z nim WSKAŹNIK do następnego elementu w ŁAŃCUCHU "
                 "i nagłówek obiektu — razem często więcej niż same dane. Po drugie tablica "
                 "KUBEŁKÓW bywa rozmiaru 2× liczby wpisów (WSPÓŁCZYNNIK OBNOŻENIA ok. 0,5), "
                 "więc pusta połowa też zajmuje miejsce. Naprawa: OTWARTE ADRESOWANIE (wpisy "
                 "w jednej zwartej tablicy, bez wskaźników), klucze i wartości w osobnych, "
                 "zwartych tablicach typów prostych oraz współczynnik obłożenia bliżej 0,7 "
                 "zamiast 0,5."
             ),
             expect="Narzut na wpis (wskaźnik, nagłówek), nadmiarowe kubełki; otwarte adresowanie."),

        Task(key="android-h-watki-ekran", domain="android", difficulty=3,
             tags=["edge", "statyczna"],
             title="Android: praca w tle blokuje odświeżanie ekranu",
             prompt=(
                 "Aplikacja pobiera listę plików w wątku roboczym, ale ekran zamarza na czas "
                 "tej operacji. Wątki nie są przecież zablokowane. Wyjaśnij, gdzie leży "
                 "problem i jak zmienić komunikację między wątkiem roboczym a widokiem."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wątek główn", "watek glown", "ui thread", "main thread", "wątku ui"],
                 ["post", "handler", "runonuithread", "kolejk", "queue", "komunikat"],
                 ["nie wolno", "zakaz", "nie można", "nie mozna", "dotykać", "dotykac", "tylko wątek"],
                 ["join", "czeka", "blokuj", "wait", "synchronizac"],
             ]),
             solution=(
                 "Zamarza WĄTEK GŁÓWNY (UI), bo to on rysuje klatki. Wątek roboczy nie może "
                 "dotykać widoków — ale wystarczy, że wątek UI CZEKA (JOIN, latch, "
                 "future.get) na wynik, i już BLOKUJE pętlę komunikatów: klatki nie powstają. "
                 "Drugi częsty błąd to publikowanie każdego postępu osobno w ogromnej liczbie "
                 "POST-ów, co zalewa KOLEJKĘ komunikatów. Poprawnie: wątek roboczy tylko "
                 "przygotowuje dane i wrzuca JEDEN komunikat przez POST/HANDLER "
                 "(runOnUiThread), a widok aktualizuje się wyłącznie w WĄTKU GŁÓWNYM."
             ),
             expect="Wątek UI czeka na wynik; aktualizacja widoku tylko przez post/handler."),

        Task(key="androidsdk-h-test-instrumentalny", domain="androidsdk", difficulty=3,
             tags=["edge", "statyczna"],
             title="Android SDK: testy jednostkowe nie widzą klasy z Androida",
             prompt=(
                 "Test jednostkowy uruchamiany lokalnie nie widzi klasy z frameworku Androida "
                 "i kończy się wyjątkiem o braku metody. Testy na urządzeniu przechodzą. "
                 "Wyjaśnij źródło różnicy i podaj dwa sposoby rozwiązania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 # „lokalnie", „urządzenie" i „instrument" są w treści zadania — punkt
                 # musi wymagać MECHANIZMU (stub-y, framework) i konkluzji, nie nazw z promptu
                 ["stub", "atrap", "zaślepk", "zaslepk", "pust", "nie maja implementacj",
                  "nie mają implementacj", "rzucaja wyjatek", "rzucają wyjątek"],
                 ["jvm", "maszyn wirtualn", "zwyklej jvm", "zwykłej jvm", "host"],
                 ["prawdziw framework", "prawdziwy framework", "frameworkiem", "na urzadzeniu dziala",
                  "na urządzeniu działa", "emulator"],
                 ["mockito", "mock", "robolectric", "shadow", "wydziel", "interfejs"],
             ]),
             solution=(
                 "Testy JEDNOSTKOWE działają na zwykłej JVM, a biblioteka android.jar użyta do "
                 "kompilacji zawiera tylko STUB-y (ZAŚLEPKI) — metody rzucają wyjątek zamiast "
                 "działać. Testy INSTRUMENTALNE jadą na URZĄDZENIU/EMULATORZE z prawdziwym "
                 "frameworkiem, więc przechodzą. Rozwiązania: (1) uruchomić kod na prawdziwym "
                 "frameworku — Robolectric (SHADOW) albo test INSTRUMENTALNY; (2) WYDZIELIĆ "
                 "logikę do klas niezależnych od Androida i testować MOCK-ami (Mockito) — to "
                 "zdrowsze, bo test jest szybki i nie wymaga urządzenia."
             ),
             expect="Stub-y w android.jar vs framework na urządzeniu; Robolectric albo wydzielenie logiki."),

        Task(key="androidsdk-u-monorepo-budowa", domain="androidsdk", difficulty=5,
             tags=["statyczna"],
             title="Android SDK: monorepo buduje wszystko przy każdej zmianie",
             prompt=(
                 "W jednym repozytorium jest kilkanaście modułów Androida; zmiana w jednym "
                 "powoduje przebudowę wszystkich i pełny zestaw testów. Zaproponuj plan "
                 "ograniczenia pracy do zmienionego wycinka i wskaż, co może pójść nie tak."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zależnoś", "zaleznos", "graf", "dependency", "zależn"],
                 ["wpływu", "wplywu", "affected", "dotknięt", "dotkniet", "impact"],
                 ["pamięć podręczn", "pamiec podreczn", "cache", "zdaln", "remote", "bufor"],
                 ["wersjonowan", "wersjonowanie", "api", "kontrakt", "interfejs"],
                 ["ryzyk", "ryzyko", "nie tak", "pułapk", "pulapk", "fałszyw"],
             ]),
             solution=(
                 "Klucz to GRAF ZALEŻNOŚCI między modułami i liczenie ZBIORU DOTKNIĘTYCH "
                 "(affected) — narzędzie buduje tylko to, co zależy od zmienionego modułu. "
                 "Uzupełnienia: (1) PAMIĘĆ PODRĘCZNA — lokalna i ZDALNA (remote cache), żeby "
                 "nie przeliczać tych samych wejść; (2) WERSJONOWANIE API modułów: kontrakt "
                 "kompatybilny wstecz pozwala pomijać konsumentów; (3) konfiguracja zbudowana "
                 "deklaratywnie, bez logiki w skryptach, bo logika psuje trafność cache. Co "
                 "może pójść nie tak: FAŁSZYWIE POMINIĘTE zależności (ukryte przez konwencję "
                 "lub refleksję), nieaktualny cache po zmianie narzędzi oraz ROZJAZD wersji, "
                 "gdy moduły zaczynają żyć własnym rytmem — dlatego trzeba mieć nocną, pełną "
                 "budowę jako siatkę bezpieczeństwa."
             ),
             expect="Graf zależności i zbiór affected, cache lokalny/zdalny, wersjonowanie; ryzyko fałszywych pominięć."),

    ]

    register(zadania)
