"""Etap 34 — część 2: czwarte zadanie V w osiemnastu dziedzinach.

Poziom V = `difficulty=4`. Etap 33 zostawił w tych dziedzinach po trzy zadania V;
etap 34 podnosi minimum do czterech.

Tematy nie powtarzają 312 istniejących zadań V:

  rozumowanie      — ludzie, którzy zawsze kłamią, i pytanie o prawdę
  kod              — ponawianie zadań w kolejce bez klucza idempotencji
  dane             — deduplikacja po adresie e-mail bez normalizacji
  programowanie    — limit czasu a gwarancja wykonania (timeout nie przerywa)
  fizyka           — opór zastępczy: szereg czy równolegle
  prawdopodob.     — próba bez zwracania a wzór na z zwracaniem
  macierze         — wektory własne macierzy osobliwej
  c                — dzielenie modulo dla liczb ujemnych
  cpp              — const a wskaźnik na element kontenera
  python           — kopiowanie obiektu a `copy.deepcopy`
  ml               — wyciek z przyszłości w cechach
  postgres         — transakcja nigdy nie kończy się bez jawnego zakończenia
  entityframework  — `ExecuteUpdate` a change tracker
  wnioskowanie     — prawo kontrapozycji w praktyce (regulamin)
  bledy            — komenda naprawcza działa na złym obiekcie
  anomalie         — outlier jednej metryki przy zależnych seriach
  wzorce           — Singleton w testach równoległych
  probabilistyka   — korelacja a wariancja sumy trzech zmiennych

Te same reguły, co w częściach 1: grupa `must_have` nie może trafiać w słowa
promptu, a rozwiązanie musi zawierać słowo z każdej grupy.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════ ROZUMOWANIE ══
        Task(key="rozum-v-kto-zawsze-klamie", domain="rozumowanie",
             difficulty=4,
             title="Rozumowanie: dwa plemiona i jedno pytanie (V)",
             prompt=(
                 "Mieszkańcy wyspy dzielą się na tych, którzy zawsze mówią prawdę, i tych, "
                 "którzy zawsze kłamią. Spotykasz dwóch. Pierwszy mówi: „Oboje jesteśmy z "
                 "kłamiących”. Co można wywnioskować o każdym z nich?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["nie może", "niemożliw", "niemozliw", "sprzecznoś", "sprzecznos"],
                 ["kłamie", "klamie", "kłamc", "klamc", "kłamc"],
                 ["prawdę", "prawde", "prawdomówn", "prawdomown"],
                 ["drugi", "drugim", "jego towarzysz", "jego towarzysz", "towarzysz"],
                 ["pierwszy", "pierwszym", "mówiący", "mowiacy", "wypowiadaj"],
             ]),
             solution=(
                 "Zdanie „oboje jesteśmy KŁAMIĄCY” nie może być prawdziwe, więc PIERWSZY nie "
                 "jest prawdomówny: gdyby mówił PRAWDĘ, prawdą byłoby, że sam należy do "
                 "kłamców — SPRZECZNOŚĆ. Wynika stąd, że pierwszy KŁAMIE, czyli jego zdanie "
                 "jest fałszywe; fałszem jest, że obaj są kłamcami, więc przynajmniej jeden "
                 "jest prawdomówny — a skoro pierwszy nie jest, to DRUGI mówi PRAWDĘ. Ale "
                 "uwaga: o drugim nie wiemy nic poza tym, że w tej chwili jego status nie "
                 "został wypowiedziany — w klasycznej zagadce przyjmujemy, że to wystarcza, "
                 "bo zdanie pierwszego obejmowało obu. Rezultat: pierwszy kłamie, DRUGI jest "
                 "prawdomówny. Klucz do zagadki: sprawdzaj, czy wypowiedź może być prawdziwa "
                 "PRZY ZAŁOŻENIU, że mówiący mówi prawdę — jeśli nie może, mówiący MUSI kłamać. "
                 "Ten jeden test rozwiązuje większość zadań tego typu, bez zgadywania."
             ),
             expect="Pierwszy kłamie (jego zdanie nie może być prawdziwe), więc drugi mówi "
                    "prawdę — przynajmniej jeden z nich nie jest kłamcą."),

        # ══════════════════════════════════════════════════════════════════ KOD ══
        Task(key="kod-v-kolejka-i-ponowienia", domain="kod",
             difficulty=4,
             title="Kod: to samo zadanie wykonane trzy razy (V)",
             prompt=(
                 "Zadania pobierane z kolejki mają politykę ponawiania: przy błędzie wracają do "
                 "kolejki z opóźnieniem, maksymalnie trzy próby. Zdarza się, że odbiorca "
                 "przetworzył wiadomość, ale nie zdążył jej potwierdzić, więc trafia do niego "
                 "ponownie. Efekt: e-mail wysłany trzy razy. Nie ma błędu w kodzie wysyłki. Co "
                 "trzeba zmienić i gdzie?"
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["potwierdzen", "potwierdz", "ack", "potwierdza"],
                 ["at-least-once", "co najmniej raz", "przynajmniej raz", "dokładnie raz",
                  "dokladnie raz", "at least once"],
                 ["idempotenc", "idempotentn", "idempotencji", "klucz"],
                 ["przed wysyłką", "przed wysylka", "zapisz stan", "oznacz jako przetworzon",
                  "znacznik przetworzen", "znacznik przetworzen"],
                 ["deduplikacj", "dedup", "nie wysyłaj ponownie", "nie wysylaj ponownie",
                  "sprawdź, czy już", "sprawdz, czy juz"],
             ]),
             solution=(
                 "Kolejka daje gwarancję CO NAJMNIEJ RAZ (at-least-once), a nie dokładnie raz: "
                 "jeśli odbiorca przetworzy wiadomość i padnie PRZED POTWIERDZENIEM (ACK), "
                 "broker uzna ją za nieprzetworzoną i dostarczy ponownie. To nie błąd, tylko "
                 "kontrakt. Rozwiązanie musi więc być po stronie odbiorcy i opierać się na "
                 "IDEMPOTENCJI: przed wykonaniem akcji zapisać znacznik PRZETWORZENIA pod "
                 "unikalnym KLUCZEM wiadomości i sprawdzać go przy każdej próbie — jeśli "
                 "znacznik istnieje, potwierdzić i pominąć. Ważne: znacznik musi być zapisany "
                 "RAZEM z efektem akcji (ta sama transakcja albo wzorzec outbox), inaczej "
                 "powstaje to samo okno między wysyłką a zapisem. Alternatywy: (1) broker z "
                 "deduplikacją po kluczu (np. kolejka z oknem deduplikacji), (2) wysyłka przez "
                 "usługę, która przyjmuje klucz IDEMPOTENCJI i sama odrzuca duplikaty, (3) "
                 "potwierdzenie PRZED wysyłką — ale wtedy ryzykujesz utratę wiadomości przy "
                 "awarii, czyli zamieniasz duplikat na brak, co zwykle jest gorsze. Wniosek: "
                 "DEDUPLIKACJA musi być częścią logiki biznesowej przetwarzania, bo "
                 "„dokładnie raz” w systemie rozproszonym nie istnieje."
             ),
             expect="At-least-once: brak potwierdzenia = ponowienie. Potrzebny znacznik "
                    "przetworzenia pod kluczem (idempotencja) w tej samej transakcji."),

        # ════════════════════════════════════════════════════════════════ DANE ══
        Task(key="dane-v-deduplikacja-po-mailu", domain="dane",
             difficulty=4,
             title="Dane: 12 000 duplikatów, których nie widać (V)",
             prompt=(
                 "Baza ma 50 000 klientów. Zespół chce usunąć duplikaty po adresie e-mail i "
                 "używa porównania dokładnego. Po czyszczeniu zostało 44 000 rekordów, ale "
                 "kampania nadal wysyła podwójne wiadomości do 3 000 osób. Zgadnij, dlaczego "
                 "dokładne porównanie nie wystarczyło, i podaj, co trzeba zrobić."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["wielk", "wielkie litery", "wielkich liter", "uppercase", "lower"],
                 ["spacj", "biał", "bial", "trim", "wiodąc", "wiodac"],
                 ["normalizacj", "znormalizow", "ujednolic", "kanoniczn"],
                 ["plus", "+", "alias", "kropk", "gmail", "domena"],
                 ["na wejściu", "na wejsciu", "przy zapisie", "przy zapisie", "w bazie",
                  "ograniczeni", "unikaln", "unique"],
             ]),
             solution=(
                 "Adresy różnią się tym, czego oko nie widzi: WIELKOŚCIĄ LITER (Jan@Example.com "
                 "vs jan@example.com — część serwerów rozróżnia, ale dla klienta to ten sam "
                 "człowiek), SPACJAMI i znakami niewidocznymi (trim, spacje w środku, "
                 "niełamliwe), znakiem PLUS z ALIASEM (jan+news@example.com to w Gmailu ta "
                 "sama skrzynka), KROPKAMI w części lokalnej (jan.kowalski@ a jankowalski@ w "
                 "Gmailu to samo) oraz IDENTYCZNOŚCIĄ DOMENY (example.com vs example.com. z "
                 "kropką końcową, aliasy domen). Porównanie dokładne widzi te adresy jako "
                 "różne, choć to jedna osoba — stąd resztka duplikatów. Rozwiązanie: "
                 "NORMALIZACJA do postaci KANONICZNEJ przed porównaniem (lower, trim, "
                 "usunięcie aliasu po plusie i kropek w części lokalnej dla znanych domen), a "
                 "potem deduplikacja po znormalizowanym kluczu i zapisanie go w osobnej "
                 "kolumnie z OGRANICZENIEM UNIKALNOŚCI. Najważniejsze: normalizacja musi "
                 "działać NA WEJŚCIU przy każdym zapisie, inaczej duplikaty wrócą po tygodniu. "
                 "Uwaga na odwagę: usuwanie rekordów po znormalizowanym adresie wymaga "
                 "zachowania historii zamówień — lepiej scalić konta niż kasować."
             ),
             expect="Wielkość liter, spacje, alias +, kropki w Gmailu, kropka w domenie; "
                    "normalizacja do klucza kanonicznego i unikalność przy zapisie."),

        # ═══════════════════════════════════════════════════════ PROGRAMOWANIE ══
        Task(key="prog-v-timeout-nie-przerywa", domain="programowanie",
             difficulty=4,
             title="Programowanie: timeout zwrócił błąd, a operacja trwa (V)",
             prompt=(
                 "Funkcja biblioteczna wykonuje zewnętrzne wywołanie z limitem 5 sekund. Po "
                 "przekroczeniu zwraca błąd, ale po stronie usługi zdalnej operacja trwa dalej i "
                 "kończy się sukcesem. Klient widzi błąd, dane jednak zostały zapisane. "
                 "Wyjaśnij, dlaczego limit czasu nie zatrzymuje pracy, i jak to obsłużyć."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["nie przerywa", "nie zatrzymuje", "nie anuluje", "nie anuluj", "po stronie",
                  "zdaln", "u nadawcy"],
                 ["klient", "wywołując", "przestaje czekać", "przestaje czekac", "przerywa czekanie"],
                 ["anulowani", "cancellation", "cancel", "przekazać limit", "przekazac limit",
                  "propagacj"],
                 ["niepewn", "nie wiadomo", "rozstrzygn", "odwracaln", "kompensacj"],
                 ["sprawdź stan", "sprawdz stan", "odczytaj stan", "polling", "zapytaj o status",
                  "status"],
             ]),
             solution=(
                 "Limit czasu działa PO STRONIE KLIENTA: wywołujący przestaje CZEKAĆ, ale nie "
                 "ma sposobu zatrzymać pracy, która już się zaczęła u usługi ZDALNEJ. To "
                 "asymetria sieci: klient porzuca oczekiwanie, serwer kończy pracę. W efekcie "
                 "stan jest NIEPEWNY — nie wiadomo, czy operacja się wykonała, a kod traktuje "
                 "timeout jak porażkę. Poprawne podejście ma trzy elementy: (1) PRZEKAZAĆ limit "
                 "dalej (propagacja kontekstu z terminem), żeby usługa zdalna sama przerwała "
                 "pracę, gdy termin minie — to ANULOWANIE po stronie wykonawcy (cancellation), "
                 "a nie tylko rezygnacja klienta; (2) zaprojektować operację jako IDEMPOTENTNĄ "
                 "albo ODWRACALNĄ, żeby po timeoucie można było bezpiecznie sprawdzić "
                 "STATUS (zapytać o stan operacji po jej identyfikatorze) albo wykonać "
                 "KOMPENSACJĘ; (3) nie traktować timeoutu jako dowodu porażki — to sygnał "
                 "„stan NIEZNANY”, wymagający rozstrzygnięcia. Wniosek: limit czasu chroni "
                 "dostępność wywołującego, nie zmienia świata po drugiej stronie; kto tego nie "
                 "uwzględni, ten dostaje błędy przy udanych operacjach."
             ),
             expect="Timeout to rezygnacja klienta, nie anulowanie pracy; trzeba przekazać termin, "
                    "mieć idempotencję i sprawdzać status po timeoucie."),

        # ══════════════════════════════════════════════════════════════ FIZYKA ══
        Task(key="fiz-v-opor-zastepczy", domain="fizyka",
             difficulty=4,
             title="Fizyka: dwa oporniki i dwa razy większy opór (V)",
             prompt=(
                 "Masz dwa oporniki po 10 omów. Student twierdzi, że niezależnie od sposobu "
                 "połączenia opór zastępczy będzie taki sam, bo „opory się sumują”. Policz oba "
                 "przypadki i wyjaśnij, dlaczego w jednym z nich wynik jest mniejszy niż każdy z "
                 "oporników osobno."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["20", "dwadzieścia", "dwadziescia"],
                 ["5", "pięć", "piec"],
                 ["odwrotnoś", "odwrotnos", "1/r", "przewodnoś", "przewodnos"],
                 ["więcej dróg", "wiecej drog", "dodatkow", "równoległ", "rownolegl", "rozgałęzi"],
                 ["mniejsz", "mniejszy", "niż każdy", "niz kazdy", "niż pojedynczy", "niz pojedynczy"],
             ]),
             solution=(
                 "Szeregowo opór zastępczy wynosi 10 + 10 = 20 omów — tu student ma rację. "
                 "RÓWNOLEGLE wynosi (10 · 10) / (10 + 10) = 5 omów, czyli MNIEJ niż każdy z "
                 "oporników osobno, i to jest sedno. Powód: przy połączeniu RÓWNOLEGŁYM prąd ma "
                 "WIĘCEJ DRÓG, więc przy tym samym napięciu płynie go więcej — a większy prąd "
                 "przy tym samym napięciu to mniejszy opór. Formalnie sumuje się nie opór, a "
                 "PRZEWODNOŚĆ, czyli ODWROTNOŚĆ oporu: 1/R = 1/10 + 1/10 = 2/10, stąd R = 5. "
                 "Reguła: przy każdym dodatkowym RÓWNOLEGŁYM odbiorniku opór zastępczy maleje "
                 "(i jest mniejszy od najmniejszego składowego), a przy SZEREGOWYM rośnie. To "
                 "wyjaśnia, dlaczego w instalacji domowej odbiorniki łączymy równolegle: każdy "
                 "dostaje pełne napięcie, a dołożenie żarówki nie przygasza pozostałych w takim "
                 "stopniu jak szeregowo. Uwaga na odwrotność: większy opór to mniejszy prąd, "
                 "więc „opór mniejszy niż każdy z osobna” nie jest błędem — to skutek "
                 "rozgałęzienia."
             ),
             expect="Szeregowo 20 Ω, równolegle 5 Ω; sumuje się przewodność (1/R), bo prąd ma "
                    "więcej dróg."),

        # ═════════════════════════════════════════════════ PRAWDOPODOBIEŃSTWO ══
        Task(key="prawd-v-bez-zwracania-i-wzor", domain="prawdopodobienstwo",
             difficulty=4,
             title="Prawdopodobieństwo: dwa asy z talii bez zwracania (V)",
             prompt=(
                 "Z talii 52 kart losujesz dwie karty bez zwracania. Student liczy "
                 "prawdopodobieństwo dwóch asów jako (4/52) · (4/52) = 1/169. Wyjaśnij, "
                 "dlaczego to nie jest poprawne, i podaj właściwy wynik."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["1/221", "1/221", "0,0045", "0.0045", "0,45%", "4/2652", "12/2652"],
                 ["3/51", "zostały trzy", "zostaly trzy", "trzy asy", "trzech asów", "trzech asow"],
                 ["ubywa", "ubyła", "ubyla", "pomniejszon", "karty mniej", "zostały 51"],
                 ["spada", "jest mniejsz", "mniejsz niż", "mniejszy niż", "6/1326"],
                 ["kolejność", "kolejnosc", "kolejne", "drugą kart", "druga kart", "drugiej karty"],
             ]),
             solution=(
                 "Błąd to policzenie drugiego losowania z PEŁNEJ talii: po wyciągnięciu asa "
                 "zostają 4/52 — a powinny być 3/51, bo w talii UBYŁA jedna karta, w tym jeden "
                 "as. Poprawnie: (4/52) · (3/51) = 12/2652 = 1/221 ≈ 0,45%. Wynik jest więc "
                 "MNIEJSZY niż 1/169 ≈ 0,59%, bo losowanie BEZ ZWRACANIA zmniejsza szansę na "
                 "drugiego asa — pierwszy as „zużył” jedną z czterech kart. Równoważnie: "
                 "sprzyjających par jest C(4,2) = 6, a wszystkich C(52,2) = 1326, więc 6/1326 = "
                 "1/221. Wzór z mnożeniem pełnych ułamków byłby poprawny tylko przy losowaniu "
                 "ZE ZWRACANIEM (albo dla dwóch niezależnych talii). Wniosek ogólny: przy "
                 "losowaniu bez zwracania każde KOLEJNE losowanie liczy się z mianownikiem "
                 "pomniejszonym o liczbę już wyciągniętych kart i z licznikiem pomniejszonym o "
                 "zużyte karty danego rodzaju — to najczęstsze źródło błędów w zadaniach z "
                 "talią, urną i losowaniem bez odkładania."
             ),
             expect="(4/52)·(3/51) = 1/221; drugie losowanie z mniejszej talii, bo karta nie wraca."),

        # ══════════════════════════════════════════════════════════════ MACIERZE ══
        Task(key="mac-v-wektory-wlasne-macierzy-osobliwej", domain="macierze",
             difficulty=4,
             title="Macierze: zerowa wartość własna i wektor (V)",
             prompt=(
                 "Macierz A = [[2, 4], [1, 2]] ma wyznacznik 0. Student twierdzi, że „skoro "
                 "wyznacznik jest zerem, to nie ma wektorów własnych, bo macierz nie jest "
                 "odwracalna”. Wyjaśnij, gdzie jest błąd, i podaj wartości i wektory własne."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["0 i 4", "0 oraz 4", "zerowa i cztery", "λ = 0", "lambda = 0"],
                 ["[2, 1]", "[-2, -1]", "(2, 1)", "(−2, −1)", "[-2, 1]"],
                 ["jądr", "jadr", "null space", "przestrzeń zerow", "przestrzen zerow",
                  "kernel"],
                 ["nieskończenie", "nieskonczenie", "nieskończon", "nieskonczon", "cała prost"],
                 ["odwracalnoś", "odwracalnos", "odwracaln", "osobliw", "nieodwracaln"], 
             ]),
             solution=(
                 "Błąd: odwracalność nie ma nic wspólnego z istnieniem WEKTORÓW WŁASNYCH. "
                 "Równanie A·v = λ·v ma rozwiązanie dla każdej macierzy kwadratowej — wartości "
                 "własne to pierwiastki wielomianu charakterystycznego, a ten zawsze istnieje "
                 "(nad ciałem algebraicznie domkniętym). Wyznacznik 0 znaczy tylko, że JEDNA z "
                 "wartości własnych wynosi 0 — i to jest kluczowa obserwacja, a nie problem. "
                 "Dla A = [[2, 4], [1, 2]]: ślad = 4, wyznacznik = 0, więc wielomian λ² − 4λ = "
                 "λ(λ − 4) daje wartości własne 0 i 4. Dla λ = 0 rozwiązujemy A·v = 0, czyli "
                 "układ 2x + 4y = 0 i x + 2y = 0 — oba to samo równanie, rozwiązaniem jest CAŁA "
                 "PROSTA v = t·[2, 1] (albo [−2, −1], to ten sam kierunek). Dla λ = 4: A·v = 4v "
                 "daje −2x + 4y = 0, czyli v = [2, 1]? Nie — dla λ = 4 mamy x = 2y, więc wektor "
                 "[2, 1]. Uwaga: przy λ = 0 zbiorem wektorów własnych jest JĄDRO macierzy, "
                 "czyli przestrzeń zerowa — i dlatego mówi się „nieskończenie wiele”, a nie "
                 "„brak”. Sens geometryczny: macierz OSOBLIWA rzutuje płaszczyznę na prostą i "
                 "wszystko, co leży w jądrze, zapada się do zera — a to właśnie znaczy „wartość "
                 "własna 0”."
             ),
             expect="λ = 0 i λ = 4; dla 0 jądro (prosta v = [2,1]), bo osobliwość ≠ brak wektorów "
                    "własnych."),

        # ═══════════════════════════════════════════════════════════════════ C ══
        Task(key="c-v-modulo-dla-ujemnych", domain="c",
             difficulty=4,
             title="C: modulo liczby ujemnej daje minus (V)",
             prompt=(
                 "Funkcja indeksuje tablicę haszową przez `hash % rozmiar` i przy ujemnym hashu "
                 "wychodzi ujemny indeks, co kończy się odczytem poza tablicą. Student twierdzi, "
                 "że „modulo zawsze daje resztę od 0 do rozmiar-1”. Sprawdź na liczbach i podaj "
                 "poprawkę."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["-3", "minus trzy"],
                 ["znak dzielnej", "znakiem dzielnej", "dzielna", "dzielnej"],
                 ["obcina", "obcina", "ku zeru", "w stronę zera", "w strone zera", "truncat"],
                 ["+ rozmiar", "+ rozmiar", "dodać rozmiar", "dodac rozmiar", "abs", "unsigned",
                  "& (rozmiar", "potęg", "poteg"],
                 ["od −3 do 3", "od -3 do 3", "zakres", "poza tablic"],
             ]),
             solution=(
                 "W C (i w większości języków z dzieleniem całkowitym) wynik dzielenia OBCINA "
                 "się KU ZERU, a reszta ma ZNAK DZIELNEJ. Dla −7 % 4 wychodzi więc −3, a nie 3: "
                 "bo −7 = (−1)·4 + (−3). To nie „reszta od 0 do 3”, tylko od −3 do 3 — ujemny "
                 "indeks, który w C prowadzi do odczytu poza tablicą (a to niezdefiniowane "
                 "zachowanie, nie wyjątek). Poprawki: (1) `((hash % rozmiar) + rozmiar) % "
                 "rozmiar` — najprostsza i przenośna wersja; (2) rzutować na typ BEZNAKOWY "
                 "(`unsigned`) przed modulo, wtedy wynik jest zawsze nieujemny; (3) przy "
                 "rozmiarze będącym POTĘGĄ DWÓJKI użyć maski `hash & (rozmiar - 1)` — szybciej "
                 "i bez problemu ze znakiem, ale tylko wtedy, gdy rozmiar jest potęgą dwójki. "
                 "Dodatkowo warto zadbać o rozmiar tablicy jako liczbę pierwszą (lepsze "
                 "rozproszenie). Wniosek: ZAKRES wyniku modulo zależy od języka — w Pythonie "
                 "wynik jest nieujemny (bo dzielenie zaokrągla w dół), w C/Java/C# ujemny. Kod "
                 "przenoszony między językami psuje się właśnie tutaj."
             ),
             expect="−7 % 4 = −3 w C (znak dzielnej, obcinanie ku zeru); poprawka: (+ rozmiar) % "
                    "rozmiar, unsigned lub maska przy potędze dwójki."),

        # ═════════════════════════════════════════════════════════════════ C++ ══
        Task(key="cpp-v-const-i-wskaznik-do-elementu", domain="cpp",
             difficulty=4,
             title="C++: const obiecuje, a wektor się zmienia (V)",
             prompt=(
                 "Funkcja przyjmuje `const std::vector<int>& dane`, zapamiętuje `&dane[0]` i "
                 "przekazuje wskaźnik dalej. Wywołujący w międzyczasie dodaje element do "
                 "wektora, a zapisany wskaźnik zaczyna pokazywać śmieci. Kompilator nie zgłasza "
                 "błędu. Wyjaśnij, co gwarantuje `const`, a czego nie."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["nie gwarantuje", "nie zapewnia", "nie chroni", "nie znaczy", "nie oznacza"],
                 ["realokacj", "realokacj", "przydzieli now", "nowy bufor", "nowa pamięc",
                  "nowa pamiec", "przeniesie"],
                 ["nieważn", "niewazn", "unieważni", "uniewazni", "wisząc", "wiszacy"],
                 ["referencj", "wskaźnik", "wskaznik", "adres"],
                 ["rezerwuj", "reserve", "stabiln", "kontener inny", "indeks", "iterator"],
             ]),
             solution=(
                 "`const` na referencji mówi wyłącznie, że ta funkcja nie wywoła metod "
                 "modyfikujących PRZEZ TĘ referencję. NIE gwarantuje, że obiekt nie zmieni się "
                 "w inny sposób: wołający może go zmienić, bo ma do niego własny, "
                 "niestały dostęp. Dodanie elementu do wektora może wymusić REALOKACJĘ — "
                 "przydzielenie NOWEGO bufora i przeniesienie danych — a wtedy zapamiętany "
                 "wskaźnik do starego bufora staje się NIEWAŻNY (wiszący). Kompilator milczy, "
                 "bo typy się zgadzają; to błąd czasu wykonania, nie kompilacji. Poprawki: "
                 "jeśli potrzebna jest stabilność adresów, wybrać kontener, który jej "
                 "gwarantuje — `std::deque` (adresy elementów przeżywają wstawianie na końcu i "
                 "początku) albo `std::list`/`std::map` (elementy nie są przenoszone); ewentualnie "
                 "zarezerwować pojemność `reserve()` PRZED pobraniem adresu, choć to wymaga "
                 "założenia o przyszłości. Praktyczna zasada: nie przechowuj wskaźników ani "
                 "iteratorów do elementów kontenera dłużej niż do najbliższej operacji "
                 "modyfikującej; jeżeli to konieczne, przechowuj INDEKS, a nie adres. `const` "
                 "to kontrola interfejsu, nie zamrożenie pamięci."
             ),
             expect="const chroni tylko przed modyfikacją przez tę referencję; realokacja wektora "
                    "unieważnia wskaźnik — indeks, reserve lub deque."),

        # ══════════════════════════════════════════════════════════════ PYTHON ══
        Task(key="py-v-kopiowanie-obiektu", domain="python",
             difficulty=4,
             title="Python: kopia, która dzieli stan z oryginałem (V)",
             prompt=(
                 "`nowy = copy.copy(stary)` zamknął sprawę płytkiej kopii, ale po zmianie "
                 "zagnieżdżonej listy w `nowy` zmieniła się też w `stary`. Student twierdzi, że "
                 "„copy.copy robi kopię, więc obiekty są niezależne”. Wyjaśnij różnicę i podaj, "
                 "kiedy trzeba użyć innego narzędzia."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["deepcopy", "deep copy", "głębok", "glebok"],
                 ["płytk", "plytk", "shallow"],
                 ["zagnieżdż", "zagniezdz", "wewnętrzn", "wewnetrzn"],
                 ["ten sam obiekt", "współdziel", "wspoldziel", "te same referencje",
                  "te same obiekty", "nie kopiuje"],
                 ["niemutowaln", "niezmienn", "immutable", "mutowaln"],
             ]),
             solution=(
                 "PŁYTKA kopia (shallow) tworzy nowy obiekt najwyższego poziomu, ale ELEMENTY "
                 "wskazują na TE SAME OBIEKTY — przy liście zagnieżdżonej nowa lista ma nową "
                 "tablicę referencji, ale do tych samych WEWNĘTRZNYCH list. Zmiana "
                 "zagnieżdżonego obiektu jest więc widoczna w obu miejscach, bo to wciąż jeden "
                 "obiekt. DEEPCOPY rekurencyjnie kopiuje CAŁE drzewo: nowe listy wewnątrz, nowe "
                 "słowniki, nowe obiekty — i dopiero wtedy struktury są niezależne. "
                 "Kiedy które: shallow wystarcza, gdy elementy są NIEMUTOWALNE (liczby, napisy, "
                 "krotki bez mutowalnych środków) albo gdy świadomie chcesz współdzielić dane; "
                 "deepcopy jest konieczna przy zagnieżdżonych strukturach MUTOWALNYCH. Uwagi "
                 "praktyczne: deepcopy jest kosztowna i może się zapętlić na strukturach z "
                 "cyklami (radzi sobie z tym przez memo, ale wolniej); nie kopiuje sensownie "
                 "uchwytów typu plik czy połączenie sieciowe — te implementują własne "
                 "`__deepcopy__`. Często najlepszym rozwiązaniem nie jest żadna kopia, tylko "
                 "struktura niemutowalna (krotki, dataclasses(frozen=True)), bo wtedy problem "
                 "przestaje istnieć."
             ),
             expect="Płytka kopia dzieli zagnieżdżone obiekty; deepcopy kopiuje całe drzewo. "
                    "Najlepiej używać struktur niemutowalnych."),

        # ══════════════════════════════════════════════════════════════════ ML ══
        Task(key="ml-v-wyciek-z-przyszlosci", domain="ml",
             difficulty=4, tags=["statyczna"],
             title="ML: model z AUC 0,99, który nie działa (V)",
             prompt=(
                 "Model przewidujący odejście klientów osiąga AUC 0,99 na zbiorze testowym, a po "
                 "wdrożeniu nie odróżnia odejść od pozostania lepiej niż losowo. Dane zawierały "
                 "kolumnę „liczba dni od ostatniego logowania” oraz informację o zamknięciu "
                 "konta. Co poszło nie tak i jak to wykryć w przyszłości?"
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["wyciek", "przeciek", "leakage", "leak"],
                 ["przyszłoś", "przyszlosc", "przyszły", "przyszly", "po fakcie", "po zdarzeniu"],
                 ["dostępn", "dostepn", "w momencie predykcj", "w chwili predykcj", "przed odejściem",
                  "przed odejsciem", "w momencie decyzji"],
                 ["zamknięc", "zamkniec", "anulow", "status kont", "po odejściu", "po odejsciu"],
                 ["podział czasow", "podzial czasow", "chronologiczn", "chronolog", "out-of-time",
                  "po dacie", "po czasie"],
             ]),
             solution=(
                 "To WYCIEK informacji z PRZYSZŁOŚCI (leakage). Model dostał cechy, które "
                 "pojawiają się dopiero PO zdarzeniu albo są jego bezpośrednim skutkiem — "
                 "informacja o ZAMKNIĘCIU KONTA jest znana dopiero po odejściu klienta, a "
                 "„liczba dni od ostatniego logowania” mierzona w momencie, gdy klient już "
                 "odszedł, rośnie bez ograniczeń. Taka cecha jest niedostępna W MOMENCIE "
                 "PREDYKCJI, więc na produkcji model dostaje inne dane niż w treningu i traci "
                 "całą moc. AUC 0,99 powinno być pierwszym sygnałem ostrzegawczym — tak dobry "
                 "wynik przy prognozie zachowań ludzi prawie zawsze oznacza przeciek. Jak "
                 "wykrywać: (1) dla każdej cechy spytać, czy jest DOSTĘPNA w chwili decyzji i "
                 "czy nie jest skutkiem etykiety; (2) dzielić dane PO CZASIE (podział "
                 "CHRONOLOGICZNY, out-of-time), a nie losowo — losowy podział pozwala modelowi "
                 "„podejrzeć” przyszłość z tych samych podmiotów; (3) sprawdzać ważność cech: "
                 "pojedyncza cecha z ogromną wagą bywa przeciekiem; (4) testować model na "
                 "symulacji wdrożenia — predykcja na stanie sprzed zdarzenia, nie po."
             ),
             expect="Wyciek z przyszłości: cechy znane dopiero po odejściu; potrzebny podział "
                    "chronologiczny i audyt dostępności cech w momencie decyzji."),

        # ════════════════════════════════════════════════════════════ POSTGRESQL ══
        Task(key="postgres-v-transakcja-bez-zakonczenia", domain="postgres",
             difficulty=4,
             title="PostgreSQL: sesja trzyma blokadę od godziny (V)",
             prompt=(
                 "Aplikacja otwiera transakcję, wykonuje kilka zapytań i — w jednej ze ścieżek "
                 "błędnych — kończy obsługę żądania bez potwierdzenia ani wycofania. Po pewnym "
                 "czasie inne zapytania zaczynają czekać, a baza rośnie. Co się dzieje i jak "
                 "temu zapobiec?"
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["transakcja otwart", "otwarta transakcj", "nie zostaje zamknięt", "wisi",
                  "idle in transaction", "bezczynn"],
                 ["blokad", "lock", "zamk", "zamek"],
                 ["autocommit", "context manager", "with", "try/finally", "połączeni", "połączen",
                  "puli"],
                 ["idle_in_transaction_session_timeout", "timeout", "statement_timeout",
                  "limit czasu"],
                 ["vacuum", "martwe wiersze", "martwych wierszy", "puchnie", "nadmuchan",
                  "nie usunie", "nie może usun"],
             ]),
             solution=(
                 "Połączenie wraca do PULI z OTWARTĄ TRANSAKCJĄ w stanie BEZCZYNNYM (idle in "
                 "transaction). Transakcja nie została zamknięta, więc trzyma BLOKADY na "
                 "wierszach i widzi stary snapshot — inne zapytania, które chcą zmienić te same "
                 "wiersze, czekają, a jeśli czekają długo, to same zaczynają się kumulować. "
                 "Dodatkowo otwarta transakcja blokuje usuwanie MARTWYCH WIERSZY przez VACUUM, "
                 "więc tabela PUCHNIE i rośnie zajęte miejsce — dokładnie to widać w objawach. "
                 "Przyczyną jest brak jawnego zakończenia w ścieżce błędnej. Poprawki: (1) "
                 "zawsze kończyć transakcję — najlepiej przez blok `with` / CONTEXT MANAGER albo "
                 "`try/finally`, które robią `rollback` przy wyjątku; (2) ustawić na poziomie "
                 "sesji lub serwera `idle_in_transaction_session_timeout` (oraz "
                 "`statement_timeout`), żeby baza sama zrywała zawieszone sesje; (3) sprawdzić "
                 "warstwę połączeń: pula powinna czyścić stan sesji przy zwrocie (reset "
                 "connection), a aplikacja nie powinna trzymać połączenia podczas oczekiwania "
                 "na zewnętrzne wywołania. Diagnostyka: widok `pg_stat_activity`, kolumna "
                 "`state` = `idle in transaction` i czas `state_change`."
             ),
             expect="Idle in transaction: niezamknięta transakcja trzyma blokady i blokuje VACUUM. "
                    "Try/finally, context manager i idle_in_transaction_session_timeout."),

        # ═════════════════════════════════════════════════ ENTITY FRAMEWORK ══
        Task(key="ef-v-executeupdate-i-tracker", domain="entityframework",
             difficulty=4, tags=["statyczna"],
             title="EF Core: ExecuteUpdate zmienił bazę, a aplikacja widzi stare dane (V)",
             prompt=(
                 "Kod masowo aktualizuje encje przez `ExecuteUpdate`, a następnie odczytuje je z "
                 "kontekstu i dostaje stare wartości. W bazie dane są nowe. Zespół oskarża EF "
                 "Core o „gubienie zmian”. Wyjaśnij, co się dzieje, i podaj dwie poprawki."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["śledzon", "sledzon", "tracker", "change tracker", "pamięci podręcznej",
                  "pamieci podrecznej", "identity map"],
                 ["executeupdate", "execute update", "bulk", "nie aktualizuje śledzon",
                  "nie odświeża śledzon", "nie odswieza sledzon"],
                 ["śwież", "swiez", "odczytaj ponownie", "ponowny odczyt", "reload", "odśwież",
                  "odswiez"],
                 ["asnotracking", "nottracking", "bez śledzenia", "bez sledzenia"],
                 ["kontekst", "nowy kontekst", "nowy obiekt dbcontext", "oddzielny kontekst",
                  "krótki czas życia", "krotki czas zycia"],
             ]),
             solution=(
                 "`ExecuteUpdate` wykonuje UPDATE bezpośrednio w bazie, Z POMINIĘCIEM CHANGE "
                 "TRACKERA — nie dotyka encji już ŚLEDZONYCH w kontekście. Kontekst trzyma "
                 "własną kopię stanu (identity map / pamięć podręczna śledzenia), więc "
                 "ponowny odczyt przez ten sam kontekst zwraca obiekty z pamięci, a nie z bazy. "
                 "EF nic nie zgubił — po prostu nie ma powodu, żeby wiedzieć, że ktoś zmienił "
                 "wiersze poza nim. Poprawki: (1) wykonać `ExecuteUpdate` PRZED wczytaniem "
                 "encji do kontekstu albo w OSOBNYM kontekście o krótkim czasie życia; (2) "
                 "odczytywać dane bez śledzenia (`AsNoTracking`) — wtedy nie ma kopii, którą "
                 "trzeba by odświeżać; (3) jeśli encje muszą zostać w kontekście, jawnie je "
                 "ODŚWIEŻYĆ (`Reload`) albo odczytać ponownie w nowym kontekście. Reguła "
                 "ogólna: kontekst EF to jednostka pracy z pamięcią, a nie widok na bazę — "
                 "każda operacja omijająca trackera (ExecuteUpdate, ExecuteDelete, zapytanie "
                 "SQL, wywołanie procedury) wymaga świadomej decyzji, co zrobić ze śledzonym "
                 "stanem. Ten sam problem dotyczy transakcji, w których część zmian idzie przez "
                 "tracker, a część przez SQL — mieszanie tych dróg jest źródłem „niemożliwych” "
                 "stanów."
             ),
             expect="ExecuteUpdate omija change tracker; odczyt zwraca śledzoną kopię. Osobny "
                    "kontekst, AsNoTracking lub Reload."),

        # ═════════════════════════════════════════════════════════ WNIOSKOWANIE ══
        Task(key="wniosk-v-kontrapozycja-w-regulaminie", domain="wnioskowanie",
             difficulty=4,
             title="Wnioskowanie: co wynika z „jeśli…, to…” w regulaminie (V)",
             prompt=(
                 "Regulamin mówi: „Jeśli wniosek wpłynie po terminie, nie zostanie rozpatrzony”. "
                 "Wniosek został rozpatrzony. Kolega wnioskuje: „czyli wpłynął w terminie”. "
                 "Ktoś inny twierdzi, że to nie wynika. Oceń oba stanowiska i wskaż, jaka "
                 "wersja zapisu byłaby jednoznaczna."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["kontrapozycj", "kontrapozycji", "przeciwstawieni", "przeciwstawienie"],
                 ["wynika", "uprawnion", "poprawn"],
                 ["jeżeli i tylko jeżeli", "jezeli i tylko jezeli", "wtedy i tylko wtedy", "wtw",
                  "tylko jeśli", "tylko jezeli"],
                 ["odwrotn", "odwrotn", "odwrócen", "odwrocen", "błęd", "bled"],
                 ["rozłączn", "rozlaczn", "wyklucz", "alternatyw"],
             ]),
             solution=(
                 "Wniosek kolegi jest POPRAWNY, i to nie przypadek: to KONTRAPOZYCJA. Jeśli "
                 "p → q (po terminie → nie rozpatrzony), to logicznie wynika z tego ¬q → ¬p "
                 "(rozpatrzony → nie po terminie, czyli w terminie). Kontrapozycja jest "
                 "równoważna implikacji, więc wolno jej używać zawsze. Ale uwaga: „ktoś inny” "
                 "ma rację w innej sprawie — jeśli regulamin miałby znaczyć „rozpatrzony W "
                 "ZASADZIE tylko po terminie”, czyli rozpatrzenie wtedy i tylko wtedy, gdy "
                 "wniosek wpłynął w terminie (wtw), to takiej równoważności z zapisu nie ma. "
                 "Sam warunek „jeśli po terminie, to nie rozpatrzony” NIE wyklucza, że wniosek "
                 "po terminie został rozpatrzony z innego powodu (np. wyjątek, odwołanie) — "
                 "po prostu nic o tym nie mówi. To ta sama pułapka, co przy „jeśli zdasz, "
                 "dostaniesz stypendium”: implikacja nie jest RÓWNOWAŻNOŚCIĄ. Jednoznaczny "
                 "zapis: „wniosek jest rozpatrywany wtedy i tylko wtedy, gdy wpłynął w "
                 "terminie” albo „wnioski po terminie nie są rozpatrywane, bez wyjątków”. "
                 "Reguła praktyczna: z implikacji wolno wnioskować przez kontrapozycję, ale "
                 "NIE przez odwrócenie (q → p)."
             ),
             expect="Wniosek poprawny przez kontrapozycję; niepoprawne byłoby odwrócenie. "
                    "Jednoznaczny zapis: wtedy i tylko wtedy, gdy."),

        # ════════════════════════════════════════════════════════════════ BŁĘDY ══
        Task(key="bledy-v-komenda-na-zlym-obiekcie", domain="bledy",
             difficulty=4,
             title="Błędy: komenda „naprawcza” naprawiła coś innego (V)",
             prompt=(
                 "Po awarii zespół uruchomił skrypt naprawczy. Alerty ustały, a problem pozostał "
                 "— teraz widać go tylko w danych. Skrypt nie zgłosił błędu i wypisał „OK: 1 "
                 "rekord zaktualizowany”. Jakie dwie rzeczy poszły nie tak i jak należało to "
                 "wykonać?"
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["warunek", "warunk", "where", "kryteri", "filtr"],
                 ["jeden rekord", "1 rekord", "za mało", "nie ten", "nie tego", "inny obiekt",
                  "innego obiektu"],
                 ["suchy", "dry-run", "dry run", "podgląd", "podglad", "bez zapisu", "próbn",
                  "probn"],
                 ["zrzut", "kopia", "backup", "snapshot", "przywróceni", "przywroceni",
                  "odwracaln"],
                 ["weryfikacj", "sprawdź po", "sprawdz po", "potwierdź efekt", "potwierdz efekt",
                  "czy problem zniknął", "czy problem zniknal"],
             ]),
             solution=(
                 "Dwie rzeczy: (1) skrypt miał ZŁY WARUNEK (WHERE / KRYTERIUM) — trafił w "
                 "INNY OBIEKT niż ten, który był zepsuty, i zaktualizował JEDEN REKORD, co "
                 "widać w jego własnym komunikacie, tylko nikt tego nie przeczytał jako "
                 "ostrzeżenia; (2) zespół uznał ustanie ALERTÓW za dowód naprawy. Alerty "
                 "patrzyły na stan, który skrypt zmienił (np. na znacznik), więc ucichły, choć "
                 "przyczyna została. Poprawna procedura: (1) DRY-RUN — tryb bez zapisu, który "
                 "pokazuje, ile rekordów zostałoby zmienionych i które dokładnie; wynik „1 "
                 "rekord” przy oczekiwanych tysiącach to sygnał stopu, a nie sukces; (2) "
                 "WERYFIKACJA EFEKTU — po wykonaniu sprawdzić, czy problem zniknął w DANYCH, a "
                 "nie tylko w ALERTACH, najlepiej tym samym zapytaniem, które go wykryło; (3) "
                 "ZRZUT / KOPIA przed zmianą i plan ODWRACALNOŚCI (jak cofnąć, gdy wyjdzie "
                 "gorzej); (4) logować WARUNEK i liczbę zmienionych rekordów przed i po, żeby "
                 "„OK” nie znaczyło „nie wiem, co zrobiłem”. Zasada ogólna: naprawa bez "
                 "weryfikacji to zmiana, nie naprawa — a cisza alertów bywa skutkiem ubocznym, "
                 "nie dowodem zdrowia."
             ),
             expect="Zły warunek trafił w inny obiekt (1 rekord); brak dry-run, weryfikacji efektu "
                    "i kopii. Alerty ucichły, bo mierzyły zmieniony stan."),

        # ═════════════════════════════════════════════════════════════ ANOMALIE ══
        Task(key="anom-v-odchylenie-jednej-metryki", domain="anomalie",
             difficulty=4,
             title="Anomalie: jedna metryka szaleje, reszta milczy (V)",
             prompt=(
                 "Detektor multimetryczny zgłasza anomalię na jednej metryce (odsetek błędów "
                 "wzrósł z 0,1% do 0,4%), a wszystkie powiązane metryki są w normie: czas "
                 "odpowiedzi bez zmian, ruch bez zmian, liczba żądań bez zmian. Zespół chce "
                 "podnieść próg. Co trzeba sprawdzić, zanim to zrobi?"
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["mianownik", "mianownik", "licznik", "liczebnoś", "liczebnos", "mało próbek",
                  "malo probek", "mała prób", "mala prob"],
                 ["próbkowan", "probkowan", "agregacj", "zliczan", "licznik", "licznik"],
                 ["błąd pomiaru", "blad pomiaru", "strument", "instrumentacj", "definicj",
                  "zmiana definicj", "zmiana definicji"],
                 ["klient", "retry", "ponowieni", "ponowien", "jedno żądanie", "jedno zadanie"],
                 ["potwierdź", "potwierdz", "sprawdź", "sprawdz", "zanim", "nie podnoś",
                  "nie podnos"],
             ]),
             solution=(
                 "Zanim podniesiesz próg, sprawdź, czy 0,4% to nie artefakt MIANOWNIKA. "
                 "Odsetek błędów to ILORAZ dwóch LICZB: jeśli w oknie było tylko 250 żądań, to "
                 "wzrost z 0,1% do 0,4% oznacza przejście z „0 lub 1 błąd” na „1 błąd” — "
                 "pojedyncze zdarzenie, a nie trend. MAŁA PRÓBA daje ogromną wariancję, a progi "
                 "procentowe na niej kłamią; przy liczeniu z LICZNIKÓW trzeba patrzeć na "
                 "LICZNOŚĆ, nie tylko na wartość. Druga możliwość: zmiana DEFINICJI albo "
                 "INSTRUMENTACJI — nowa wersja aplikacji zaczęła zaliczać do błędów coś, co "
                 "wcześniej nie było błędem (np. odrzucone RETRY klienta), albo AGREGACJA "
                 "przełączyła się na inne okno. Trzecia: to prawdziwy, ale wąski problem — "
                 "błędy rosną, a czas odpowiedzi nie, bo odrzucenie następuje NATYCHMIAST "
                 "(walidacja, autoryzacja, rate limit), więc nie zdąża wpłynąć na czasy; wtedy "
                 "brak zmian w innych metrykach jest OCZEKIWANY, a nie uspokajający. Co zrobić: "
                 "sprawdzić LICZNIK i MIANOWNIK (ile błędów, ile żądań), porównać DEFINICJĘ "
                 "błędu między wersjami, zobaczyć rozkład w dłuższym oknie i po endpointach, i "
                 "dopiero POTWIERDZIĆ, że to szum — wtedy podnosić próg. Podnoszenie progu "
                 "jako pierwszy odruch to trenowanie siebie, żeby nie widzieć problemów."
             ),
             expect="Sprawdzić mianownik i małą próbę, definicję błędu, natychmiastowe odrzucenia "
                    "i rozkład po endpointach — dopiero potem próg."),

        # ═══════════════════════════════════════════════════════════════ WZORCE ══
        Task(key="wzorce-v-singleton-w-testach-rownoleglych", domain="wzorce",
             difficulty=4,
             title="Wzorce: testy przechodzą pojedynczo, padają razem (V)",
             prompt=(
                 "Testy jednostkowe przechodzą, gdy uruchamiam je pojedynczo, a w całym pakiecie "
                 "kilka z nich pada w losowych miejscach. Kod produkcyjny używa singletonu do "
                 "konfiguracji i klienta HTTP. Wyjaśnij mechanizm i podaj poprawkę, która nie "
                 "polega na wyłączeniu równoległości."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["stan", "stanu", "stanem", "współdzielon", "wspoldzielon", "globaln"],
                 ["kolejnoś", "kolejnosc", "kolejnosc", "kolejności", "porzadek", "porządek"],
                 ["zanieczyszcz", "przeciek", "przenikanie", "wpływ jednego", "cudzy ślad",
                  "cudzy slad", "ślad", "slad"],
                 ["wstrzykiwan", "wstrzykiw", "wstrzykni", "dependency injection", "fabryk"],
                 ["izolacj", "niezależn", "niezalezn", "nowa instancj", "śwież", "swiez"],
             ]),
             solution=(
                 "Singleton to jeden WSPÓŁDZIELONY obiekt na cały proces, więc jego STAN jest "
                 "wspólny dla wszystkich testów uruchomionych w tym samym procesie. Gdy testy "
                 "idą razem (i równolegle), jeden zostawia w singielonie konfigurację, licznik "
                 "albo podszytą odpowiedź HTTP, a następny czyta cudzy ślad — wynik zależy od "
                 "KOLEJNOŚCI i od czasu, dlatego błędy są losowe i niepowtarzalne. Po uruchomieniu "
                 "osobno każde testy widzą czysty stan i przechodzą. To nie problem testów, "
                 "tylko dowód, że kod ma ukrytą zależność od globalnego STANU. Poprawka: "
                 "odwrócić zależność — WSTRZYKIWAĆ zależność (konstruktor, parametr, fabryka) i "
                 "pozwolić, żeby każdy test zrobił sobie ŚWIEŻĄ instancję; wtedy nie ma stanu "
                 "wspólnego, a testy są NIEZALEŻNE. Jeśli singleton musi zostać, dać mu metodę "
                 "resetującą stan na potrzeby testów (i wywoływać ją w fixture), ale to "
                 "obejście — prawdziwym rozwiązaniem jest IZOLACJA przez wstrzykiwanie. Wyłączanie "
                 "równoległości chowa problem, którego źródłem jest projekt: kod, który działa "
                 "tylko przy jednym kliencie naraz, nie jest gotowy na produkcję."
             ),
             expect="Współdzielony stan singletona + kolejność testów = zależność. Wstrzykiwanie "
                    "zależności i świeża instancja na test."),

        # ═══════════════════════════════════════════════════════ PROBABILISTYKA ══
        Task(key="prob-v-korelacja-trzech-zmiennych", domain="probabilistyka",
             difficulty=4,
             title="Probabilistyka: trzy zmienne i wariancja sumy (V)",
             prompt=(
                 "Trzy zmienne mają wariancje 1, 4 i 9. Student liczy wariancję ich sumy jako "
                 "14. Kolega pyta, czy to na pewno. Podaj wzór ogólny, policz skrajne wartości "
                 "i wyjaśnij, kiedy wynik 14 jest poprawny."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["2·(cov", "2·cov", "2 cov", "podwojon", "podwojen", "trzy pary", "trzech par"],
                 ["czternaście", "czternascie", "suma wariancji"],
                 ["36", "trzydzieści sześć", "trzydziesci szesc", "od −8", "od -8", "między 14"],
                 ["-14", "minus czternaście", "minus czternascie", "ujemn"],
                 ["niezależn", "niezalezn", "korelacja zero", "kowariancje zero", "zerowe kowariancj"],
             ]),
             solution=(
                 "Wzór ogólny: Var(X+Y+Z) = Var X + Var Y + Var Z + 2·(Cov(X,Y) + Cov(X,Z) + "
                 "Cov(Y,Z)) — UWAGA na współczynnik 2, bo w sumie trzech zmiennych są trzy "
                 "pary, a każda liczy się podwójnie. Suma wariancji to 1 + 4 + 9 = 14 i to jest "
                 "wynik POPRAWNY tylko wtedy, gdy wszystkie kowariancje są ZEROWE (zmienne "
                 "NIEZALEŻNE albo przynajmniej nieskorelowane). Skrajności: kowariancja pary "
                 "sięga ±√(Var_i · Var_j), czyli dla par (1,4), (1,9) i (4,9) odpowiednio ±2, "
                 "±3 i ±6 — suma |kowariancji| to 11, więc składnik 2·(...) leży w przedziale "
                 "od −22 do +22. Stąd wariancja sumy mieści się między 14 − 22 = −8 a 14 + 22 "
                 "= 36; wynik UJEMNY jest niemożliwy, co samo pokazuje, że skrajne korelacje "
                 "nie mogą wystąpić jednocześnie dla wszystkich par (macierz kowariancji musi "
                 "być dodatnio półokreślona). Realne granice wyznacza się z tej macierzy — "
                 "dlatego zadanie uczy ostrożności: prosta suma wariancji zakłada "
                 "nieskorelowanie, którego nikt nie sprawdził. Praktyka: przy portfelu trzech "
                 "aktywów znak korelacji decyduje o ryzyku; przy korelacjach dodatnich "
                 "ryzyko jest WIĘKSZE niż suma wariancji, przy ujemnych — mniejsze."
             ),
             expect="14 tylko przy zerowych kowariancjach; ogólnie + 2·ΣCov, a granice z macierzy "
                    "kowariancji (dodatnio półokreślonej)."),
    ]
    register(zadania)
