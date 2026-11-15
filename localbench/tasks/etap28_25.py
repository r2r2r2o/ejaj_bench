"""Etap 28 — partia 10g: powershell, soap, sqlite (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════════════ POWERSHELL H ══
        Task(key="ps-h-pipelina-obiekty", domain="powershell", difficulty=3,
             tags=["edge", "statyczna"],
             title="PowerShell: porównanie działa inaczej niż w powłoce tekstowej",
             prompt=(
                 "Skrypt porównuje to, co zwróciło polecenie, z tym, co widać na ekranie, i "
                 "zawsze dostaje fałsz. Wyjaśnij, dlaczego wynik w potoku nie jest tym samym co "
                 "jego postać przy wypisywaniu, i jak porównywać dane poprawnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["obiekt", "struktur", "właściwośc", "wlasciwosc", "typ", "formatowan"],
                 ["tekst", "napis", "string", "sformatowan", "wyświetlan", "wyswietlan"],
                 ["właściwośc", "wlasciwosc", "pole", "property", "rozbierz", "wybierz", "select"],
                 ["liczb", "konwersj", "rzutowan", "wartośc", "wartosc"],
             ]),
             solution=(
                 "Rurą płyną OBIEKTY, nie TEKST. Wynik polecenia to obiekt ze WŁAŚCIWOŚCIAMI, a "
                 "to, co widzisz na ekranie, jest tylko SFORMATOWANYM widokiem. Porównanie "
                 "obiektu z LICZBĄ jest więc porównaniem różnych TYPÓW i daje fałsz, choć "
                 "wygląda na równość. Poprawnie: WYBRAĆ właściwość (select) albo odwołać się do "
                 "niej bezpośrednio, porównywać konkretną WARTOŚĆ, a w razie potrzeby jawnie "
                 "RZUTOWAĆ na typ LICZBOWY. Ta sama zasada wyjaśnia, dlaczego „dopasowanie "
                 "tekstu” działa na formatowaniu, a nie na danych, i dlaczego sortowanie bywa "
                 "alfabetyczne zamiast liczbowe."
             ),
             expect="Rurą płyną obiekty, ekran pokazuje sformatowany tekst; porównywać właściwość z rzutowaniem."),

        Task(key="ps-h-blad-nie-zatrzymuje", domain="powershell", difficulty=3,
             tags=["edge", "statyczna"],
             title="PowerShell: skrypt kończy się sukcesem mimo błędów w środku",
             prompt=(
                 "Skrypt wypisuje kilka czerwonych komunikatów, a mimo to proces kończy się "
                 "kodem sukcesu i potok wdrażania idzie dalej. Wyjaśnij, jakie rodzaje błędów "
                 "występują i jak wymusić przerwanie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["nieprzerywaj", "nieprzerywajac", "non-terminating", "nie zatrzym", "kontynuuj", "ostrzeżen", "ostrzezen"],
                 ["przerywaj", "przerywajac", "terminating", "zatrzym", "przerwij", "wyjątek", "wyjatek"],
                 ["kod", "exit", "wyjścia", "wyjscia", "status", "sukces", "zero", "0"],
                 ["preferencj", "erroraction", "stop", "tryb", "globaln", "na cały skrypt", "na caly skrypt"],
             ]),
             solution=(
                 "Polecenia mają dwa rodzaje błędów: PRZERYWAJĄCE, które kończą dane polecenie i "
                 "lecą jako WYJĄTEK, oraz NIEPRZERYWAJĄCE, które tylko wypisują komunikat i "
                 "idą dalej. Domyślnie większość to te drugie, więc skrypt kończy się KODEM "
                 "SUKCESU (zero), a potok wdrażania uznaje, że wszystko się udało. Naprawa: "
                 "ustawić PREFERENCJĘ zachowania błędów na „zatrzymaj” (w całym skrypcie na "
                 "początku, najlepiej w trybie ścisłym), opakować krytyczne kroki w obsługę "
                 "WYJĄTKÓW i jawnie ustawiać KOD WYJŚCIA przy wyjściu. Dodatkowo warto "
                 "uruchamiać w trybie, który niekontynuuje po żadnym błędzie, żeby cicha awaria "
                 "była niemożliwa — w automatyzacji to różnica między „działa” a „wygląda, że "
                 "działa”."
             ),
             expect="Błędy nieprzerywające nie zmieniają kodu wyjścia; ustawić ErrorAction stop i jawny kod wyjścia."),

        Task(key="ps-h-sciezka-wiele-elementow", domain="powershell", difficulty=3,
             tags=["edge", "statyczna"],
             title="PowerShell: polecenie dostaje listę zamiast jednej wartości",
             prompt=(
                 "Funkcja oczekuje jednej wartości, a dostaje kolekcję; raz działa poprawnie, raz "
                 "nie. Wyjaśnij, skąd bierze się ta różnica, i jak zabezpieczyć funkcję."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["rozpakow", "rozpakowuje", "unroll", "pojedyncz", "jeden element", "kolekcj"],
                 ["jeden wynik", "wiele wyników", "liczb", "krotn"],
                 ["parametr", "typ", "deklaracj", "jaw", "tablic", "wymuś", "wymus"],
                 ["pust", "null", "brak wynik", "zwraca nic", "pusta", "zero element"],
             ]),
             solution=(
                 "Rura ROZPAKOWUJE kolekcje: wynik z JEDNYM elementem staje się pojedynczą "
                 "wartością, a z WIELOMA — tablicą. Dlatego zachowanie zależy od LICZBY "
                 "ELEMENTÓW: jeden wynik to wartość, wiele wyników to kolekcja. Funkcja, która raz dostaje obiekt, raz tablicę, działa różnie (a przy "
                 "ZERO wyników dostaje PUSTKĘ). Rozwiązanie: JAWNIE deklarować TYP PARAMETRU i "
                 "wymuszać tablicę, a w środku normalizować wejście — opakowywać w kolekcję i "
                 "obsługiwać przypadek BRAKU wyniku osobno. Ta sama pułapka dotyczy zwracania: "
                 "funkcja powinna jawnie zwracać tablicę (przecinek przed wynikiem), a nie "
                 "polegać na rozpakowaniu. Test: wywołać funkcję dla zera, jednego i wielu "
                 "elementów."
             ),
             expect="Rura rozpakowuje kolekcje: jeden element staje się wartością; wymusić typ tablicy i obsłużyć pusty wynik."),

        # ═════════════════════════════════════════════════════════════════ POWERSHELL V ══
        Task(key="ps-v-cudzyslowy-rozszerzanie", domain="powershell", difficulty=4,
             tags=["statyczna"],
             title="PowerShell: tekst z podstawieniem raz się rozwija, raz nie",
             prompt=(
                 "Ten sam napis z podstawieniem zmiennej daje różne wyniki w dwóch miejscach "
                 "skryptu. Wyjaśnij regułę i jak budować teksty bezpiecznie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pojedyncz", "apostrof", "nie podstawia", "dosłown", "doslown", "literaln", "bez rozwijania"],
                 ["podwójn", "podwojn", "podstawia", "rozwija", "interpolacj", "podmienia"],
                 ["nawias", "nawias klamrow", "granic", "granice nazwy", "dwukropek", "ogranicz"],
                 ["format", "operator", "składni", "skladni", "unikaj", "nie buduj", "łączen", "laczen"],
             ]),
             solution=(
                 "Tekst w APOSTROFACH (pojedyncze cudzysłowy) jest DOSŁOWNY — nic się nie "
                 "PODSTAWIA. Tekst w cudzysłowach PODWÓJNYCH jest ROZWIJANY, ale tylko dla "
                 "prostych nazw zmiennych: przy sklejeniu nazwy ze znakiem (dwukropek, "
                 "właściwość) silnik nie wie, gdzie kończy się NAZWA — trzeba wtedy użyć NAWIASÓW "
                 "KLAMROWYCH, żeby GRANICE nazwy były jednoznaczne. Dlatego ten sam napis w "
                 "różnych miejscach daje różne wyniki. Bezpieczne budowanie: używać OPERATORA "
                 "FORMATU albo składania części zamiast żmudnej interpolacji; przy danych z "
                 "zewnątrz nie składać tekstu poleceń w ogóle, a przekazywać PARAMETRY — bo "
                 "podstawienie do tekstu polecenia to wstrzyknięcie kodu."
             ),
             expect="Apostrofy bez podstawiania, cudzysłowy rozwijają; granice nazwy w nawiasach, format zamiast sklejania."),

        Task(key="ps-v-pulapka-wynik-pusty", domain="powershell", difficulty=4,
             tags=["statyczna"],
             title="PowerShell: warunek przechodzi, choć wynik jest pusty",
             prompt=(
                 "Test oparty na wyniku polecenia zachowuje się nieprzewidywalnie: raz przechodzi, "
                 "raz nie, zależnie od tego, ile wyników wróciło. Wyjaśnij reguły rządzące takim "
                 "testem i podaj sposób weryfikacji odporny na domysły."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pust", "brak", "zero element", "false"],
                 ["fałsz", "falsz", "prawda", "konwersj", "rzutowan", "traktowan"],
                 ["osobno", "oddzieln", "jawn", "sprawdź", "sprawdz", "porównaj", "warunek"],
                 ["kolekcj", "tablic", "jeden element", "rozpakow", "elementów", "elementow"],
             ]),
             solution=(
                 "Puste wartości są w warunkach rzutowane na FAŁSZ: brak wyniku, pusta kolekcja, "
                 "pusty tekst i zero. Ale UWAGA: pusta kolekcja jest fałszem, a kolekcja z JEDNYM "
                 "elementem bywa ROZPAKOWANA do tej wartości — więc jej prawdziwość zależy od "
                 "samego elementu, a nie od tego, że coś zwrócono. Stąd sprzeczne objawy: raz "
                 "warunek „jeśli wynik” przechodzi przy braku danych w innym miejscu niż "
                 "oczekiwano. Poprawnie: sprawdzać jawnie, czy wynik jest BRAKIEM, czy jest "
                 "KOLEKCJĄ, i liczyć ELEMENTY; nie polegać na ogólnej prawdziwości. W pętlach "
                 "osobno obsłużyć pusty wynik, bo zero iteracji to nie to samo co brak danych do "
                 "przetworzenia — komunikat i kod wyjścia powinny to rozróżniać."
             ),
             expect="Puste wartości rzutują na fałsz, a jeden element bywa rozpakowany; sprawdzać brak i liczbę elementów jawnie."),

        Task(key="ps-v-zdalne-wykonanie", domain="powershell", difficulty=4,
             tags=["statyczna"],
             title="PowerShell: polecenia zdalne działają u jednego administratora",
             prompt=(
                 "Skrypt uruchamiany zdalnie działa na jednej maszynie, a na innej zgłasza brak "
                 "uprawnień, choć konto jest to samo. Wyjaśnij, od czego zależy uwierzytelnienie "
                 "przy połączeniu zdalnym."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["uwierzytelnien", "uwierzytelnien", "kerberos", "ntlm", "negocjacj", "logowan"],
                 ["podwójn", "podwojn", "przekaz", "delegacj", "drugie przeskok", "hop", "łańcuch", "lancuch"],
                 ["zaufan", "domena", "grupa", "konfiguracj", "strefa", "winrm", "zaufanie"],
                 ["poświadczen", "poswiadczen", "jawn", "podaj", "credential", "przekazan"],
             ]),
             solution=(
                 "Połączenie zdalne wymaga UWIERZYTELNIENIA, a to zależy od RELACJI ZAUFANIA "
                 "między maszynami: w domenie działa KERBEROS i możliwe jest PRZEKAZANIE "
                 "poświadczeń (DELEGACJA), poza domeną zostaje NEGOCJACJA bez przekazania — więc "
                 "drugi przeskok (do kolejnego zasobu) kończy się brakiem uprawnień. Objaw "
                 "„u jednego działa” wynika z tego, że tam połączenie jest lokalne albo maszyna "
                 "jest ZAUFANA i skonfigurowana (zaufanie, KONFIGURACJA usługi zdalnej). "
                 "Rozwiązania: jawnie PRZEKAZAĆ POŚWIADCZENIA dla operacji wymagającej drugiego "
                 "przeskoku, użyć konfiguracji z zaufaniem, albo zrezygnować z łańcucha i "
                 "wykonać operację na maszynie docelowej. Nigdy nie „naprawiać” tego przez "
                 "dawanie kontu większych uprawnień — problem jest w przepływie tożsamości, nie w "
                 "prawach."
             ),
             expect="Zależy od zaufania i Kerberosa; bez delegacji drugi przeskok pada, trzeba przekazać poświadczenia."),

        # ═════════════════════════════════════════════════════════════════ POWERSHELL U ══
        Task(key="ps-u-automatyzacja-bezpieczna", domain="powershell", difficulty=5,
             tags=["statyczna"],
             title="PowerShell: skrypty operacyjne bez kontroli wersji i uprawnień",
             prompt=(
                 "Zespół operacyjny ma sto skryptów uruchamianych ręcznie, częściowo z konta "
                 "administratora. Opisz plan uporządkowania i wskaż najgroźniejsze ryzyka."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["repozytori", "kontrol", "wersjonowan", "git", "histori", "przegląd", "przeglad"],
                 ["podpis", "sygnatur", "podpisywan", "integralnośc", "integralnos", "zaufan", "certyfikat"],
                 ["najmniejsz", "least", "uprawnie", "konto", "rol", "tylko potrzebn", "tylko potrzebne"],
                 ["parametr", "jawn", "wejści", "wejsci", "walidacj", "sprawdzen", "nie na sztywno"],
                 ["log", "dziennik", "ślad", "slad", "audyt", "co uruchomiono", "wynik", "historia uruchomie"],
             ]),
             solution=(
                 "Porządkowanie po kolei: (1) do REPOZYTORIUM z KONTROLĄ WERSJI i HISTORIĄ, z "
                 "PRZEGLĄDEM zmian — bez tego nikt nie wie, co działa na produkcji; (2) "
                 "PODPISYWANIE skryptów i ograniczenie uruchamiania do ZAUFANYCH (integralność, "
                 "żeby podmieniony plik nie wykonał się po cichu); (3) odbieranie uprawnień: "
                 "uruchamianie z konta z NAJMNIEJSZYMI potrzebnymi prawami, a nie z "
                 "administratora „bo tak działa”; (4) PARAMETRY zamiast wartości NA SZTYWNO, z "
                 "WALIDACJĄ WEJŚCIA; (5) DZIENNIK i ŚLAD AUDYTOWY każdego uruchomienia — kto, "
                 "kiedy, z jakim wynikiem. Najgroźniejsze ryzyka: skrypt z pełnymi prawami "
                 "edytowany na produkcji, wstrzyknięcie treści przez parametr wklejony do "
                 "polecenia, brak możliwości odtworzenia, co dokładnie zmieniono, oraz klucze i "
                 "hasła wpisane w treści. Docelowo: skrypty jako potok z kontrolą, a nie ręczne "
                 "uruchamianie przez ludzi pod presją."
             ),
             expect="Repozytorium i przegląd, podpisy i integralność, najmniejsze uprawnienia, parametry z walidacją, ślad audytowy."),

        # ═════════════════════════════════════════════════════════════════════════ SOAP H ══
        Task(key="soap-h-koperta-blad", domain="soap", difficulty=3,
             tags=["edge", "statyczna"],
             title="SOAP: serwer zwraca błąd zamiast danych, a klient nie widzi treści",
             prompt=(
                 "Wywołanie kończy się niepowodzeniem, a biblioteka klienta pokazuje tylko ogólny "
                 "tekst. Wyjaśnij, gdzie w treści odpowiedzi zapisano przyczynę, czym różni się "
                 "ona od niepowodzenia samego połączenia i jak dotrzeć do sedna."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kopert", "envelope", "cial", "xml"],
                 ["fault"],
                 ["kod", "code", "opis", "reason", "szczegół", "szczegol", "komunikat"],
                 ["nagłów", "naglow", "header", "surow", "status"],
             ]),
             solution=(
                 "Odpowiedź ma KOPERTĘ z NAGŁÓWKIEM i CIAŁEM, a błąd aplikacyjny wraca w "
                 "ciele jako element FAULT z własnym KODEM i OPISEM — inaczej niż błąd "
                 "transportu, który widać w statusie HTTP. Biblioteki często pokazują tylko "
                 "ogólny komunikat i gubią szczegóły, więc trzeba PRZECHWYCIĆ SUROWĄ treść "
                 "odpowiedzi i odczytać FAULT: jego KOD i SZCZEGÓŁY. Praktyka: logować pełną "
                 "kopertę błędu po stronie klienta, rozróżniać błąd protokołu (niedostępny "
                 "serwer) od błędu logiki (nieprawidłowe dane) i mapować KODY z kontraktu na "
                 "własne wyjątki. Bez tego diagnostyka kończy się na „nie działa”."
             ),
             expect="Błąd aplikacyjny w ciele jako Fault z kodem i opisem; przechwycić surową odpowiedź i logować kopertę."),

        Task(key="soap-h-naglowek-wszechobecny", domain="soap", difficulty=3,
             tags=["edge", "statyczna"],
             title="SOAP: powtarzanie tego samego parametru w każdym wywołaniu",
             prompt=(
                 "W każdym żądaniu trzeba dokładać ten sam numer klienta i czas wykonania, a te "
                 "fragmenty są rozsiane po kodzie. Wyjaśnij, do czego służy część komunikatu inna "
                 "niż dane operacji, i jak obsłużyć ją raz, w jednym miejscu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["nagłów", "naglow", "header", "kopert", "metadan", "kontekst"],
                 ["powtarzan", "wspóln", "wspoln", "wielokrotn", "rutynow"],
                 ["przechwyt", "przechwytywacz", "warstw", "centraln", "fabryk"],
                 ["znacznik", "identyfikator", "korelacj", "podpis"],
             ]),
             solution=(
                 "KOPERTA ma NAGŁÓWEK i CIAŁO: w ciele idą dane operacji, a NAGŁÓWEK przenosi "
                 "METADANE wspólne dla wszystkich wywołań — UWIERZYTELNienie, PODPIS, ZNACZNIK "
                 "czasu, IDENTYFIKATOR korelacji, SESJĘ. Powtarzanie ich w kodzie dla każdej "
                 "operacji jest RUTYNOWE i podatne na błędy. Poprawnie: obsłużyć NAGŁÓWEK raz w "
                 "WARSTWIE (PRZECHWYTYWACZ/ filtry/ FABRYKA klienta), która dokłada go do "
                 "każdego żądania i ewentualnie podpisuje. Dzięki temu zmiana poświadczeń lub "
                 "formatu znacznika jest zmianą w jednym miejscu, a kod biznesowy zajmuje się "
                 "tylko danymi. Uwaga: część serwerów wymaga podpisu obejmującego także "
                 "nagłówki, więc warstwa musi to robić po ich złożeniu."
             ),
             expect="Nagłówek koperty niesie metadane wspólne; obsłużyć raz w warstwie przechwytującej."),

        Task(key="soap-h-wersja-kontraktu", domain="soap", difficulty=3,
             tags=["edge", "statyczna"],
             title="SOAP: po aktualizacji opisu usługi klient przestał się kompilować",
             prompt=(
                 "Dostawca opublikował nową wersję definicji usługi; po ponownym utworzeniu kodu "
                 "klienta projekt przestał się kompilować w miejscach, gdzie używał starych nazw. "
                 "Wyjaśnij, jak traktować taką definicję i jak ograniczyć skutki zmian."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kontrakt", "opis", "wsdl", "schemat", "interfejs", "umow", "publiczn"],
                 ["generowan", "wygener", "narzędzi", "klas", "szkielet"],
                 ["niekompatybiln", "zerwanie", "wstecz", "zgodnośc", "zgodnosc"],
                 ["warstw", "oddziel", "adapter", "mapowan", "izolacj"],
             ]),
             solution=(
                 "OPIS usługi (kontrakt) jest publiczną UMOWĄ i jego zmiany są zmianami "
                 "INTERFEJSU. Wygenerowane klasy są tylko NARZĘDZIEM — regeneracja po zmianie "
                 "przynosi nowe nazwy i typy, więc kod, który się do nich odwoływał, przestaje "
                 "się kompilować. Ograniczenie skutków: (1) traktować kontrakt jako wersjonowany "
                 "i pytać dostawcę o ZGODNOŚĆ WSTECZ; (2) nie używać wygenerowanych klas w całej "
                 "aplikacji — ODDZIELIĆ je WARSTWĄ ADAPTERA z własnym modelem i MAPOWANIEM, "
                 "wtedy zmiana kontraktu dotyka jednego miejsca; (3) generować kod z przypiętej "
                 "wersji opisu wersjonowanej w repozytorium, a nie „zawsze najnowszej”; (4) "
                 "mieć testy kontraktowe. Wniosek: generowanie oszczędza pisanie, ale nie zwalnia "
                 "z izolacji."
             ),
             expect="Kontrakt to publiczna umowa, wygenerowane klasy tylko narzędziem; warstwa adaptera i przypięta wersja opisu."),

        # ═════════════════════════════════════════════════════════════════════════ SOAP V ══
        Task(key="soap-v-styl-kodowania", domain="soap", difficulty=4,
             tags=["statyczna"],
             title="SOAP: narzędzie innego producenta nie rozumie komunikatu",
             prompt=(
                 "Dwie biblioteki wymieniają komunikaty, ale jedna odrzuca komunikaty drugiej, "
                 "choć pola się zgadzają. Wyjaśnij, co decyduje o interpretacji komunikatu i jak "
                 "uzyskać zgodność."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["styl", "document", "rpc", "kodowan", "encoded", "literal", "konwencj"],
                 ["schemat", "xsd", "opis", "kontrakt", "definicj", "deklaracj"],
                 ["przestrzeń nazw", "przestrzen nazw", "namespace", "kwalifikowan", "prefiks", "przedrostek"],
                 ["zgodnośc", "zgodnosc", "uzgodn", "dopasow", "wymus", "narzędzi", "narzedzi", "weryfikacj"],
             ]),
             solution=(
                 "Interpretacja zależy od STYLU i KONWENCJI kodowania, nie tylko od nazw pól. "
                 "Styl DOCUMENT przekazuje dane zgodnie ze SCHEMATEM, a styl RPC z KODOWANIEM "
                 "wkłada dodatkowe metadane typów do komunikatu — oba wyglądają podobnie, ale "
                 "narzędzia interpretują je inaczej, zwłaszcza przy opakowaniu w element "
                 "operacji. Drugi czynnik to PRZESTRZENIE NAZW i KWALIFIKOWANIE elementów: ta "
                 "sama nazwa w innej przestrzeni to inny element. Zgodność uzyskuje się przez "
                 "uzgodniony KONTRAKT (SCHEMAT), ten sam STYL po obu stronach i jawną "
                 "DEKLARACJĘ, które elementy są KWALIFIKOWANE. Praktyka: nie polegać na "
                 "domyślnych ustawieniach biblioteki, testować komunikaty krzyżowo między "
                 "narzędziami producentów i przechwytywać surowy XML, bo to jedyne wiarygodne "
                 "źródło prawdy."
             ),
             expect="Styl document/rpc i kodowanie literal/encoded; zgodność przez schemat, przestrzenie nazw i kwalifikowanie."),

        Task(key="soap-v-ponowienie-a-efekt", domain="soap", difficulty=4,
             tags=["statyczna"],
             title="SOAP: ponowienie po timeoucie wykonało operację dwa razy",
             prompt=(
                 "Wywołanie zakończyło się bez odpowiedzi; automatyczna kolejna próba utworzyła "
                 "nadmiarowy wpis. Wyjaśnij, jak zaprojektować wywołania i umowę, żeby ponawianie "
                 "było bezpieczne: co musi nieść żądanie i co musi zapisać strona usługi."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["timeout", "przekroczen", "brak odpowiedzi", "nie wiadomo", "strona wykonawcz"],
                 ["idempotentn", "idempotencj", "klucz", "identyfikator żądania", "identyfikator zadania"],
                 ["duplikat", "powtórzen", "powtorzen", "drugi rekord", "dwa razy"],
                 ["deduplikacj", "pamięt", "pamiet", "zapamięt", "zapamiet", "okno"],
             ]),
             solution=(
                 "Przekroczenie CZASU nie mówi, czy operacja się WYKONAŁA — to stan "
                 "nieokreślony. Bezpieczne ponowienie wymaga IDEMPOTENTNOŚCI: kontrakt przyjmuje "
                 "KLUCZ OPERACJI (identyfikator żądania), a strona wykonawcza go PAMIĘTA i przy "
                 "POWTÓRZENIU zwraca poprzedni wynik, nie wykonując pracy drugi raz. Wtedy "
                 "klient może ponawiać bez obawy o DUPLIKAT. Dodatkowo: retry tylko po stronie "
                 "operacji idempotentnych, backoff między próbami, ograniczona liczba prób i "
                 "logowanie klucza operacji. Trzecie wyjście, gdy kontraktu zmienić nie można: "
                 "przed ponowieniem zapytać o stan (odczyt po identyfikatorze nadanym przez "
                 "klienta). Zasada: każdą operację, którą można ponowić, projektuje się z "
                 "kluczem; te, których nie można, nie są ponawiane automatycznie."
             ),
             expect="Timeout oznacza stan nieokreślony; klucz operacji i deduplikacja po stronie wykonawczej."),

        Task(key="soap-v-wydajnosc-koperta", domain="soap", difficulty=4,
             tags=["statyczna"],
             title="SOAP: pobieranie listy trwa sekundy",
             prompt=(
                 "Jedno wywołanie zwraca listę dziesięciu tysięcy pozycji i trwa kilka sekund; "
                 "interfejs czeka. Wyjaśnij, gdzie powstaje koszt, i podaj sposoby jego "
                 "ograniczenia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["rozmiar", "wielkośc", "wielkosc", "bajt", "megabajt", "xml", "narzut", "kopert"],
                 ["stronic", "stronicowan", "porcj", "strona", "limit", "zakres", "kolejne porcje"],
                 ["projekcj", "tylko potrzebn", "tylko potrzebne", "pola", "kolumn", "szczupł", "szczupl"],
                 ["bufor", "cache", "pamięc podręczn", "pamiec podreczn", "raz", "wielokrotn", "wielokrotnego"],
                 ["asynchroniczn", "kolejk", "w tle", "przyrost", "przyrostow", "delta", "od przyrost"],
             ]),
             solution=(
                 "Koszt to ROZMIAR: komunikat w XML z KOPERTĄ i powtarzanymi nazwami elementów "
                 "jest wielokrotnie większy niż same dane, a serializacja i deserializacja "
                 "kosztują po obu stronach. Ograniczenia: (1) STRONICOWANIE — zwracać PORCJE i "
                 "pobierać kolejne, zamiast wszystkiego naraz; (2) PROJEKCJA — tylko POTRZEBNE "
                 "POLA, wąski kontrakt dla listy i osobny dla szczegółów; (3) BUFOR po stronie "
                 "usługi dla często powtarzanych zestawień oraz PRZYROSTOWE pobieranie (DELTA/od "
                 "znacznika czasu); (4) przy dużych zbiorach rozważyć pracę ASYNCHRONICZNĄ: "
                 "zlecenie, numer, potem odbiór gotowego wyniku — interfejs nie czeka. Zasada: w "
                 "usługach opartych na komunikatach rozmiar ma większe znaczenie niż w JSON, więc "
                 "kontrakt listy zawsze powinien być stronicowany."
             ),
             expect="Rozmiar XML i serializacja; stronicowanie, projekcja, bufor i przyrost, praca asynchroniczna."),

        # ═════════════════════════════════════════════════════════════════════════ SOAP U ══
        Task(key="soap-u-utrzymanie-kontraktu", domain="soap", difficulty=5,
             tags=["statyczna"],
             title="SOAP: kontrakt współdzielony przez wiele systemów",
             prompt=(
                 "Jeden kontrakt usługi jest używany przez sześć systemów, w tym przez klienta, "
                 "którego nie da się szybko zmienić. Opisz zasady rozwoju kontraktu i wskaż, co "
                 "jest naprawdę trudne."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zgodnośc", "zgodnosc", "wstecz", "kompatybiln", "nie łama", "nie lama", "rozszerzan"],
                 ["opcjonaln", "dodawan", "nowe pole", "nowy element", "nie usuwaj", "nie zmieniaj znaczen"],
                 ["wersjonowan", "nowa wersj", "v2", "przestrzeń nazw", "przestrzen nazw", "równolegle", "rownolegle"],
                 ["telemetr", "metryk", "użycie", "uzycie", "któr", "ktory", "monitor", "zużycie", "zuzycie"],
                 ["koordynacj", "uzgodnien", "zespoł", "zespol", "harmonogram", "okres przejściow", "okres przejsciow"],
             ]),
             solution=(
                 "Zasady: (1) ZGODNOŚĆ WSTECZ jako domyślna reguła — dodawanie OPCJONALNYCH "
                 "elementów jest bezpieczne, USUWANIE i zmiana ZNACZENIA pola łamie klientów; (2) "
                 "WERSJONOWANIE przy każdej zmianie niekompatybilnej: nowa wersja RÓWNOLEGLE, "
                 "osobna PRZESTRZEŃ NAZW, wspólna logika pod spodem; (3) TELEMETRIA UŻYCIA "
                 "poszczególnych operacji i WERSJI — bez tego nie wiadomo, kogo blokuje "
                 "wyłączenie starej; (4) uzgodniony HARMONOGRAM i OKRES PRZEJŚCIOWY z datą "
                 "wycofania. Naprawdę trudne: (1) KOORDYNACJA między zespołami, bo każdy ma "
                 "własne priorytety i okno wydania; (2) klient, którego nie da się zmienić — "
                 "wymusza utrzymywanie dwóch światów dłużej, niż się chce; (3) brak telemetrii "
                 "sprawia, że decyzja o wyłączeniu jest zgadywaniem; (4) „drobne” rozszerzenia "
                 "kumulują się w kontrakt, który nikt już nie rozumie. Wniosek: sukces zależy od "
                 "procesu wydawniczego i pomiaru użycia, nie od samego formatu komunikatu."
             ),
             expect="Zgodność wstecz i opcjonalne pola, wersjonowanie równoległe, telemetria użycia, harmonogram; trudna koordynacja."),

        # ═════════════════════════════════════════════════════════════════════════ SQLITE H ══
        Task(key="ps-v-transkrypcja-i-audyt", domain="powershell", difficulty=4,
             tags=["statyczna"],
             title="PowerShell: odtworzenie przebiegu skryptu po fakcie",
             prompt=(
                 "Po incydencie zespół nie potrafi odtworzyć, co dokładnie zrobił skrypt na "
                 "serwerze. Opisz, co trzeba rejestrować i jak gromadzić zapisy, żeby nie "
                 "zapełniły dysku i były wiarygodne."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["transkrypcj", "transcript", "zapis sesji", "dziennik", "log"],
                 ["kto", "kiedy", "parametr", "wejści", "wejsc", "kontekst", "wywołując"],
                 ["wyjści", "wyjsc", "strumien", "błąd", "blad", "wynik", "kod wyjścia", "kod wyjscia"],
                 ["wersjonowan", "centraln", "zbiorcz", "agregacj", "wysyłk", "wysylk", "rotacj", "przechowywan"],
             ]),
             solution=(
                 "Rejestrować trzeba: TRANSKRYPCJĘ sesji albo DZIENNIK zdarzeń (nie tylko "
                 "komunikaty wypisywane ręcznie), KTO uruchomił, KIEDY, z jakimi PARAMETRAMI i "
                 "WEJŚCIEM oraz w jakim KONTEKŚCIE (maszyna, konto, wersja skryptu), a także "
                 "WYJŚCIE, STRUMIEŃ błędów i końcowy KOD WYJŚCIA. Gromadzenie: zapisy "
                 "WYSYŁAĆ do CENTRALNEGO, ZBIORCZEGO miejsca (AGREGACJA), z WERSJONOWANIEM "
                 "skryptów w tym samym systemie, żeby zapis wskazywał konkretną wersję, oraz z "
                 "ROTACJĄ i limitem PRZECHOWYWANIA, bo lokalne pliki bez rotacji zapełnią dysk i "
                 "stracą wartość. Wiarygodność: zapisy poza kontrolą operatora, znacznik czasu z "
                 "jednego źródła, a najlepiej pisanie do systemu, którego zwykły skrypt nie może "
                 "edytować."
             ),
             expect="Transkrypcja, kto/kiedy/parametry/kod wyjścia; centralna agregacja, rotacja i wersjonowanie."),

        # ═══════════════════════════════════════════════════════ POWERSHELL U (uzupełnienie) ══
        Task(key="ps-u-moduly-wspoldzielone", domain="powershell", difficulty=5,
             tags=["statyczna"],
             title="PowerShell: trzy zespoły kopiują te same funkcje pomocnicze",
             prompt=(
                 "Trzy zespoły utrzymują niemal identyczne funkcje pomocnicze, kopiowane między "
                 "skryptami. Opisz, jak zrobić z tego jedno wspólne źródło, którym da się "
                 "bezpiecznie posługiwać, i co może pójść nie tak."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["moduł", "modul", "pakiet", "bibliotek", "galeri", "repozytori"],
                 ["wersj", "numer", "semantyczn", "zgodnośc", "zgodnosc", "kompatybiln"],
                 ["podpis", "sygnatur", "certyfikat", "zaufan", "integralnośc", "integralnos"],
                 ["zależnośc", "zaleznosc", "wymagan", "minimum", "zakres", "przypię", "przypie"],
                 ["test", "walidacj", "sprawdzen", "potoku", "pipeline", "automatyczn", "przegląd", "przeglad"],
             ]),
             solution=(
                 "Wspólne funkcje wydzielić do MODUŁU publikowanego w PAKIECIE w wewnętrznym "
                 "REPOZYTORIUM/GALERII, a skrypty mają go tylko importować — zero kopiowania. "
                 "Kluczowe elementy: WERSJONOWANIE semantyczne i zasada ZGODNOŚCI wstecz, bo "
                 "trzy zespoły będą aktualizować w różnym tempie; PODPIS cyfrowy i reguła "
                 "ZAUFANIA, żeby podmieniony pakiet nie wykonał się po cichu; jawne "
                 "ZALEŻNOŚCI z WYMAGANIEM MINIMALNEJ wersji i PRZYPIĘCIEM zakresu wersji w "
                 "skryptach produkcyjnych. Co może pójść nie tak: moduł staje się wąskim gardłem "
                 "(wszyscy czekają na jedną zmianę), „drobne” zmiany łamią zgodność i psują "
                 "skrypty zespołów, które nie aktualizowały, brak TESTÓW i WALIDACJI w POTOKU "
                 "sprawia, że błąd trafia do wszystkich naraz, a nieaktualizowany skrypt cicho "
                 "korzysta ze starej wersji przez miesiące. Dlatego potrzebny jest PRZEGLĄD zmian "
                 "i AUTOMATYCZNE testy modułu przed publikacją."
             ),
             expect="Moduł w wewnętrznym repozytorium, wersjonowanie i zgodność, podpis i zaufanie, przypięte zależności, testy w potoku."),

        Task(key="ps-u-provisioning-idempotentny", domain="powershell", difficulty=5,
             tags=["statyczna"],
             title="PowerShell: skrypt zakładający konta nie znosi drugiego uruchomienia",
             prompt=(
                 "Skrypt zakłada konta i grupy na serwerach; przy kolejnym uruchomieniu zgłasza "
                 "usterki i tworzy duplikaty. Opisz, jak go przepisać, żeby powtarzanie było "
                 "bezpieczne, i jak zweryfikować efekt."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["idempotentn", "wielokrotn", "powtórn", "powtorn", "stan", "pożądan", "pozadan", "deklaratyw"],
                 ["sprawdź", "sprawdz", "porównaj", "porownaj", "różnic", "roznicy", "czy istnieje", "obecn"],
                 ["wpis", "konto", "grupa", "zasob", "obiekt", "rekord"],
                 ["uprawnie", "rol", "dostęp", "dostep", "najmniejsz", "least"],
                 ["log", "raport", "dry-run", "podsumowan", "wynik", "zmian"],
             ]),
             solution=(
                 "Przepisać na styl DEKLARATYWNY: opisać POŻĄDANY STAN obiektów, a skrypt ma go "
                 "osiągnąć, nie „wykonać polecenia”. W praktyce: najpierw SPRAWDZIĆ, CZY ISTNIEJE "
                 "dany OBIEKT, PORÓWNAĆ go z opisem i zastosować tylko RÓŻNICE — wtedy każde "
                 "kolejne uruchomienie jest IDEMPOTENTNE i nie tworzy duplikatów. Konieczne: "
                 "UPRAWNIENIA w duchu NAJMNIEJSZYCH potrzebnych (skrypt nie powinien być "
                 "administratorem wszystkiego), tryb DRY-RUN/RAPORT „co by się zmieniło” przed "
                 "wprowadzeniem zmian, LOG i PODSUMOWANIE wykonanych ZMIAN oraz WYNIK końcowy. "
                 "Weryfikacja: uruchomić dwukrotnie i sprawdzić, że drugi przebieg nie zgłasza "
                 "błędów ani nie tworzy obiektów; objąć to testem w potoku. Uwaga: stan trzeba "
                 "mierzyć na obiekcie, a nie na podstawie odpowiedzi polecenia — część poleceń "
                 "zwraca „sukces” mimo braku zmiany."
             ),
             expect="Styl deklaratywny, sprawdzenie stanu i różnice, najmniejsze uprawnienia, dry-run i raport zmian."),

        # ═════════════════════════════════════════════════════════════════════════ SOAP V/U ══
        Task(key="soap-v-bezpieczenstwo-podpis", domain="soap", difficulty=4,
             tags=["statyczna"],
             title="SOAP: potwierdzenie nadawcy i niezmienności przekazu",
             prompt=(
                 "Wymagane jest, aby odbiorca mógł potwierdzić, że przekaz nie został podmieniony "
                 "i że pochodzi od nadawcy. Wyjaśnij, co dokładnie trzeba zabezpieczyć i na czym "
                 "opiera się to potwierdzenie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["podpis", "signature", "podpisywan", "sygnatur", "integralnośc", "integralnos", "naruszen"],
                 ["szyfrowan", "szyfruj", "poufnośc", "poufnos", "zaszyfrow", "tresc"],
                 ["klucz", "certyfikat", "para kluczy", "prywatn", "publiczn", "zaufan"],
                 ["nagłów", "naglow", "kopert", "element", "zakres", "obejmuje", "część", "czesc"],
             ]),
             solution=(
                 "Potwierdzenie opiera się na PODPISIE cyfrowym: nadawca liczy skrót wskazanego "
                 "ZAKRESU komunikatu i podpisuje go swoim kluczem PRYWATNYM, a odbiorca weryfikuje "
                 "kluczem PUBLICZNYM z CERTYFIKATU, który musi być ZAUFANY. To daje "
                 "INTEGRALNOŚĆ (wykrycie NARUSZENIA treści) i tożsamość nadawcy. Trzeba jawnie "
                 "ustalić, co PODPIS OBEJMUJE — ELEMENTY ciała, fragment KOPERTY czy także "
                 "NAGŁÓWKI (znacznik czasu, identyfikator); podpis części komunikatu nie chroni "
                 "reszty, a podpisanie nagłówków wymaga ich złożenia przed podpisaniem. "
                 "POUFNOŚĆ to osobna sprawa: SZYFROWANIE (części lub całości) chroni TREŚĆ przed "
                 "podsłuchem i wymaga klucza odbiorcy — podpis sam nie ukrywa danych. Typowe "
                 "błędy: podpisywanie tylko wybranych pól, brak weryfikacji łańcucha zaufania, "
                 "wygasłe CERTYFIKATY i ponowne użycie podpisu (replay), dlatego do podpisu dołącza "
                 "się znacznik czasu i unikalny identyfikator."
             ),
             expect="Podpis cyfrowy na jawnie wskazanym zakresie, weryfikacja certyfikatu, szyfrowanie osobno dla poufności."),

        Task(key="soap-u-migracja-na-rest", domain="soap", difficulty=5,
             tags=["statyczna"],
             title="SOAP: zastąpienie usługi nowym interfejsem przy sześciu odbiorcach",
             prompt=(
                 "Firma chce zastąpić starą usługę nowocześniejszym interfejsem, ale sześć "
                 "systemów nadal korzysta z obecnego. Opisz plan przejścia i wskaż, co w takiej "
                 "zmianie sprawia najwięcej problemów."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["rest", "json", "http", "zasob", "zasoby", "styl"],
                 ["zgodnośc", "zgodnosc", "okres przejściow", "okres przejsciow", "równolegle", "rownolegle", "warstw"],
                 ["kontrakt", "umow", "opis", "specyfikacj", "schema", "schemat"],
                 ["wyjątk", "wyjatk", "błąd", "blad", "kod", "status", "obslug"],
                 ["nie da się", "nie da sie", "transakcj", "ograniczen", "koszt", "kosztow"],
             ]),
             solution=(
                 "Plan: (1) nowy interfejs wystawić RÓWNOLEGLE obok starego, nie zamiast; (2) "
                 "zdefiniować KONTRAKT/SPECYFIKACJĘ nowego stylu (REST, JSON, ZASOBY, metody "
                 "HTTP) i utrzymywać ZGODNOŚĆ ze starym przez cały OKRES PRZEJŚCIOWY — najlepiej "
                 "przez WARSTWĘ pośrednią, która tłumaczy jedno na drugie; (3) przenosić "
                 "odbiorców pojedynczo, z telemetrią użycia starych operacji; (4) uzgodnić "
                 "jednolite mapowanie BŁĘDÓW (KODY i STATUSY), bo dotychczasowe WYJĄTKI nie mają "
                 "odpowiednika w nowym stylu; (5) wyłączyć stare po potwierdzeniu, że nikt nie "
                 "woła. Najwięcej problemów: (a) różnice semantyki — operacja biznesowa nie zawsze "
                 "jest ZASOBEM, a część operacji jest TRANSACYJNA i nie da się jej rozbić na "
                 "pojedyncze wywołania bez zmiany zachowania; (b) OGRANICZENIA wydajności i koszt "
                 "utrzymywania dwóch światów; (c) odbiorca, którego nie da się zmienić w terminie, "
                 "przedłuża całość; (d) ukryte zależności — ktoś czyta format komunikatów wprost. "
                 "Wniosek: sukces zależy od mapowania semantyki i telemetrii, nie od wyboru stylu."
             ),
             expect="Równoległe wystawienie, kontrakt i zgodność, mapowanie błędów, telemetria; trudna semantyka transakcyjna i koszt dwóch światów."),

        Task(key="soap-u-korelacja-i-diagnostyka", domain="soap", difficulty=5,
             tags=["statyczna"],
             title="SOAP: zgłoszenie klienta ginie między usługami",
             prompt=(
                 "Zgłoszenie dotyczy jednego wywołania, ale po drodze bierze udział kilka usług i "
                 "nikt nie potrafi powiedzieć, w której z nich coś poszło nie tak. Opisz, co "
                 "trzeba wprowadzić, żeby odpowiedź była możliwa."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["korelacj", "identyfikator", "znacznik", "numer żądania", "trace"],
                 ["log", "dziennik", "ślad", "slad", "zapis", "monitor"],
                 ["rozproszon", "wielu usług", "wielu uslug", "kilku system", "przepływ", "przeplyw", "łańcuch", "lancuch"],
                 ["przekaz", "propagacj", "dołącz", "dolacz", "nagłów", "naglow", "każdym wywołani", "kazdym wywolani"],
                 ["czas", "kolejnośc", "kolejnosc", "opóźnien", "opoznien", "porównan", "porownan"],
             ]),
             solution=(
                 "Wprowadzić IDENTYFIKATOR KORELACJI: przy pierwszym żądaniu nadawany jest "
                 "ZNACZNIK, który jest PRZEKAZYWANY (PROPAGACJA w NAGŁÓWKU) w KAŻDYM WYWOŁANIU do "
                 "kolejnych usług. Każda usługa pisze DZIENNIK/ŚLAD zawierający ten "
                 "IDENTYFIKATOR, znacznik CZASU i wynik, więc po zgłoszeniu można odtworzyć cały "
                 "PRZEPŁYW/ŁAŃUCH w systemie ROZPROSZONYM i zobaczyć, gdzie nastąpiło "
                 "OPÓŹNIENIE lub błąd. Porównanie CZASÓW i KOLEJNOŚCI zdarzeń pokazuje, która "
                 "usługa zawiodła. Warunki powodzenia: identyfikator musi być obowiązkowy "
                 "(generowany, gdy brak), spójny format, wspólny MONITORING i jednakowy format "
                 "zapisu, a także świadome decyzje o próbkowaniu przy dużym ruchu. Uwaga: bez "
                 "propagacji przez wszystkie warstwy (włącznie z asynchronicznymi) łańcuch się "
                 "rwie, a zegary maszyn trzeba synchronizować."
             ),
             expect="Identyfikator korelacji propagowany w nagłówkach każdego wywołania, wspólny dziennik ze znacznikami czasu, porównanie śladów."),

        Task(key="soap-u-uwierzytelnianie-miedzy-systemami", domain="soap", difficulty=5,
             tags=["statyczna"],
             title="SOAP: wymiana komunikatów przez granicę organizacji",
             prompt=(
                 "Dwie organizacje wymieniają komunikaty przez granicę sieci. Opisz, jak zapewnić, "
                 "że każda strona wie, z kim rozmawia, że dane nie są czytelne po drodze i kto "
                 "może co wywołać."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["uwierzytelnien", "tożsamośc", "tozsamosc", "logowan", "token", "certyfikat", "kerberos"],
                 ["transport", "tls", "https", "szyfrowan", "szyfruj", "kanał"],
                 ["poziom komunikat", "na poziomie komunikatu", "podpis", "nagłów", "naglow", "kopert", "end-to-end"],
                 ["uprawnie", "autoryzacj", "rol", "zakres", "polityk"],
                 ["wygasa", "odświeżan", "odswiezan", "rotacj", "cykl", "sekret", "przechowywan"],
             ]),
             solution=(
                 "Trzy warstwy: (1) UWIERZYTELNIENIE — obie strony dowodzą TOŻSAMOŚCI: "
                 "CERTYFIKAT klienta albo TOKEN z serwera autoryzacji (np. KERBEROS w domenie), z "
                 "weryfikacją, że certyfikat jest zaufany i nie WYGASŁ; (2) poufność w "
                 "TRANSPORCIE — TLS na całym KANALE, najlepiej wymuszony i z aktualnymi wersjami; "
                 "(3) ochrona samego komunikatu: PODPIS i/lub SZYFROWANIE na POZIOMIE KOMUNIKATU "
                 "(części KOPERTY, NAGŁÓWKI) daje ochronę END-TO-END, także gdy po drodze stoi "
                 "pośrednik kończący TLS. AUTORYZACJA: POLITYKA po stronie usługi określa, jakie "
                 "OPERACJE i jaki ZAKRES danych wolno danemu podmiotowi — samo uwierzytelnienie "
                 "nie wystarcza. Utrzymanie: SEKRETY i klucze nie w konfiguracji w repozytorium, "
                 "lecz w PRZECHOWYWANIU zarządzanym; ROTACJA kluczy i certyfikatów w CYKLU; TOKENY z "
                 "krótkim czasem życia i ODŚWIEŻANIEM. Typowe błędy: zaufanie dowolnemu "
                 "certyfikatowi, jeden współdzielony SEKRET dla wszystkich integracji, brak "
                 "rozróżnienia środowisk."
             ),
             expect="Uwierzytelnienie certyfikatem/tokenem, TLS w transporcie, podpis/ szyfrowanie komunikatu, autoryzacja polityką, rotacja sekretów."),

        # ════════════════════════════════════════════════════════════════════════ SQLITE H/V/U ══
        Task(key="sqlite-u-synchronizacja-offline", domain="sqlite", difficulty=5,
             title="SQLite: te same dane zmieniane offline na dwóch urządzeniach",
             prompt=(
                 "Aplikacja działa także bez sieci: użytkownik zmienia dane na telefonie i na "
                 "laptopie. Opisz, jak pogodzić te zmiany po połączeniu, i jakich sytuacji nie da "
                 "się pogodzić bez pytania użytkownika."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["konflikt", "kolizj", "rozbieżn", "rozbiezn", "dwóch wersji", "dwoch wersji", "sprzeczn"],
                 ["znacznik", "wersj", "numer", "kolejn", "sekwencj"],
                 ["scal", "scalen", "rozstrzyg", "ostatni zapis", "autor", "reguł", "regul", "priorytet"],
                 ["kolejk", "kolejka", "zsynchronizowan", "ponów", "ponow", "zaległośc", "zaleglos"],
                 ["identyfikator", "uuid", "guid", "nadawan", "klient", "lokaln", "lokalnie"],
             ]),
             solution=(
                 "Podstawa: każdy wiersz dostaje globalny IDENTYFIKATOR nadawany po stronie "
                 "KLIENTA (UUID/GUID), żeby rekordy z różnych urządzeń nie kolidowały, oraz "
                 "ZNACZNIK WERSJI i numer SEKWENCJI zmian. Zmiany lokalne trafiają do KOLEJKI "
                 "operacji i są wysyłane po odzyskaniu sieci; przy ROZBIEŻNOŚCI wykrywany jest "
                 "KONFLIKT (ta sama wersja zmieniona w dwóch miejscach). Rozstrzyganie: reguły "
                 "automatyczne — SCALANIE pól niezależnych, „ostatni zapis wygrywa” z AUTOREM i "
                 "PRIORYTETEM urządzenia — albo interwencja użytkownika. Nie da się pogodzić bez "
                 "pytania: zmian tego samego pola na dwie różne wartości (semantyka nie mówi, "
                 "która jest właściwa), usunięcia u jednego i edycji u drugiego, konfliktów "
                 "reguł biznesowych (np. rezerwacja tego samego zasobu) oraz operacji "
                 "zależnych kolejnością. Wniosek: trzeba jawnie zaprojektować model konfliktów i "
                 "trwałą kolejkę z ponawianiem; milczące „ostatni wygrywa” gubi dane bez śladu."
             ),
             expect="UUID od klienta, znaczniki wersji i kolejka zmian; jawne reguły scalania i przypadki wymagające decyzji użytkownika."),

        Task(key="sqlite-u-szyfrowanie-danych", domain="sqlite", difficulty=5,
             title="SQLite: wrażliwe dane w pliku na dysku użytkownika",
             prompt=(
                 "Aplikacja desktopowa trzyma wrażliwe informacje w pliku na dysku użytkownika. "
                 "Opisz, jak ograniczyć skutki przejęcia komputera, i wskaż słaby punkt takich "
                 "zabezpieczeń."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["szyfrowan", "szyfruj", "zaszyfrow", "szyfr"],
                 ["klucz", "hasło", "haslo", "sekret", "przechowywan"],
                 ["pamięć", "pamiec", "proces", "połączen", "tymczasow", "swap", "zrzut"],
                 ["kopia", "backup", "przenośn", "przenosn", "utrat", "urządzen", "urzadzen"],
                 ["uprawnie", "dostęp", "dostep", "rol", "system", "użytkownik", "uzytkownik", "profil"],
             ]),
             solution=(
                 "Plik trzeba ZASZYFROWAĆ (szyfrowanie całej bazy rozszerzeniem silnika albo "
                 "warstwą plikową), a nie tylko ukryć. KLUCZ nie może leżeć obok bazy w "
                 "konfiguracji: powinien być wyprowadzony z HASŁA użytkownika przez funkcję "
                 "wolno działającą (KDF) albo trzymany w magazynie SEKRETÓW systemu, z ochroną "
                 "sprzętową, jeśli dostępna. Co jeszcze: dane trafiają do PAMIĘCI PROCESU i do "
                 "pliku TYMCZASOWEGO/SWAP — szyfrowanie pliku bazy tego nie obejmuje, więc "
                 "trzeba ograniczyć zrzuty i czyścić pliki tymczasowe. KOPIE: zaszyfrowane i z "
                 "osobno chronionym kluczem, bo nieszyfrowana kopia obchodzi całą ochronę. "
                 "UPRAWNIENIA: minimalne prawa do pliku i katalogu, osobny UŻYTKOWNIK/PROFIL, "
                 "brak danych wrażliwych w logach. Słaby punkt: przy przejęciu komputera z "
                 "uruchomioną aplikacją klucz jest w pamięci, a użytkownik ma dostęp — szyfrowanie "
                 "chroni przed kradzieżą nośnika, nie przed żywym atakiem; do tego dochodzi "
                 "URZĄDZENIE bez blokady ekranu i możliwość UTRATY klucza wraz z danymi."
             ),
             expect="Szyfrowanie bazy, klucz z hasła/KDF lub magazynu sekretów, ochrona pamięci i kopii, uprawnienia; słabość to aktywna sesja."),
    ]
    register(zadania)
