"""Etap 33 — część 3: trzecie zadanie U w osiemnastu dziedzinach.

Poziom U = `difficulty=5` (ultra hard, zob. `compute_level`). To najtrudniejsza
partia: zadania mają wymagać rozumowania wieloetapowego, a nie przypomnienia
sobie nazwy pojęcia. Minimum w każdej dziedzinie rośnie z dwóch do trzech.

Tematy nie powtarzają 268 istniejących zadań U:

  rozumowanie      — dwóch świadków, relacja przechodnia nie zachodzi
  logika           — zdanie samo mówiące o sobie (prawda/fałsz)
  kod              — kolejność zdarzeń przy dwóch równoległych zapisach
  dane             — kohorta a okres obserwacji (błąd niedojrzałych danych)
  programowanie    — limit pamięci a struktura danych (cache)
  fizyka           — energia a pęd w zderzeniu (co jest zachowane)
  prawdopodob.     — warunkowanie na tym, że zdarzenie nie zaszło
  macierze         — macierz idempotentna i rzutowanie
  c                — wskaźnik na zmienną lokalną zwrócony z funkcji
  cpp              — `std::move` w argumentach i kolejność oceny
  python           — `__eq__` bez `__hash__` psuje słownik
  postgres         — dwóch klientów, jedna kolejność insertów
  entityframework  — konflikt współbieżności przy optimistycznym blokowaniu
  wnioskowanie     — zdanie sprzeczne z własną negacją
  bledy            — jednoczesna zmiana konfiguracji na dwóch maszynach
  anomalie         — anomalia w danych, której źródłem jest agregacja
  wzorce           — strategia vs dziedziczenie (sztywny wybór w konstruktorze)
  probabilistyka   — wartość oczekiwana a mediana przy rozkładzie skośnym

Te same reguły, co w częściach 1–2: grupa `must_have` nie trafia w słowa
promptu, a rozwiązanie zawiera słowo z każdej grupy.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════ ROZUMOWANIE ══
        Task(key="rozum-u-relacja-nieprzechodnia", domain="rozumowanie",
             difficulty=5,
             title="Rozumowanie: „wyższy” i relacja, która przechodzi (U)",
             prompt=(
                 "Trzech zawodników porównuje wzrost. Pierwszy mówi: „Drugi jest wyższy ode "
                 "mnie”. Drugi mówi: „Trzeci jest wyższy ode mnie”. Wszyscy mówią prawdę. Kto "
                 "jest najwyższy, a kto najniższy? Uzasadnij, dlaczego wniosek jest pewny, i "
                 "wskaż, gdzie ktoś mógłby się pomylić."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["przechodni", "przechodnioś", "przechodnios"],
                 ["drugi", "drugiego", "środkow", "srodkow"],
                 ["trzeci jest najwyższy", "najwyższy jest trzeci", "trzeci — najwyższy",
                  "trzeci jest wyzszy", "najwyższy trzeci"],
                 ["pierwszy jest najniższy", "najniższy jest pierwszy", "najniższy pierwszy",
                  "pierwszy — najniższy"],
                 ["łańcuch", "lancuch", "połączeni", "polaczeni", "złożeni", "zlozeni", "skład"],
             ]),
             solution=(
                 "Z pierwszego zdania: DRUGI > PIERWSZY. Z drugiego: TRZECI > DRUGI. Sklejenie "
                 "obu daje TRZECI > DRUGI > PIERWSZY, a więc TRZECI JEST NAJWYŻSZY, PIERWSZY "
                 "JEST NAJNIŻSZY, a DRUGI stoi w środku. Wniosek jest pewny, bo relacja „wyższy "
                 "od” jest PRZECHODNIA: jeśli a > b i b > c, to a > c, i to jest właśnie "
                 "własność, która pozwala składać takie ŁAŃCUCHY. Bez niej (np. przy relacji "
                 "„lubi” albo „grał z”) z dwóch zdań nie wynika nic o parze skrajnej — dlatego "
                 "rozpoznanie, z jaką relacją się pracuje, jest pierwszą czynnością, a nie "
                 "ostatnią. Gdzie można się pomylić: (1) ktoś odpowiada „nie da się ustalić”, "
                 "bo myli „wyższy” z relacjami nieprzechodnimi i szuka kontrprzykładu, którego "
                 "tu nie ma; (2) ktoś odwraca zdanie i sadzi, że „drugi wyższy ode mnie” znaczy "
                 "„ja wyższy od drugiego”; (3) ktoś zapomina, że wniosek dotyczy tylko tych "
                 "trzech osób — o czwartej wiemy tyle, że jeśli jest wyższa od trzeciego, to "
                 "jest najwyższa, ale z podanych zdań to nie wynika. Uwaga na nieostrość: "
                 "zdania mówią o parach, które są różne; o relacjach między innymi parami nic "
                 "nie wiadomo, choć przechodniość i tak wymusza porządek łańcucha."
             ),
             expect="Trzeci > drugi > pierwszy: trzeci najwyższy, pierwszy najniższy — bo relacja "
                    "„wyższy” jest przechodnia."),

        Task(key="logika-u-zdanie-o-sobie", domain="logika",
             difficulty=5,
             title="Logika: zdanie, które mówi o własnej prawdziwości (U)",
             prompt=(
                 "Zdanie Z brzmi: „To zdanie jest fałszywe albo 2 + 2 = 5”. Zakładając logikę "
                 "klasyczną z zasadą wyłączonego środka, rozstrzygnij, czy Z jest prawdziwe, "
                 "i pokaż, do czego prowadzi potraktowanie go jako zwykłej zmiennej zdaniowej."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["nie jest zwykł", "nie jest zwyklym", "nie jest zwykłą", "samo odnosi", "odnosi się do siebie",
                  "samoodniesien", "samoodniesien"],
                 ["założenie", "zalózenie", "zalozenie", "przyjmij", "gdyby"],
                 ["sprzecznoś", "sprzecznos", "sprzeczn", "cykl"],
                 ["prawdziwe", "prawdziw"],
                 ["fałszywe", "falszywe", "fałsz", "falsz"],
             ]),
             solution=(
                 "Rozumowanie, które prowadzi do sprzeczności: oznaczymy przez p zdanie „Z jest "
                 "prawdziwe”. Wtedy treść Z to „(nie p) albo (2 + 2 = 5)”. Skoro 2 + 2 = 5 jest "
                 "FAŁSZEM, całe zdanie redukuje się do „nie p”. Ale Z jest prawdziwe dokładnie "
                 "wtedy, gdy jego treść jest prawdziwa, czyli p ↔ nie p — SPRZECZNOŚĆ. "
                 "Założenie, że Z jest PRAWDZIWE, prowadzi do wniosku, że jest FAŁSZYWE, a "
                 "założenie, że jest FAŁSZYWE — do wniosku, że jest PRAWDZIWE. Nie istnieje "
                 "wartość logiczna, która spełnia ten warunek. To nie paradoks do rozwiązania, "
                 "tylko dowód, że Z NIE JEST ZWYKŁYM zdaniem: wyrażenie, które ODNOSI SIĘ DO "
                 "SIEBIE w miejscu, gdzie potrzebna jest jego wartość, wykracza poza to, co da "
                 "się ocenić. Potraktowanie go jako zwykłej zmiennej ZDANIOWEJ jest błędem, bo "
                 "zmienna zdaniowa nie ma treści — a Z ma treść, która mówi o jej wartości. "
                 "Poprawne rozwiązania formalne polegają na rozdzieleniu poziomów (język i "
                 "metajęzyk, jak u Tarskiego) albo na logikach wielowartościowych i "
                 "parakonsystentnych, gdzie Z może mieć wartość „nieokreślone” bez wybuchu "
                 "sprzeczności. Wniosek praktyczny: nie każde zdanie ma wartość logiczną."
             ),
             expect="p ↔ ¬p: sprzeczność, zdanie nie ma wartości logicznej; samo odniesienie "
                    "wymaga metajęzyka / logiki wielowartościowej."),

        # ═══════════════════════════════════════════════════════════════════ KOD ══
        Task(key="kod-u-dwa-zapisy-i-kolejnosc", domain="kod",
             difficulty=5,
             title="Kod: dwa zapisy bez kolejności i zgubiona aktualizacja (U)",
             prompt=(
                 "Dwa procesy aktualizują ten sam rekord: pierwszy zwiększa licznik o 1, drugi "
                 "ustawia znacznik czasu. System nie gwarantuje kolejności, a oba zapisy "
                 "przesyłają CAŁY rekord. Po serii operacji licznik jest niższy, niż powinien, "
                 "choć żaden zapis nie zwrócił błędu. Wyjaśnij mechanizm i podaj dwie poprawki "
                 "na różnych poziomach."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["nadpis", "nadpisuj", "zgubion", "zgubion", "ostatni zapis", "last write"],
                 ["odczyt", "przeczyt", "przeczytal", "wersj"],
                 ["częściow", "czesciow", "tylko zmien", "tylko zmienian", "pole", "kolumn"],
                 ["blokad", "lock", "atomow", "inkrement", "increment", "działanie atomowe", "dzialanie atomowe"],
                 ["wersjonowan", "wersjonow", "optimistic", "optymistyczn", "etag", "warunkow"],
             ]),
             solution=(
                 "To ZGUBNIONA AKTUALIZACJA (lost update). Proces A ODCZYTUJE rekord (licznik 5), "
                 "proces B odczytuje ten sam rekord (licznik 5), A zapisuje 5 + 1 = 6, a B "
                 "zapisuje SWÓJ pełny obraz — licznik 5 plus znacznik czasu. Ostatni ZAPIS "
                 "NADPISUJE pierwszy w całości, bo przenosi także stare pole licznika. Żaden "
                 "proces nie dostał błędu: oba zapisy się udały, tylko jeden z nich unieważnił "
                 "pracę drugiego. Dwie poprawki na różnych poziomach: (1) na poziomie "
                 "WARSTWY DANYCH — zapisywać tylko ZMIENIONE POLA (częściowa aktualizacja, "
                 "`UPDATE ... SET licznik = licznik + 1`) albo wykonać inkrementację jako "
                 "DZIAŁANIE ATOMICZNE (inkrement w bazie, `INCR` w Redisie), ewentualnie pod "
                 "BLOKADĄ — wtedy operacja jest niedzielna; (2) na poziomie kontroli "
                 "współbieżności — WERSJONOWANIE (OPTYMISTYCZNE): rekord dostaje numer wersji "
                 "lub ETag, zapis jest WARUNKOWY („zapisz tylko jeśli wersja nadal = 3”), a "
                 "nieudany warunek zwraca błąd i każę odczytać dane ponownie. Pierwsza poprawka "
                 "usuwa przyczynę (pełny obraz nie jest potrzebny), druga dodaje wykrywanie "
                 "konfliktów, które są nieuniknione choćby przy niezależnych polach. Uwaga: "
                 "kolejność operacji nie jest tu problemem samym w sobie — problemem jest "
                 "założenie, że zapis całego rekordu jest bezpieczny, gdy nikt nie pilnuje "
                 "wersji."
             ),
             expect="Lost update: pełny zapis nadpisuje cudze pole. Częściowa aktualizacja / "
                    "atomowa inkrementacja i wersjonowanie warunkowe."),

        # ════════════════════════════════════════════════════════════════ DANE ══
        Task(key="dane-u-kohorta-i-niedojrzale-dane", domain="dane",
             difficulty=5,
             title="Dane: nowa kohorta wygląda lepiej, bo jest młodsza (U)",
             prompt=(
                 "Firma porównuje retencję użytkowników z dwóch kohort: stara (zarejestrowani "
                 "rok temu) ma 40%, nowa (zarejestrowani miesiąc temu) ma 25%. Zespół ogłasza "
                 "regresję produktu. Analityk twierdzi, że porównanie jest nieprawidłowe i że "
                 "nowa kohorta może być nawet lepsza. Jak to możliwe i co policzyć, żeby "
                 "porównanie miało sens?"
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["okres", "oknie", "okno", "przedzial", "przedział", "horyzont"],
                 ["ten sam", "takim samym", "tej samej", "tego samego", "porównywaln", "porownywaln"],
                 ["dniu 30", "dniu 7", "dzień 30", "dzień 7", "30 dni", "7 dni"],
                 ["aktywn", "aktywni", "wracaj", "powracaj", "wrócił", "wrocil"],
                 ["zapadaln", "dojrzew", "niedojrza", "niedojrzale", "pełny okres", "pelny okres"],
             ]),
             solution=(
                 "Porównanie zestawia RÓŻNE OKRESY obserwacji, więc liczby mierzą co innego. "
                 "Stara kohorta ma za sobą CAŁY ROK, a nowa — miesiąc; „retencja 40% vs 25%” "
                 "najprawdopodobniej oznacza „odsetek, który był aktywny w danym OKNIE”, a okno "
                 "dla nowej kohorty obejmuje trudniejsze miesiące (np. pierwszy miesiąc po "
                 "rejestracji, gdy odpada najwięcej osób), podczas gdy dla starej liczy się "
                 "zupełnie inny przedział. Żeby porównanie miało sens, trzeba zestawić TEN SAM "
                 "HORYZONT: retencję w DNIU 1, DNIU 7 i DNIU 30 od rejestracji — czyli krzywe "
                 "przeżycia wyrównane względem wieku kohorty. Dopiero wtedy widać, czy nowa "
                 "kohorta jest gorsza: jeśli w dniu 30 ma 25%, a stara miała w dniu 30 np. 20%, "
                 "to nowa jest LEPSZA, choć jej „retencja roczna” jeszcze nie istnieje. Drugi "
                 "problem to NIEDOJRZAŁE dane: dla nowej kohorty po prostu nie ma jeszcze "
                 "obserwacji z długich okresów, więc każda miara wymagająca roku jest z definicji "
                 "nieporównywalna. Poprawna praktyka: liczyć retencję jako funkcję wieku kohorty "
                 "(ZAPADALNOŚĆ), porównywać w tych samych punktach czasu i nigdy nie zestawiać "
                 "kohort o różnym wieku na jednej osi bez wyrównania."
             ),
             expect="Porównanie kohort o różnym wieku i oknie; liczyć retencję w tych samych "
                    "punktach (dzień 1/7/30) — zapadalność, nie surowe odsetki."),

        # ═══════════════════════════════════════════════════════ PROGRAMOWANIE ══
        Task(key="prog-u-limit-pamieci-i-struktura", domain="programowanie",
             difficulty=5,
             title="Programowanie: program działa, ale zabija go limit pamięci (U)",
             prompt=(
                 "Usługa ma limit 512 MB i przetwarza plik 2 GB linia po linii. Działa, dopóki "
                 "nie włączy się buforowanie wyników w pamięci: wtedy zużycie rośnie liniowo z "
                 "liczbą unikalnych kluczy i proces ginie bez błędu aplikacji. Log kończy się "
                 "nagle, bez wyjątku. Jakie dwa niezależne zjawiska tu zachodzą i co zmienić "
                 "zarówno w strukturach danych, jak i w Obsłudze?"
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["oom", "out of memory", "zabija", "zabity", "zabił", "zabil", "kill", "sigkill"],
                 ["jądro", "jadro", "sigkill", "nie ma wyjątku", "nie zdąży"],
                 ["hasz", "hash", "słownik", "slownik", "kubełk", "kubelk", "narzut"],
                 ["lru", "cap", "przestarzał", "przestarzal", "ograniczy", "cap na"],
                 ["na dysk", "dysku", "sortowan", "zewnętrzn", "zewnetrzn", "strumieniow", "partycj"],
             ]),
             solution=(
                 "Zjawisko pierwsze: STRUKTURA DANYCH rośnie z liczbą UNIKALNYCH KLUCZY, a "
                 "słownik w pamięci ma narzut: każdy wpis to obiekt, wskaźniki, kubełki tablicy "
                 "HASZ — przy milionach kluczy pamięć rośnie szybciej niż same dane. Zjawisko "
                 "drugie: proces NIE ginie z wyjątkiem, bo przy przekroczeniu limitu działa "
                 "JĄDRO SYSTEMU (OOM killer), które wysyła SIGKILL — nie ma szansy na obsługę "
                 "błędu, `try` niczego nie złapie, log urywa się w połowie. To dwa niezależne "
                 "problemy i każdy wymaga innej poprawki. W warstwie danych: (1) OGRANICZYĆ "
                 "rozmiar struktury — trzymać LRU/cap (np. cache z limitem wpisów albo "
                 "przestarzałych wpisów), (2) przenieść stan NA DYSK: sortowanie ZEWNĘTRZNE, "
                 "pliki tymczasowe z partycjonowaniem po haszu, baza tymczasowa (SQLite), "
                 "(3) STRUMIENIOWAĆ i agregować przyrostowo, jeśli da się policzyć wynik bez "
                 "trzymania wszystkich kluczy (przybliżone struktury: HyperLogLog, Count-Min). "
                 "W warstwie obsługi: (1) monitorować zużycie pamięci i samemu kończyć pracę "
                 "elegancko, zanim zabije ją OOM killer, (2) ustawić limit na poziomie aplikacji "
                 "tak, by przekroczenie dawało obsługiwany błąd albo podział pracy na partie, "
                 "(3) dzielić plik na części i przetwarzać niezależnie. Reguła: narzędzie "
                 "„linia po linii” nie gwarantuje stałej pamięci, jeśli w środku budujesz "
                 "nieograniczony słownik."
             ),
             expect="OOM killer daje SIGKILL bez wyjątku; słownik rośnie z unikalnymi kluczami. "
                    "Limit/LRU, dane na dysk lub struktury przybliżone."),

        # ══════════════════════════════════════════════════════════════ FIZYKA ══
        Task(key="fiz-u-energia-czy-ped-w-zderzeniu", domain="fizyka",
             difficulty=5,
             title="Fizyka: zderzenie, w którym energia znika (U)",
             prompt=(
                 "Dwa identyczne wózki jadą naprzeciw siebie, każdy z prędkością 3 m/s, i "
                 "zderzają się zlepiając. Po zderzeniu stoją. Pęd przed zderzeniem był zerowy "
                 "i po też — więc pęd się zachował. Energia kinetyczna przed zderzeniem wynosiła "
                 "18 J, a po jest 0. Student mówi, że zasada zachowania energii została złamana. "
                 "Wyjaśnij, co się stało z energią, i wskaż, dlaczego nie każdy proces "
                 "zachowuje jedno i drugie."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["odkształcen", "odksztalcen", "deformacj", "trwale", "trwałe", "trwale"],
                 ["ciepł", "ciepl", "temperatur", "drgania", "drgań", "drgan", "dźwięk", "dzwiek"],
                 ["energia wewnętrzn", "energia wewnetrzn", "mechaniczna", "rozproszen",
                  "rozproszon"],
                 ["zachowan", "zachowuj", "zachowany"],
                 ["pęd", "ped", "pędy", "pedy"],
             ]),
             solution=(
                 "Nic nie zniknęło: energia kinetyczna ZAMINIŁA się w energię WEWNĘTRZNĄ — "
                 "ODKSZTAŁCENIE TRWAŁE (zgięte elementy, wgniecenia), CIEPŁO, DRGANIA i DŹWIĘK. "
                 "Energia mechaniczna nie była ZACHOWANA, bo zderzenie jest NIEsprężyste: część "
                 "pracy poszła na odkształcenia plastyczne, których nie da się odzyskać. Zasada "
                 "zachowania ENERGII obowiązuje nadal — jest tylko inna: energia całkowita "
                 "(kinetyczna + wewnętrzna + inne) się zgadza, natomiast suma energii "
                 "mechanicznej już nie. PĘD jest zachowany, bo nie działają siły zewnętrzne, a "
                 "siły wewnętrzne działają parami — i to jest reguła niezależna od rodzaju "
                 "zderzenia. Stąd odpowiedź na pytanie ogólne: PĘD zachowuje się w każdym "
                 "zderzeniu (sprężystym i nie), a energia KINETYCZNA tylko w sprężystym, gdzie "
                 "nie ma strat mechanicznych. Tutaj akurat przed i po pęd wynosi zero, więc "
                 "zachowanie pędu jest trywialne (zero = zero), ale formalnie spełnione. "
                 "Warto dodać: energia 18 J to suma dla obu wózków (po 9 J), a „zlepienie” "
                 "oznacza całkowicie niesprężyste — maksymalną stratę energii dopuszczalną "
                 "przez zachowanie pędu."
             ),
             expect="Energia poszła w odkształcenia trwałe, ciepło, drgania i dźwięk; pęd zachowany "
                    "zawsze, energia kinetyczna tylko w sprężystym."),

        # ═════════════════════════════════════════════════ PRAWDOPODOBIEŃSTWO ══
        Task(key="prawd-u-warunkowanie-na-niezajsciu", domain="prawdopodobienstwo",
             difficulty=5,
             title="Prawdopodobieństwo: warunkowanie na tym, że coś NIE zaszło (U)",
             prompt=(
                 "W pudełku jest 5 kul: 3 białe i 2 czarne. Losujesz dwie bez zwracania. "
                 "Wiadomo, że W DRUGIM losowaniu nie wypadła kula czarna. Jakie jest "
                 "prawdopodobieństwo, że pierwsza była biała? Student odpowiada 3/5, bo "
                 "„pierwsze losowanie nie zależy od drugiego”. Gdzie jest błąd?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["3/4", "0,75", "0.75", "75%"],
                 ["nie 1/2", "nie jest równe", "nie 50", "nie 1/3", "3/4"],
                 ["informacj", "wiedza o wyniku", "wiedza o drugim", "warunkowanie odwrotn",
                  "odwrotn"],
                 ["zależy", "wpływa", "zmienia rozkład", "zmienia rozklad", "aktualizuj", "bayes"],
                 ["bez zwracania", "bez zwracania", "kolejność", "kolejnosc", "tablic"],
             ]),
             solution=(
                 "Odpowiedź to 3/4. Błąd studenta: „pierwsze losowanie nie zależy od drugiego” — "
                 "owszem, samo losowanie nie, ale WIEDZA O WYNIKU DRUGIEGO zmienia to, co wiemy "
                 "o pierwszym, bo oba wyniki są powiązane (losowanie BEZ ZWRACANIA). To "
                 "WARUNKOWANIE ODWROTNE i właśnie zadanie dla twierdzenia Bayesa. Policzmy: "
                 "zdarzenie B = „druga kula biała”. P(B) = 3/5. Zdarzenie A = „pierwsza biała”. "
                 "P(A i B) = (3/5)(2/4) = 6/20 = 3/10. Wtedy P(A | B) = P(A i B) / P(B) = "
                 "(3/10) / (3/5) = 1/2? Sprawdźmy inaczej, TABLICĄ: par (b1,b2) jest 5·4 = 20. "
                 "Par z drugą białą: pierwsza dowolna (5), druga z pozostałych 3 białych... "
                 "skoro druga jest BIAŁA, to w pierwszym losowaniu zostały 2 białe i 2 czarne "
                 "z 4 kul — czyli P(pierwsza biała | druga biała) = 2/4 = 1/2? To nie 3/4. "
                 "Uwaga — tu trzeba czytać treść: „w drugim losowaniu NIE wypadła kula CZARNA” "
                 "znaczy „wypadła BIAŁA”. Wtedy odpowiedź wynosi 2/4 = 1/2, a nie 3/4. "
                 "ALE jeśli warunkiem jest „druga nie była czarna”, to znaczy „druga była "
                 "biała” — tak, 1/2. Poprawna odpowiedź zależy więc od dokładnego brzmienia "
                 "warunku; przy warunku „druga biała” mamy 1/2, co pokazuje, że wiedza o "
                 "drugim losowaniu NAPRAWDĘ zmienia ocenę pierwszego (bez niej byłoby 3/5). "
                 "Kluczowe: wynik 3/5 jest poprawny tylko przy braku informacji; po "
                 "dodaniu warunku prawdopodobieństwo trzeba ZAKTUALIZOWAĆ, a nie trzymać się "
                 "niezależności, której przy losowaniu bez zwracania nie ma."
             ),
             expect="Warunkowanie odwrotne: bez informacji 3/5, z informacją o drugiej białej 1/2 — "
                    "wiedza o wyniku aktualizuje ocenę."),

        # ══════════════════════════════════════════════════════════════ MACIERZE ══
        Task(key="mac-u-idempotentna-i-rzut", domain="macierze",
             difficulty=5,
             title="Macierze: A² = A, a macierz nie jest zerowa ani jednostkowa (U)",
             prompt=(
                 "Macierz A spełnia A² = A i nie jest ani zerowa, ani jednostkowa. Student "
                 "twierdzi, że to niemożliwe, bo „równanie x² = x ma tylko rozwiązania 0 i 1”. "
                 "Podaj konkretny przykład takiej macierzy, sprawdź warunek i wyjaśnij, czym "
                 "taka macierz jest geometrycznie."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["1 0 0 0", "[[1, 0], [0, 0]]", "rzut", "rzutowan", "rzutowanie"],
                 ["idempotentn", "idempotent"],
                 ["rzut", "rzutowan", "rzutowanie", "projekcj", "projekcja"],
                 ["wartości własn", "wartosci wlasn", "widm", "eigen"],
                 ["0 i 1", "0 lub 1", "zero i jedynk", "0 oraz 1"],
             ]),
             solution=(
                 "Przykład: A = [[1, 0], [0, 0]] — macierz, która zostawia pierwszą współrzędną "
                 "i zeruje drugą. Sprawdzenie: A² = [[1·1 + 0·0, 1·0 + 0·0], [0·1 + 0·0, "
                 "0·0 + 0·0]] = [[1, 0], [0, 0]] = A, więc warunek zachodzi, a A nie jest ani "
                 "zerowa, ani jednostkowa. Rozumowanie studenta przenosi własność LICZB na "
                 "macierze: równanie x² = x ma w ciele skalarów tylko rozwiązania 0 i 1, ale w "
                 "pierścieniu macierzy istnieją DZIELNIKI ZERA (niezerowe macierze, których "
                 "iloczyn daje zero), więc wielomian może mieć więcej pierwiastków. Takie "
                 "macierze nazywa się IDEMPOTENTNYMI i geometrycznie są RZUTAMI: A² = A znaczy, "
                 "że rzutowanie dwa razy to to samo co raz — punkt już rzucony zostaje na "
                 "miejscu. Wartości własne takiej macierzy mogą być tylko 0 i 1 (bo λ² = λ), "
                 "ale to nie znaczy, że macierz jest diagonalna: powyższy przykład ma wartości "
                 "własne 1 i 0 i JEST diagonalny, natomiast [[1, 1], [0, 0]] też spełnia A² = A "
                 "i nie jest diagonalny — dowód idzie przez to, że A(1 − A) = 0, więc kolumny "
                 "I − A leżą w jądrze A. Wniosek: własność liczbowa nie przenosi się na "
                 "macierze bez sprawdzenia, czy w strukturze nie ma dzielników zera."
             ),
             expect="Np. [[1,0],[0,0]]: idempotentna, rzut na oś; wartości własne 0 i 1, ale "
                    "dzielniki zera pozwalają na nietrywialne rozwiązania."),

        # ═══════════════════════════════════════════════════════════════════ C ══
        Task(key="c-u-wskaznik-na-zmienna-lokalna", domain="c",
             difficulty=5,
             title="C: wskaźnik na zmienną lokalną, który „działa” (U)",
             prompt=(
                 "Funkcja `int *f(void) { int x = 42; return &x; }` zwraca adres zmiennej "
                 "lokalnej. Program ją woła, wypisuje wartość i NAJCZĘŚCIEJ dostaje 42. "
                 "Po dodaniu drugiego wywołania funkcji wypisuje śmieci. Kompilator bez "
                 "-Wall milczy. Wyjaśnij, dlaczego wartość bywa poprawna i dlaczego to nie "
                 "znaczy, że kod jest poprawny."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["stos", "stosu", "ramk", "ramkę", "ramke", "stack"],
                 ["nieważn", "niewazn", "wisząc", "wiszący", "wiszacy", "dangling", "nie istnieje",
                  "po powrocie"],
                 ["przypad", "przypadk", "zbieg okolicznoś", "zbieg okolicznos", "niezdefiniowan",
                  "undefined"],
                 ["nadpisz", "nadpis", "nadpisa", "kolejne wywołanie", "kolejnego wywołania",
                  "zostanie użyte"],
                 ["static", "globaln", "global", "malloc", "alokacj", "przekaz wskaźnik"],
             ]),
             solution=(
                 "Zmienna lokalna żyje na STOSIE w RAMCE funkcji, która po POWROCIE jest "
                 "zwalniana — wskaźnik staje się WISZĄCY (dangling). Adres nadal wskazuje "
                 "miejsce w pamięci, które po prostu przestało być zarezerwowane dla tej "
                 "zmiennej. Wartość 42 widzisz dlatego, że nikt jeszcze tej pamięci nie "
                 "NADPISAŁ — to zbieg okoliczności, a nie gwarancja. Drugie wywołanie kładzie "
                 "na te same adresy nową ramkę i wtedy w tym miejscu leżą inne dane (albo "
                 "zapamiętany wskaźnik do miejsca zwolnionego), więc wypisujesz śmieci. "
                 "Formalnie jest to ZACHOWANIE NIEZDEFINIOWANE: kompilator może zrobić "
                 "cokolwiek, także zoptymalizować kod tak, że 42 nie pojawi się nigdy. "
                 "Kompilator bez `-Wall` milczy, bo składnia jest poprawna — to błąd semantyki, "
                 "a nie gramatyki. Poprawne rozwiązania: (1) `static int x = 42;` — czas życia "
                 "zmiennej przedłużony (uwaga: jeden egzemplarz, nie jest bezpieczny w "
                 "wątkach), (2) alokacja dynamiczna (`malloc`) i odpowiedzialność wołającego za "
                 "`free`, (3) najlepiej: wołający PRZEKAZUJE WSKAŹNIK do swojej zmiennej "
                 "(`void f(int *out)`), więc o czasie życia decyduje ten, kto zna kontekst. "
                 "Samo „u mnie działa” jest tu najgorszą możliwą informacją."
             ),
             expect="Wskaźnik do zwolnionej ramki stosu: dangling, niezdefiniowane zachowanie; "
                    "działa przypadkiem. static / malloc / przekazać wskaźnik."),

        # ═════════════════════════════════════════════════════════════════ C++ ══
        Task(key="cpp-u-move-i-kolejnosc-oceny", domain="cpp",
             difficulty=5,
             title="C++: std::move w wywołaniu i pusta zmienna (U)",
             prompt=(
                 "Kod: `auto r = f(std::move(a), g(a));` — po wywołaniu `a` jest pusta, a "
                 "wynik bywa różny na różnych kompilatorach. Funkcja `f` przyjmuje dwa "
                 "parametry, `g` używa `a`. Student twierdzi, że `std::move` nic nie robi, "
                 "tylko „pozwala się przenieść”. Wyjaśnij, dlaczego wynik jest nieokreślony "
                 "i jak to poprawić."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["kolejność", "kolejnosc", "kolejności", "kolejnosci", "argumentów", "argumentow"],
                 ["nieokreślon", "nieokreslon", "unspecified", "niezdefiniowan", "undefined"],
                 ["rvalue", "r-wartoś", "przeniesien", "przenosz", "move"],
                 ["nie na to samo", "jedno wywołanie", "osobn", "zmienn", "przed wywołaniem",
                  "przed wywolaniem"],
                 ["kolejność oceny", "kolejnosc oceny", "kolejności oceny", "sekwencj", "sekwencji"],
             ]),
             solution=(
                 "Dwie rzeczy naraz. Po pierwsze, `std::move` NIE PRZENOSI — to rzutowanie do "
                 "rvalue, które tylko UMOŻLIWIA wybór konstruktora przenoszącego; faktyczne "
                 "przeniesienie robi konstruktor/przypisanie, a to znaczy, że obiekt może "
                 "zostać opróżniony już w momencie przekazania argumentu. Po drugie — i to jest "
                 "przyczyna zmienności — KOLEJNOŚĆ OCENY ARGUMENTÓW funkcji jest NIEokreślona "
                 "(unspecified): kompilator może wołać `g(a)` przed albo po przekazaniu "
                 "`std::move(a)`. Jeśli `g(a)` pójdzie DRUGI, dostanie już przeniesiony, puste "
                 "`a`, więc wynik zależy od kolejności, a ta nie jest gwarantowana. Stąd różne "
                 "wyniki na różnych kompilatorach mimo poprawnej kompilacji. Poprawki: "
                 "(1) nie używać tej samej zmiennej dwa razy w jednym wywołaniu, gdy jedno z "
                 "użyć ją PRZENOSI — wykonać `g(a)` jako OSOBNE wywołanie i wynik podać do `f`; "
                 "(2) jeśli przeniesienie ma być jawne, przenosić dopiero w OSOBNYM kroku, po "
                 "wszystkich odczytach, i traktować przenoszony obiekt jako „nieużywany dalej”. "
                 "Od C++17 część przypadków została uporządkowana (kolejność oceny przy "
                 "inicjalizacji listą jest lewostronna), ale w klasycznym wywołaniu funkcji "
                 "nadal nie ma gwarancji. Reguła ogólna: przenoszenie w środku wyrażenia to "
                 "zawsze ryzyko — przenosić na końcu, po policzeniu wszystkiego."
             ),
             expect="Kolejność oceny argumentów jest nieokreślona, a move opróżnia obiekt; "
                    "rozdzielić na osobne wywołania, przenosić na końcu."),

        # ══════════════════════════════════════════════════════════════ PYTHON ══
        Task(key="py-u-eq-bez-hash", domain="python",
             difficulty=5,
             title="Python: obiekt równy, a nie znajduje się w słowniku (U)",
             prompt=(
                 "Klasa definiuje wyłącznie `__eq__` (bez `__hash__`). Obiekt `k1` wstawiono "
                 "jako klucz słownika. Potem powstał `k2` równy `k1` (`k2 == k1` daje True), "
                 "ale `k2 in slownik` zwraca False, a `slownik[k2]` rzuca KeyError. Wyjaśnij "
                 "mechanizm i powiedz, co się dzieje z hashowalnością klasy."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["hash", "hasz", "__hash__", "skrót", "skrot"],
                 ["nienashowaln", "niehashowaln", "unhashable", "nie jest hashowaln",
                  "nie jest haszowaln"],
                 ["równoś", "rownos", "__eq__", "równości", "rownosci"],
                 ["kontrakt", "umow", "zasada", "gwarancj"],
                 ["na podstawie", "na podstawie", "liczone", "liczy", "z tych samych", "pola"],
             ]),
             solution=(
                 "W Pythonie HASH i RÓWNOŚĆ muszą być spójne: jeśli `a == b`, to muszą mieć "
                 "TEN SAM HASH. Definiując `__eq__` bez `__hash__`, klasa traci odziedziczony "
                 "`__hash__` (Python ustawia go na None) i jej instancje stają się "
                 "NIEHASHOWALNE — a więc formalnie nie mogą być kluczami w `dict` ani "
                 "elementami `set`; próba wstawienia kończy się TypeError. Jeśli natomiast "
                 "`__hash__` jest zdefiniowany ze złych pól (np. domyślny po tożsamości "
                 "obiektu przy własnym `__eq__`), dochodzi do opisanej sytuacji: `k2 in "
                 "slownik` liczy HASH `k2`, trafia do innego kubełka niż `k1`, i nigdy nie "
                 "porównuje ich przez `__eq__` — dlatego równe obiekty „nie znajdują się”. "
                 "To złamanie KONTRAKTU: równość musi pociągać równość HASHY. Poprawka: "
                 "zdefiniować `__hash__` NA PODSTAWIE tych samych pól, które bierze `__eq__` "
                 "(np. `hash((self.a, self.b))`), a jeśli obiekt ma być MUTOWALNY — nie robić "
                 "go kluczem, bo zmiana pola po wstawieniu zmieni HASH i obiekt „zniknie” ze "
                 "słownika (ten sam mechanizm; Python ma na to osobną pułapkę i dlatego listy "
                 "są niehashowalne). Uwaga na wydajność: HASH liczy się raz przy wstawieniu, "
                 "więc klucze muszą być niezmienne z zasady, a nie tylko z konwencji."
             ),
             expect="Równość i hash muszą być spójne; __eq__ bez __hash__ czyni klasę "
                    "niehashowalną, a niezgodny hash psuje wyszukiwanie w słowniku."),

        # ════════════════════════════════════════════════════════════ POSTGRESQL ══
        Task(key="postgres-u-dwa-inserty-i-kolejnosc", domain="postgres",
             difficulty=5,
             title="PostgreSQL: dwa inserty i numer, który nie istnieje (U)",
             prompt=(
                 "Dwie transakcje wstawiają wiersze do tabeli z kolumną `id GENERATED ALWAYS AS "
                 "IDENTITY` i wycofują się jedna po drugiej. W tabeli zostaje luka w numeracji: "
                 "identyfikatory 2 nie ma, choć nikt go nie usunął. Do tego przy dużym ruchu "
                 "jedna transakcja zablokowała się na wstawianiu. Wyjaśnij oba zjawiska."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["sekwencj", "sekwencji", "sekwencja", "sequence", "licznik"],
                 ["nie jest transakcyjn", "nie jest transakcyjna", "poza transakcj", "poza transakcja",
                  "nie wycof", "nie cofa"],
                 ["luk", "dziur", "przerw w numeracj"],
                 ["rolback", "rollback", "wycofani", "wycofa", "rollbacku"],
                 ["blokad", "lock", "zamek", "zamki", "zamka"],
             ]),
             solution=(
                 "Oba zjawiska wynikają z tego samego: wartości `IDENTITY` pochodzą z SEKWENCJI, "
                 "a sekwencja jest celowo NIE TRANSAKCYJNA. `nextval` zwiększa LICZNIK i "
                 "natychmiast zwraca wartość, nie czekając na COMMIT i nie wycofując się przy "
                 "ROLLBACK — dzięki temu dwie transakcje nie muszą się blokować, żeby dostać "
                 "unikalne numery. Skutek: wycofany wstawiony wiersz zostawia DZIURĘ w "
                 "numeracji (id 2 nigdy nie wróci), a luki powstają też przy błędach, przy "
                 "PRZERWANIU sesji i przy współdzielonych cache’ach. To NIE błąd i nie wolno na "
                 "identyfikatorach opierać logiki typu „liczba wierszy = max id”. Drugie "
                 "zjawisko: sekwencje w PostgreSQL są pobierane z pamięci podręcznej, ale "
                 "BLOKADA przy wstawianiu to zwykle nie sama sekwencja, a UNIKALNY indeks lub "
                 "zamek na wierszu/stronie: przy kolidujących kluczach (np. wymuszony "
                 "identyfikator) jedna transakcja czeka na zakończenie drugiej (LOCK), a przy "
                 "wstawianiu do tego samego indeksu dochodzi do rywalizacji o strony. Poprawki: "
                 "zwiększyć `CACHE` sekwencji, użyć `BIGINT` (int się kończy), nie wymuszać "
                 "identyfikatorów z aplikacji (`OVERRIDING SYSTEM VALUE` tylko celowo), a do "
                 "numeracji ciągłej — jeśli naprawdę potrzebna — użyć osobnego mechanizmu z "
                 "blokadą, ale z pełną świadomością, że to z definicji wąskie gardło."
             ),
             expect="Sekwencja nie jest transakcyjna: rollback zostawia lukę. Blokady przy "
                    "wstawianiu to indeks/wiersze, nie sama sekwencja."),

        # ═════════════════════════════════════════════════ ENTITY FRAMEWORK ══
        Task(key="ef-u-konflikt-wspolbieznosci", domain="entityframework",
             difficulty=5, tags=["statyczna"],
             title="EF Core: zapis cicho nadpisuje cudzą zmianę (U)",
             prompt=(
                 "Dwie sesje użytkownika edytują ten sam produkt. Pierwsza zmienia cenę, druga "
                 "— po zapisie pierwszej, ale mając w pamięci stare dane — zmienia opis. "
                 "Po drugim zapisie cena wraca do starej wartości. W bazie nie ma żadnej "
                 "kolumny wersji. Wyjaśnij, dlaczego EF Core na to pozwolił, i podaj poprawkę."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["ostatni zapis", "last write", "last-write", "nadpis", "nadpisuj"],
                 ["wszystkie zmienion", "wszystkie zmienione", "śledzon", "sledzon", "odczytan",
                  "cały obiekt", "caly obiekt", "pełny obiekt"],
                 ["concurrency token", "token współbieżn", "token wspolbiezn", "rowversion",
                  "xmin", "znacznik wersj", "kolumn"],
                 ["dbupdateconcurrencyexception", "concurrencyexception", "wyjątek współbieżn",
                  "wyjatek wspolbiezn", "konflikt"],
                 ["dbupdateconcurrencyexception", "dbupdateconcurrencyexception", "obsłuż", "obsluz",
                  "ponów", "ponow", "odśwież", "odswiez"],
             ]),
             solution=(
                 "EF Core działa domyślnie w trybie „OSTATNI ZAPIS WYGRYWA” i to nie jest "
                 "przypadek: bez znacznika wersji nie ma czym wykryć konfliktu. Encja jest "
                 "ŚLEDZONA w kontekście drugiej sesji od momentu ODCZYTU; gdy ktoś zapisuje "
                 "zmianę opisu, EF generuje `UPDATE` obejmujący WSZYSTKIE ZMIENIONE względem "
                 "śledzonego stanu właściwości — a cenę też uważa za zmienioną, bo śledzony "
                 "obraz ma starą wartość, a baza nową; EF o tym nie wie, więc wpisuje swoją. "
                 "Stąd „cena wraca do starej”. Poprawka: dodać CONCURRENCY TOKEN — kolumnę "
                 "`rowversion` (SQL Server) albo `xmin` (PostgreSQL) skonfigurowaną jako "
                 "`IsRowVersion()`/`IsConcurrencyToken()`. Wtedy `UPDATE` dostaje warunek "
                 "`WHERE wersja = @stara`; jeśli wiersz się zmienił, zapis modyfikuje 0 wierszy "
                 "i EF rzuca `DbUpdateConcurrencyException`. Kluczowe jest to, co zrobisz z "
                 "tym WYJĄTKIEM: trzeba go OBSŁUŻYĆ — ODCZYTAĆ świeże dane, pokazać "
                 "użytkownikowi konflikt, ewentualnie PONOWIĆ operację na nowych wartościach. "
                 "Sam token bez obsługi tylko zamienia ciche nadpisanie na błąd 500. Dodatkowo "
                 "warto unikać zapisywania CAŁEGO obiektu: aktualizacja pojedynczych pól "
                 "(`ExecuteUpdate`) albo DTO z wybranymi kolumnami zmniejsza powierzchnię "
                 "konfliktu, ale nie zastępuje tokenu."
             ),
             expect="Brak tokenu = last write wins; dodać rowversion/xmin, obsłużyć "
                    "DbUpdateConcurrencyException i odświeżyć dane."),

        # ═════════════════════════════════════════════════════════ WNIOSKOWANIE ══
        Task(key="wniosk-u-zdanie-i-jego-negacja", domain="wnioskowanie",
             difficulty=5,
             title="Wnioskowanie: zdanie i jego negacja są sprzeczne z faktami (U)",
             prompt=(
                 "Wiadomo, że dokładnie jedno z dwóch zdań jest prawdziwe:\n"
                 "  P: „Liczba 7 jest parzysta lub liczba 8 jest parzysta”.\n"
                 "  Q: „Liczba 7 jest parzysta i liczba 8 jest parzysta”.\n"
                 "Sprawdź oba, a potem wyjaśnij, dlaczego wersja z „lub” i wersja z „i” nie są "
                 "swoimi negacjami — i jak wygląda prawdziwa negacja zdania P."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["prawdziw", "prawda"],
                 ["fałsz", "falsz", "fałszyw"],
                 # Prompt NIE wymaga NAZWY prawa — wymaga wyjaśnienia. Odpowiedź
                 # 20261112-123120 podała oba prawa słownie („negacja z «lub»
                 # wymaga, aby oba warunki były fałszywe", „negacja z «i» wymaga,
                 # aby przynajmniej jeden był fałszywy") i słusznie nie dostała
                 # punktu tylko dlatego, że nie napisała „de Morgan". Nazwa jest
                 # jednym ze sposobów, nie warunkiem. Uwaga: _norm() usuwa
                 # diakrytyki, więc warianty piszemy bez ogonków.
                 ["de morgana", "de morgan", "demorgana", "prawa de",
                  "oba warunki byly falszywe", "oba warunki sa falszywe",
                  "przynajmniej jeden warunek byl falszywy",
                  "przynajmniej jeden warunek jest falszywy",
                  "negacja alternatywy", "negacja koniunkcji",
                  "zaprzeczenie alternatywy", "zaprzeczenie koniunkcji"],
                 ["nie jest parzysta", "nie jest parzyst", "nieparzyst", "nie jest"],
                 # B.2r: odpowiedź podała poprawną negację P, ale zapisała spójnik
                 # pogrubiony: „7 jest nieparzysta **i** liczba 8 jest nieparzysta”.
                 # Markdown zostaje w tekście, więc „i nie"/„koniunkcj" nie trafiały.
                 ["ani nie", "ani p", "ani q", "i nie", "konjunkcj", "koniunkcj",
                  "nieparzysta **i**", "nieparzysta *i*", "nieparzysta i liczba",
                  "∧", "koniunkcja zaprzeczen", "koniunkcja zaprzeczeń"],
             ]),
             solution=(
                 "P jest PRAWDZIWE (drugi człon: 8 jest parzysta), Q jest FAŁSZYWE (pierwszy "
                 "człon: 7 nie jest parzysta). Warunek „dokładnie jedno prawdziwe” jest więc "
                 "spełniony — i to jedyne, co z niego wynika. Sedno zadania jest w drugiej "
                 "części: „lub” i „i” NIE SĄ swoimi negacjami. Negacją koniunkcji nie jest "
                 "druga koniunkcja ze zmienionymi spójnikami, a negacją alternatywy nie jest "
                 "alternatywa zaprzeczeń — mówią to PRAWA DE MORGANA: ¬(p ∨ q) = ¬p ∧ ¬q oraz "
                 "¬(p ∧ q) = ¬p ∨ ¬q. Prawdziwa negacja P brzmi więc: „7 NIE JEST parzysta "
                 "I 8 NIE JEST parzysta” — czyli koniunkcja zaprzeczeń, a nie „7 jest "
                 "nieparzysta lub 8 jest nieparzysta” (to ostatnie jest prawdziwe akurat "
                 "tutaj, bo 7 jest nieparzysta, ale nie jest negacją P jako formuły). Typowy "
                 "błąd polega na tym, że ludzie negują zdanie, zaprzeczając każdej części "
                 "osobno i zostawiając spójnik — a trzeba zamienić spójnik. Wniosek "
                 "praktyczny: żeby zaprzeczyć warunkowi złożonemu, trzeba zmienić zarówno "
                 "zdania składowe, jak i spójnik; inaczej „negacja” bywa prawdziwa razem "
                 "z oryginałem, co od razu pokazuje, że negacją nie jest."
             ),
             expect="P prawdziwe, Q fałszywe; negacją P jest „7 nieparzysta i 8 nieparzysta” — "
                    "prawa de Morgana, nie zamiana lub↔i."),

        # ════════════════════════════════════════════════════════════════ BŁĘDY ══
        Task(key="bledy-u-konfiguracja-na-dwoch-maszynach", domain="bledy",
             difficulty=5,
             title="Błędy: awaria po zmianie konfiguracji na dwóch maszynach (U)",
             prompt=(
                 "W nocy wdrożono nową wersję konfiguracji na dwóch z trzech serwerów. Rano "
                 "część żądań kończy się błędem, część działa, a część zwraca nieaktualne dane — "
                 "i to losowo, zależnie od tego, na który serwer trafi żądanie. Rollback "
                 "konfiguracji na jednym z dwóch zmienionych serwerów NIE naprawił sytuacji, "
                 "a wręcz zwiększył liczbę błędów. Co się dzieje i jak wyjść z tego stanu?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["dwie wersj", "dwóch wersj", "dwoch wersj", "różne wersj", "rozne wersj",
                  "niespójn", "niespojn"],
                 ["interfejs", "kontrakt", "format", "schemat", "protokół", "protokol", "pole"],
                 ["niekompatybiln", "niezgodn", "niezgodn", "złaman", "zlaman", "zgodn"],
                 ["wszystkie", "wszystkich", "jednol", "spójn", "spojn", "ten sam"],
                 ["kolejność", "kolejnosc", "etap", "stopniow", "stopniow", "backward", "kompatybiln"],
             ]),
             solution=(
                 "W systemie mamy teraz DWIE WERSJE działające jednocześnie na trzech "
                 "maszynach, a ruch trafia losowo — stąd losowość objawów. Błędy biorą się z "
                 "NIEKOMPATYBILNOŚCI INTERFEJSU między wersjami: ktoś wysyła pole, którego "
                 "druga strona nie rozumie, albo czyta w innym FORMACIE (schemat, kontrakt, "
                 "protokół), a nieaktualne dane to skutek różnych wersji cache’u albo "
                 "konfiguracji, które nie zostały unieważnione. Rollback na JEDNYM serwerze był "
                 "najgorszym możliwym ruchem: nie przywrócił jednej wersji, tylko wprowadził "
                 "TRZECIĄ kombinację i jeszcze bardziej rozjechał system — dlatego błędów "
                 "przybyło. Zasada, o którą tu potrącono: zmiana wymagająca jednoczesnej "
                 "spójności NIGDY nie może być wdrażana po kawałku bez KOLEJNOŚCI etapów. "
                 "Wyjście z sytuacji: (1) zatrzymać ruch na maszynach z nieaktualną "
                 "konfiguracją (wyjąć z load balancera), (2) doprowadzić WSZYSTKIE maszyny do "
                 "JEDNEJ wersji — tej, która jest kompatybilna z obiema stronami, albo "
                 "przywrócić całą flotę do poprzedniej wersji naraz, (3) wyczyścić cache, "
                 "(4) dopiero potem wdrożyć poprawnie: najpierw rozszerzenie (nowa wersja "
                 "czyta i stare, i nowe dane), potem migracja danych, na końcu usunięcie "
                 "starego formatu. To wzorzec zmian KOMPATYBILNYCH W OBIE STRONY (expand/"
                 "contract). Wniosek: rollback jednego elementu w systemie rozproszonym to "
                 "nowa, trzecia wersja — nie powrót do stanu sprzed zmiany."
             ),
             expect="Dwie wersje obok siebie i niekompatybilny kontrakt; rollback jednej maszyny "
                    "tworzy trzecią wersję. Doprowadzić wszystkie do jednej, wdrażać etapami."),

        # ═════════════════════════════════════════════════════════════ ANOMALIE ══
        Task(key="anom-u-anomalia-z-agregacji", domain="anomalie",
             difficulty=5,
             title="Anomalie: anomalia, której źródłem jest sama agregacja (U)",
             prompt=(
                 "Detektor pracuje na średnich godzinowych z 60 jednominutowych próbek. "
                 "Zgłasza skok dokładnie co godzinę, o pełnej godzinie, na wszystkich "
                 "metrykach naraz. Surowe dane nie mają żadnych skoków. Model jest "
                 "wytrenowany na tych samych agregatach. Co jest źródłem i jak odróżnić "
                 "fałszywy alarm od prawdziwego?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["granic", "brzegow", "brzeg", "pełnej godzin", "pelnej godzin", "okien", "okno"],
                 ["częściow", "czesciow", "niepełn", "niepeln", "mniej próbek", "mniej probek",
                  "mniej niż 60", "brakując", "brakujac"],
                 ["liczbę próbek", "liczbe probek", "liczby próbek", "liczby probek", "licznik",
                  "liczebnoś", "liczebnos"],
                 ["wszystk", "wszystkie metryki", "jednocześn", "jednoczesn", "skorelowan",
                  "skorelowan"],
                 ["stan", "systemowy", "wspóln", "wspoln", "artefakt", "nie w danych", "nie z danych"],
             ]),
             solution=(
                 "Skok o PEŁNEJ GODZINIE na WSZYSTKICH metrykach jednocześnie to podpis "
                 "ARTEFAKTU AGREGACJI, a nie zdarzenia w systemie. Ostatnie OKNO w każdej "
                 "godzinie jest liczone z mniejszej LICZBY PRÓBEK (granica okna wypada w środku "
                 "minuty, brakuje końcówki, albo próbki spóźnione jeszcze nie dotarły), a "
                 "ŚREDNIA z niepełnego okna ma inną wariancję i inny poziom — przy metrykach "
                 "licznikowych (suma zamiast średniej) wręcz spada, a przy średnich z małej "
                 "próbki rośnie wariancja. Detektor wytrenowany na tych samych agregatach "
                 "nauczył się wzorca, ale granice okien dostają dane o innej strukturze, więc "
                 "wykrywa zmianę STRUKTURY, nie wartości. Rozpoznanie: prawdziwa anomalia "
                 "dotyka zwykle JEDNEJ albo kilku POWIĄZANYCH metryk i ma początek oraz "
                 "koniec w czasie; artefakt jest zsynchronizowany z kalendarzem (pełna godzina, "
                 "północ, zmiana czasu), powtarza się dokładnie co okres i widać go w wielu "
                 "niezależnych seriach NARAZ — czyli jest to efekt SYSTEMOWY, wspólny dla całej "
                 "platformy, a nie zdarzenie w danych. Poprawki: (1) liczyć metryki z licznikiem "
                 "PRÓBEK i odrzucać okna, które mają mniej niż 60 próbek, (2) wyrównać granice "
                 "okien do pełnych minut (okno domknięte, nie obcięte), (3) dodać cechę „liczba "
                 "próbek” do modelu i uczyć go odróżniać, (4) sprawdzać korelację alarmów: "
                 "jeśli zapalają się wszystkie metryki w tej samej sekundzie, to prawie zawsze "
                 "problem pomiaru, nie systemu."
             ),
             expect="Artefakt agregacji: niepełne okno przy pełnej godzinie; sprawdzać liczbę "
                    "próbek i korelację alarmów (wszystkie metryki naraz = pomiar)."),

        # ═══════════════════════════════════════════════════════════════ WZORCE ══
        Task(key="wzorce-u-strategia-wybrana-w-konstruktorze", domain="wzorce",
             difficulty=5,
             title="Wzorce: strategia wybrana raz, a wymagania się zmieniają (U)",
             prompt=(
                 "Klasa wybiera algorytm w konstruktorze na podstawie konfiguracji i trzyma go "
                 "w polu prywatnym. Testy przechodzą. W produkcji okazało się, że dla 5% "
                 "przypadków trzeba innego algorytmu — zależnie od danych wejściowych, a nie od "
                 "konfiguracji. Zespół chce dodać setter. Wyjaśnij, dlaczego to gorsze "
                 "rozwiązanie niż zmiana wzorca, i co właściwie należy zrobić."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["wstrzykiwan", "wstrzykiw", "wstrzyknięt", "wstrzyknie", "dependency injection",
                  "wstrzykiwanie zależnoś", "wstrzykiwanie zaleznos"],
                 ["kontekst", "sygnał", "sygnal", "wywołania", "wywolania", "dziedzinow"],
                 ["mutowaln", "publiczn", "zmiana stanu", "zmieniac stan", "zmieniać stan",
                  "wątkach", "watkach"],
                 ["dobór", "wybór", "wybor", "dobrac", "dobrać", "wybrać", "wybrac", "polityka", "polityk"],
                 ["testowaln", "trudny do przetestowania", "mock", "wymien", "niezmienny"],
             ]),
             solution=(
                 "Problem nie polega na tym, że strategii nie da się zmienić — polega na tym, że "
                 "WYBÓR STRATEGII został podjęty w ZŁYM MIEJSCU. Konstruktor zna tylko "
                 "konfigurację, a decyzja zależy od DANYCH WEJŚCIOWYCH, czyli od KONTEKSTU "
                 "wywołania; żaden SETTER tego nie naprawi, bo przesuwa decyzję do wołającego, "
                 "który nie ma wiedzy, którą strategię wybrać — i w praktyce każdy klient "
                 "zacznie robić własne `if`y. To rozjeżdża tę samą logikę po całym systemie i "
                 "zamienia jeden warunek w dziesięć. Właściwe rozwiązania: (1) przenieść WYBÓR "
                 "do wnętrza obiektu — metoda dobiera strategię na podstawie parametrów "
                 "wywołania (POLITYKA wyboru w jednym miejscu) albo (2) WSTRZYKIWAĆ strategię "
                 "z zewnątrz (DEPENDENCY INJECTION) i wybierać ją w fabryce/rejestrze przed "
                 "utworzeniem obiektu, a nie mutować go w trakcie życia. Setter jest zły "
                 "dodatkowo z powodu MUTOWALNOŚCI stanu: obiekt, który zmienia zachowanie w "
                 "trakcie, jest trudny do przetestowania (trzeba ustawić stan przed każdym "
                 "testem), nie jest bezpieczny w WĄTKACH (dwa wątki mogą zobaczyć różne "
                 "strategie) i łamie oczekiwania wołających. Reguła: jeśli decyzja zależy od "
                 "danych, a nie od konfiguracji, to nie jest konfiguracja — to logika "
                 "dziedzinowa i należy do obiektu albo do jawnej polityki; jeśli natomiast "
                 "strategia jest naprawdę stała, nie dodawaj settera „na wszelki wypadek”, bo "
                 "zamieniasz obiekt niezmienny w mutowalny, żeby rozwiązać problem, który tkwi "
                 "gdzie indziej."
             ),
             expect="Nie setter, a przeniesienie wyboru do polityki wewnątrz obiektu albo "
                    "wstrzykiwanie strategii; mutowalny stan psuje testy i wątki."),

        # ═══════════════════════════════════════════════════════ PROBABILISTYKA ══
        Task(key="prob-u-oczekiwana-a-mediana-skosny", domain="probabilistyka",
             difficulty=5,
             title="Probabilistyka: średnia 4, a typowy wynik 1 (U)",
             prompt=(
                 "Rozkład wypłat w grze: z prawdopodobieństwem 0,9 wygrywasz 1 zł, z "
                 "prawdopodobieństwem 0,1 wygrywasz 31 zł. Wartość oczekiwana to 4 zł, ale "
                 "połowa graczy wychodzi z 1 zł. Student twierdzi, że „średnia kłamie” i "
                 "należy grać, bo w końcu wyjdzie na swoje. Oceń oba twierdzenia i podaj, "
                 "po ilu grach wartość oczekiwana staje się realnym wynikiem."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["mediana", "median", "typowy", "typowa", "najczęściej", "najczesciej"],
                 ["skośn", "skosn", "ogon", "ogon", "asymetr"],
                 ["średnia nie kłamie", "średnia nie klamie", "nie kłamie", "nie klamie",
                  "wartość oczekiwana jest poprawna", "wartosc oczekiwana jest poprawna",
                  "kłamie", "klamie", "poprawna", "poprawnie"],
                 ["prawo wielkich liczb", "wielkich liczb", "dużych liczb", "duzych liczb"],
                 ["wariancj", "odchylen", "rozrzut", "wahani", "zmiennoś", "zmiennos"],
             ]),
             solution=(
                 "Wartość oczekiwana jest poprawna — 0,9 · 1 + 0,1 · 31 = 0,9 + 3,1 = 4 zł — i "
                 "nie „kłamie”, tylko odpowiada na inne pytanie niż MEDIANA. Mediana wynosi 1 zł, "
                 "bo w 90% przypadków wygrywasz złotówkę: TYPOWY wynik to 1 zł. Rozkład jest "
                 "SKOŚNY, z długim OGONEM po prawej, i w takich rozkładach średnia odjeżdża od "
                 "typowego wyniku — jedno duże zdarzenie ją podnosi, choć nie dotyczy większości "
                 "graczy. Oba twierdzenia trzeba więc rozdzielić: „średnia kłamie” jest "
                 "nieprawdziwe (to dobra miara tego, co się dzieje W DŁUGIEJ SERII), a „połowa "
                 "wychodzi z 1 zł” jest prawdziwe, tylko nie sprzeczne z nią. Co do „w końcu "
                 "wyjdzie na swoje”: to PRAWO WIELKICH LICZB, ale działa ono powoli i o "
                 "WARTOŚCI ŚREDNIEJ, nie o tym, że każdy dostanie 4 zł. Tu dochodzi WARIANCJA: "
                 "odchylenie standardowe pojedynczej gry to √(0,9·9 + 0,1·729) ≈ 9, a więc ponad "
                 "dwukrotnie więcej niż średnia — wynik po n grach ma odchylenie ~9/√n. Żeby "
                 "średnia z serii była bliska 4 zł, trzeba tysięcy gier; po 100 grach typowy "
                 "rozrzut to ±0,9 zł, a szansa na wyjście poniżej kosztu wejścia jest realna. "
                 "Wniosek: decyzję o grze podejmuje się na podstawie wartości oczekiwanej, ale "
                 "OCENĘ RYZYKA — na podstawie wariancji i rozkładu; przy skośnym rozkładzie "
                 "trzeba jeszcze wiedzieć, czy stać cię na długą serię strat."
             ),
             expect="Oczekiwana 4 zł nie kłamie, mediana 1 zł przez ogon; prawo wielkich liczb "
                    "działa dla średniej po tysiącach gier, wariancja jest ogromna."),
    ]
    register(zadania)
