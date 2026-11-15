"""Etap 28 — partia 10d/3: ml (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════════════════ ML H ══
        Task(key="ml-h-dokladnosc-mylaca", domain="ml", difficulty=3,
             tags=["edge", "statyczna"],
             title="ML: model ma wysoki wskaźnik trafności i jest bezużyteczny",
             prompt=(
                 "Model rozpoznający rzadkie zdarzenie ma bardzo wysoki wskaźnik poprawnych "
                 "odpowiedzi, a w praktyce nie wykrywa niczego. Wyjaśnij, jak to możliwe, i "
                 "jaką metrykę podać zamiast niego."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["niezbalansowan", "niezbilansowan", "rzadk", "mniejszośc", "mniejszosc", "dominuj", "większośc", "wiekszosc"],
                 ["zawsze", "wszystko", "jedna klasa", "najczęstsz", "najczestsz", "stała odpowiedz", "stala odpowiedz"],
                 ["czułośc", "czulosc", "recall", "precyzj", "precision", "f1"],
                 ["macierz", "confusion", "pomyłek", "pomylek", "fałszyw", "falszyw", "trafien"],
             ]),
             solution=(
                 "Wskaźnik poprawnych odpowiedzi liczy wszystkie przypadki, a przy danych "
                 "NIEZBALANSOWANYCH klasa DOMINUJĄCA stanowi niemal całość zbioru. Model, który "
                 "ZAWSZE mówi „brak zdarzenia”, ma więc wysoki wskaźnik i zerową użyteczność — "
                 "rzadkiej klasy nie wykrywa nigdy. Trzeba patrzeć na metryki per klasa: "
                 "CZUŁOŚĆ (ile z rzeczywistych zdarzeń złapano), PRECYZJĘ (ile alarmów było "
                 "prawdziwych) i ich wypadkową; pełny obraz daje MACIERZ POMYŁEK z liczbą FAŁSZYWYCH "
                 "przeczeń i fałszywych alarmów. Wybór metryki zależy od kosztu obu błędów, nie "
                 "od tego, która wygląda lepiej."
             ),
             expect="Klasa dominująca daje wysoki wskaźnik przy zerowej czułości; czułość, precyzja i macierz pomyłek."),

        Task(key="ml-h-cecha-przyszla", domain="ml", difficulty=3,
             tags=["edge", "statyczna"],
             title="ML: model w produkcji działa gorzej niż w testach",
             prompt=(
                 "Model ma świetne wyniki na zbiorze testowym, a po wdrożeniu traci je z dnia na "
                 "dzień. Wyjaśnij, jaka właściwość danych może to powodować, i jak ją wykryć."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["przyszł", "przyszlos", "późniejsz", "pozniejsz", "po zdarzeniu", "z tej samej chwili", "wyprzedza"],
                 ["dostępn", "dostepn", "w chwili", "czasie rzeczywistym", "produkcj", "nie ma"],
                 ["przeciek", "wyciek", "leak", "informacj", "podgląd", "podglad"],
                 ["czas", "chronolog", "kolejnośc", "kolejnosc", "podział", "podzial", "odcięcie", "odciecie"],
             ]),
             solution=(
                 "Najczęstsza przyczyna to CECHY PRZYSZŁE: w zbiorze historycznym jest kolumna, "
                 "która w chwili predykcji nie jest jeszcze DOSTĘPNA (wynik zdarzenia, status po "
                 "rozstrzygnięciu, dane uzupełnione później). Model uczy się z PRZECIEKU i "
                 "wygląda świetnie, a w produkcji tych danych po prostu nie ma. Wykrycie: (1) "
                 "sprawdzić dla każdej cechy, czy jest DOSTĘPNA w chwili decyzji — pytanie do "
                 "właściciela danych, nie do statystyki; (2) dzielić dane po CZASIE, a nie "
                 "losowo, i mierzyć wyniki na przyszłości; (3) test „czy cecha powstała PO "
                 "etykiecie” — jeśli tak, do usunięcia. Objawem bywa też nagły spadek w "
                 "produkcji, gdy system źródłowy przestaje uzupełniać kolumnę."
             ),
             expect="Cechy przyszłe i przeciek informacji; dzielić po czasie, sprawdzać dostępność cechy w chwili decyzji."),

        Task(key="ml-h-powtorzenia-zbioru", domain="ml", difficulty=3,
             tags=["edge", "statyczna"],
             title="ML: wynik 99% na zbiorze z duplikatami",
             prompt=(
                 "Zbiór danych zawiera wiele niemal identycznych rekordów, a model osiąga wynik "
                 "bliski doskonałości, którego nie potwierdza świeżo zebrane dane. Wyjaśnij "
                 "mechanizm i jak przygotować części zbioru."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kopi", "duplikat", "powtórzen", "powtorzen", "te sam", "niemal identyczn", "blisk"],
                 ["przeciek", "wyciek", "leak", "przenik", "przedostan", "trafi do ucząc", "uczyc", "trening"],
                 ["grup", "klastr", "podobn", "grupow", "grupuj", "cał", "cala"],
                 ["podział", "podzial", "testow", "walidacj", "odłóż", "odloz", "osobn"],
             ]),
             solution=(
                 "Jeśli niemal identyczne rekordy trafią i do części uczącej, i do testowej, model "
                 "nie tyle się uczy, ile ROZPOZNAJE ZNANE PRZYKŁADY — wynik jest zawyżony przez "
                 "PRZECIEK KOPII. Zbiór testowy przestaje mierzyć uogólnianie. Postępowanie: (1) "
                 "wykryć i scalić DUPLIKATY; (2) przy wariantach tych samych obiektów (ten sam "
                 "klient, ten sam pacjent, kolejne zdjęcia) dzielić po GRUPACH, tak żeby cała "
                 "grupa trafiła w całości do jednej części; (3) dopiero potem podział na części "
                 "uczącą, walidacyjną i TESTOWĄ. Test: jeśli po usunięciu duplikatów wynik spada "
                 "o dziesiątki punktów, podział był przeciekowy, nie model był dobry."
             ),
             expect="Kopie w części uczącej i testowej zawyżają wynik; dzielić po grupach i usuwać duplikaty."),

        # ═════════════════════════════════════════════════════════════════════ ML V ══
        Task(key="ml-v-rozklad-danych", domain="ml", difficulty=4,
             tags=["statyczna"],
             title="ML: model działa na danych ze stycznia, a nie z lipca",
             prompt=(
                 "Model wdrożony na danych historycznych przestaje działać po kilku miesiącach, "
                 "a dane docierające do niego wyglądają inaczej niż wtedy. Wyjaśnij rodzaje "
                 "takiego zjawiska i jak je monitorować."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["rozkład", "rozklad", "dystrybuant", "zmian", "przesunięc", "przesuniec", "drift"],
                 ["cech", "wejści", "wejsci", "predyktor", "kolumn", "atrybut"],
                 ["związek", "zwiazek", "relacj", "zależnośc", "zaleznosc", "wpływ", "wplyw", "koncept"],
                 ["monitor", "metryk", "porównuj", "porownuj", "statystyk", "okres", "próg", "prog", "alert"],
                 ["etykiet", "opóźnion", "opoznion", "sprzężeni", "sprzezeni", "feedback", "prawdziw"],
             ]),
             solution=(
                 "Wyróżnia się dwa zjawiska. (1) Zmiana ROZKŁADU CECH wejściowych: dane "
                 "wyglądają inaczej niż w czasie uczenia (inne przedziały, nowe kategorie), choć "
                 "ZWIĄZEK między cechami a wynikiem zostaje — model może się mylić, ale da się to "
                 "wykryć bez etykiet, porównując statystyki cech z wzorcem. (2) Zmiana samego "
                 "ZWIĄZKU (konceptu): zmieniło się zachowanie, które model odwzorowywał, więc "
                 "nawet te same dane znaczą co innego — tego nie widać bez ŚWIEŻYCH ETYKIET, "
                 "które zwykle nadchodzą z OPÓŹNIENIEM. Monitorowanie: śledzić rozkłady cech i "
                 "wyników z ustalonym progiem alarmowym, a dla jakości — mierzyć na "
                 "SPRZĘŻONYCH, później dostępnych etykietach i porównywać z wzorcem. Planowo: "
                 "harmonogram przeglądu i ponownego uczenia, nie „wdrożyliśmy i zapomnieliśmy”."
             ),
             expect="Drift cech i zmiana związku (konceptu); monitorować rozkłady, a jakość na opóźnionych etykietach."),

        Task(key="ml-v-selekcja-cech", domain="ml", difficulty=4,
             tags=["statyczna"],
             title="ML: model z setką cech działa gorzej niż z dwudziestoma",
             prompt=(
                 "Po dodaniu kolejnych zmiennych jakość modelu spadła, a na treningu nadal rośnie. "
                 "Wyjaśnij mechanizm i jak wybierać cechy w sposób powtarzalny."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["nadmiern", "przeuczen", "przeucz", "overfit", "zapamiętyw", "zapamiet", "szum"],
                 ["walidacj", "walidacyjn", "testow", "odłożon", "odlozon", "niezależn", "niezalezn"],
                 ["selekcj", "wybór", "wybor", "redukcj", "współliniow", "wspolliniow", "korelacj"],
                 ["przycinan", "regularyzacj", "kary", "ogranicz", "liczba cech", "prostsz"],
             ]),
             solution=(
                 "To NADMIERNE DOPASOWANIE: zbyt wiele cech pozwala modelowi dopasować SZUM w "
                 "danych uczących, więc wynik na treningu rośnie, a na nowych danych spada. "
                 "Dodatkowo WSPÓŁLINIOWOŚĆ rozmywa wkład cech i utrudnia interpretację. "
                 "Powtarzalna selekcja: (1) oceniać na zbiorze WALIDACYJNYM/TESTOWYM "
                 "NIEZALEŻNYM od uczącego, nigdy na treningowym; (2) odsiać cechy na podstawie "
                 "wiedzy o procesie (niedostępne, przeciekowe, duplikaty); (3) usunąć silnie "
                 "skorelowane; (4) zastosować selekcję lub REGULARYZACJĘ z karą za liczbę "
                 "parametrów, a wynik potwierdzić powtórzoną walidacją krzyżową. Liczba cech ma "
                 "wynikać z pomiaru, nie z ambicji."
             ),
             expect="Nadmierne dopasowanie do szumu; ocena na niezależnym zbiorze, usuwanie współliniowych, regularyzacja."),

        Task(key="ml-v-prog-decyzyjny", domain="ml", difficulty=4,
             tags=["statyczna"],
             title="ML: model zwraca prawdopodobieństwo, a system oczekuje decyzji",
             prompt=(
                 "Model podaje wartości ciągłe, a proces wymaga rozstrzygnięcia tak lub nie, "
                 "przy czym oba rodzaje pomyłek mają inną cenę. Wyjaśnij, jak dobrać wartość "
                 "graniczną i dlaczego przyjmowana bez namysłu zwykle zawodzi."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["koszt", "kary", "cena", "straty", "zysk", "asymetr"],
                 ["próg", "prog", "odcięc", "odciec", "punkt odciecia", "cut"],
                 ["domyśln", "domysln", "pół", "pol", "0,5", "założen", "zalozen"],
                 ["kalibracj", "prawdopodobieńst", "prawdopodobienst", "skala", "rzeczywist", "częstośc", "czestosc"],
             ]),
             solution=(
                 "Punkt odcięcia to DECYZJA biznesowa, nie własność modelu. Wybiera się go z "
                 "uwzględnieniem KOSZTÓW obu błędów: jeśli przeoczenie jest dziesięć razy "
                 "droższe niż fałszywy alarm, próg musi być niższy niż przy równowadze. "
                 "DOMYŚLNE pół jest dobre tylko wtedy, gdy oba błędy kosztują tyle samo i gdy "
                 "prawdopodobieństwa są KALIBROWANE — czyli wartość 0,7 naprawdę oznacza, że w "
                 "70% przypadków zdarzenie zachodzi. Bez kalibracji próg 0,5 nie ma "
                 "interpretacji. Postępowanie: policzyć macierz kosztów na zbiorze walidacyjnym "
                 "dla różnych progów, wybrać ten o najmniejszym oczekiwanym koszcie (albo "
                 "największym zysku), a przy niezbalansowaniu danych połączyć to z wagami klas. "
                 "Próg trzeba też przeglądać, bo zmienia się wraz z danymi."
             ),
             expect="Próg wynika z macierzy kosztów, nie z 0,5; kalibracja prawdopodobieństw i przegląd progu."),

        # ═════════════════════════════════════════════════════════════════════ ML U ══
        Task(key="ml-u-wyjasnienie-decyzji", domain="ml", difficulty=5,
             tags=["statyczna"],
             title="ML: model odmawia kredytu i nikt nie umie powiedzieć dlaczego",
             prompt=(
                 "Decyzje modelu trzeba uzasadniać osobom, których dotyczą. Opisz, jak uzyskać "
                 "wyjaśnienie i gdzie jest granica jego wiarygodności."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["cech", "wpływ", "wplyw", "udział", "udzial", "ważnośc", "waznos", "atrybucj"],
                 ["lokaln", "dla tego przypadku", "per przypadek", "konkretn", "pojedyncz"],
                 ["korelacj", "przyczynow", "nie znaczy", "nie oznacza", "wiarygodn", "ogranicz"],
                 ["prostsz", "interpretowaln", "drzewo decyzyjn", "reguł", "regul", "model zastępczy", "model zastepczy"],
                 ["stałość", "stabiln", "stabilnosc", "powtarzaln", "różni", "rozni", "zgodn", "spójn", "spojn"],
             ]),
             solution=(
                 "Wyjaśnienie LOKALNE pokazuje, które CECHY i z jakim WPŁYWEM zadziałały w "
                 "konkretnym przypadku; istnieją też metody globalne opisujące cały model. "
                 "Granice są jednak poważne: (1) wyjaśnienie opiera się na modelu, a nie na "
                 "świecie — wskazanie cechy nie jest dowodem PRZYCZYNOWOŚCI; (2) przy "
                 "współliniowych cechach wpływ bywa rozdzielany arbitralnie, więc dwa uruchomienia "
                 "mogą dać różne udziały — potrzebna ocena STABILNOŚCI (powtarzalność "
                 "wyjaśnienia); (3) wyjaśnienie modelu przybliżonego nie musi odpowiadać "
                 "rzeczywistemu modelowi. Środki zaradcze: stosować prostsze modele "
                 "INTERPRETOWALNE, gdy decyzje wymagają uzasadnienia, weryfikować wyjaśnienia z "
                 "ekspertem domenowym, dokumentować wersję modelu i metodę wyjaśniania, bo "
                 "wyjaśnienie zależy od wersji. Prawnie i etycznie wyjaśnienie musi być zrozumiałe "
                 "dla odbiorcy, a nie tylko technicznie poprawne."
             ),
             expect="Atrybucja cech lokalna; brak przyczynowości, niestabilność przy współliniowości, prostsze modele i weryfikacja."),

        Task(key="ml-u-podzial-pracy-uczenie", domain="ml", difficulty=5,
             tags=["statyczna"],
             title="ML: system uczy się na danych, których nie kontroluje",
             prompt=(
                 "Model ma być douczany na bieżąco danymi z produkcji. Opisz ryzyka takiego "
                 "podejścia i warunki, które muszą być spełnione, by to miało sens."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["etykiet", "etykietowan", "oznaczen", "opisanie", "prawdziw", "ground truth", "opóźnion", "opoznion"],
                 ["jakośc", "jakosc", "zaszumion", "błędn", "bledn", "weryfikacj", "kontrol", "audyt"],
                 ["sprzężeni", "sprzezeni", "pętla", "petla", "feedback", "wzmacnia", "utrwal", "błęd", "bled"],
                 ["kandydat", "cień", "shadow", "test", "walidacj", "porównan", "porownan", "wersj", "wersjonowan"],
                 ["cofnięcie", "cofniecie", "rollback", "monitor", "zatrzyman", "wyłącznik", "wylacznik", "nadzór", "nadzor"],
             ]),
             solution=(
                 "Uczenie na danych produkcyjnych ma trzy zasadnicze ryzyka. (1) ETYKIETY: w "
                 "produkcji zwykle ich nie ma albo nadchodzą Z OPÓŹNIENIEM i są gorszej JAKOŚCI — "
                 "douczanie na błędnych etykietach psuje model. (2) PĘTLA SPRZĘŻENIA: model "
                 "wpływa na to, jakie dane powstają (pokazuje to, co przewidział), więc uczy się "
                 "na własnych decyzjach i UTRWALA błędy; trzeba dbać o eksplorację i dane z "
                 "innego źródła. (3) BRAK KONTROLI: zmiana danych może przejść niezauważona. "
                 "Warunki sensowności: osobny zbiór walidacyjny z WIARYGODNYMI etykietami; nowy "
                 "model przechodzi jako KANDYDAT (cień) obok działającego, porównywany na "
                 "wspólnym okresie; WDROŻENIE z możliwością COFNIĘCIA; MONITORING jakości po "
                 "wdrożeniu i WYŁĄCZNIK bezpieczeństwa; wersjonowanie danych i modeli, żeby dało "
                 "się odtworzyć każdy wynik. Bez tych elementów „uczenie online” to lot bez "
                 "przyrządów."
             ),
             expect="Etykiety opóźnione i zaszumione, pętla sprzężenia utrwalająca błędy; kandydat w cieniu, monitoring, cofnięcie."),

        Task(key="ml-u-wdrozenie-a-utrzymanie", domain="ml", difficulty=5,
             tags=["statyczna"],
             title="ML: prototyp w notesie, a produkt w systemie",
             prompt=(
                 "Model powstał w notesie analitycznym i trzeba go wdrożyć jako usługę. Opisz, "
                 "co trzeba odtworzyć i zabezpieczyć, żeby wyniki w produkcji zgadzały się z "
                 "badaniem, i gdzie najczęściej się to psuje."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["przetwarzanie", "przygotowan", "transformacj", "potok", "pipeline", "te same kroki", "odtworzen"],
                 ["wersj", "wersjonowan", "zależnośc", "zaleznos", "bibliotek", "środowisk", "srodowisk", "odtwarzaln"],
                 ["cechy", "obliczan", "trening", "uczenie", "serwowan", "niespójn", "niespojn", "rozjazd"],
                 ["opóźnien", "opoznien", "czas odpowiedzi", "przepustowoś", "przepustowosc", "zasob", "wydajnośc", "wydajnosc"],
                 ["test", "porównan", "porownan", "zgodnośc", "zgodnosc", "monitor", "regresj", "walidacj"],
             ]),
             solution=(
                 "Trzeba odtworzyć wszystko, co wpłynęło na wynik: PRZETWARZANIE danych w tej "
                 "samej kolejności (uzupełnianie braków, kodowanie kategorii, skalowanie), "
                 "WERSJE bibliotek i ŚRODOWISKA, oraz kolejność i dobór CECH. Najczęstsza "
                 "awaria to ROZJAZD między obliczaniem cech przy UCZENIU i przy SERWOWANIU — w "
                 "produkcji liczy się je innym kodem albo w innym momencie, więc model dostaje "
                 "inne dane niż te, na których się uczył (problem „train-serving skew”). Środki: "
                 "jeden wspólny POTOK cech używany w obu ścieżkach, ZAPISYWANIE surowych wejść i "
                 "wyników do odtworzenia predykcji, WERSJONOWANIE modelu i potoku razem. Drugi "
                 "obszar: wymagania OPERACYJNE — czas ODPOWIEDZI, PRZEPUSTOWOŚĆ, ZASOBY i koszt "
                 "jednostkowy, obsługa braków i nietypowych wejść. Trzeci: TESTY ZGODNOŚCI, "
                 "które porównują wynik nowej implementacji z wzorcem na ustalonym zbiorze i "
                 "łapią REGRESJĘ przed wdrożeniem."
             ),
             expect="Odtworzenie potoku, wersji i cech; rozjazd trening–serwowanie; testy zgodności i wymagania operacyjne."),
    ]
    register(zadania)
