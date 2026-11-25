"""Etap 28 — partia 10h, część 2: wcf, webforms (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ══════════════════════════════════════════════════════════════════════════ WCF H ══
        Task(key="wcf-h-kontrakt-wersja", domain="wcf", difficulty=3,
             tags=["edge", "statyczna"],
             title="WCF: dodanie metody do interfejsu zepsuło starych klientów",
             prompt=(
                 "Po dołożeniu jednej metody do serwisu część aplikacji przestała się poprawnie "
                 "łączyć, choć nie woła tej metody. Wyjaśnij, dlaczego taka zmiana może psuć "
                 "współpracę ze starymi klientami, i jak rozwijać serwis bezpiecznie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["umow", "kontrakt", "interfejs", "atrybut"],
                 ["zgodnośc", "zgodnosc", "wstecz", "kompatybiln", "niekompatybiln"],
                 ["wersj", "now", "osobn", "równolegl", "rownolegl", "nowy interfejs"],
                 ["nazw", "przestrzen", "namespace", "nazwa operacj", "opis", "wsdl"],
             ]),
             solution=(
                 "UMOWA (kontrakt) jest publicznym interfejsem, a narzędzia generują z niej opis "
                 "usługi; każda zmiana interfejsu zmienia ten opis i może zerwać ZGODNOŚĆ "
                 "WSTECZ. Dokładanie operacji bywa niekompatybilne, gdy zmienia się nazwa umowy "
                 "lub sposób jej prezentacji w opisie; jeszcze groźniejsze jest zmienianie "
                 "istniejących operacji i typów danych. Bezpieczne rozwijanie: dodawać NOWE "
                 "operacje bez ruszania starych, a zmiany niekompatybilne wprowadzać jako OSOBNĄ "
                 "WERSJĘ umowy (inna NAZWA lub PRZESTRZEŃ NAZW), utrzymywaną RÓWNOLEGLE w okresie "
                 "przejściowym. Nie zmieniać nazw operacji ani znaczenia parametrów, nie usuwać "
                 "pól bez uzgodnionego terminu. Praktyka: umowę traktować jak API — wersjonować, "
                 "testować starym klientem po każdej zmianie i pytać o telemetrię użycia, zanim "
                 "cokolwiek wyłączyć."
             ),
             expect="Kontrakt to publiczny interfejs; nowa operacja może zmienić opis — nowa umowa/namespace i wersjonowanie równoległe."),

        Task(key="wcf-h-serializacja-typy", domain="wcf", difficulty=3,
             tags=["edge", "statyczna"],
             title="WCF: pole w odpowiedzi jest puste mimo ustawionej wartości",
             prompt=(
                 "Serwer zwraca obiekt z wypełnionymi danymi, ale u klienta część pól jest pusta. "
                 "Wyjaśnij, co decyduje o tym, które pola przechodzą przez granicę, i jak to "
                 "naprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["serializacj", "serializowan", "szeregowanie", "kontrakt danych", "atrybut"],
                 ["prywatn", "publiczn", "pole", "właściwośc", "wlasciwosc", "getter", "setter", "dostęp", "dostep"],
                 ["oznacz", "oznaczen", "adnotacj", "atrybut", "deklaracj", "konfiguracj"],
                 ["domyśln", "domysln", "null", "pominięt", "pominiety", "ignorowan"],
             ]),
             solution=(
                 "Przez granicę przechodzi tylko to, co SERIALIZATOR uzna za część KONTRAKTU "
                 "DANYCH: zależą od tego OZNACZENIA/ATRYBUTY, widoczność członków (POLA "
                 "PRYWATNE i WŁAŚCIWOŚCI bez odpowiednich akcesorów wypadają), a także "
                 "KONFIGURACJA samego serializatora (tryb opt-in kontra opt-out). Dlatego obiekt "
                 "może mieć wartość u nadawcy, a u odbiorcy puste pole — nie ma błędu, jest "
                 "tylko POMINIĘTY element. Kwalifikacja: przy kontrakcie OZNACZENIOWYM "
                 "jawnie OZNACZONY (ADNOTACJA, ATRYBUT, DEKLARACJA) członek PRYWATNY też się "
                 "serializuje — pole przechodzi, bo je OZNACZONO, nie dlatego że jest publiczne. "
                 "Naprawa: jawnie OZNACZYĆ członki, które mają być przesyłane, użyć WŁAŚCIWOŚCI "
                 "z publicznym GETTEREM i SETTEREM, sprawdzić ustawienia serializacji "
                 "(kolejność, tryb, nazwy elementów) i czy nie wykluczono pola (IGNOROWANE). "
                 "Diagnostyka: przechwycić surowy komunikat i zobaczyć, czy pole w ogóle jest "
                 "w XML/JSON — to od razu rozstrzyga, czy problem jest w umowie, czy w logice. "
                 "Wartości DOMYŚLNE i NULL bywają dodatkowo pomijane w komunikacie (DOMYŚLNIE "
                 "POMINIĘTE), więc odbiorca powinien mieć zdefiniowane zachowanie dla braku "
                 "pola. DOSTĘP (dostępność) członka to warunek domyślny, nie reguła absolutna."
             ),
             expect="Serializator wysyła tylko oznaczone publiczne członki; sprawdzić atrybuty, właściwości i surowy komunikat."),

        Task(key="wcf-h-wyjatki-na-kliencie", domain="wcf", difficulty=3,
             tags=["edge", "statyczna"],
             title="WCF: klient widzi ogólny błąd zamiast przyczyny",
             prompt=(
                 "Serwis zgłasza wyjątek z czytelnym opisem, ale klient widzi tylko jedno zdanie "
                 "o niepowodzeniu i nie wie, co poszło nie tak. Wyjaśnij, dlaczego reszta "
                 "informacji nie dociera do wołającego, i co zrobić, żeby obsługa niepowodzeń była "
                 "użyteczna."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wyjątk", "wyjatk", "błąd", "blad", "szczegół", "szczegol", "stos"],
                 ["nie ujawnia", "ukryw", "ukrywan", "maskowan", "włączan", "wlaczan"],
                 ["fault", "błąd umowy", "błąd kontraktu", "blad umowy", "kontrakt", "typ błędu", "typ bledu"],
                 ["własn", "wlasn", "mapowan", "przekaz", "opak", "kod", "komunikat"],
             ]),
             solution=(
                 "Domyślnie usługa nie UJAWNIA szczegółów WYJĄTKU poza serwerem — klient dostaje "
                 "ogólny BŁĄD, żeby nie wyciekły STOSY wywołań i informacje wewnętrzne. Szczegóły "
                 "można włączyć w konfiguracji (tryb wysyłania wyjątków), ale to rozwiązanie dla "
                 "środowiska developerskiego, nie produkcyjnego. Poprawnie: zdefiniować WŁASNY "
                 "typ BŁĘDU w UMOWIE (element błędu z KODEM i KOMUNIKATEM) i MAPOWAĆ wyjątki "
                 "logiki na ten typ, a klient powinien obsługiwać go jawnie. Wtedy PRZEKAZANE są "
                 "dane potrzebne do reakcji, a nie stos wywołań. Dodatkowo: logować pełne "
                 "szczegóły po stronie serwera z identyfikatorem korelacji i zwracać ten "
                 "identyfikator klientowi — diagnostyka bez wyciekania wnętrza."),
             expect="Szczegóły wyjątku są domyślnie ukrywane; własny typ błędu w umowie i mapowanie + korelacja w logach."),

        # ══════════════════════════════════════════════════════════════════════════ WCF V ══
        Task(key="wcf-v-wydajnosc-sesja", domain="wcf", difficulty=4,
             tags=["statyczna"],
             title="WCF: tysiąc wywołań w pętli trwa minutę",
             prompt=(
                 "Klient wywołuje usługę w pętli tysiąc razy; całość trwa bardzo długo, choć "
                 "pojedyncze wywołanie jest szybkie. Wyjaśnij, gdzie znika czas, i podaj sposoby "
                 "skrócenia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["narzut", "koszt", "połączen", "połączenia", "polaczenia", "nawiązan", "nawiazan", "uwierzytelnien"],
                 ["jedn", "wielokrotn", "ponown", "współdziel", "wspoldziel", "reuse", "buforowan", "single"],
                 ["wsad", "grup", "batch", "paczk", "porcj", "jedno wywołanie", "zbiorcz"],
                 ["asynchroniczn", "równolegl", "rownolegl", "współbieżn", "wspolbiezn", "równolegle", "rownolegle"],
             ]),
             solution=(
                 "Czas znika na NARZUT połączenia: nawiązanie sesji, UWIERZYTELNIENIE, tworzenie "
                 "kanału i serializacja nagłówków powtarzają się przy każdym wywołaniu, mimo że "
                 "samo przetwarzanie jest krótkie. Sposoby: (1) WSPÓŁDZIELIĆ klienta/kanał i "
                 "tworzyć go JEDEN raz, buforować, zamiast konstruować w pętli; (2) łączyć "
                 "operacje w JEDNO WYWOŁANIE zbiorcze — grupować porcje (WSAD/BATCH) zamiast "
                 "tysiąca osobnych; (3) wywoływać RÓWNOLEGLE/asynchronicznie, jeśli operacje są "
                 "niezależne, pamiętając o limitach; (4) ograniczyć rozmiar nagłówków i "
                 "sprawdzić, czy nie włączono zbędnych zachowań (śledzenie, niezawodne "
                 "komunikaty) dla każdego wywołania. Uwaga: współdzielenie kanału ma reguły — po "
                 "błędzie kanału trzeba go odtworzyć, a klient nie zawsze jest bezpieczny dla "
                 "wielu wątków; dlatego mierzy się i wybiera świadomie."
             ),
             expect="Narzut połączenia i uwierzytelnienia; współdzielony kanał, wywołania zbiorcze i równoległe."),

        Task(key="wcf-v-binding-dobor", domain="wcf", difficulty=4,
             tags=["statyczna"],
             title="WCF: usługa dostępna tylko z sieci wewnętrznej, a klient jest poza nią",
             prompt=(
                 "Ta sama usługa działa dla aplikacji w obrębie firmy, a z zewnątrz nie można jej "
                 "osiągnąć. Wyjaśnij, co decyduje o tym zasięgu, i jak to naprawić bez "
                 "pogorszenia ochrony."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["transport", "binding", "protokół", "protokol", "kanał", "kanal", "http", "tcp"],
                 ["siec", "sieci", "port", "zapor", "firewall", "adres", "dostęp", "dostep"],
                 ["bezpieczenstw", "szyfrowan", "szyfruj", "uwierzytelnien", "certyfikat", "tls"],
                 ["proxy", "brama", "bram", "pośrednik", "posrednik", "most", "ekspozycj"],
             ]),
             solution=(
                 "O zasięgu decyduje KANAŁ i wdrożenie razem: BINDING wybiera TRANSPORT "
                 "(PROTOKÓŁ, HTTP, TCP), a SIEC (ZAPORA/firewall, PORT, ADRES, DOSTĘP) decyduje, "
                 "skąd ten transport jest osiągalny. Kwalifikacja: TCP jest routowalny — "
                 "„intranet-only” to KONFIGURACJA sieci, nie cecha protokołu; nie wolno mylić "
                 "TCP z potokiem nazwanym (ten naprawdę nie wychodzi z maszyny). Jeśli wewnątrz "
                 "działa, a z zewnątrz nie, to zwykle zaporze/ADRESOWI nie ma czego przekazać "
                 "albo brak autoryzowanej ścieżki. Naprawa bez osłabiania zabezpieczeń: "
                 "autoryzowany przegląd, na zewnątrz wspierany PROTOKÓŁ za zgodą właściciela "
                 "sieci (HTTP/HTTPS z TLS i UWIERZYTELNieniem — CERTYFIKAT klienta albo token), "
                 "klient zgodny z nowym KANAŁEM, ewentualnie za PROXY/BRAMĄ (POŚREDNIK), która "
                 "kończy połączenie i przekazuje dalej — a nie otwierać wewnętrznego PORTU "
                 "na świat. Trzeba też przemyśleć model uwierzytelnienia: to, co wystarczało "
                 "wewnątrz, na zewnątrz wymaga silniejszego. Wniosek: wybór KANAŁU to decyzja "
                 "o ZASIĘGU i SZYFROWANIU jednocześnie, a nie tylko o wydajności; EKSPOZYCJA "
                 "zawsze za zgodą, nie przez obejście."
             ),
             expect="Binding decyduje o transporcie i zasięgu; na zewnątrz HTTP/HTTPS z TLS, uwierzytelnienie i brama."),

        Task(key="wcf-v-instancja-stan", domain="wcf", difficulty=4,
             tags=["statyczna"],
             title="WCF: licznik w usłudze rośnie inaczej niż oczekiwano",
             prompt=(
                 "Usługa trzyma licznik w prywatnym polu klasy i jego wartość zachowuje się "
                 "nieprzewidywalnie: raz narasta, a raz przy kolejnym żądaniu zaczyna się od zera. "
                 "Wyjaśnij, od czego zależy, jak długo żyje klasa obsługująca żądanie, i jak "
                 "utrzymać dane między wezwaniami."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["cykl", "życia", "zycia", "instancj", "obiekt"],
                 ["pojedyncz", "wielokrotn", "na wywołanie", "na sesj", "per call", "per session", "tryb"],
                 ["stan", "współdzielon", "wspoldzielon", "pole", "wspoldzielon", "trwa"],
                 ["zależnośc", "zaleznosc", "współbieżn", "wspolbiezn", "zamek", "blokad", "magazyn"],
             ]),
             solution=(
                 "To kwestia CYKLU ŻYCIA: usługa ma tryb INSTANCJOWANIA — obiekt na WYWOŁANIE, "
                 "obiekt na SESJĘ albo jeden WSPÓŁDZIELONY obiekt. Przy trybie na wywołanie każde "
                 "ŻĄDANIE dostaje nowy obiekt, więc POLA zerują się między wywołaniami; przy "
                 "współdzielonym to samo pole żyje długo, ale dostęp musi być bezpieczny "
                 "WSPÓŁBIEŻNIE (ZAMEK/BLOKADA), inaczej licznik gubi inkrementacje. Niezależnie "
                 "od trybu stan biznesowy należy trzymać w MAGAZYNIE zewnętrznym (baza, pamięć "
                 "podręczna współdzielona), a nie w polach usługi — wtedy nie zależy od ŻYCIA "
                 "obiektu i przetrwa restart. Wniosek: stan w polach to pułapka; trzeba jawnie "
                 "wybrać tryb i albo dodać synchronizację, albo przenieść ZALEŻNOŚĆ do magazynu."
             ),
             expect="Tryb instancjonowania (na wywołanie/na sesję/współdzielony) decyduje o polach; stan w magazynie i synchronizacja."),

        # ══════════════════════════════════════════════════════════════════════════ WCF U ══
        Task(key="wcf-u-utrzymanie-uslugi", domain="wcf", difficulty=5,
             tags=["statyczna"],
             title="WCF: usługa używana przez wiele aplikacji, brak planu rozwoju",
             prompt=(
                 "Usługa obsługuje aplikacje desktopowe, mobilne i integrację partnerską. Każda "
                 "grupa ma inne potrzeby, a każda zmiana kończy się awarią u kogoś. Opisz plan "
                 "uporządkowania i wskaż, co jest trudne."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["umow", "kontrakt", "interfejs", "opis", "wsdl"],
                 ["wersj", "now", "osobn", "równolegl", "rownolegl", "rozdziel"],
                 ["zgodnośc", "zgodnosc", "wstecz", "niekompatybiln", "okres przejściow", "okres przejsciow"],
                 ["telemetr", "metryk", "użycie", "uzycie", "któr", "ktory", "monitor", "zużycie", "zuzycie"],
                 ["wspóln", "wspoln", "warstw", "adapter", "pośredn", "posredn", "logik"],
             ]),
             solution=(
                 "Plan: (1) ustalić, że UMOWA to produkt — z WERSJONOWANIEM i jawną polityką "
                 "ZGODNOŚCI WSTECZ; (2) rozdzielić potrzeby: wspólną LOGIKĘ trzymać w jednej "
                 "WARSTWIE, a dla różnych grup wystawić osobne UMOWY (wersje) zamiast jednego "
                 "konglomeratu z opcjonalnymi polami; (3) zmiany niekompatybilne wdrażać jako "
                 "NOWĄ wersję RÓWNOLEGLE, z OKRESEM PRZEJŚCIOWYM i datą wyłączenia starej; (4) "
                 "mieć TELEMETRIĘ UŻYCIA — które operacje i wersje woła który klient; bez tego "
                 "wyłączenie jest zgadywaniem; (5) POŚREDNIA WARSTWA (ADAPTER) po stronie "
                 "odbiorców, żeby zmiany kontraktu nie rozchodziły się po całym kodzie. Trudne: "
                 "koordynacja zespołów o różnych cyklach wydawniczych; utrzymywanie kilku wersji "
                 "naraz (koszt i ryzyko rozjazdu logiki); klienci, których nie da się zmienić "
                 "(stare aplikacje desktopowe); brak telemetrii, który blokuje wygaszanie; oraz "
                 "„drobne” wyjątki w kontrakcie, które z czasem tworzą nieprzewidywalne API."
             ),
             expect="Kontrakt jako produkt z wersjami, wspólna logika i osobne umowy, telemetria użycia, warstwa pośrednia; trudna koordynacja."),

        Task(key="wcf-u-diagnostyka-rozproszona", domain="wcf", difficulty=5,
             tags=["statyczna"],
             title="WCF: zgłoszenia o wolnych odpowiedziach bez wspólnego obrazu",
             prompt=(
                 "Użytkownicy zgłaszają wolne odpowiedzi, ale logi aplikacji i usług nie układają "
                 "się w jeden obraz, bo każdy zapisuje po swojemu. Opisz, co wprowadzić, żeby "
                 "dało się odpowiedzieć na pytanie „gdzie to zwalnia”."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["korelacj", "identyfikator", "trace", "znacznik", "numer żądania"],
                 ["śledzen", "sledzen", "ślad", "slad", "rozproszon", "rozproszon", "wywołan", "wywolan"],
                 ["czas", "czasu", "opóźnien", "opoznien", "zmierzon", "pomiar", "durat"],
                 ["standard", "wspóln", "wspoln", "format", "jednolity", "uzgodnion", "konwencj"],
                 ["próbkowan", "probkowan", "narzut", "koszt", "wydajnośc", "wydajnosc", "objętośc", "objetosc"],
             ]),
             solution=(
                 "Wprowadzić ŚLEDZENIE ROZPROSZONE: każdemu żądaniu nadać IDENTYFIKATOR "
                 "KORELACJI, przekazywany w każdym WYWOŁANIU, i zapisywać ZNACZNIK CZASU oraz "
                 "CZAS trwania (DURACJĘ) każdego etapu. Wszystkie warstwy muszą pisać w JEDNYM, "
                 "UZGODNIONYM FORMALNIE FORMACIE do wspólnego miejsca — inaczej każdy zespół ma "
                 "własne logi i nikt nie układa obrazu. To daje ŚLAD pokazujący, gdzie powstało "
                 "OPÓŹNIENIE. Uwagi praktyczne: PRÓBKOWANIE przy dużym ruchu, bo pełne ślady "
                 "generują ogromny NARZUT objętości i kosztu; synchronizacja zegarów; rozróżnienie "
                 "czasu oczekiwania (sieć, kolejka) od czasu przetwarzania. Warunek konieczny: "
                 "identyfikator musi przechodzić przez WSZYSTKIE wywołania, także asynchroniczne i "
                 "przez granice usług — inaczej ślad się urywa i pytanie „gdzie to zwalnia” "
                 "znów pozostaje bez odpowiedzi."
             ),
             expect="Identyfikator korelacji, śledzenie rozproszone z czasem trwania, wspólny format i miejsce, próbkowanie i zegary."),

        # ══════════════════════════════════════════════════════════════════════ WEBFORMS H ══
        Task(key="webforms-h-viewstate-rozmiar", domain="webforms", difficulty=3,
             tags=["edge", "statyczna"],
             title="WebForms: strona wysyła ogromne żądania zwrotne",
             prompt=(
                 "Formularz z dużą tabelą edytowalną zwalnia, a w każdym wierszu siedzi po kilka "
                 "pól. Przy każdym kliknięciu przeglądarka przesyła w obie strony znaczną ilość "
                 "danych, których użytkownik nie widzi. Wyjaśnij, skąd się biorą, i jak "
                 "zmniejszyć ich ilość bez psucia działania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["viewstate", "ukryw", "serializowan"],
                 ["kontrolk", "siatk", "grid", "wiersz"],
                 ["wyłącz", "wylacz", "na poziomie kontrolk", "selektywn"],
                 ["postback", "rozmiar", "bajt", "wielko"],
             ]),
             solution=(
                 "Dane w każdym żądaniu to VIEWSTATE — serializowany STAN wszystkich KONTROLEK "
                 "strony, przenoszony w ukrytym polu. Przy SIATCE z KONTROLKAMI w każdym WIERSZU "
                 "daje ROZMIAR rzędu setek KILOBAJTÓW, powtarzany przy każdym POSTBACKu. Ograniczenie: WYŁĄCZYĆ stan tam, gdzie nie jest potrzebny — "
                 "SELEKTYWNIE, na POZIOMIE KONTROLKI (dane odtwarzane z bazy przy każdym żądaniu "
                 "nie muszą podróżować), a nie globalnie na STRONIE, jeśli inne kontrolki go "
                 "potrzebują. Dodatkowo: zamiast siatki z kontrolkami w każdym wierszu użyć "
                 "lżejszego renderowania, dzielić stronicę, przenosić stan do pamięci serwera "
                 "(przy uważaniu na pamięć i identyfikację użytkownika) i włączyć kompresję. "
                 "Uwaga: wyłączenie stanu zmienia zachowanie — trzeba sprawdzić zdarzenia i "
                 "odtworzenie danych po odświeżeniu."
             ),
             expect="ViewState serializuje stan kontrolek i rośnie z siatką; wyłączać selektywnie na kontrolkach, stronicować."),

        Task(key="webforms-h-sesja-a-sklep", domain="webforms", difficulty=3,
             tags=["edge", "statyczna"],
             title="WebForms: koszyk w pamięci serwera ginie po restarcie",
             prompt=(
                 "Sklep trzyma zawartość koszyka po stronie aplikacji; po ponownym uruchomieniu "
                 "witryny klienci tracą zawartość, a przy kilku maszynach koszyk bywa niespójny. "
                 "Wyjaśnij przyczyny i wskaż lepsze miejsce przechowywania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["sesj", "stan", "pamięc", "pamiec", "proces"],
                 ["restart", "recykl", "przeładowan", "przeladowan", "utrat", "ginie", "znika"],
                 ["serwer", "maszyn", "węzł", "wezl", "wiele", "rozproszon", "rozproszon"],
                 ["trwa", "baz", "magazyn", "cookie", "identyfikator", "zapisan"],
             ]),
             solution=(
                 "Dwie przyczyny: (1) stan SESJI trzymany w PAMIĘCI PROCESU znika przy RESTARCIE/"
                 "RECYKLINGU aplikacji, bo był tylko w pamięci; (2) przy WIELU SERWERACH każdy ma "
                 "własną pamięć, więc żądanie trafiające na inną MASZYNĘ/WĘZEŁ widzi pustą sesję, "
                 "chyba że jest przyklejanie sesji (kruche i nierówne). Lepsze miejsce: TRWAŁY "
                 "MAGAZYN — BAZA albo rozproszona pamięć podręczna jako wspólne źródło, z kluczem "
                 "będącym IDENTYFIKATOREM sesji/koszyka z COOKIE. Wtedy restart nie gubi danych, a "
                 "każdy serwer czyta to samo. Dodatkowo: koszyk warto wiązać z kontem, a nie tylko "
                 "z sesją, i mieć politykę wygasania nieużywanych. Uwaga na dane wrażliwe: nie "
                 "trzymać ich w COOKIE jawnie; cookie ma tylko identyfikator."
             ),
             expect="Sesja w pamięci procesu ginie przy restarcie i nie jest wspólna dla serwerów; trwały magazyn z identyfikatorem w cookie."),

        # ══════════════════════════════════════════════════════════════════════ WEBFORMS V ══
        Task(key="webforms-v-postback-a-logika", domain="webforms", difficulty=4,
             tags=["statyczna"],
             title="WebForms: dane pobrane dwa razy albo wcale",
             prompt=(
                 "Strona raz wykonuje zapytanie do bazy dwa razy, a raz w ogóle go nie wykonuje — "
                 "zależnie od tego, czy przyszło kliknięcie. Wyjaśnij, jak rozróżnić sytuacje i "
                 "gdzie umieścić logikę."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pierwsz", "pierwsze wejści", "pierwsze wejscie", "odpowiedź zwrotn", "odpowiedz zwrotn", "postback"],
                 ["warunk", "rozróżni", "rozrozni", "sprawdzen", "flaga", "ispostback"],
                 ["zdarzen", "obsług", "obslug", "etap", "kolejnośc", "kolejnosc"],
                 ["ładuj", "laduj", "wypełniaj", "wypelniaj", "dane", "bindowan"],
             ]),
             solution=(
                 "Trzeba rozróżnić PIERWSZE WEJŚCIE od ODPOWIEDZI ZWROTNEJ (POSTBACK) i nie "
                 "mieszać faz: dane wypełnia się WARUNKOWO, tzn. pełne ŁADOWANIE danych tylko przy "
                 "pierwszym wejściu, a przy odpowiedzi zwrotnej po sprawdzeniu WARUNKU/flagi. "
                 "Drugi problem to KOLEJNOŚĆ: wypełnianie w fazie, która biegnie przed obsługą "
                 "ZDARZEŃ, nadpisuje wybór użytkownika; dlatego odczyt i bindowanie powinny być w "
                 "jawnym ETAPIE, świadomie wybranym. Praktyka: dane odtwarzać z widoku stanu albo "
                 "ładować ponownie tylko wtedy, gdy to konieczne; logikę biznesową umieszczać w "
                 "obsłudze zdarzeń, a nie w ogólnym przebiegu strony. Test: wejście bezpośrednie "
                 "i kliknięcie powinny dać tę samą zawartość, ale różną liczbę OPERACJI na bazie "
                 "— to widać w logach zapytań."
             ),
             expect="Rozróżnić pierwsze wejście od postbacku, warunkowe ładowanie, logika w obsłudze zdarzeń i właściwy etap."),

        Task(key="webforms-v-kontrolki-dynamiczne", domain="webforms", difficulty=4,
             tags=["statyczna"],
             title="WebForms: kontrolki dodane w kodzie znikają po kliknięciu",
             prompt=(
                 "Kontrolki dodawane w kodzie są widoczne po pierwszym otwarciu strony, ale po "
                 "kliknięciu przycisku znikają, a wpisane w nich wartości giną. Wyjaśnij, dlaczego "
                 "strona ich nie pamięta, i jak to poprawić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["odtworz", "odtworzen", "ponown", "każd", "kazd", "żądani", "zadani"],
                 ["stan", "widok", "viewstate", "utrat", "ginie", "przepad"],
                 ["faz", "etap", "init", "wczesn", "przed", "ładowan", "ladowan"],
                 ["identyfikator", "nazw", "spójn", "spojn", "ten sam", "kolejnośc", "kolejnosc"],
             ]),
             solution=(
                 "Kontrolki tworzone w kodzie nie są częścią strony z pliku, więc strona ich nie "
                 "ODTWARZA automatycznie — a skoro ich nie ma w momencie odczytu STANU i "
                 "odtworzenia, ich wartości giną. Trzeba tworzyć je PONOWNIE przy KAŻDYM ŻĄDANIU, "
                 "w odpowiednio WCZESNEJ FAZIE/ETAPIE (przed ładowaniem stanu i obsługą ZDARZEŃ), "
                 "na podstawie danych trwałych (np. liczby wierszy z bazy). Warunki: ta sama "
                 "KOLEJNOŚĆ i te same identyfikatory/NAZWY przy każdym tworzeniu, inaczej "
                 "mechanizm nie dopasuje kontrolek do zapamiętanego stanu. Wniosek: struktura "
                 "dynamiczna musi być odtwarzalna z danych, a nie tylko z pierwotnego zdarzenia; "
                 "gdy tak jest, wartości i zdarzenia przetrwają kliknięcia."
             ),
             expect="Kontrolki trzeba odtwarzać przy każdym żądaniu w wczesnej fazie, w tej samej kolejności i z tymi samymi identyfikatorami."),

        Task(key="webforms-v-walidacja-klient-serwer", domain="webforms", difficulty=4,
             tags=["statyczna"],
             title="WebForms: walidacja w przeglądarce przepuszcza złe dane",
             prompt=(
                 "Formularz ma walidację po stronie przeglądarki, a i tak do bazy trafiają "
                 "niepoprawne wartości. Wyjaśnij, gdzie trzeba powtórzyć sprawdzanie i dlaczego "
                 "samo sprawdzenie w przeglądarce nie wystarcza."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pominięt", "pominiety", "obejśc", "obejsc", "wyłączon", "wylaczon", "ręczn", "reczn", "nie ufa"],
                 ["serwer", "stronie serwera", "po stronie serwera", "po stronie usług"],
                 ["powtórz", "powtorz", "te same reguł", "te same regul", "wspóln", "wspoln", "jedno źródł"],
                 ["bezpieczenstw", "wstrzykn", "wstrzykniec", "uprawnie", "spójnośc", "spojnosc"],
             ]),
             solution=(
                 "Sprawdzenie w PRZEGLĄDARCE jest wyłącznie wygodą dla użytkownika: można je "
                 "WYŁĄCZYĆ, OBEJŚĆ albo wysłać żądanie RĘCZNIE, więc nigdy nie jest "
                 "zabezpieczeniem. Dlatego te same reguły trzeba POWTÓRZYĆ PO STRONIE SERWERA — "
                 "najlepiej w JEDNYM WSPÓLNYM ŹRÓDLE (wspólne reguły używane po obu stronach), "
                 "żeby nie rozjechały się z czasem. Walidacja serwerowa chroni przed niepoprawnymi "
                 "danymi, WSTRZYKNIĘCIEM treści, obejściem UPRAWNIEŃ i utratą SPÓJNOŚCI, a także "
                 "służy jako miejsce komunikatów błędów. Wniosek: przeglądarka filtruje, serwer "
                 "decyduje — jeśli reguła istnieje tylko po jednej stronie, to jest tylko po "
                 "niewłaściwej."
             ),
             expect="Walidacja przeglądarkowa jest do obejścia; te same reguły po stronie serwera w jednym źródle."),

        # ══════════════════════════════════════════════════════════════════════ WEBFORMS U ══
        Task(key="webforms-u-migracja-na-nowoczesny-stos", domain="webforms", difficulty=5,
             tags=["statyczna"],
             title="WebForms: duża aplikacja do przepisania etapami",
             prompt=(
                 "Firma ma rozbudowaną aplikację WebForms i chce ją stopniowo przenosić na nowszy "
                 "stos. Opisz strategię, wskaż kolejność kroków i ryzyka, których nie da się "
                 "uniknąć."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["etap", "krok", "stopniow", "inkrementaln", "po kolei", "fragment"],
                 ["współistnien", "wspolistnien", "obok", "równolegle", "rownolegle", "hybryd"],
                 ["logik", "warstw", "wydziel", "oddziel", "biznesow"],
                 ["uwierzytelnien", "sesj", "tożsamośc", "tozsamosc", "wspóln", "wspoln", "nagłów", "naglow"],
                 ["test", "regresj", "zachowan", "charakterystyk", "pokryc", "pomiar"],
             ]),
             solution=(
                 "Strategia: migracja INKREMENTALNA, FRAGMENT po FRAGMENCIE, z WSPÓŁISTNIENIEM "
                 "starzenia i nowego stosu (HYBRYDA) przez długi czas — próba przepisania „na raz” "
                 "to niemal zawsze porażka. Kolejność: (1) WYDZIELIĆ LOGIKĘ biznesową do WARSTWY "
                 "niezależnej od widoku, bo to ona ma największą wartość i najdłużej żyje; (2) "
                 "zacząć od modułów o małym ruchu i luźnych zależnościach; (3) ujednolicić "
                 "UWierzytelnienie, SESJĘ i TOŻSAMOŚĆ oraz ruting/nagłówki, żeby oba światy "
                 "widziały tego samego użytkownika; (4) utrzymywać wspólną bazę i kontrakty, ale "
                 "oddzielić warstwę dostępu. Ryzyka, których nie da się uniknąć: PODWÓJNE "
                 "utrzymywanie w okresie przejściowym, rozjazd logiki kopiowanej do dwóch miejsc, "
                 "stan VIEWSTATE/stan widoku nieprzenośny wprost, ukryte zależności (kontrolki "
                 "trzecich firm, komponenty) oraz spadek morale zespołu przy długim projekcie bez "
                 "widocznych efektów. Dlatego kluczowe są TESTY REGRESJI i ZACHOWANIA (pomiar, że "
                 "nowy fragment działa jak stary), kolejność według ryzyka i widoczne kamienie "
                 "milowe."
             ),
             expect="Migracja inkrementalna z współistnieniem, wydzielenie logiki, wspólna tożsamość, testy regresji; ryzyko podwójnego utrzymania."),

        Task(key="webforms-u-bezpieczenstwo-stanu", domain="webforms", difficulty=5,
             tags=["statyczna"],
             title="WebForms: stan przeglądany z zewnątrz i podmieniane dane formularza",
             prompt=(
                 "Ktoś z zewnątrz potrafi odczytać zawartość ukrytych pól strony i podmienić "
                 "wartości wysyłane do serwera. Opisz, co trzeba zabezpieczyć i jak to zrobić "
                 "systemowo."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["podpis", "sygnatur", "integralnośc", "integralnos", "szyfrowan", "szyfruj"],
                 ["klucz", "maszynow", "per użytkownik", "na użytkownika", "rotacj", "przechowywan"],
                 ["nie ufa", "nie ufac", "nigdy", "walidacj", "sprawdzen", "po stronie serwera"],
                 ["uprawnie", "autoryzacj", "rol", "zakres", "polityk"],
                 ["wrażliw", "wrazliw", "tajn", "sekret", "danych osobow", "identyfikator"],
             ]),
             solution=(
                 "Ukryte pola nie są tajne — wszystko, co wysyłasz do przeglądarki, użytkownik "
                 "widzi i może zmienić. Zabezpieczenia: (1) PODPIS (sygnatura integralności, "
                 "opcjonalnie SZYFROWANIE) stanu, z KLUCZEM trzymanym po stronie serwera, "
                 "najlepiej PER UŻYTKOWNIK/MASZYNĘ z ROTACJĄ, żeby nie dało się podmienić ani "
                 "odtworzyć z innej sesji; (2) ZASADA: NIGDY NIE UFAĆ danym z przeglądarki — "
                 "każda wartość podlega WALIDACJI i weryfikacji PO STRONY SERWERA, także "
                 "identyfikatory rekordów (nie wierzyć, że klient przysłał swój); (3) "
                 "AUTORYZACJA na każdą OPERACJĘ i ZAKRES danych, bo pole może być poprawne, a "
                 "uprawnienia nie; (4) nie umieszczać w stanie WRAŻLIWYCH/Tajnych danych "
                 "(SEKRETY, DANE OSOBOWE), tylko IDENTYFIKATOR i odtworzenie z magazynu. "
                 "Systemowo: jedno miejsce podpisuje i weryfikuje stan, wspólna walidacja, testy "
                 "penetracyjne i przegląd, oraz świadomość, że każda nowa kontrolka dziedziczy "
                 "te reguły."
             ),
             expect="Podpisywanie/szyfrowanie stanu z kluczem per użytkownik, walidacja i autoryzacja serwerowa, brak danych wrażliwych w polach."),
    ]
    register(zadania)
