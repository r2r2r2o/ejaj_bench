"""Etap 28 — partia 10c/1: java (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ════════════════════════════════════════════════════════════════ JAVA H ══
        Task(key="java-h-klucz-w-zbiorze", domain="java", difficulty=3,
             tags=["edge"],
             title="Java: obiekt ginie w zbiorze po zmianie pola",
             prompt=(
                 "Obiekt wrzucony do zbioru opartego na skrócie przestaje być w nim znajdowany "
                 "po zmianie jednego z pól. Wyjaśnij, dlaczego tak się dzieje, i jak zbudować "
                 "typ, który jest bezpieczny jako element takiego zbioru."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["skrót", "skrot", "hash", "kubełek", "kubelek", "koszyk"],
                 ["zmian", "niemutowaln", "niezmien", "final", "modyfikow"],
                 ["equals", "równoś", "rownos", "porównan", "porownan"],
                 ["inny kubełek", "inny kubelek", "nie znajdz", "nie trafia", "znikną", "znikna"],
             ]),
             solution=(
                 "Zbiór najpierw liczy SKRÓT, żeby wybrać KUBEŁEK, a dopiero tam porównuje "
                 "przez EQUALS. Skrót zależy od wartości pól, więc po ZMIANIE pola obiekt "
                 "szuka się w INNYM KUBEŁKU niż ten, w którym leży — więc obiekt NIE ZOSTAJE "
                 "ZNALEZIONY (NIE TRAFIA do wyniku), choć wciąż jest w kolekcji. Zasada: klucz musi być "
                 "NIEMUTOWALNY — pola składowe finalne i niezmienne, a typ bez setterów. Jeśli "
                 "mutacja jest konieczna, trzeba najpierw usunąć obiekt, zmienić i wstawić "
                 "ponownie."
             ),
             expect="Skrót zależy od pola; po zmianie inny kubełek, więc brak trafienia. Klucz niemutowalny."),

        Task(key="java-h-tekst-porownanie", domain="java", difficulty=3,
             tags=["edge"],
             title="Java: porównanie tekstów działa na testach, a pada w produkcji",
             prompt=(
                 "Fragment, który porównuje napisy operatorem dwuznakowym, przechodzi wszystkie "
                 "testy, a po wdrożeniu przestaje działać. Wyjaśnij, czym różnią się dwa rodzaje "
                 "napisu w tym języku i jak porównywać je poprawnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["pula", "puli", "pool", "stałych", "stalych", "internowan", "jedna instancja"],
                 ["referencj", "adres", "tożsamośc", "tozsamosc", "ten sam obiekt", "wskaźnik"],
                 ["nowy obiekt", "nowa instancja", "new string", "runtime", "dynamiczn", "zbudowan"],
                 ["equals", "równoś", "rownos", "wartośc", "wartosc", "znak"],
             ]),
             solution=(
                 "Napisy z literału trafiają do PULI STAŁYCH, więc dwa identyczne literały to "
                 "JEDNA INSTANCJA i operator porównujący REFERENCJE przypadkiem zwraca prawdę. "
                 "Napis ZBUDOWANY w czasie działania (konkatenacja ze zmienną, odczyt z pliku) "
                 "jest NOWYM OBIEKTEM, więc ten sam operator porównuje TOŻSAMOŚĆ, nie WARTOŚĆ — "
                 "i zwraca fałsz. Poprawnie: zawsze EQUALS, a przy porównaniu z literałem "
                 "odwrotna kolejność (literał.equals(zmienna)) chroni przed brakiem wartości. "
                 "Testy przechodzą, bo w testach dane są literałami z tej samej puli."
             ),
             expect="Literał z puli stałych vs nowy obiekt; operator porównuje referencję, trzeba equals."),

        Task(key="java-h-petla-opakowania", domain="java", difficulty=3,
             tags=["edge"],
             title="Java: suma w pętli liczy się minutami",
             prompt=(
                 "Pętla sumująca milion liczb działa setki razy dłużej, niż wynika z liczby "
                 "iteracji, a ta sama pętla z innym typem zmiennej jest natychmiastowa. "
                 "Wyjaśnij różnicę i kiedy warto ją uwzględnić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["opakowan", "wrapper", "obiekt", "pudełk", "pudelk", "boxing", "box"],
                 ["typ prosty", "prymityw", "int", "long", "wartośc na stosie"],
                 ["alokacj", "tworzy obiekt", "nowy obiekt", "sterta", "garbage", "odśmiec", "odsmiec"],
                 ["pamięc podręczn", "pamiec podreczn", "cache", "bufor", "przydział", "przydzial", "zakres"],
             ]),
             solution=(
                 "Różnica to OPAKOWANIE: typ obiektowy przy każdej operacji tworzy NOWY OBIEKT "
                 "na STERCIE (albo wypożycza go z PAMIĘCI PODRĘCZNEJ dla małych zakresów), więc "
                 "pętla mnoży ALOKACJE i pracę ODŚMIECACZA. Typ PROSTY trzyma WARTOŚĆ bezpośrednio "
                 "na stosie i nie alokuje nic. Wniosek: w gorących pętlach i dużych kolekcjach "
                 "liczbowych używać typów prostych albo strumieni po typach prostych; opakowania "
                 "zostawić tam, gdzie potrzebna jest wartość pusta (brak wartości) albo API tego "
                 "wymaga. Uwaga: dla małych liczb pamięć podręczna opakowań maskuje problem w "
                 "mikrobenchmarku."
             ),
             expect="Opakowanie alokuje obiekt przy każdej operacji; typ prosty trzyma wartość na stosie."),

        # ════════════════════════════════════════════════════════════════ JAVA V ══
        Task(key="java-v-usuwanie-w-petli", domain="java", difficulty=4,
             title="Java: usuwanie z listy w pętli kończy się wyjątkiem",
             prompt=(
                 "Pętla przechodząca po liście i usuwająca wybrane elementy kończy się błędem "
                 "modyfikacji współbieżnej. Wyjaśnij, skąd ta kontrola się bierze i podaj dwa "
                 "poprawne sposoby usuwania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["licznik modyfikacj", "modcount", "wersj", "licznik zmian"],
                 ["iterator", "kursor", "przechodz", "następny element", "nastepny element"],
                 ["usuń przez iterator", "iterator.remove", "iteratora", "remove()"],
                 ["usuń jeśli", "removeif", "usuń wszystkie", "usun wszystkie", "kopia", "nowa lista"],
             ]),
             solution=(
                 "Iterator sprawdza LICZNIK MODYFIKACJI: lista podbija go przy każdej zmianie "
                 "struktury, a iterator zapamiętuje wartość z chwili utworzenia. Usunięcie "
                 "bezpośrednio z listy zmienia licznik, więc przy kolejnym kroku iterator "
                 "wykrywa rozjazd i rzuca wyjątek. Poprawnie: (1) USUWAĆ PRZEZ ITERATOR "
                 "(iterator.remove()) — wtedy oba liczniki idą razem; (2) REMOVEIF z warunkiem "
                 "albo przejść po KOPII i usuwać z oryginału. Trzeci wariant — indeks w dół od "
                 "końca — też działa, ale wymaga rozumienia przesuwania elementów."
             ),
             expect="Iterator porównuje licznik modyfikacji; usuwać przez iterator albo removeIf."),

        Task(key="java-v-strumien-nie-startuje", domain="java", difficulty=4,
             title="Java: strumień nic nie robi, dopóki nie poprosi się o wynik",
             prompt=(
                 "Kod buduje potok operacji na kolekcji i nic się nie dzieje; po dodaniu jednej "
                 "linii wszystko rusza, ale wynik jest policzony dwa razy. Wyjaśnij mechanizm "
                 "i jak go używać świadomie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["leniw", "laz", "lazy", "odroczon", "nie wykonuje", "dopiero po"],
                 ["końcow", "koncow", "terminal", "zakończ", "zakoncz", "collect", "reduce", "foreach"],
                 ["jednorazow", "nie można użyć ponownie", "nie mozna uzyc ponownie", "zużyt", "zuzy"],
                 ["pośredni", "posredni", "intermediate", "chain", "łańcuch", "lancuch"],
             ]),
             solution=(
                 "Operacje POŚREDNIE (filtr, mapowanie, sortowanie) są LENIWE — tylko opisują "
                 "potok i nie ruszają danych. Praca zaczyna się dopiero przy operacji KOŃCOWEJ "
                 "(collect, reduce, forEach), która pobiera elementy. Dlatego sam potok nic nie "
                 "robi, a dodanie wypisania uruchamia całość. Drugi objaw wynika z tego samego: "
                 "strumień jest JEDNORAZOWY — po zużyciu nie wolno go użyć ponownie, więc "
                 "dwukrotne wywołanie operacji końcowej wymaga zbudowania potoku od nowa, inaczej "
                 "jest wyjątek. Przy powtarzalnych potrzebach lepiej zwrócić funkcję budującą "
                 "strumień niż sam strumień."
             ),
             expect="Operacje pośrednie są leniwe, startuje operacja końcowa; strumień jednorazowy."),

        Task(key="java-v-flaga-stopu", domain="java", difficulty=4,
             title="Java: wątek nie widzi, że ma przestać",
             prompt=(
                 "Wątek roboczy sprawdza w pętli pole logiczne i kończy pracę dopiero po "
                 "restarcie procesu. Wyjaśnij, dlaczego nie widzi zmiany, i jak to naprawić bez "
                 "kosztownej synchronizacji całości."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["widocznoś", "widocznos", "visibility", "pamięc podręczn", "pamiec podreczn", "rejestr"],
                 ["volatile", "ulotn", "barier", "ogrodzen", "flus"],
                 ["kompilator", "optymalizacj", "hoist", "wyniesion", "raz odczyt", "cache"],
                 ["atomow", "atomic", "synchroniz", "lock", "bariera"],
             ]),
             solution=(
                 "Brakuje WIDOCZNOŚCI: każdy wątek może trzymać zmienną w REJESTRZE albo w "
                 "PAMIĘCI PODRĘCZNEJ i nie musi jej odczytywać ponownie. Kompilator dodatkowo "
                 "wykonuje OPTYMALIZACJĘ i WYNOSI odczyt przed pętlę, więc wątek kręci się na "
                 "starej wartości. Rozwiązanie: oznaczyć pole jako VOLATILE — wymusza odczyt z "
                 "pamięci i ustanawia BARIERĘ; nie daje jednak atomowości złożonych operacji. "
                 "Gdy potrzebny jest licznik albo warunkowa aktualizacja, użyć typu ATOMICznego "
                 "albo SYNCHRONIZACJI na małym fragmencie, a nie na całej pętli."
             ),
             expect="Brak widoczności i wyniesienie odczytu; volatile daje widoczność, atomic dla złożonych."),

        Task(key="java-v-pauzy-zbieracza", domain="java", difficulty=4,
             title="Java: aplikacja zamarza na sekundy co jakiś czas",
             prompt=(
                 "Usługa przetwarza dużo krótkich żądań i co kilkadziesiąt sekund notuje "
                 "wielosekundowe zatrzymanie wszystkich wątków. Wyjaśnij przyczynę i jak "
                 "ograniczyć te pauzy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pauz", "stop the world", "zatrzyman", "wstrzyman", "przestój", "przestoj"],
                 ["młod", "mlod", "young", "stary", "old", "promocj", "kolektor", "zbieracz"],
                 ["sterta", "heap", "rozmiar", "za mał", "za mal", "próg", "prog"],
                 ["alokacj", "śmieci", "smieci", "garbage", "obiektów na sekund", "obiektow na sekund"],
                 ["kolektor", "g1", "zgc", "shenandoah", "równoległ", "rownolegl", "przyrostow"],
             ]),
             solution=(
                 "To PAUZA zbieracza (stop-the-world): przy pełnym STARYM pokoleniu kolektor musi "
                 "zatrzymać wątki aplikacji. Dwie typowe przyczyny: STERTA jest ZA MAŁA, więc "
                 "obiekty szybko awansują do starego pokolenia (PROMOCJA), oraz aplikacja tworzy "
                 "tak dużo ŚMIECI, że MŁODE pokolenie przepełnia się natychmiast. Środki: zwiększyć "
                 "STERTĘ i młode pokolenie, zmniejszyć ALOKACJE w gorącej ścieżce (ponowne użycie "
                 "buforów, unikanie kopii), oraz wybrać KOLEKTOR projektowany pod krótkie pauzy "
                 "(G1 z celem czasowym, ZGC albo Shenandoah, gdzie część pracy idzie "
                 "RÓWNOLEGLE z aplikacją)."
             ),
             expect="Stop-the-world przy pełnym starym pokoleniu; większa sterta, mniej alokacji, kolektor niskich pauz."),

        # ════════════════════════════════════════════════════════════════ JAVA U ══
        Task(key="java-u-wyciek-pamieci", domain="java", difficulty=5,
             title="Java: pamięć rośnie mimo poprawnego zwalniania obiektów",
             prompt=(
                 "Usługa po kilku dniach pracy kończy się brakiem pamięci, choć nie ma "
                 "nieskończonych kolekcji w kodzie żądań. Opisz metodę znalezienia przyczyny "
                 "i trzy wzorce, które najczęściej ją powodują."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zrzut", "heap dump", "dump", "zrzut sterty", "analiz", "profil"],
                 ["śmieci", "smieci", "garbage", "gc", "odśmiec", "odsmiec", "sterta", "heap"],
                 ["statyczn", "singleton", "mapa", "cache", "pamięc podręczn", "pamiec podreczn", "statycznej"],
                 ["nasłuchiwacz", "nasluchiwacz", "listener", "subskrypcj", "obserwator", "callback", "rejestr"],
                 ["wątek", "threadlocal", "pula", "statyczny", "statyczne", "kontekst"],
             ]),
             solution=(
                 "Najpierw DOWÓD, nie domysł: ZRZUT STERTY w momencie problemu i analiza, co "
                 "trzyma najwięcej PAMIĘCI i przez kogo jest OSIĄGALNE — narzędzie pokazuje "
                 "ścieżkę od korzenia przez ŚMIECI po obiekt. Trzy klasyczne wzorce: (1) "
                 "STATYCZNA MAPA jako CACHE bez ograniczenia rozmiaru i bez wygasania — rośnie "
                 "w nieskończoność; (2) NASŁUCHIWACZE i SUBKRYPCJE, których nikt nie WYREJESTROWUJE, "
                 "więc obiekt źródłowy trzyma wszystkie obiekty pośrednie; (3) WĄTKI i ich "
                 "lokalne konteksty — pula wątków żyje dłużej niż żądanie, a dane w kontekście "
                 "wątku nie są czyszczone. Dodatkowo: klasa ładująca w kontenerze potrafi trzymać "
                 "cały kontekst aplikacji. Naprawa to ograniczona pamięć podręczna z wygasaniem, "
                 "jawne wyrejestrowanie i czyszczenie kontekstu w finally."
             ),
             expect="Zrzut sterty jako dowód; statyczna mapa bez limitu, niezdejmowane nasłuchiwacze, kontekst wątku."),

        Task(key="java-u-poziom-izolacji", domain="java", difficulty=5,
             title="Java: raport widzi wiersze, których nigdy nie było",
             prompt=(
                 "Raport uruchamiany w trakcie pracy aplikacji pokazuje sumę, która nie "
                 "odpowiada żadnemu stanowi bazy: część wierszy już jest, część jeszcze nie. "
                 "Opisz, jaka właściwość transakcji za to odpowiada i jak wybrać poziom izolacji "
                 "świadomie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["poziom izolacji", "izolacj", "isolation", "read committed", "repeatable"],
                 ["niepowtarzaln", "niejednoznacz", "phantom", "duch", "ulotn", "wiersze pojawiają"],
                 ["spójn", "spojn", "snapshot", "migawk", "odczyt migawk", "jednolity obraz"],
                 ["blokad", "lock", "zakres", "przedział", "przedzial", "serializ", "kolejkowan"],
                 ["koszt", "wydajnoś", "wydajnosc", "współbieżn", "wspolbiezn", "wycofan", "konflikt"],
             ]),
             solution=(
                 "Za objaw odpowiada POZIOM IZOLACJI. Przy domyślnym poziomie odczytu "
                 "zatwierdzonego każda instrukcja widzi inny stan, więc długi raport czyta "
                 "NIEJEDNOLITY obraz w czasie — pojawiają się WIERSZE DUCHY i suma nie "
                 "odpowiada żadnemu momentowi. Rozwiązania: podnieść poziom do powtarzalnego "
                 "odczytu albo lepiej do odczytu ze SPÓJNEJ MIGAWKI (snapshot), gdzie cała "
                 "transakcja widzi JEDEN obraz danych; w niektórych bazach trzeba jeszcze "
                 "zadbać o BLOKADĘ ZAKRESU, bo inaczej duplikaty nadal występują. Cena jest "
                 "realna: dłuższe transakcje zwiększają sprzeczność z WSPÓŁBIEŻNOŚCIĄ, mogą "
                 "powstawać KONFLIKTY wymagające WYCOFANIA transakcji i ponowienia. Dlatego "
                 "poziom izolacji dobiera się do konkretnego odczytu, a nie globalnie „na "
                 "wszelki wypadek”."
             ),
             expect="Poziom izolacji i niejednolity obraz; migawka lub serializacja, kosztem współbieżności i wycofań."),

        Task(key="java-u-kontekst-ladowania", domain="java", difficulty=5,
             title="Java: klasa widzi inną kopię typu niż reszta aplikacji",
             prompt=(
                 "W aplikacji uruchomionej pod serwerem aplikacyjnym rzutowanie działa "
                 "wszędzie poza jedną ścieżką, gdzie kończy się błędem niezgodności typów, choć "
                 "nazwy klas są identyczne. Wyjaśnij przyczynę i jak się przed tym zabezpieczyć."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["classloader", "ładując", "ladujac", "ładującego", "ladujacego", "zasięg", "zasieg"],
                 ["dwie kopie", "dwie instancje", "osobn kopi", "nie ten sam", "inna kopia", "parent"],
                 ["tożsamośc typu", "tozsamosc typu", "identyfikowan po", "ten sam obiekt klasy", "pełna nazwa"],
                 ["bibliotek", "wersj", "duplikat", "dependencj", "zależnoś", "zaleznos", "pakiet"],
                 ["interfejs", "api wspóln", "api wspoln", "kontrakt", "wspólny moduł", "wspolny modul", "dostawca"],
             ]),
             solution=(
                 "Typ jest tożsamy tylko wtedy, gdy pochodzi z TEJ SAMEJ KOPII klasy w tym samym "
                 "CLASSLOADERZE. Serwer aplikacyjny ma IZOLOWANE classloadery dla aplikacji, a "
                 "BIBLIOTEKA dostarczana raz przez serwer i raz w paczce aplikacji istnieje jako "
                 "DWIE OSOBNE KOPIE (NIE TEN SAM plik klasy) — więc klasy o identycznej nazwie są RÓŻNYMI "
                 "TYPAMI i rzutowanie zawodzi. Tożsamość typu obejmuje PEŁNĄ NAZWĘ i CLASSLOADER, "
                 "nie tylko napis. Zabezpieczenie: uznać biblioteki platformowe za DOSTARCA i "
                 "wyłączyć je z paczki, pilnować DRZEWA ZALEŻNOŚCI (duplikaty wersji), a na "
                 "granicy modułów komunikować się INTERFEJSEM/KONTRAKTEM dostarczanym przez "
                 "platformę, a nie własną kopią klasy."
             ),
             expect="Dwie kopie klasy w różnych classloaderach to różne typy; wykluczyć biblioteki, używać wspólnego API."),

        Task(key="java-u-rownolegly-strumien", domain="java", difficulty=5,
             title="Java: równoległy strumień gubi wyniki i daje różne sumy",
             prompt=(
                 "Po przełączeniu potoku na wariant równoległy wyniki zmieniają się między "
                 "uruchomieniami, a część elementów znika. Opisz, co złamano, i jak zaprojektować "
                 "przetwarzanie równoległe poprawnie, wraz z kryteriami opłacalności."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["współdzielon", "wspoldzielon", "mutable", "mutowaln", "wspólna kolekcja", "wspolna kolekcja"],
                 ["niezmiennik", "immutable", "zbieracz", "collector", "redukcj", "akumulator"],
                 ["efekt uboczn", "side effect", "stan", "zapis do", "nieatomow", "nie atomow", "wyścig"],
                 ["kolejnoś", "kolejnos", "kolejn", "encounter order", "uporządk", "uporzadk", "niedeterminiz"],
                 ["podział", "spliterator", "partycj", "próg", "prog", "opłacaln", "oplacaln", "narzut"],
             ]),
             solution=(
                 "Złamano zasady bezpieczeństwa działań równoległych: potok zapisywał do "
                 "WSPÓŁDZIELONEJ, MUTOWALNEJ kolekcji — to EFEKT UBOCZNY i WYŚCIG, więc elementy "
                 "giną albo trafiają dwa razy. Poprawnie: potok ma być BEZSTANOWY, a wynik "
                 "zbiera ZBIERACZ (collector) albo REDUKCJA, która zakłada nowy AKUMULATOR na "
                 "wątek i scala je na końcu. Drugi objaw to utrata KOLEJNOŚCI — równoległy "
                 "potok domyślnie nie zachowuje kolejności spotkania, więc jeśli ma znaczenie, "
                 "trzeba ją jawnie wymusić (co ogranicza równoległość). Trzecia rzecz to "
                 "OPŁACALNOŚĆ: podział (Spliterator) i scalanie mają NARZUT, więc zysk jest "
                 "tylko przy dużych, kosztownych porcjach i danych, które dobrze się dzielą; "
                 "przy małych zadaniach albo źródle o złym PODZIALE wynik jest gorszy niż "
                 "sekwencyjnie."
             ),
             expect="Współdzielona mutowalna kolekcja i efekt uboczny; zbieracz bezstanowy, kolejność, opłacalność podziału."),
    ]
    register(zadania)
