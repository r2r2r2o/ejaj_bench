"""Etap 28 — partia 10i: windbg, wpf (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════════════════════ WINDBG H ══
        Task(key="windbg-h-zrzut-nie-ten-proces", domain="windbg", difficulty=3,
             tags=["edge", "statyczna"],
             title="WinDbg: zrzut otwiera się, ale stos nie ma sensu",
             prompt=(
                 "Otwarto plik zrzutu z serwera firmowego. Stos wygląda na przypadkowe adresy, "
                 "nazwy funkcji się nie zgadzają, a analiza wskazuje miejsce, którego nikt nie "
                 "kojarzy. Wyjaśnij, co trzeba ustalić najpierw — od czego zależy wiarygodność "
                 "takiej analizy — i jak zorganizować pracę, by pomyłka się nie powtórzyła."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wersj", "kompilacj", "build", "numer", "zgodn", "pasuje", "ten sam", "wydani"],
                 ["symbol", "pdb", "ścieżk", "sciez", "cache"],
                 ["architektur", "bit", "x86", "x64", "proces", "zrzut", "dump"],
                 ["artefakt", "archiw", "przechowywan", "katalogowan"],
             ]),
             solution=(
                 "Najpierw sprawdzić, czy zrzut pochodzi z TEJ SAMEJ KOMPILACJI i tej samej "
                 "ARCHITEKTURY co pliki, którymi się go otwiera: inne NUMERY WERSJI/BUILD, inna "
                 "liczba BITÓW albo inny PROCES dają bezsensowny stos, bo adresy i przesunięcia "
                 "nie pasują. Potem SYMBOLE: właściwa ŚCIEŻKA do serwera symboli, właściwy CACHE i "
                 "pliki PDB dla tej kompilacji — bez nich nazwy funkcji są zgadywane, a ramki "
                 "przesunięte. Poprawka systemowa: archiwizować ARTEFAKTY (binaria + symbole + "
                 "numer kompilacji) dla każdego wydania i oznaczać ZRZUT numerem BUILD, żeby "
                 "dopasowanie było natychmiastowe. Wniosek: analiza zrzutu zaczyna się od "
                 "ustalenia tożsamości, nie od komend."
             ),
             expect="Ta sama kompilacja i architektura, właściwe PDB i ścieżka symboli; archiwizować artefakty i oznaczać zrzuty numerem build."),

        Task(key="windbg-h-watki-zakleszczenie", domain="windbg", difficulty=3,
             tags=["edge", "statyczna"],
             title="WinDbg: aplikacja stoi, a procesor jest bezczynny",
             prompt=(
                 "Program przestaje odpowiadać, ale procesor nie jest zajęty. Zrzut nie pokazuje "
                 "gorącej pętli. Wyjaśnij, jakiego rodzaju problem podejrzewać i jak go potwierdzić "
                 "w debuggerze."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zakleszczen", "zakleszcz", "blokad", "zamek", "mutex", "semafor", "czeka"],
                 ["wątk", "watek", "stos", "ramk", "callstack", "stosy"],
                 ["czekan", "oczekiwan", "wait", "sleep", "bezczynn", "zawieszon"],
                 ["wszystkie", "każd", "kazd", "porownan", "porownan", "zależnośc", "zaleznosc", "cykl"],
             ]),
             solution=(
                 "Bezczynny procesor przy zawieszeniu wskazuje na CZEKANIE, nie na liczenie: "
                 "najczęściej ZAKLESZCZENIE na BLOKADACH (ZAMEK, MUTEX, SEMAFOR) albo czekanie na "
                 "operację, która nigdy się nie zakończy (oczekiwanie na WAIT, uśpienie, "
                 "synchroniczne wezwanie do zablokowanego zasobu). Potwierdzenie: przejrzeć "
                 "STOSY WSZYSTKICH WĄTKÓW (nie tylko bieżącego), znaleźć te w stanie "
                 "OCZEKIWANIA i sprawdzić, na czym CZEKAJĄ. Kluczowe jest PORÓWNANIE "
                 "ZALEŻNOŚCI: wątek A trzyma zamek, którego chce B, a B trzyma ten, którego chce "
                 "A — CYKL w grafie oczekiwań. Wniosek: przy zawieszeniu patrzy się na wszystkie "
                 "wątki naraz i szuka cyklu, a nie na jeden najgorętszy."
             ),
             expect="Czekanie na blokadach, nie gorąca pętla; przejrzeć stosy wszystkich wątków i znaleźć cykl zależności."),

        # ═════════════════════════════════════════════════════════════════════════ WINDBG V ══
        Task(key="windbg-v-pamiec-rosnaca", domain="windbg", difficulty=4,
             tags=["statyczna"],
             title="WinDbg: pamięć rośnie z godziny na godzinę",
             prompt=(
                 "Proces zajmuje coraz więcej pamięci, aż zostaje zrestartowany. Opisz, jak w "
                 "debuggerze podejść do takiego problemu i co pozwala odróżnić dwa różne rodzaje "
                 "przyczyn."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["sterta", "heap", "alokacj", "obiekt", "typ", "rozmiar"],
                 ["statystyk", "podsumowan", "zestawien", "grupowan", "najwięcej", "najwiecej"],
                 ["uchwyt", "handle", "uchwyt", "zasob", "zwalnian", "zwolnien", "wyciek"],
                 ["narast", "wzrost", "przyrost", "porownan", "porownan", "dwa zrzuty", "dwóch zrzutów", "dwoch zrzutow"],
             ]),
             solution=(
                 "Zacząć od STATYSTYK STERTY: podsumowanie według TYPÓW z liczbą i ROZMIAREM "
                 "obiektów pokazuje, co dominuje i rośnie. Potem PORÓWNANIE DWÓCH ZRZUTÓW z "
                 "odstępem czasu: PRZYROST według typu wskazuje sprawcę WZROSTU, a nie tylko "
                 "największego konsumenta. Drugi, odrębny rodzaj przyczyny to WYCIEK ZASOBÓW "
                 "poza stertą — UCHWYTY i obiekty systemowe: wtedy sterta wygląda niewinnie, a "
                 "rośnie liczba UCHWYTÓW/ZASOBÓW i trzeba je zliczyć według typu. Dopiero mając "
                 "typ i wzorzec, przegląda się obiekty i ścieżki, które je trzymają. Wniosek: "
                 "najpierw ZESTAWIENIE i GRUPOWANIE, nie przeglądanie pojedynczych obiektów."
             ),
             expect="Statystyki sterty według typów, porównanie dwóch zrzutów; odróżnić wyciek na stercie od wycieku uchwytów/zasobów."),

        Task(key="windbg-v-symbole-prywatne", domain="windbg", difficulty=4,
             tags=["statyczna"],
             title="WinDbg: nazwy funkcji zasłonięte w analizie zrzutów",
             prompt=(
                 "Zespół chce analizować zrzuty z produkcji, ale nie chce udostępniać plików "
                 "diagnostycznych poza firmę. Wyjaśnij, jak pogodzić dokładność analizy z ochroną "
                 "informacji i co się wtedy traci."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["symbol", "pdb", "prywatn", "publiczn"],
                 ["nazw", "funkcj", "pełn", "peln", "szczegół", "szczegol", "struktur", "typ"],
                 ["wewnętrzn", "wewnetrzn", "lokaln", "u siebie", "wewnątrz", "u nas"],
                 ["ślad", "slad", "stos", "ramk", "zrzut", "adres"],
             ]),
             solution=(
                 "Rozdzielić SYMBOLE na PUBLICZNE (z nazwami FUNKCJI i adresami) i PRYWATNE (z "
                 "PEŁNYMI informacjami o TYPACH, STRUKTURACH i zmiennych lokalnych). Wystawia się "
                 "serwer z wersją PUBLICZNĄ, która pozwala odczytać ŚLAD/STOS i ramki, ale nie "
                 "pokazuje wewnętrznych STRUKTUR. Pełną analizę z PRYWATNYMI symbolami prowadzi "
                 "się WEWNĄTRZ firmy na tym samym zrzucie — trzeba tylko zachować zgodność "
                 "identyfikatora kompilacji. Co się traci: analiza na zewnątrz jest ograniczona "
                 "(brak typów, mniej dokładne ramki, brak dostępu do pól), a każda głębsza sprawa "
                 "wymaga przekazania ZRZUTU do środka. Wniosek: to kompromis między dokładnością i "
                 "ochroną, a nie darmowe rozwiązanie."
             ),
             expect="Rozdział symboli publicznych i prywatnych, serwer publiczny, pełna analiza wewnątrz; traci się typy i szczegóły."),

        # ═════════════════════════════════════════════════════════════════════════ WINDBG U ══
        Task(key="windbg-u-produkcja-bez-debuggera", domain="windbg", difficulty=5,
             tags=["statyczna"],
             title="WinDbg: jak zbierać dane o awariach z produkcji",
             prompt=(
                 "Aplikacja działa u klientów i nie wolno podłączać do niej debuggera, a awarie "
                 "trzeba wyjaśniać. Opisz strategię zbierania wystarczających danych i jej "
                 "ograniczenia."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zrzut", "dump", "pamiec", "pełn", "peln", "mini"],
                 ["konfiguracj", "włącz", "wlacz", "zapis", "katalog", "polityk", "rejestr"],
                 ["symbol", "pdb", "wersj", "kompilacj", "build", "archiw"],
                 ["rozmiar", "dysk", "obciążen", "obciazen", "narzut", "koszt", "wydajnośc"],
                 ["poufnośc", "poufnos", "dane osob", "wrazliw", "wrażliw", "szyfrowan", "przekazywan"],
             ]),
             solution=(
                 "Strategia: (1) WŁĄCZYĆ automatyczne ZRZUTY przy awarii przez KONFIGURACJĘ "
                 "systemu/REJESTR, z JEDNYM KATALOGIEM i POLITYKĄ rotacji; wybrać właściwy typ "
                 "(pełny zrzut pamięci jest ogromny, więc często wystarczy zrzut z danymi "
                 "wątków); (2) ARCHIWIZOWAĆ SYMBOLE i NUMERY KOMPILACJI — zrzut bez zgodnych "
                 "symboli jest bezużyteczny; (3) ograniczyć NARZUT: zrzuty tylko przy wyjątkach, "
                 "limit ROZMIARU i DYSKU, żeby awaria nie zapełniła dysku klienta; (4) zadbać o "
                 "PRZEKAZYWANIE i POUFNOŚĆ — zrzut zawiera dane osobowe i dane WRAŻLIWE, więc "
                 "potrzebna jest zgoda, SZYFROWANIE, kontrola dostępu i procedura usuwania. "
                 "Ograniczenia: zrzut pokazuje stan, nie historię — do przyczyny potrzebne są "
                 "LOGIKA i LOGI; nie każdą awarię da się odtworzyć; a gdy klient nie dostarczy "
                 "zrzutu, pozostaje analiza po objawach. Wniosek: skuteczność zależy od "
                 "przygotowania przed awarią, nie od umiejętności po."
             ),
             expect="Automatyczne zrzuty z konfiguracji, archiwum symboli, limity rozmiaru i dysku, szyfrowanie i zgody; zrzut to stan, nie historia."),

        Task(key="windbg-u-warsztat-analizy", domain="windbg", difficulty=5,
             tags=["statyczna"],
             title="WinDbg: zespół nie umie analizować zrzutów",
             prompt=(
                 "Zespół dostaje zrzuty, ale analiza kończy się na pierwszych komendach i "
                 "zgadywaniu. Opisz, jak zbudować powtarzalny proces analizy i czego w nim nie "
                 "może zabraknąć."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["procedur", "powtarzaln", "krok", "scenariusz", "lista", "notatk"],
                 ["symbol", "ścieżk", "sciez", "konfiguracj", "skrypt", "startow"],
                 ["hipotez", "potwierdz", "zapis", "wniosk", "dowod", "weryfikacj"],
                 ["zespoł", "zespol", "wiedzy", "szkolen", "przekazywan", "wspóln", "wspoln", "baza"],
                 ["regresj", "zapobiec", "poprawk", "przyczyn", "przyczyna", "napraw"],
             ]),
             solution=(
                 "Zbudować PROCEDURĘ: KROK po kroku lista czynności od zabezpieczenia zrzutu, "
                 "przez KONFIGURACJĘ SYMBOLI i ŚCIEŻEK (na starcie, w SKRYPCIE, żeby nie zależało "
                 "od pamięci operatora), pierwsze komendy, po zapis HIPOTEZ i ich POTWIERDZENIE "
                 "dowodami ze zrzutu. Wymagane elementy procesu: (1) notatka z każdą analizą — co "
                 "sprawdzono i jaki był wniosek, żeby nie powtarzać pracy; (2) WSPÓLNA baza "
                 "wiedzy o znanych objawach i rozwiązaniach; (3) SZKOLENIE i PRZEKAZYWANIE wiedzy "
                 "w ZESPOLE (jedna osoba, która „wszystko wie”, jest wąskim gardłem); (4) "
                 "domykanie pętli: PRZYCZYNA → POPRAWKA → sposób wykrycia REGRESJI, bo bez tego "
                 "ten sam problem wraca. Wniosek: jakość analizy to rezultat procesu i nawyków, "
                 "nie talentu; a najgorszym wynikiem jest „chyba to”, niepoparte dowodem."
             ),
             expect="Powtarzalna procedura z konfiguracją symboli, notatki i hipotezy z dowodami, wspólna baza wiedzy, domykanie poprawką."),

        # ═════════════════════════════════════════════════════════════════════════════ WPF H ══
        Task(key="wpf-h-binding-null", domain="wpf", difficulty=3,
             tags=["edge", "statyczna"],
             title="WPF: powiązanie nie działa i nie ma błędu",
             prompt=(
                 "Widok jest powiązany z właściwością, ale nic się nie pokazuje, a aplikacja nie "
                 "zgłasza wyjątku. Wyjaśnij, jak ustalić, dlaczego powiązanie nie dostarcza "
                 "danych, i jakie są najczęstsze przyczyny."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["śledzen", "sledzen", "diagnostyk", "poziom", "log", "wyjści", "wyjsc"],
                 ["ścieżk", "sciez", "nazw", "literówk", "literowk", "wielk", "wlasciwosc"],
                 ["kontekst", "datacontext", "źródł", "zrodl", "ustawion", "dziedziczon"],
                 ["tryb", "binding", "domyśln", "oneway", "twoway", "powiadomien"],
             ]),
             solution=(
                 "Powiązania nie rzucają wyjątków, tylko piszą DIAGNOSTYKĘ do LOGU/WYJŚCIA "
                 "debugowania na określonym POZIOMIE ŚLEDZENIA — to pierwsze miejsce, gdzie widać "
                 "przyczynę. Najczęstsze: (1) zła ŚCIEŻKA/NAZWA (LITERÓWKA, inna wielkość liter "
                 "przy błędzie w nazwie) albo właściwość niepubliczna; (2) brak KONTEKSTU/ŹRÓDŁA — "
                 "nie ustawiony lub nadpisany niżej w drzewie, mimo DZIEDZICZENIA; (3) właściwość "
                 "nie istnieje w chwili wiązania; (4) TRYB wiązania i brak POWIADOMIEŃ. Praktyka: "
                 "włączyć śledzenie wiązań w konfiguracji, sprawdzić wynik diagnostyki, potem "
                 "kolejno źródło, ścieżkę i tryb. Wniosek: „ciche” wiązanie jest ciche tylko do "
                 "momentu włączenia diagnostyki."
             ),
             expect="Śledzenie wiązań w logu/wyjściu; typowe: zła ścieżka/nazwa, brak DataContext, tryb i powiadomienia."),

        Task(key="wpf-h-kolekcja-bez-odswiezania", domain="wpf", difficulty=3,
             tags=["edge", "statyczna"],
             title="WPF: lista nie pokazuje nowych elementów",
             prompt=(
                 "Widok listy jest powiązany ze zbiorem danych, ale po dodaniu elementów w kodzie "
                 "lista na ekranie się nie zmienia, choć dane są. Wyjaśnij, dlaczego widok nie "
                 "reaguje, i jak to poprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["powiadomie", "zawiadomie", "notyfikacj", "obserwowal", "obserwowan"],
                 ["obserwowaln", "inotify", "powiadamia"],
                 ["dodan", "odswiez", "odśwież", "aktualizacj"],
                 ["wątk", "watek", "dispatcher", "obserwowal", "ui"],
             ]),
             solution=(
                 "Zwykła KOLEKCJA nie informuje nikogo o ZMIANACH. Widok odświeża się tylko "
                 "wtedy, gdy kolekcja zgłasza ZMIANY przez mechanizm POWIADOMIEŃ (interfejs "
                 "kolekcji obserwowalnej / zdarzenia o DODANIU i usunięciu). Poprawka: użyć "
                 "kolekcji OBSERWOWALNEJ albo samodzielnie zgłaszać zmiany przy modyfikacji. "
                 "Drugi, częsty powód braku reakcji: zmiana wykonana z innego WĄTKU niż WĄTEK "
                 "INTERFEJSU — wtedy potrzebne jest przeniesienie przez DISPATCHER. Wniosek: "
                 "widok nie „czyta danych”, tylko reaguje na powiadomienia, więc kontraktem jest "
                 "zawiadamianie o zmianach."
             ),
             expect="Kolekcja musi zgłaszać powiadomienia o zmianach (obserwowalna); modyfikacje w wątku interfejsu."),

        # ═════════════════════════════════════════════════════════════════════════════ WPF V ══
        Task(key="wpf-v-pole-vs-wlasciwosc", domain="wpf", difficulty=4,
             tags=["statyczna"],
             title="WPF: zmiana pola w modelu nie odświeża widoku",
             prompt=(
                 "W modelu widoku jedno powiązanie działa, a drugie nie, choć w kodzie wyglądają "
                 "tak samo. Wyjaśnij, od czego zależy, czy zmiana dociera do ekranu, i jak "
                 "zaprojektować model, żeby nie było wątpliwości."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pole", "właściwośc", "wlasciwosc", "akcesor", "setter"],
                 ["powiadomie", "notyfikacj", "zawiadamian", "event"],
                 ["nazw", "tekstow", "magiczn", "napis", "literow"],
                 ["wiązan", "zwiazan", "binding", "ścieżk", "sciez"],
             ]),
             solution=(
                 "Widok wiąże się z WŁAŚCIWOŚCIĄ, nie z polem: powiązanie musi mieć ŚCIEŻKĘ do "
                 "publicznego AKCESORA (GET/SET). Zmiana POLA nie jest widoczna, dopóki nie "
                 "zostanie zgłoszone POWIADOMIENIE o zmianie — a zgłasza się je dla WŁAŚCIWOŚCI. "
                 "Drugi warunek to zgodność NAZWY w powiadomieniu: jeśli nazwa jest podana jako "
                 "TEKST i się rozjedzie z rzeczywistą nazwą, powiadomienie trafia w próżnię. "
                 "Dlatego różnica „oba wyglądają tak samo” polega zwykle na tym, że jeden "
                 "przechodzi przez właściwość z powiadomieniem, a drugi nie. Projekt: tylko "
                 "właściwości publiczne, powiadomienia z nazwą wyprowadzaną z kodu (nie "
                 "literalnie powtarzaną), zero logiki w setterach poza zgłoszeniem, a stan "
                 "wyliczany z jednego źródła."
             ),
             expect="Wiązanie dotyczy właściwości z akcesorami; bez powiadomienia o zmianie i zgodnej nazwy widok się nie odświeży."),

        Task(key="wpf-v-watki-i-ui", domain="wpf", difficulty=4,
             tags=["statyczna"],
             title="WPF: aplikacja zawiesza się przy dłuższej operacji",
             prompt=(
                 "Po kliknięciu przycisku okno przestaje reagować, a o postępie prac nic nie "
                 "wiadomo aż do końca. Opisz, jak zorganizować taką operację i jak bezpiecznie "
                 "odświeżać to, co widać na ekranie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wątk", "watek", "tło", "tle", "asynchroniczn", "await", "zadani", "zadan"],
                 ["interfejs", "ui", "główn", "glown", "dispatcher", "kontekst"],
                 ["aktualizacj", "powiadomien", "marshall", "przenie"],
                 ["anulowan", "postęp", "postep", "blokad", "wyjątk", "wyjatek"],
             ]),
             solution=(
                 "Długa praca na WĄTKU INTERFEJSU blokuje pętlę komunikatów, dlatego okno nie "
                 "odpowiada. Trzeba przenieść OPERACJĘ do WĄTKU TŁA (zadanie ASYNCHRONICZNE albo "
                 "osobny wątek) i AWAIT zamiast czekać synchronicznie. Aktualizacja widoku musi "
                 "wrócić na WĄTEK INTERFEJSU (DISPATCHER/kontekst synchronizacji) — inaczej dostaje "
                 "się wyjątek albo ciche błędy; bezpiecznie jest zgłaszać POWIADOMIENIA o zmianie "
                 "po przejściu na właściwy wątek. Do tego: POSTĘP raportowany przyrostowo, "
                 "możliwość ANULOWANIA, obsługa WYJĄTKÓW z wątku tła (inaczej giną) i blokada "
                 "ponownego uruchomienia w trakcie pracy. Wniosek: interfejs ma być wolny, a "
                 "wątek tła nie może dotykać widoku bezpośrednio."
             ),
             expect="Praca w wątku tła z await, aktualizacje przez Dispatcher, postęp i anulowanie, obsługa wyjątków."),

        Task(key="wpf-v-styl-i-zasoby", domain="wpf", difficulty=4,
             tags=["statyczna"],
             title="WPF: ten sam wygląd kopiowany w wielu widokach",
             prompt=(
                 "Ten sam format przycisków i kolorów jest powtarzany w każdym widoku. Opisz, jak "
                 "to zorganizować w WPF, i co decyduje o tym, który zasób zostanie użyty."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zasob", "zasób", "slownik", "słownik", "resource", "styl"],
                 ["wspóln", "wspoln", "wielokrotn", "wielu widok", "jedn miejsc", "globaln"],
                 ["zakres", "zasięg", "zasi", "dziedzicz", "hierarch", "poziom"],
                 ["klucz", "nazw", "typ", "domyśln", "domysln", "kolejnośc", "pierwszeństw", "pierwszenstw"],
             ]),
             solution=(
                 "Wydzielić ZASOBY do WSPÓLNEGO SŁOWNIKA (dictionary) włączanego na poziomie "
                 "aplikacji, tak aby STYL i szablony były definiowane JEDEN raz i używane w WIELU "
                 "WIDOKACH. Co decyduje o wyborze: ZAKRES/HIERARCHIA — zasób znaleziony najbliżej "
                 "elementu wygrywa, potem wyżej; oraz KLUCZ/NAZWY: styl jawnie wskazany kluczem "
                 "ma pierwszeństwo przed DOMYŚLNYM dla TYPU, a przy powtórzeniu na tym samym "
                 "poziomie liczy się KOLEJNOŚĆ definicji. Praktyka: warstwy — motyw globalny "
                 "(kolory, rozmiary), style kontrolek, style lokalne widoku; zmiana wyglądu w "
                 "jednym miejscu, przewidywalne nadpisywanie. Uwaga: nadużywanie lokalnych "
                 "zasobów prowadzi do tego samego problemu w innym miejscu."
             ),
             expect="Wspólne słowniki zasobów aplikacji, zakres hierarchii decyduje o wyborze, klucz przed stylem domyślnym."),

        # ═════════════════════════════════════════════════════════════════════════════ WPF U ══
        Task(key="wpf-u-wydajnosc-duzych-list", domain="wpf", difficulty=5,
             tags=["statyczna"],
             title="WPF: lista dziesięciu tysięcy pozycji przewija się z oporem",
             prompt=(
                 "Widok pokazuje bardzo dużo elementów; przewijanie jest płynne tylko na początku, "
                 "a pamięć rośnie. Opisz, jak podejść do problemu i jakie mechanizmy pomagają."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wirtualizacj", "wirtualizacj", "recykl", "tylko widoczn", "tylko widoczne", "na żądanie"],
                 ["szablon", "złożonośc", "zlozonosc", "uproszczen", "lekki", "prosty", "grafik"],
                 ["stronic", "porcj", "przyrost", "doładowan", "doladowan", "leniw"],
                 ["pomiar", "zmierz", "profil", "czas", "wąskim gardle", "waskim gardle"],
                 ["wiązania", "powiadomien", "konwersj", "wyliczan", "odciąż"],
             ]),
             solution=(
                 "Podstawa to WIRTUALIZACJA: tworzyć i mierzyć tylko elementy WIDOCZNE (z "
                 "RECYKLINGIEM kontenerów) zamiast wszystkich naraz; przy bardzo dużych zbiorach "
                 "dochodzi STRONICOWANIE/PRZYROSTOWE DOŁADOWANIE danych. Drugi czynnik: "
                 "ZŁOŻONOŚĆ SZABLONU — rozbudowane drzewo kontrolek w każdym wierszu kosztuje "
                 "układ i render, więc upraszcza się wizualnie (LEKKI szablon, PROSTY GRAFIK, "
                 "brak efektów). Trzeci: WIĄZANIA i KONWERSJE — zbędne powiadomienia, konwersje "
                 "liczone przy każdej zmianie i WYLICZANE właściwości potrafią zjeść więcej niż "
                 "rysowanie. Czwarty: LENIWE obrazy i zasoby. Metodycznie: POMIAR (co jest WĄSKIM "
                 "GARDŁEM — układ, render, dane czy wiązania), jedna zmiana naraz i porównanie "
                 "przed/po. Wniosek: przy dużych listach wygrywa nie „szybszy kod”, a mniejsza "
                 "liczba elementów do zrobienia."
             ),
             expect="Wirtualizacja z recyklingiem, prosty szablon, stronicowanie danych, pomiar wąskiego gardła, odciążenie wiązań."),

        Task(key="wpf-u-nawigacja-i-stan", domain="wpf", difficulty=5,
             tags=["statyczna"],
             title="WPF: stan ekranów gubi się przy przełączaniu widoków",
             prompt=(
                 "Aplikacja przełącza ekrany, ale po powrocie filtry i rozwinięcia są "
                 "wyzerowane, a dane pobierane od nowa. Opisz, jak zorganizować to, co ma "
                 "przetrwać przełączenie, i jak zarządzać życiem poszczególnych ekranów."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["stan", "zapamiętan", "zapamietan", "przechowywan", "utrzyman"],
                 ["model", "viewmodel", "danych", "warstw", "oddziel", "wlasciwosc"],
                 ["cykl", "życia", "zycia", "utworzen", "odtworzen", "cache", "bufor", "trzyman"],
                 ["ład", "lad", "odśwież", "odswiez", "ponown", "raz", "leniw"],
                 ["nawigacj", "przełączan", "przelaczan", "widok", "ekran", "zakres"],
             ]),
             solution=(
                 "Stan powinien mieszkać w MODELU WIDOKU (albo szerzej: w WARSTWIE stanu), a nie "
                 "w kontrolkach: WTEDY przełączanie WIDOKÓW go nie gubi, bo nowy widok wiąże się "
                 "z tym samym modelem. Drugi element to CYKL ŻYCIA: decyzja, czy widok/model jest "
                 "TWORZONY za każdym razem, czy TRZYMANY w BUFORZE/CACHE przez czas życia "
                 "NAWIGACJI. Trzeci: ŁADOWANIE DANYCH — raz na wejście albo LENIWE, z jawnym "
                 "odświeżeniem, zamiast przy każdym powrocie. Czwarty: ZAKRES stanu — co jest "
                 "wspólne dla aplikacji, co dla ekranu, a co dla okna dialogowego. Wniosek: "
                 "problemy z „gubieniem się” stanu biorą się z trzymania go w miejscu o krótkim "
                 "ŻYCIU i z braku jawnej decyzji o ODTWORZENIU."
             ),
             expect="Stan w modelu widoku, jawny cykl życia i bufor widoków, ładowanie raz/leniwie, wyraźny zakres stanu."),
    ]
    register(zadania)
