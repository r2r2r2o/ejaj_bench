"""Etap 28 — partia 10i, dopełnienie: windbg (2 H, 2 V, 2 U) i wpf (1 H, 1 V, 2 U)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ══════════════════════════════════════════════════════════════════════ WINDBG H (2) ══
        Task(key="windbg-h-wyjatek-pierwszy", domain="windbg", difficulty=3,
             tags=["edge", "statyczna"],
             title="WinDbg: analiza wskazuje skutek, nie przyczynę",
             prompt=(
                 "Zrzut pokazuje miejsce, w którym niepowodzenie zostało już przejęte przez "
                 "warstwę wyżej, choć źródło problemu leżało wcześniej. Wyjaśnij, dlaczego "
                 "debugger staje właśnie tam, a nie u źródła, i jak ustawić przerwanie już na "
                 "samym początku łańcucha zdarzeń."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["drugi", "kolejny", "pierwsz", "ponown", "obsług", "obslug", "przechwyc", "zatrzym"],
                 ["wyjątk", "wyjatek", "dwukrotn", "dwa razy", "zgłoszen"],
                 ["śledzen", "sledzen", "log", "zapis", "kolejnośc"],
                 ["konfiguracj", "przechwytywanie", "pierwszego wyjątku", "ustawien"],
             ]),
             solution=(
                 "Debugger zatrzymuje się na miejscu, gdzie niepowodzenie zostało OBSŁUŻONE albo "
                 "PRZECHWYCONE, a nie tam, gdzie powstało — przy powtórnym zgłoszeniu widzi się "
                 "DRUGI, a nie PIERWSZY wyjątek. To typowy skutek uboczny warstw obsługi, które "
                 "zamieniają jedno niepowodzenie na inne. Dojście do źródła: włączyć zatrzymywanie "
                 "na PIERWSZYM zgłoszeniu (Ustawienia/PRZECHWYTYWANIE pierwszego wyjątku w "
                 "KONFIGURACJI), użyć ŚLEDZENIA i LOGU, które zapisują zdarzenia w KOLEJNOŚCI, i "
                 "przejrzeć zdarzenia poprzedzające w ZAPISIE. Wniosek: miejsce zatrzymania i "
                 "miejsce przyczyny to dwie różne rzeczy; trzeba jawnie poprosić debugger o "
                 "przerwanie na pierwszym zdarzeniu."
             ),
             expect="Debugger staje na obsłużonym/drugim wyjątku; włączyć zatrzymanie na pierwszym zgłoszeniu i przejrzeć log zdarzeń."),

        Task(key="windbg-h-adres-funkcji", domain="windbg", difficulty=3,
             tags=["edge", "statyczna"],
             title="WinDbg: w stosie są adresy bez nazw",
             prompt=(
                 "Na liście ramek widać wpisy z samymi liczbami, bez nazw, choć sąsiednie są "
                 "opisane. Wyjaśnij, co to oznacza i jak ustalić, skąd pochodzi taki wpis — czego "
                 "trzeba, żeby nazwy były dostępne, i co jeszcze może sprawić, że lista wygląda "
                 "niespójnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["pust", "nieznan", "???", "niezidentyfikowan", "anonimow"],
                 ["bibliotek", "dll", "zakres", "obraz"],
                 ["symbol", "pdb", "ścieżk", "sciez", "wersj", "kompilacj"],
                 ["ramk", "stos", "wywołan", "wywolan", "uszkodzon", "nadpis", "odczyt"],
             ]),
             solution=(
                 "Adres BEZ NAZWY, czyli wpis PUSTY, oznacza, że debugger NIE ZNA SYMBOLU dla tego "
                 "ZAKRESU ADRESÓW "
                 "albo adres nie należy do żadnego znanego MODUŁU (biblioteki/DLL). Przyczyny: "
                 "brakujący SYMBOL, inna WERSJA/KOMPILACJA niż plik PDB, inna ŚCIEŻKA do serwera "
                 "symboli, kod generowany dynamicznie albo USZKODZONA RAMKA stosu (NADPISANY "
                 "stos). Ustalenie przynależności: sprawdzić, w jakim MODUŁU mieści się ADRES (lista "
                 "OBRAZÓW), porównać z zakresem i zweryfikować, czy WYWOŁANIE w tej RAMCE ma sens "
                 "względem sąsiednich. Praktyka: najpierw naprawić symbole, potem sądzić stos; "
                 "pojedyncza „dziwna” ramka w środku zwykle oznacza nadpisany stos, a nie "
                 "tajemniczą funkcję."
             ),
             expect="Brak symbolu dla adresu albo obcy moduł; sprawdzić moduły, zgodność PDB i ewentualnie nadpisany stos."),

        # ══════════════════════════════════════════════════════════════════════ WINDBG V (2) ══
        Task(key="windbg-v-petla-gora", domain="windbg", difficulty=4,
             tags=["statyczna"],
             title="WinDbg: procesor zajęty w jednym wątku bez końca",
             prompt=(
                 "Jeden wątek zjada procesor, inne czekają, a aplikacja nie kończy pracy. Opisz, "
                 "jak podejść do takiego zrzutu i co pozwala wskazać winowajcę."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["który", "ktory", "ten", "wskaz", "znajdz", "najwięcej", "najwiecej", "zajęty", "zajety"],
                 ["stos", "ramk", "wywołan", "wywolan", "callstack"],
                 ["pęt", "pet", "powtarz", "cykl", "oczekiwan", "spin", "blokad"],
                 ["dwa", "dwóch", "dwoch", "porownan", "porownan", "wzor", "powtarzaln"],
             ]),
             solution=(
                 "Najpierw USTALIĆ, KTÓRY wątek faktycznie zajmuje procesor (zestawienie czasu "
                 "procesora per wątek, nie tylko bieżący wątek). Potem obejrzeć jego STOS/RAMKI "
                 "WYWOŁAŃ: jeśli powtarza się ten sam ZESPÓŁ ramek, to PĘTLA, która nie ma warunku "
                 "wyjścia albo czeka w miejscu (SPIN/obrót na BLOKADZIE). Jeśli zrzutów jest "
                 "więcej, PORÓWNANIE DWÓCH z odstępem pokazuje ten sam WZÓR — dowód powtarzalnej "
                 "pracy w miejscu. Wniosek: „zajęty procesor” to nie jeden fakt, tylko pytanie "
                 "„gdzie dokładnie i czy w kółko”; odpowiedź daje powtarzalny stos, a nie "
                 "pojedyncza migawka."
             ),
             expect="Ustalić wątek zużywający procesor, obejrzeć powtarzający się stos, porównać dwa zrzuty — pętla lub spin na blokadzie."),

        Task(key="windbg-v-pula-kontener", domain="windbg", difficulty=4,
             tags=["statyczna"],
             title="WinDbg: proces znika bez zapisu w logach aplikacji",
             prompt=(
                 "Aplikacja w kontenerze uruchamia się ponownie bez śladu w logach. Opisz, jak "
                 "ustalić, czy problem jest w aplikacji, czy poza nią — na co patrzeć: kod "
                 "wyjścia i sygnał, limity pamięci oraz dziennik gospodarza — i jakie dane trzeba "
                 "zabezpieczyć, żeby nie zginęły razem z procesem."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["status", "zakończ", "przerw", "sygnal"],
                 ["oom", "zabity", "zabici", "wyczerpan", "przekrocz"],
                 ["sterown", "systemow", "host", "warstw"],
                 ["zrzut", "dump", "konfiguracj", "włącz", "wlacz", "poza kontener"],
             ]),
             solution=(
                 "Najpierw KOD WYJŚCIA/STATUS i SYGNAŁ: gwałtowne zakończenie bez wpisu zwykle "
                 "znaczy, że proces został ZABITY z zewnątrz, a nie że sam się zakończył — typowo "
                 "przez LIMIT PAMIĘCI (OOM) albo RESTART zarządzany przez środowisko. Dane "
                 "potrzebne: LOGI oraz DZIENNIK ZDARZEŃ na poziomie SYSTEMU (nie tylko "
                 "aplikacji), metryki zużycia PAMIĘCI na tle LIMITU, oraz ZRZUT/DANE zapisane na "
                 "zewnątrz, bo plik "
                 "wewnątrz kontenera ginie razem z nim. Wniosek: brak wpisu w LOG-u aplikacji to "
                 "sygnał, że patrzy się na złą warstwę — najpierw ustalić, kto zakończył proces, "
                 "potem szukać przyczyny w kodzie."
             ),
             expect="Kod wyjścia/sygnał, limity pamięci OOM, logi gospodarza; zrzuty zapisywać poza kontenerem."),

        # ══════════════════════════════════════════════════════════════════════ WINDBG U (2) ══
        Task(key="windbg-u-rozproszony-system", domain="windbg", difficulty=5,
             tags=["statyczna"],
             title="WinDbg: awarie w systemie wielu usług",
             prompt=(
                 "Kilka usług działa razem i jedna z nich się przewraca, ale nie wiadomo która "
                 "pierwsza. Opisz, jak zorganizować diagnozowanie takiego systemu, żeby odpowiedź "
                 "była możliwa."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["korelacj", "identyfikator", "znacznik", "trace", "ślad", "slad"],
                 ["czas", "zegar", "synchroniz", "kolejnośc", "kolejnosc", "porownan"],
                 ["zrzut", "dump", "log", "dziennik", "metryk", "zbiorcz"],
                 ["centraln", "wspóln", "wspoln", "agregacj", "jedn miejsc", "przekazywan"],
                 ["scenariusz", "powtarzaln", "odtworzen", "hipotez", "weryfikacj", "dowod"],
             ]),
             solution=(
                 "Podstawa: wspólny IDENTYFIKATOR KORELACJI przekazywany między usługami i "
                 "ZAPISYWANY w każdym LOG-u/ŚLADZIE, zsynchronizowany CZAS i ZEGARY, żeby dało się "
                 "ustalić KOLEJNOŚĆ zdarzeń. Wszystkie ZRZUTY, LOGI i METRYKI mają trafiać do "
                 "CENTRALNEGO, WSPÓLNEGO miejsca z JEDNYM formatem — inaczej każda usługa mówi "
                 "własnym językiem. Metoda: najpierw ustalić PORÓWNANIEM czasów, która usługa "
                 "zawiodła pierwsza, potem zabrać ZRZUT tej usługi i analizować stan, a hipotezy "
                 "WERYFIKOWAĆ dowodami, nie przeczuciem. Do tego POWTARZALNY SCENARIUSZ: jeśli da "
                 "się ODTWORZYĆ warunki, diagnoza przestaje być zgadywaniem. Wniosek: w systemie "
                 "wielu usług kolejność zdarzeń jest cenniejsza niż jakikolwiek pojedynczy zrzut."
             ),
             expect="Korelacja i zsynchronizowany czas, centralne logi i zrzuty, ustalenie pierwszej awarii, powtarzalny scenariusz."),

        Task(key="windbg-u-dlugotrwale-sesje", domain="windbg", difficulty=5,
             tags=["statyczna"],
             title="WinDbg: proces działa tygodniami i powoli się psuje",
             prompt=(
                 "Usługa działa bez przerwy tygodniami; z czasem zwalnia, pamięć rośnie, a po "
                 "ponownym uruchomieniu problem znika. Opisz, jak prowadzić obserwację i co brać "
                 "pod uwagę, żeby znaleźć przyczynę — także gdy pojedynczy zrzut nic nie pokazuje."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zrzut", "dump", "okresow", "co jakiś czas", "co jakis czas", "porownan"],
                 ["narast", "wzrost", "trend", "przyrost"],
                 ["sterta", "heap", "uchwyt", "handle", "zasob", "fragmentacj", "zbior"],
                 ["metryk", "monitor", "pomiar", "log", "obserwacj"],
                 ["restart", "próg", "progow", "zaplanowan", "obejśc", "obejsc", "tymczasow"],
             ]),
             solution=(
                 "Prowadzić OBSERWACJĘ w czasie: METRYKI i POMIAR trendu (pamięć, liczba "
                 "UCHWYTÓW/ZASOBÓW, czas odpowiedzi), a co jakiś CZAS ZRZUTY — najlepiej serię i "
                 "PORÓWNANIE między nimi, bo pojedynczy zrzut pokazuje stan, nie NARAST. Kluczowe "
                 "rozróżnienia: wzrost STERTY (obiekty trzymane) versus wzrost liczby UCHWYTÓW "
                 "versus FRAGMENTACJA pamięci — każdy wymaga innej poprawki; dodatkowo LOG z "
                 "okresów, gdy proces zwalnia. TYMCZASOWO: zaplanowany RESTART lub próg alarmowy "
                 "jako OBEJŚCIE, ale nie jako rozwiązanie. Wniosek: problemy „z czasem” diagnozuje "
                 "się trendem i porównaniem, a nie jednym zrzutem; i trzeba mieć plan awaryjny, "
                 "zanim przyczyna zostanie znaleziona."
             ),
             expect="Seria zrzutów i porównanie, trend metryk, rozróżnienie sterty/uchwytów/fragmentacji, restart jako obejście."),

        # ════════════════════════════════════════════════════════════════════════ WPF H (1) ══
        Task(key="wpf-h-konwersja-wartosci", domain="wpf", difficulty=3,
             tags=["edge", "statyczna"],
             title="WPF: wartość logiczna pokazuje się jako tekst",
             prompt=(
                 "Właściwość typu prawda/fałsz ma sterować widocznością elementu, ale element nie "
                 "zmienia się, a w diagnostyce widać próbę zamiany jednego typu na drugi. Wyjaśnij, "
                 "gdzie leży problem i jak go rozwiązać — jakiego elementu trzeba wtedy użyć, żeby "
                 "zadziałało."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["konwerter", "konwersj", "przeliczan", "mapowan", "tłumacz"],
                 ["widocznośc", "widocznosc", "visible", "ukryty", "collapsed"],
                 ["bool", "logiczn"],
                 ["klas", "interfejs", "zarejestrow", "zasob", "parametr"],
             ]),
             solution=(
                 "Widoczność to nie prawda/fałsz: element ma osobny STAN WIDOCZNOŚCI z kilkoma "
                 "wartościami. Potrzebny jest KONWERTER, który PRZELICZY (ZMAPUJE) wartość "
                 "LOGICZNĄ na właściwy STAN — bo bez niego wiązanie próbuje dopasować typy i "
                 "zawodzi. Konwerter: KLASA implementująca właściwy INTERFEJS, ZAREJESTROWANA jako "
                 "ZASÓB i PODANA w powiązaniu; w środku obsługa obu kierunków, jeśli powiązanie ma "
                 "być dwukierunkowe, oraz wartości domyślnej dla braku danych. Alternatywy bez "
                 "konwertera: właściwość w modelu już w postaci stanu widoczności albo wyzwalacze w "
                 "stylu. Wniosek: wiązanie porównuje typy; jeśli źródło i cel mówią różnymi "
                 "typami, potrzebne jest jawne PRZELICZENIE."
             ),
             expect="Potrzebny konwerter bool→stan widoczności, zarejestrowany jako zasób; albo właściwość już w docelowym typie."),

        # ════════════════════════════════════════════════════════════════════════ WPF V (1) ══
        Task(key="wpf-v-priorytet-wiazania", domain="wpf", difficulty=4,
             tags=["statyczna"],
             title="WPF: ustawiona w kodzie wartość nie nadpisuje tej z widoku",
             prompt=(
                 "Kod ustawia właściwość elementu, ale na ekranie zostaje wartość inna, choć w "
                 "debuggerze widać wpisanie nowej. Wyjaśnij, dlaczego tak się dzieje, i jak "
                 "świadomie ustalać, która wartość wygrywa."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["priorytet", "kolejnośc", "kolejnosc", "ważniej", "wazniej", "pierwszeństw", "pierwszenstw"],
                 ["lokaln", "ustawion", "kod", "przypisan", "bezpośredn"],
                 ["wiązan", "zwiazan", "binding", "źródł", "zrodl", "zasob", "styl", "wyzwalacz"],
                 ["wyczyś", "wyczys", "usun", "nadpisz", "nadpisan", "jawn"],
             ]),
             solution=(
                 "Wartości właściwości mają ustaloną KOLEJNOŚĆ WAŻNOŚCI (PRIORYTETY): wartość z "
                 "ZASOBU lub STYLU, WYZWALACZA, WIĄZANIA i wartość ustawiona LOKALNIE w KODZIE "
                 "walczą o pierwszeństwo według ściśle określonej reguły, a przegrywająca wartość "
                 "wcale nie znika — jest tylko przesłonięta. Dlatego ustawienie w kodzie może nie "
                 "mieć efektu, jeśli mocniejszy priorytet trzyma WIĄZANIE. Ustalanie świadome: "
                 "zmieniać ŹRÓDŁO, do którego wiązanie się odwołuje, albo jawnie USUNĄĆ/NADPISAĆ "
                 "przypisanie o wyższym priorytecie i ustawić wartość LOKALNĄ. Praktyka: gdy "
                 "„ustawiam, a nie działa”, sprawdzić, skąd wartość pochodzi (diagnostyka "
                 "właściwości), zamiast ustawiać ją mocniej w kilku miejscach."
             ),
             expect="Wartości mają priorytety (styl/zasób/wyzwalacz/wiązanie/lokalna); przesłonięta wartość nie znika, usuń/zmień źródło."),

        # ════════════════════════════════════════════════════════════════════════ WPF U (2) ══
        Task(key="wpf-u-testowanie-modeli-widoku", domain="wpf", difficulty=5,
             tags=["statyczna"],
             title="WPF: logika w widoku i brak testów",
             prompt=(
                 "Zespół nie potrafi przetestować aplikacji, bo logika siedzi w obsłudze zdarzeń "
                 "okien. Opisz, jak to uporządkować, żeby dało się testować bez uruchamiania "
                 "interfejsu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["model", "viewmodel", "warstw", "wydziel", "oddziel"],
                 ["test", "jednostkow", "sprawdzen", "weryfikacj"],
                 ["interfejs", "uruchamian", "okn", "grafik", "nie zależ", "nie zalez"],
                 ["polecen", "komend", "akcj", "operacj"],
                 ["stan", "właściwośc", "wlasciwosc", "wynik", "asercj"],
             ]),
             solution=(
                 "Wydzielić logikę do MODELU WIDOKU (WARSTWY niezależnej od INTERFEJSU): stan w "
                 "WŁAŚCIWOŚCIACH, akcje jako POLECENIA/KOMENDY, a widok tylko wiąże i wyświetla. "
                 "Wtedy TESTY JEDNOSTKOWE sprawdzają zachowanie bez URUCHAMIANIA okna i bez "
                 "GRAFIKI: ustawia się wejście, wywołuje akcję i porównuje STAN/WYNIK (ASERCJE). "
                 "Warunki powodzenia: model nie odwołuje się do kontrolek, nie tworzy okien i nie "
                 "zależy od wątku interfejsu; zależności (dane, czas, usługi) wstrzykiwane, żeby "
                 "dały się zastąpić w teście. Co dalej: testy samego widoku ograniczyć do nielicznych "
                 "przypadków (wiązania Krytyczne), a resztę pokryć testami logiki. Wniosek: "
                 "testowalność to skutek architektury, a nie narzędzi — dopóki logika jest w "
                 "zdarzeniach okna, żadne narzędzie nie pomoże."
             ),
             expect="Logika w modelu widoku ze stanem i poleceniami, testy jednostkowe bez okna, wstrzykiwane zależności."),

        Task(key="wpf-u-dostepnosc-i-ux", domain="wpf", difficulty=5,
             tags=["statyczna"],
             title="WPF: aplikacja nie działa z klawiaturą i czytnikiem ekranu",
             prompt=(
                 "Użytkownicy zgłaszają, że nie da się obsłużyć aplikacji bez myszy, a czytnik "
                 "ekranu czyta niemal wszystko jako jeden przycisk. Opisz, co trzeba poprawić i "
                 "jak włączyć to do procesu pracy."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["klawiatur", "tab", "skrót", "skrot", "fokus", "kolejnośc", "kolejnosc"],
                 ["czytnik", "ekranu", "nazw", "etykiet", "opis", "rola", "dostępn"],
                 ["kontrast", "kolor", "czcionk", "rozmiar", "skalowan", "motyw"],
                 ["kontrol", "sprawdzen", "test", "przegląd", "przeglad", "narzędzi", "narzedzi"],
                 ["wymagan", "polityk", "standard", "proces", "zespoł", "zespol", "przegląd"],
             ]),
             solution=(
                 "Trzy obszary. KLASKI: pełna obsługa KLAWIATURĄ — logiczna KOLEJNOŚĆ przechodzenia "
                 "(TAB), widoczny FOKUS, SKRÓTY dla najważniejszych akcji, brak pułapek. CZYTNIK "
                 "EKRANU: każdy element musi mieć NAZWĘ/ETYKIETĘ, OPIS i właściwą ROLĘ, a grupy "
                 "porządek logiczny — inaczej wszystko czyta się jako jedna kontrolka. WYGLĄD: "
                 "KONTRAST, ROZMIAR CZCIONKI, SKALOWANIE, obsługa MOTYWU i niepoleganie wyłącznie "
                 "na KOLORZE. Proces: DOSTĘPNOŚĆ jako WYMAGANIE w kryteriach przyjęcia, "
                 "automatyczne i ręczne SPRAWDZENIA (NARZĘDZIA + test z czytnikiem), PRZEGLĄD przy "
                 "każdej zmianie widoku i STANDARD w zespole. Wniosek: dostępność nie jest "
                 "dodatkiem na koniec — jeśli nie ma jej w PROCESIE, zawsze zabraknie czasu."
             ),
             expect="Klawiatura z fokusem i skrótami, nazwy/role dla czytnika, kontrast i skalowanie, sprawdzenia i wymaganie w procesie."),
    ]
    register(zadania)
