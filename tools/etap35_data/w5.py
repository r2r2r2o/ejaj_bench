# -*- coding: utf-8 -*-
"""Dane etapu 35, czesc U."""

U3 = [
    (
        'mvvm-u-walidacja-async',
        'mvvm',
        'MVVM: walidacja asynchroniczna a stan przycisku (U)',
        ('Formularz sprawdza dostępność nazwy użytkownika zapytaniem do serwera. Przycisk „Zapisz” jest '
 'aktywny, zanim odpowiedź dotrze, więc można wysłać niepoprawne dane. Jak to zorganizować?'),
        [['walidacj', 'walidacja'],
 ['asynchroniczn', 'async', 'await'],
 ['canexecute', 'stan', 'przycisk'],
 ['oczekiwani', 'zakaz', 'zablokuj', 'w toku', 'flaga']],
        ('Walidacja asynchroniczna nie kończy się natychmiast, więc między zmianą pola a odpowiedzią '
 'serwera jest okno, w którym stan jest nieznany. Poprawnie: model widoku prowadzi stan „WALIDACJA '
 'W TOKU”, a reguła CANEXECUTE zwraca fałsz, dopóki walidacja się nie zakończy i dopóki nie ma '
 'wyniku pozytywnego. Po odpowiedzi trzeba podnieść powiadomienie o zmianie możliwości wykonania. '
 'Dodatkowo: anulować poprzednie zapytania (żeby odpowiedź na starszą wartość nie nadpisała '
 'nowszej) i pokazać użytkownikowi, że trwa sprawdzanie. Serwer i tak musi walidować ponownie — '
 'stan z interfejsu nie jest gwarancją. Zasada: ASYNCHRONICZNOŚĆ wprowadza stan pośredni, który '
 'musi być jawny w regule dostępności.'),
    ),
    (
        'docker-u-warstwy-a-rozmiar',
        'docker',
        'Docker: obraz rośnie mimo czyszczenia w tej samej warstwie (U)',
        ('Obraz waży gigabajty, choć na końcu usunięto pliki tymczasowe i cache. W tej samej instrukcji '
 'pobieranie i czyszczenie. Co decyduje o rozmiarze obrazu?'),
        [['warstwa', 'warstwy', 'warstw'],
 ['nie zmniejsza obrazu', 'historii warstw', 'zasłania', 'zaslania'],
 ['jednej instrukcji', 'rozdzielenie', 'rozdzielenie ich'],
 ['wieloetapowe', 'artefakty', 'etap budowania']],
        ('Obraz składa się z WARSTW, a rozmiar to suma warstw, nie stan końcowy systemu plików. Usunięcie '
 'pliku w TEJ SAMEJ warstwie, w której został utworzony, nie zmniejsza obrazu — warstwa nadal '
 'zawiera dane, a kolejna tylko je zasłania. Dlatego pobieranie i USUWANIE w jednej instrukcji RUN '
 'ma sens, a rozdzielenie ich na dwie instrukcje już nie. Druga, skuteczniejsza technika to '
 'budowanie WIELOETAPOWE: osobny ETAP BUDOWANIA z kompilatorami i cache, a do obrazu wynikowego '
 'kopiuje się tylko artefakty. Efekt: obraz zawiera to, co potrzebne w czasie działania, a nie '
 'narzędzia budowania. Diagnostyka: historia warstw pokaże, która z nich zajmuje najwięcej.'),
    ),
    (
        'k8s-u-requests-a-limits',
        'kubernetes',
        'Kubernetes: pod nie startuje mimo wolnych zasobów (U)',
        ('W klastrze jest wolna pamięć, a pod pozostaje w stanie oczekiwania i nie jest uruchamiany. Co '
 'decyduje o przydziale i jak to poprawić?'),
        [['requests', 'żądania', 'zadania'],
 ['scheduler', 'harmonogram', 'planowanie'],
 ['limit', 'przydział', 'przydzial'],
 ['wolnych', 'wolne', 'rezerwacj', 'suma']],
        ('Scheduler patrzy na REQUESTS (żądania), a nie na bieżące zużycie: rezerwuje zadeklarowaną '
 'wartość na węźle, nawet jeśli aplikacja jej nie używa. Jeśli suma REQUESTS na wszystkich węzłach '
 'przekracza pojemność, pod nie zostanie uruchomiony — mimo WOLNEJ pamięci, bo jest zarezerwowana, '
 'a nie zajęta. Poprawka: urealnić wartości żądań (zmierzyć rzeczywiste zużycie), rozważyć '
 'automatyczne skalowanie i większą liczbę mniejszych węzłów. LIMITY to osobna sprawa: określają '
 'górną granicę, a nie rezerwację. Zasada: „nie ma miejsca” w Kubernetesie znaczy „nie ma '
 'nieprzydzielonej rezerwacji”, a nie „brak wolnej pamięci”.'),
    ),
    (
        'vb-u-watki-a-forma',
        'vbnet',
        'VB.NET: aktualizacja formularza z wątku w tle (U)',
        ('Wątek w tle aktualizuje kontrolkę i pojawia się błąd o nieprawidłowym wątku. Jak to zrobić '
 'poprawnie i dlaczego samo sprawdzenie nie wystarcza?'),
        [['invoke', 'marshaling'],
 ['wątku interfejsu', 'watku interfejsu', 'tylko z wątku'],
 ['wyścig', 'wyscig', 'uchwyt kontrolki', 'między sprawdzeniem'],
 ['w środku', 'w srodku', 'bezpieczniej']],
        ('Kontrolki można modyfikować tylko z WĄTKU INTERFEJSU, więc aktualizacja z wątku w tle musi być '
 'przekazana przez INVOKE (albo BeginInvoke) z DELEGATEM. Sprawdzenie InvokeRequired jest '
 'poprawne, ale samo nie wystarcza: między SPRAWDZENIEM a wywołaniem uchwyt kontrolki może zniknąć '
 '(kontrolka została usunięta), co daje WYŚCIG. Bezpieczniej: wywołać Invoke i w środku sprawdzić '
 'stan, albo użyć asynchronicznego wzorca z await i aktualizacją po powrocie do wątku interfejsu. '
 'Zasada: marshaling do wątku interfejsu wykonuje się jednym wywołaniem, a warunek sprawdza się w '
 'środku, nie na zewnątrz.'),
    ),
    (
        'pg-u-blokada-a-transakcja',
        'postgres',
        'PostgreSQL: zapytanie czeka i blokuje innych (U)',
        ('Jedno zapytanie wisi, a kolejne operacje na tej samej tabeli czekają. Jak ustalić, kto blokuje i '
 'co zrobić, żeby nie zabić złej sesji?'),
        [['pg_locks', 'blokady', 'łańcuch blokad', 'lancuch blokad'],
 ['oczekującą', 'oczekujaca', 'wisi', 'identyfikator procesu'],
 ['idle in transaction', 'porzucona', 'bezczynności', 'bezczynnosci'],
 ['anulować zapytanie', 'anulowac zapytanie', 'pierwszą z brzegu']],
        ('Trzeba ustalić łańcuch BLOKAD: zapytać o BLOKADY i sesje oczekujące, a potem powiązać oczekującą '
 'SESJĘ z tą, która trzyma blokadę — w praktyce przez identyfikator PROCESU i widoki systemowe. '
 'Częsta przyczyna to TRANSKAKCJA otwarta i porzucona (stan bezczynności w transakcji), która '
 'trzyma blokadę bez końca. Po ustaleniu: zakończyć właściwą sesję (anulować zapytanie albo '
 'ROLLBACK), a nie pierwszą z brzegu — zabicie złej może przerwać poprawną operację. Dodatkowo '
 'ustawić limity czasu dla bezczynnych transakcji. Zasada: najpierw zdiagnozować łańcuch, potem '
 'przerywać; „restart bazy” to ostateczność.'),
    ),
    (
        'orm-u-sekwencja-a-sesja',
        'orm',
        'ORM: encja w dwóch sesjach i konflikt zapisu (U)',
        ('Dwie sesje pobierają tę samą encję, obie ją zmieniają, druga zapisuje i nadpisuje zmiany '
 'pierwszej bez ostrzeżenia. Jak wykryć konflikt i jaki mechanizm go rozwiązuje?'),
        [['blokada optymistyczna', 'pole wersji', 'znacznik czasu'],
 ['lost update', 'utraconej aktualizacji', 'współbieżności', 'wspolbieznosci'],
 ['ostatni zapis wygrywa', 'po cichu', 'nadpisać'],
 ['ponowić operację', 'ponowic operacje', 'scalić', 'scalic']],
        ('To problem utraconej aktualizacji (LOST UPDATE). Rozwiązaniem jest blokada OPTYMISTYCZNA: do '
 'encjI dodaje się pole WERSJI (albo znacznik czasu), a przy zapisie ORM sprawdza, czy wersja w '
 'bazie się nie zmieniła — jeśli się zmieniła, zgłasza WYJĄTEK (konflikt współbieżności) zamiast '
 'po cichu NADPISAĆ. Aplikacja ma wtedy trzy wyjścia: pokazać użytkownikowi KONFLIKT, PONOWIĆ '
 'operację na świeżych danych albo scalić zmiany. Alternatywa to blokada pesymistyczna (zajęcie '
 'wiersza na czas transakcji), ale ogranicza współbieżność. Zasada: bez kontroli wersji ostatni '
 'zapis wygrywa po cichu, a to jest błąd danych, nie tylko problem interfejsu.'),
    ),
    (
        'ef-u-async-w-petli',
        'entityframework',
        'EF: `await` w pętli zamiast jednego zapytania (U)',
        ('Pętla pobiera po kolei pojedyncze encje i wykonuje sto zapytań asynchronicznie. Strona działa, '
 'ale wolno. Co zmienić, żeby nie zmieniać logiki?'),
        [['jedno zapytanie', 'jednym zapytaniem', 'contains', 'where in', 'zbiorcz'],
 ['n+1', 'suma czekań', 'suma czekan', 'żądanie sieciowe'],
 ['kluczy', 'klucze', 'warunek po zbiorze', 'contains'],
 ['jednym zapytaniem', 'spada do jednego']],
        ('Pętla z await daje N+1 zapytań, tylko asynchronicznie — każde żądanie sieciowe trwa, a suma '
 'czekań rośnie. Zmiana bez ruszania logiki: zebrać KLUCZE z LISTY i pobrać wszystkie encje JEDNYM '
 'zapytaniem (warunek po zbiorze, np. Contains albo WHERE IN), a potem dopasować w pamięci. Liczba '
 'zapytań spada do jednego, a wynik jest ten sam. Jeśli potrzebne są też zależności, dołączyć je '
 'do tego samego zapytania. Uwaga na rozmiar: przy bardzo wielu kluczach dzielić na partie. '
 'Zasada: await w pętli nie jest błędem samym w sobie, ale sto zapytań zamiast jednego jest błędem '
 'projektowym.'),
    ),
    (
        'sqlite-u-indeks-a-kolacja',
        'sqlite',
        'SQLite: indeks istnieje, a zapytanie go nie używa (U)',
        ('Kolumna ma indeks, a zapytanie z porównaniem tekstu nadal skanuje całą tabelę. Co sprawdzić i '
 'dlaczego indeks bywa pomijany?'),
        [['kolacj', 'collate', 'nocase'],
 ['typ', 'afinit', 'affinity', 'tekst', 'text'],
 ['plan', 'explain', 'zapytania'],
 ['wielkoś', 'wielkosc', 'case', 'wielo']],
        ('Indeks jest pomijany najczęściej z powodu niezgodności sposobu porównania: inna KOLLACJA '
 '(wielkość liter, COLLATE NOCASE), inny TYP wartości (AFINITY — porównanie tekstu z liczbą), albo '
 'wyrażenie na kolumnie (np. dolna/wielkie litery), które uniemożliwia użycie indeksu. '
 'Sprawdzenie: PLAN zapytania (EXPLAIN QUERY PLAN) — jeśli widnieje skan, indeksu nie użyto. '
 'Naprawa: porównywać tak samo, jak zdefiniowano indeks, unikać funkcji na kolumnie, a przy '
 'potrzebie porównania bez WIELKOŚCI liter — indeks z kolacją NOCASE. Zasada: indeks działa tylko '
 'wtedy, gdy porównanie jest identyczne z definicją.'),
    ),
    (
        'kt-u-synchronized-a-korutyny',
        'kotlin',
        'Kotlin: `synchronized` w korutynie blokuje wątek (U)',
        ('Funkcja suspendująca wykonuje operację wejścia/wyjścia pod blokadą i aplikacja przestaje '
 'odpowiadać. Dlaczego w korutynach to szczególnie groźne?'),
        [['blokuje wątek', 'blokuje watek', 'zablokuje wątek'],
 ['mutex', 'withlock', 'zawiesza korutynę'],
 ['wiele korutyn', 'obsługiwać wiele', 'stoją'],
 ['zawęzić sekcję', 'zawezic sekcje', 'nie trzymać blokady', 'niweczy']],
        ('Blokada typu synchronized ZABLOKUJE WĄTEK, na którym korutyna jest uruchomiona — a wątek może '
 'obsługiwać wiele KORUTYN, więc wszystkie stoją. Gdy w sekcji krytycznej jest operacja '
 'WEJŚCIA/WYJŚCIA, blokada trwa długo i wątek nie może przejść do innych zadań, co niweczy cały '
 'sens korutyn. Poprawka: użyć MUTEX z biblioteki korutyn, która ZAWIESZA korutynę, a nie wątek, i '
 'nie trzymać blokady podczas operacji I/O (zawęzić sekcję do zmiany stanu). Zasada: w świecie '
 'korutyn blokowanie wątku jest błędem, nawet jeśli kod „wygląda” poprawnie.'),
    ),
    (
        'android-u-obrot-a-stan',
        'android',
        'Android: obrót ekranu gubi dane formularza (U)',
        ('Po obrocie ekranu formularz jest pusty albo stan wraca do początkowego. Jak zachować stan i czym '
 'to się różni od zapisu trwałego?'),
        [['zapisz stan', 'savedinstancestate', 'onsaveinstancestate'],
 ['obrót', 'obrot', 'konfiguracj', 'odtworz'],
 ['viewmodel', 'przetrwa'],
 ['trwał', 'trwal', 'baz', 'plik', 'proces']],
        ('Obrót ekranu niszczy aktywność i tworzy nową, więc stan w polach ginie. Rozwiązania: (1) '
 'zachować stan w mechanizmie systemowym (ZAPISZ STAN instancji) — dobry dla małych danych, które '
 'trzeba odtworzyć po ODTWORZENIU; (2) trzymać stan w VIEWMODEL, który PRZETRWA zmianę '
 'konfiguracji; (3) dla danych, które mają zostać po zamknięciu aplikacji, użyć zapisu TRWAŁEGO '
 '(baza, plik, preferencje). To trzy różne poziomy: zmiana konfiguracji, cykl życia procesu i '
 'trwałość danych. Zasada: nie trzymać istotnego stanu wyłącznie w aktywności, a wybierać '
 'mechanizm zależnie od tego, jak długo stan ma żyć.'),
    ),
    (
        'androidsdk-u-watki-a-glowny',
        'androidsdk',
        'Android SDK: sieć w wątku głównym (U)',
        ('Aplikacja działa, ale przy żądaniu sieciowym na chwilę zastyga, a na nowszych wersjach systemu '
 'wywołanie kończy się wyjątkiem. Co jest regułą i jak to poprawić?'),
        [['główn', 'glown', 'main'],
 ['zastyg', 'egzekwowana', 'inaczej egzekwowana'],
 ['puli wątków', 'puli watkow', 'executor', 'wątku roboczym'],
 ['wątek główny ma tylko', 'wynik ma być dostarczony', 'dostarczony']],
        ('Reguła systemu: operacje sieciowe i inne długie zadania nie mogą być wykonywane w WĄTKU GŁÓWNYM '
 '(interfejsu). Na nowszych wersjach wywołanie sieci w wątku głównym kończy się WYJĄTKIEM, a '
 'wcześniej objawiało się zastyganiem — to ta sama zasada, tylko inaczej egzekwowana. Poprawka: '
 'przenieść pracę do WĄTKU ROBOCZEGO (pula wątków, executor) albo użyć KORUTYN i '
 'asynchroniczności, a wynik przekazać do wątku głównego dopiero przy aktualizacji interfejsu. '
 'Trzeba też obsłużyć błędy i anulowanie. Zasada: wątek główny ma tylko rysować i obsługiwać '
 'dotknięcia, a wynik ma być dostarczony, nie „dociągnięty”.'),
    ),
    (
        'wniosk-u-kolejnosc-regul',
        'wnioskowanie',
        'Wnioskowanie: kolejność reguł zmienia wynik (U)',
        ('System ma dwie reguły prowadzące do przeciwnych wniosków i w zależności od uruchomienia wynik '
 'jest inny. Jak działa silnik wnioskowania i jak uzyskać przewidywalność?'),
        [['priorytet', 'kolejnoś', 'kolejnos', 'konflikt'],
 ['pierwsza dopasowana', 'przegląda reguły', 'przeglada reguly'],
 ['determinizm', 'priorytetami', 'wagi'],
 ['testy regresyjne', 'zapisany porządek', 'zapisany porzadek']],
        ('Silnik wnioskowania przegląda REGUŁY w pewnej KOLEJNOŚCI, a gdy dwie prowadzą do sprzecznych '
 'wniosków, wygrywa pierwsza dopasowana — stąd wynik zależny od uruchomienia, jeśli kolejność jest '
 'niejawna. Determinizm uzyskuje się przez jawne PRIORYTETY (każda reguła ma wagę) albo przez '
 'podział na reguły domyślne i WYJĄTKI, z jawnym pierwszeństwem wyjątku. Drugi wymóg: zapisany '
 'porządek wersji reguł i testy regresyjne, żeby dodanie reguły nie zmieniało wcześniejszych '
 'wyników w nieoczekiwany sposób. Zasada: konflikt reguł trzeba rozstrzygnąć w modelu, a nie przez '
 'kolejność w pliku, bo ta się zmienia przy każdym porządkowaniu.'),
    ),
    (
        'bledy-u-timeout-a-states',
        'bledy',
        'Błędy: limit czasu zabija poprawną operację (U)',
        ('Operacja przekracza limit czasu u klienta, ale kończy się po stronie serwera poprawnie. Klient '
 'raportuje błąd, a stan zdążył się zmienić. Jak to obsłużyć?'),
        [['timeout', 'limit czasu', 'przekroczeni'],
 ['nie znaczy', 'nie wiadomo', 'stan nieostateczn', 'nieostateczn'],
 ['odpyt', 'sprawdz', 'status', 'wynik', 'potwierdzen'],
 ['kompensacj', 'wycof', 'idempotent', 'ponow']],
        ('Timeout to brak odpowiedzi, a nie brak wykonania: serwer mógł zakończyć operację POPRAWNIE, a '
 'klient tego nie wie. Dlatego nie wolno traktować błędu limitu czasu jako porażki i cofać po '
 'omacku. Poprawnie: po timeoucie ODPYTAĆ o STATUS operacji (jeśli system prowadzi identyfikator '
 'operacji), a przy braku takiej możliwości — ponowić operację ZABEZPIECZONĄ kluczem idempotencji '
 'albo wykonać KOMPENSACJĘ opartą na sprawdzonym stanie. Wniosek: stan po timeoucie jest '
 'NIEOSTATECZNY i trzeba go ustalić, zanim podejmie się decyzję. Zasada: brak odpowiedzi to brak '
 'wiedzy, nie dowód niepowodzenia.'),
    ),
    (
        'anomalie-u-sezon-a-alarm',
        'anomalie',
        'Anomalie: alarm przy normalnym szczycie (U)',
        ('Detektor zgłasza anomalię codziennie o tej samej porze, choć nic się nie dzieje. System ma '
 'sezonowość dobową i tygodniową. Jak poprawić detekcję?'),
        [['profil', 'profilu', 'profil dla'],
 ['ta sama godzina', 'ten sam dzień', 'slot', 'slotu'],
 ['reszt', 'reszcie', 'odjąć oczekiwaną', 'odjac oczekiwana'],
 ['dni robocze', 'weekend', 'świąt', 'swiat']],
        ('Stały próg nie uwzględnia SEZONOWOŚCI: szczyt o tej samej godzinie jest normalny, ale przekracza '
 'próg wyznaczony dla średniej doby. Poprawka: porównywać z PROFILEM dla tego samego okresu (ta '
 'sama godzina, TEN SAM dzień TYGODNIA), a nie ze średnią globalną. Praktycznie: NORMALIZOWAĆ '
 'wartość przez typowy poziom dla danego slotu (ODJĄĆ oczekiwaną wartość albo podzielić przez nią) '
 'i dopiero na RESZTACH stosować próg — wtedy odchylenie mierzy to, co nietypowe, a nie to, co '
 'duże. Model powinien mieć osobne profile dla dni roboczych i weekendów oraz dla świąt. Zasada: '
 'detektor bez sezonowości zamienia normalne szczyty w alarmy, a prawdziwe anomalie gubi w szumie.'),
    ),
    (
        'wzorce-u-obserwator-a-wyciek',
        'wzorce',
        'Wzorce: obserwatorzy nie są usuwani (U)',
        ('Aplikacja działa coraz wolniej po każdej aktualizacji widoku, a obiekty nie znikają z pamięci. '
 'Wzorzec obserwatora jest używany poprawnie. Co jest niedopatrzeniem?'),
        [['lista rośnie', 'lista rosnie', 'referencje do obserwatorów'],
 ['odsubskrybować', 'odsubskrybowani', 'odpięcie', 'odpiecie'],
 ['dłużej', 'dluzer', 'żyje dłużej', 'zyje dluzej'],
 ['cyklu życia', 'cyklu zycia', 'słabych referencji', 'slabych referencji']],
        ('Podmiot trzyma referencje do OBSERWATORÓW i powiadamia ich przy każdej zmianie. Jeśli '
 'obserwatorzy nie są USUWANI (odsubskrybowani), lista rośnie, a obiekty pozostają w pamięci, bo '
 'podmiot żyje dłużej — to WYCIEK pamięci. Efekt uboczny: każda aktualizacja odwiedza coraz więcej '
 'nieaktualnych odbiorców, stąd spadek wydajności. Poprawka: obserwator powinien odsubskrybować '
 'się przy końcu swojego CYKLU ŻYCIA (i to jest część kontraktu, nie uprzejmość), a podmiot '
 'powinien używać słabych referencji tam, gdzie to możliwe. Zasada: każde zasubskrybowanie musi '
 'mieć odpowiadające odpięcie — inaczej długo żyjący podmiot trzyma wszystkich, którzy '
 'kiedykolwiek się zapisali.'),
    ),
    (
        'algorytmika-u-heurystyka-nie-gwarancja',
        'algorytmika',
        'Algorytmika: heurystyka bez gwarancji (U)',
        ('Algorytm heurystyczny daje dobre wyniki na testach i nie ma gwarancji jakości. Jak uczciwie '
 'ocenić taki algorytm i kiedy można go użyć?'),
        [['górnej granicy', 'gornej granicy', 'rozwiązanie referencyjne', 'rozwiazanie referencyjne'],
 ['reprezentatywnych', 'instancjach', 'rozkład wyników', 'rozklad wynikow'],
 ['dolna granica', 'dolnej granicy', 'dolna granica', 'optymaln'],
 ['najgorszy przypadek', 'najgorszym', 'ryzyko gorszej']],
        ('Heurystyka nie ma GÓRNEJ GRANICY błędu, więc jej jakość trzeba zmierzyć na reprezentatywnych '
 'INSTANCJACH, a nie na kilku wygodnych przykładach. Uczciwa ocena: policzyć stosunek do '
 'rozwiązania referencyjnego (albo OPTYMALNEGO na małych instancjach) i podać rozkład wyników z '
 'NAJGORSZYM przypadkiem, nie tylko średnią. Warto też znać DOLNĄ GRANICĘ problemu, żeby wiedzieć, '
 'ile jest do wygrania. Użycie: tylko tam, gdzie ryzyko gorszej odpowiedzi jest zaakceptowane '
 'biznesowo, albo jako krok wstępny przed dokładnym rozwiązaniem. Zasada: gwarancja to inna '
 'informacja niż dobre wyniki na testach — w systemach krytycznych liczy się najgorszy przypadek, '
 'a nie średnia.'),
    ),
    (
        'prob-u-rozklad-sumy',
        'probabilistyka',
        'Probabilistyka: rozkład sumy zamiast iloczynu (U)',
        ('Zmienna jest sumą stu niezależnych składowych o rozkładzie jednostajnym. Ktoś mnoży '
 'prawdopodobieństwa składowych, żeby dostać prawdopodobieństwo sumy. Co jest źle i jakie jest '
 'poprawne podejście?'),
        [['sum', 'sumy'],
 ['spójnikiem', 'spojnikiem', 'wszystkie naraz', 'różne konstrukcje', 'rozne konstrukcje'],
 ['splot', 'konwolucj', 'normalnego', 'normaln'],
 ['wariancji', 'wariancja', 'średnią', 'srednia']],
        ('Iloczyn prawdopodobieństw opisuje zdarzenia połączone spójnikiem „i” (wszystkie naraz), a suma '
 'to zdarzenie „albo” — to różne konstrukcje, więc MNOŻENIE prawdopodobieństw składowych dla SUMY '
 'jest błędem. Poprawne podejście: wyznaczyć ROZKŁAD SUMY — przez SPLOT (konwolucję) rozkładów '
 'składowych albo, przy wielu niezależnych składowych, skorzystać z twierdzenia GRANICZNEGO: suma '
 'dąży do rozkładu NORMALNEGO, więc wystarczy znać średnią i wariancję (te dla sumy niezależnych '
 'zmiennych się dodają). Dla stu składowych APROKSYMACJA normalna jest zwykle bardzo dobra, a '
 'dokładny rozkład wylicza się splotem. Zasada: pytanie „suma” wymaga rozkładu sumy, a nie '
 'iloczynu prawdopodobieństw.'),
    ),
]
