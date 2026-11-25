"""Etap 28 — partia 10h, część 3: dopełnienie wcf i webforms do 4/4/4."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ══════════════════════════════════════════════════════════════════════════ WCF V ══
        Task(key="wcf-v-kolejka-niezawodna", domain="wcf", difficulty=4,
             tags=["statyczna"],
             title="WCF: komunikat zginął przy chwilowym braku sieci",
             prompt=(
                 "Podczas krótkiej awarii sieci jeden komunikat nie dotarł, a nadawca nie "
                 "zauważył problemu. Wyjaśnij, jakie zachowanie trzeba włączyć i czym się za to "
                 "płaci."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kolejk", "bufor", "kolejkowan", "przechowywan", "ponown"],
                 ["potwierdzen", "potwierdz", "dostarczen", "ack", "gwarancj"],
                 ["duplikat", "powtórzen", "powtorzen", "dwa razy", "idempotentn", "klucz"],
                 ["koszt", "narzut", "opóźnien", "opoznien", "wydajnośc", "wydajnosc", "złożonośc", "zlozonosc"],
             ]),
             solution=(
                 "Niezawodność zależy od mechanizmu — trzeba włączyć trwałe KOLEJKOWANIE "
                 "(KOLEJKA, BUFOR): nadawca zapisuje komunikaty lokalnie i PONAWIA DOSTARCZENIE "
                 "(PONOWNIE), aż odbierze POTWIERDZENIE (ACK, POTWIERDZONE DOSTARCZENIE), "
                 "a warstwa pośrednia je PRZECHOWUJE — z WYGAŚNIĘCIEM (timeout komunikatu) "
                 "i kolejką dead-letter dla tych, których nie dało się doręczyć. To daje "
                 "GWARANCJĘ dostarczenia przynajmniej raz, ale otwiera problem DUPLIKATÓW "
                 "(DWA RAZY ten sam komunikat) — dlatego odbiorca musi być IDEMPOTENTNY albo "
                 "odrzucać POWTÓRZENIA po KLUCZU operacji. Kwalifikacja: POTWIERDZENIE "
                 "KOLEJKI to nie dowód przetworzenia biznesowego — mówi tylko, że komunikat "
                 "nie zginął w transporcie; „niezawodność” liczy się do granicy mechanizmu, "
                 "nie dalej. Cena: większy NARZUT (KOSZT zapisu lokalnego, potwierdzenia, "
                 "większe komunikaty), rosnące OPÓŹNIENIE (komunikat leci dopiero, gdy jest "
                 "kanał), wyższa ZŁOŻONOŚĆ i spadek WYDAJNOŚCI. Wniosek: niezawodność "
                 "kupuje się kosztem szybkości i prostoty, więc włącza się ją tam, gdzie utrata "
                 "komunikatu jest naprawdę niedopuszczalna."
             ),
             expect="Kolejkowanie z ponawianiem i potwierdzeniem, idempotencja po kluczu; koszt to narzut, opóźnienie i złożoność."),

        # ══════════════════════════════════════════════════════════════════════════ WCF U ══
        Task(key="wcf-u-wydzielenie-granic", domain="wcf", difficulty=5,
             tags=["statyczna"],
             title="WCF: jedna usługa obsługuje wszystko i nie da się jej rozwijać",
             prompt=(
                 "Jedna duża usługa obsługuje zamówienia, klientów i płatności; każda zmiana "
                 "wymaga wdrożenia całości, a zespół boi się cokolwiek ruszać. Zaplanuj, jak rozbić "
                 "tę całość, co zrobić ze wspólnym składowaniem danych, od czego zacząć, w jakiej "
                 "sekwencji działać i jak później sprawdzić, że to pomogło."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["granic", "podział", "podziel", "wydziel", "rozdziel", "moduł", "modul"],
                 ["umow", "kontrakt", "interfejs", "opis", "api"],
                 ["baz", "schemat", "tabel", "własnośc", "wlasnosc", "rozdziel", "przechowywan"],
                 ["najpierw", "kolejnośc", "kolejnosc", "etap", "stopniow", "po kolei", "z kolei"],
                 ["monitor", "telemetr", "metryk", "logi", "obserwowaln", "mierzon", "pomiar"],
             ]),
             solution=(
                 "Najpierw USTALIĆ GRANICE odpowiedzialności (moduły wokół zdolności biznesowych), "
                 "a nie dzielić po technicznym podobieństwie. Kolejność: (1) wydzielić moduły w "
                 "kodzie bez zmiany wdrożenia — to najtańszy krok i od razu poprawia zrozumienie; "
                 "(2) ustalić UMOWY między modułami (KONTRAKT/INTERFEJS), żeby zależały od "
                 "zachowania, nie od wnętrza; (3) rozdzielić DANE — każdy moduł właścicielem "
                 "swojego SCHEMATU; WSPÓŁDZIELONA baza i TABELE to główna przeszkoda, więc "
                 "trzeba ją rozplątać etapami; (4) dopiero potem wydzielić osobne usługi, "
                 "zaczynając od najmniej ryzykownej i najlepiej zrozumiałej; (5) dodać MONITORING, "
                 "TELEMETRIĘ i pomiar przed i po, bo bez OBSERWOWALNOŚCI nie da się ocenić, czy "
                 "podział pomógł. Ryzyka: rozproszenie zamiast podziału (wiele usług bez granic), "
                 "przejściowe podwójne zapisy do danych, wzrost liczby wywołań sieciowych i "
                 "trudniejsze transakcje. Zasada: podział ma sens, gdy zmniejsza sprzężenie — jeśli "
                 "go nie zmniejsza, dodaje tylko koszt."
             ),
             expect="Granice wokół zdolności biznesowych, umowy, rozdział danych; kolejność od modułów w kodzie, monitoring i pomiar."),

        Task(key="wcf-u-uwierzytelnianie-i-uprawnienia", domain="wcf", difficulty=5,
             tags=["statyczna"],
             title="WCF: każdy klient może wywołać każdą operację",
             prompt=(
                 "Usługa ufa, że jeśli klient się zalogował, to wszystko mu wolno. Opisz, jak "
                 "wprowadzić kontrolę uprawnień i gdzie popełnia się przy tym najczęstsze błędy."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["uwierzytelnien", "tożsamośc", "tozsamosc", "zalogowan", "certyfikat", "token"],
                 ["uprawnie", "autoryzacj", "rol", "polityk", "zakres", "operacj"],
                 ["danych", "rekord", "zasob", "właściciel", "wlasciciel", "przysługuj", "przysluguj"],
                 ["sprawdz", "weryfikacj", "na serwerze", "nigdy nie ufa", "decyzj", "centraln"],
                 ["dziennik", "log", "audyt", "ślad", "slad", "monitor"],
             ]),
             solution=(
                 "UWIERZYTELNIENIE mówi, KIM jest wołający, ale AUTORYZACJA musi zdecydować, czy "
                 "wolno mu wykonać tę OPERACJĘ na TYCH DANYCH — i to za każdym razem, PO STRONIE "
                 "SERWERA. Model: role albo polityki na poziomie operacji plus sprawdzanie "
                 "WŁAŚCICIELA/PRZYSŁUGUJĄCEGO ZAKRESU na poziomie REKORDU (samo „zalogowany” nie "
                 "wystarcza; identyfikator z żądania nie może decydować o dostępie). Decyzja w "
                 "JEDNYM CENTRALNYM miejscu, nie rozsiana po metodach w postaci powtarzanych "
                 "warunków. Najczęstsze błędy: sprawdzanie uprawnień tylko w interfejsie, "
                 "ufanie identyfikatorowi przysłanemu przez klienta, brak kontroli na poziomie "
                 "rekordu (dostęp do cudzych danych przy poprawnym żądaniu), „ukrywanie” akcji w "
                 "UI zamiast blokady po stronie usługi, oraz brak DZIENNIKA/AUDYTU, przez co nie "
                 "wiadomo, kto co zrobił. Do tego zasada najmniejszych uprawnień dla samej usługi "
                 "względem bazy."
             ),
             expect="Autoryzacja per operacja i per rekord po stronie usługi, centralna decyzja, audyt; typowe błędy: zaufanie ID klienta."),

        # ══════════════════════════════════════════════════════════════════════ WEBFORMS H ══
        Task(key="webforms-h-przycisk-wielokrotny", domain="webforms", difficulty=3,
             tags=["edge", "statyczna"],
             title="WebForms: zamówienie zapisane dwa razy po podwójnym kliknięciu",
             prompt=(
                 "Użytkownik kliknął przycisk kilka razy w pośpiechu i w efekcie powstały trzy "
                 "identyczne rekordy. Wyjaśnij, jak do tego dochodzi w aplikacji webowej i jak "
                 "temu zapobiec, żeby zapis wykonał się tylko raz — także wtedy, gdy żądanie "
                 "dotrze ponownie po odświeżeniu strony."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["dwukrotn", "podwojn", "kilkukrotn", "wielokrotn", "dwa"],
                 ["postback", "przesłan", "przeslan", "zadań", "zadan"],
                 ["token", "klucz"],
                 ["serwer", "baz", "transakcj", "ograniczen", "sprawdzen", "zapisan"],
             ]),
             solution=(
                 "Przycisk wysyła ŻĄDANIE, a szybkie kliknięcie to DWA osobne PRZESŁANE żądania; "
                 "serwer przetwarza je niezależnie, bo nie wie, że dotyczą tej samej intencji. "
                 "Sama blokada w przeglądarce nie wystarcza — wyłączony przycisk można obejść, a "
                 "odświeżenie strony powtarza POSTBACK. Obrona po stronie SERWERA: TOKEN "
                 "JEDNORAZOWY/ KLUCZ operacji wysyłany ze formularzem i zapisywany, a przy "
                 "POWTÓRZENIU odrzucany; dodatkowo WARUNEK UNIKALNOŚCI w BAZIE i zapis w jednej "
                 "TRANSAKCJI. Wtedy DUPLIKAT nie powstaje niezależnie od tego, jak zachowa się "
                 "przeglądarka. Dobra praktyka: po udanym zapisie PRZEKIEROWAĆ na inny adres, żeby "
                 "odświeżenie nie powtarzało operacji."
             ),
             expect="Dwa kliknięcia to dwa żądania; token jednorazowy/klucz operacji plus unikalność w bazie i przekierowanie po zapisie."),

        # ══════════════════════════════════════════════════════════════════════ WEBFORMS V ══
        Task(key="webforms-v-ajax-odswiezanie", domain="webforms", difficulty=4,
             tags=["statyczna"],
             title="WebForms: częściowe odświeżanie psuje stan strony",
             prompt=(
                 "Strona odświeża tylko fragment i po kilku kliknięciach inne części przestają "
                 "reagować albo pokazują stare dane. Wyjaśnij, gdzie powstaje problem i jak "
                 "zaprojektować takie odświeżanie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["częśc", "czesc", "fragment", "obszar", "panel", "region"],
                 ["stan", "widok", "viewstate", "kontekst", "spójn", "spojn"],
                 ["serwer", "pełn", "peln", "cał", "cal", "odtworzen", "cykl", "żądan", "zadan"],
                 ["jaw", "jawn", "zależnośc", "zaleznosc", "kolejnośc", "kolejnosc", "unika", "oddziel"],
             ]),
             solution=(
                 "Odświeżanie CZĘŚCI wysyła żądanie dotyczące jednego OBSZARU, ale serwer i tak "
                 "odtwarza CAŁY cykl strony: jeśli inne fragmenty nie są odtworzone w tym żądaniu "
                 "(bo nie ma ich w drzewie albo są warunkowo pomijane), ich STAN/CZĘŚĆ WIDOKU "
                 "przestaje być spójna — stąd stare dane i martwe kontrolki. Projekt: trzymać "
                 "niezależne fragmenty jako ODDZIELNE, JAWNIE zdefiniowane REGIONY, a KONTROLKI "
                 "odtwarzać w każdym żądaniu w tej samej KOLEJNOŚCI; dane odczytywać z jednego "
                 "źródła, a nie z kopii w kilku miejscach; unikać mieszania pełnego i częściowego "
                 "odświeżania w tym samym obszarze. Wniosek: „częściowe” dotyczy tylko tego, co "
                 "wraca do przeglądarki — cykl serwerowy jest nadal CAŁY, więc STAN trzeba "
                 "projektować JAWNIE, a nie liczyć, że sam się utrzyma."
             ),
             expect="Serwer odtwarza cały cykl, więc odtwarzanie kontrolek i spójność stanu fragmentów trzeba projektować jawnie."),

        # ══════════════════════════════════════════════════════════════════════ WEBFORMS U ══
        Task(key="webforms-u-wydajnosc-strony", domain="webforms", difficulty=5,
             tags=["statyczna"],
             title="WebForms: strona z danymi ładuje się kilkanaście sekund",
             prompt=(
                 "Strona listy z filtrami ładuje się bardzo długo, a baza jest obciążona. Opisz, "
                 "jak znaleźć przyczynę i jak uporządkować ładowanie danych."
             ),
             max_tokens=800,
             evaluator=must_have([
                 # B.2y: `log` USUNIĘTE — trafiało w „Monitoruj **query logs**",
                 # czyli w diagnostykę bazy, a nie w pomiar czasu odpowiedzi.
                 # Grupa ma wymagać POMIARU (czas/profil), nie słowa „log".
                 # B.2y: `log` USUNIĘTE — trafiało w „Monitoruj **query logs**",
                 # czyli w diagnostykę bazy, bez ani jednego pomiaru czasu.
                 # Grupa ma wymagać POMIARU (czas/profil/zmierz), nie słowa „log".
                 ["pomiar", "zmierz", "profil", "czas", "diagnostyk"],
                 ["zapytań", "zapytan", "n+1", "wielu zapytań", "wielu zapytan", "kolejnych"],
                 ["stronic", "stronicowan", "porcj", "limit", "tylko potrzebn", "tylko potrzebne"],
                 ["bufor", "cache", "pamięc podręczn", "pamiec podreczn", "raz", "wielokrotn"],
                 ["postback", "odśwież", "odswiez", "stan", "widok", "przesyłan", "przesylan"],
             ]),
             solution=(
                 "Najpierw POMIAR: czasy odpowiedzi, LOG zapytań i PROFIL, bo bez tego „optymalizuje "
                 "się” losowo. Typowe przyczyny: problem N+1 — dla każdego WIERSZA osobne "
                 "ZAPYTANIE (setki KOLEJNYCH zapytań zamiast jednego), brak STRONICOWANIA i "
                 "pobieranie całości, powtarzanie tych samych ZAPYTAŃ przy każdym POSTBACKu, "
                 "przesyłanie wielkiego STANU/WIDOKU w obie strony oraz odpytywanie bazy w "
                 "miejscach, gdzie wystarczy BUFOR. Porządkowanie: jedno zapytanie zbiorcze zamiast "
                 "wielu, PROJEKCJA tylko POTRZEBNYCH kolumn, STRONICOWANIE i LIMIT, BUFOR/"
                 "PAMIĘĆ PODRĘCZNA dla danych rzadko zmienianych, ładowanie danych tylko wtedy, "
                 "gdy trzeba (a nie przy każdym ODSWIEŻENIU), oraz indeksy pod rzeczywiste filtry. "
                 "Na końcu zmierzyć ponownie — bez porównania przed/po nie wiadomo, co pomogło."
             ),
             expect="Pomiar i log zapytań, usunięcie N+1, stronicowanie i projekcja, bufor, ograniczenie postbacku; zmierzyć przed i po."),

        Task(key="webforms-u-bledy-i-doswiadczenie", domain="webforms", difficulty=5,
             tags=["statyczna"],
             title="WebForms: użytkownicy widzą techniczne błędy, wsparcie nie ma danych",
             prompt=(
                 "Po awarii użytkownik widzi stronę z technicznym opisem, a wsparcie nie potrafi "
                 "powiązać zgłoszeń z konkretnym zdarzeniem. Opisz, jak to uporządkować po obu "
                 "stronach: co pokazać użytkownikowi, co zapisać i po czym wsparcie ma odnaleźć "
                 "zdarzenie w zapisach. Opisz też, co ma zawierać komunikat dla użytkownika i po "
                 "czym powiązać go z wpisem technicznym."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["przyjazn", "zrozumia", "krótk", "krotk"],
                 ["szczegół", "szczegol", "wewnętrzn", "wewnetrzn", "wyciek", "ujawnia"],
                 ["identyfikator", "numer", "korelacj", "odniesien"],
                 ["dziennik", "log", "pełn", "peln", "stos", "kontekst"],
                 ["powiązan", "powiazan", "wyszukan", "odtworzen", "odnale"],
             ]),
             solution=(
                 "Rozdzielić dwa światy: UŻYTKOWNIK ma dostać KRÓTKI, ZROZUMIAŁY KOMUNIKAT i "
                 "IDENTYFIKATOR zdarzenia (NUMER/KOD do podania w ZGŁOSZENIU), a TECHNICZNE "
                 "SZCZEGÓŁY — STOS, KONTEKST, parametry — mają trafić wyłącznie do DZIENNIKA. To "
                 "chroni przed WYCIEKIEM informacji wewnętrznych i jednocześnie daje WSPARCIU "
                 "punkt zaczepienia: po IDENTYFIKATORZE można ODTWORZYĆ PEŁNY zapis, znaleźć "
                 "POWIĄZANE zdarzenia i WYSZUKAĆ przyczynę. Wdrożenie: jeden mechanizm obsługi "
                 "błędów dla całej aplikacji, spójny format zapisu z KORELACJĄ, komunikaty "
                 "pogrupowane według przyczyn (nie „wystąpił błąd” do wszystkiego), oraz test "
                 "sytuacji awaryjnych. Wniosek: dobry komunikat mówi, co zrobić, a dobry zapis "
                 "mówi, co się stało — nigdy odwrotnie."
             ),
             expect="Użytkownik: krótki komunikat z identyfikatorem; szczegóły w dzienniku z korelacją, jeden mechanizm obsługi błędów."),
    ]
    register(zadania)
