"""Etap 28 — partia 10d/1: kryptografia (dopełnienie do 4/4/4)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════ KRYPTOGRAFIA H ══
        Task(key="crypto-h-ten-sam-klucz", domain="kryptografia", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kryptografia: szyfrowanie i podpis na jednym kluczu",
             prompt=(
                 "Zespół używa jednej pary kluczy do szyfrowania i do podpisywania. Wyjaśnij, "
                 "dlaczego to błąd, i opisz, do czego służy każdy z dwóch kluczy w parze."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["podpis", "podpisywan", "uwierzytelnien", "autentyczn", "tożsamośc", "tozsamosc"],
                 ["prywatn", "tajny", "sekretn", "nie ujawnia"],
                 ["publiczn", "jawn", "otwart", "weryfikacj"],
                 ["właściciel", "wlasciciel", "autor", "kto wysłał", "kto wyslal", "kto utworzył", "kto utworzyl"],
             ]),
             solution=(
                 "Klucze w parze mają różne zadania. SZYFROWANIE chroni treść: nadawca używa "
                 "klucza PUBLICZNEGO odbiorcy, a odbiorca odszyfrowuje swoim PRYWATNYM — tu "
                 "klucz publiczny może znać cały świat. PODPIS dowodzi AUTORSTWA i integralności: "
                 "twórca podpisuje swoim PRYWATNYM, a każdy weryfikuje PUBLICZNYM — więc podpis "
                 "identyfikuje WŁAŚCICIELA klucza prywatnego. Użycie jednej pary do obu celów "
                 "zaciera to rozróżnienie i otwiera ataki: podpisana wiadomość może być "
                 "odtworzona jako szyfrogram, a odszyfrowanie staje się dowodem tożsamości. "
                 "Praktyka: osobne klucze (i osobne certyfikaty) do szyfrowania i do podpisu, "
                 "z różnymi okresami ważności i różnym przechowywaniem."
             ),
             expect="Szyfrowanie kluczem publicznym odbiorcy, podpis kluczem prywatnym autora; nie mieszać celów."),

        Task(key="crypto-h-sol-unikalna", domain="kryptografia", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kryptografia: hasła w bazie łamane hurtowo mimo soli",
             prompt=(
                 "Baza haseł ma sól, a mimo to po wycieku większość haseł udało się złamać w "
                 "godzinę. Wyjaśnij, gdzie popełniono błąd, i jak dobierać parametry funkcji "
                 "przetwarzającej hasło."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wspóln", "wspoln", "jedna sól", "ta sama sól", "stała sól", "stala sol", "globaln"],
                 ["unikaln", "osobn", "per użytkownik", "per uzytkownik", "losow", "przypadkow"],
                 ["wolna", "kosztown", "iteracj", "round", "obciążen", "obciazen", "pamięci", "pamieci", "czas"],
                 ["ardzo szybk", "sha256", "sha-256", "md5", "szybk", "ogóln", "ogoln", "jednym przebiegu"],
             ]),
             solution=(
                 "Błąd to WSPÓLNA sól (albo stała w kodzie): przy jednej soli dla wszystkich "
                 "atakujący liczy raz i porównuje z całą bazą — sól przestaje chronić. Sól musi "
                 "być UNIKALNA i LOSOWA dla każdego wpisu, zapisana obok skrótu. Drugi błąd: "
                 "użyto SZYBKIEJ funkcji ogólnego przeznaczenia, projektowanej pod "
                 "przepustowość — a właśnie szybkość jest tym, co napastnik wykorzystuje. "
                 "Właściwe są funkcje celowo WOLNE i KOSZTOWNE: liczba ITERACJI, zużycie PAMIĘCI "
                 "i CZAS dobrane tak, by jedno sprawdzenie trwało dziesiąte części sekundy na "
                 "twoim sprzęcie; parametry zapisuje się razem z hashem i podnosi co kilka lat. "
                 "Do tego klucz pieprzu (pepper) trzymany poza bazą, żeby wyciek samej bazy nie "
                 "wystarczał."
             ),
             expect="Wspólna sól niweluje ochronę; sól unikalna i losowa, funkcja wolna, kosztowna, z jawnymi parametrami."),

        Task(key="crypto-h-losowosc-klucza", domain="kryptografia", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kryptografia: klucz wygenerowany generatorem, który da się przewidzieć",
             prompt=(
                 "Klucz sesji był generowany funkcją dostępną w standardowej bibliotece języka, "
                 "a mimo to daje się odtworzyć. Wyjaśnij, jak to możliwe, i czym różnią się dwa "
                 "rodzaje generatorów."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["przewidywaln", "deterministyczn", "ziarn", "ziarno", "seed", "ten sam ciąg", "ten sam ciag"],
                 ["kryptograficzn", "bezpieczn", "siln", "cryptographic", "csprng", "szyfrow"],
                 ["statystyczn", "symulacj", "losow", "rozkład", "rozklad", "tabela"],
                 ["entropi", "źródł", "zrodl", "systemow", "sprzętow", "sprzetow", "urządzen", "urzadzen"],
             ]),
             solution=(
                 "Są dwa rodzaje generatorów. Zwykły generator LICZB LOSOWYCH dba tylko o to, "
                 "żeby ciąg wyglądał STATYSTYCZNIE dobrze — jest DETERMINISTYCZNY i po znajomości "
                 "ZIARNA (albo stanu wewnętrznego) daje TEN SAM CIĄG, więc klucz da się "
                 "PRZEWIDZIEĆ. Kryptograficznie bezpieczny generator dodatkowo zakłada, że nie da "
                 "się odróżnić wyjścia od losowego bez znajomości stanu, i czerpie ENTROPię z "
                 "ŹRÓDŁA systemowego. Reguła: każdy klucz, sól, nonce i identyfikator sesji "
                 "pochodzi wyłącznie z generatora KRYPTOGRAFICZNIE BEZPIECZNEGO; zwykły nadaje "
                 "się do symulacji, gier i rozkładania obciążenia, nigdy do tajemnic."
             ),
             expect="Zwykły generator jest deterministyczny i przewidywalny ze znanym ziarnem; klucze z generatora kryptograficznego."),

        # ═════════════════════════════════════════════════════════ KRYPTOGRAFIA V ══
        Task(key="crypto-v-tryb-operacji", domain="kryptografia", difficulty=4,
             tags=["statyczna"],
             title="Kryptografia: zaszyfrowane bloki można przestawiać",
             prompt=(
                 "Szyfrowanie blokowe w najprostszym ustawieniu daje szyfrogram, w którym "
                 "atakujący potrafi przestawić i powtórzyć fragmenty, a odbiorca tego nie "
                 "zauważa. Wyjaśnij, czego brakuje w takim ustawieniu, i jak zbudować "
                 "szyfrowanie odporne na manipulację."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["tryb", "cbc", "ecb", "ctr", "łączen", "laczen", "łańcuch", "lancuch", "sposób użycia"],
                 ["integralnośc", "integralnos", "autentyczn", "uwierzytelnien", "manipulacj", "modyfikacj"],
                 ["nonce", "iv", "wektor", "inicjalizacyjn", "unikaln", "losow", "powtórzon", "powtorzon"],
                 ["aead", "gcm", "mac", "hmac", "tag", "szyfruj potem", "encrypt then mac", "uwierzytelnione"],
             ]),
             solution=(
                 "Prosty TRYB pracy (np. dzielenie na niezależne BLOKI) nie wiąże bloków ze "
                 "sobą, więc przestawienie albo powtórzenie bloku daje inny tekst, którego nikt "
                 "nie wykryje — brakuje INTEGRALNOŚCI. Rozwiązania: (1) tryb ŁAŃCUCHOWY z "
                 "losowym, UNIKALNYM wektorem inicjalizacyjnym (NONCE) wiąże bloki, ale nadal "
                 "nie daje autentyczności; (2) tryb uwierzytelnionego szyfrowania (AEAD, np. "
                 "GCM), który dokłada TAG i wykrywa każdą modyfikację; (3) klasycznie: szyfruj, "
                 "potem licz MAC i weryfikuj PRZED odszyfrowaniem (encrypt-then-MAC). "
                 "Praktyka: używać AEAD, nonce generować losowo i nigdy nie POWTARZAĆ przy tym "
                 "samym kluczu — powtórzenie nonce w GCM łamie poufność i pozwala podrobić tag."
             ),
             expect="Brak integralności w prostym trybie; AEAD/GCM albo szyfruj-potem-MAC, unikalny nonce."),

        Task(key="crypto-v-wymiana-klucza", domain="kryptografia", difficulty=4,
             tags=["statyczna"],
             title="Kryptografia: ustalanie klucza sesji w otwartym kanale",
             prompt=(
                 "Dwie strony ustalają wspólny klucz, komunikując się kanałem, który każdy może "
                 "podsłuchać. Wyjaśnij, dlaczego samo to nie daje bezpieczeństwa, i co trzeba "
                 "dołożyć."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["podsłuch", "obserwator", "eavesdrop", "widzi", "zna", "publiczn", "jawn"],
                 ["dyskretn", "logarytm", "trudn", "problem", "matematyczn", "założeni", "zalozeni"],
                 ["pośrednik", "posrednik", "man in the middle", "mitm", "podmian", "tożsamośc", "tozsamosc"],
                 ["certyfikat", "podpis", "uwierzytelnien", "weryfikacj", "zaufan", "tożsamośc strony", "tozsamosc strony"],
             ]),
             solution=(
                 "Ustalenie klucza w otwartym kanale chroni przed PODSŁUCHEM tylko przy "
                 "założeniu, że pewne zadanie matematyczne (np. DYSKRETNY LOGARYTM) jest "
                 "TRUDNE — z wymienionych jawnych wartości OBSERWATOR nie potrafi odtworzyć "
                 "wspólnego sekretu. To jednak nie wystawia żadnego CERTYFIKATU tożsamości, więc "
                 "aktywny atakujący może stanąć w środku: z każdą stroną ustali osobny klucz i "
                 "przepuszcza ruch, czytając wszystko (POŚREDNIK, man-in-the-middle). Dlatego "
                 "samo ustalenie klucza NIE WYSTARCZA: trzeba UWIERZYTELNIĆ strony — przez "
                 "CERTYFIKAT podpisany przez zaufany ośrodek albo przez klucze przypięte w "
                 "aplikacji. Bez weryfikacji TOŻSAMOŚCI drugiej strony kanał jest poufny wobec "
                 "podsłuchującego, ale nie wobec pośrednika."
             ),
             expect="Trudność problemu chroni przed podsłuchem, nie przed pośrednikiem; potrzebny certyfikat i weryfikacja."),

        Task(key="crypto-v-podpis-a-hash", domain="kryptografia", difficulty=4,
             tags=["statyczna"],
             title="Kryptografia: własny schemat podpisu z samym skrótem",
             prompt=(
                 "Zespół podpisuje dokument, szyfrując jego skrót kluczem prywatnym, i twierdzi, "
                 "że to bezpieczny podpis. Wyjaśnij, które elementy tego podejścia są poprawne, "
                 "a których brakuje."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["funkcj skrótu", "funkcj skrotu", "hash", "streszczen", "skracan"],
                 ["kolizj", "drugie odwzorowanie", "kolizyj", "odporn"],
                 ["dopełnien", "dopelnien", "padding", "schemat", "standard", "pss", "pkcs"],
                 ["domena", "kontekst", "faktur", "co podpisano", "co podpisano", "przeznaczen", "oddziel"],
             ]),
             solution=(
                 "Poprawne: podpisywanie SKRÓTU, a nie całego dokumentu (szybkość, stały "
                 "rozmiar), oraz użycie klucza PRYWATNEGO. Brakuje trzech rzeczy. (1) HASH — "
                 "FUNKCJA SKRÓTU — musi być ODPORNA NA KOLIZJE: skrót z kolizją pozwala podłożyć inny "
                 "dokument o tym samym skrócie i podpis nadal pasuje. (2) DOPEŁNIENIE według "
                 "standardu (PSS albo PKCS#1) — bez niego schemat staje się podatny na "
                 "manipulacje strukturą; „szyfrowanie skrótu” to nie to samo co podpis z "
                 "dopełnieniem. (3) DOMENA/KONTEKST: bez znacznika, co podpisano, podpis od "
                 "jednego dokumentu bywa przenoszony do innego. Wniosek: nie budować własnego "
                 "schematu — używać gotowej biblioteki z ustalonym trybem podpisu."
             ),
             expect="Skrót odporny na kolizje, standardowe dopełnienie, oznaczenie kontekstu; użyć gotowej biblioteki."),

        # ═════════════════════════════════════════════════════════ KRYPTOGRAFIA U ══
        Task(key="crypto-u-zarzadzanie-kluczami", domain="kryptografia", difficulty=5,
             title="Kryptografia: klucze w konfiguracji, rotacja nigdy",
             prompt=(
                 "Aplikacja trzyma klucze szyfrujące w plikach konfiguracyjnych, nikt ich nie "
                 "rotuje, a jeden wyciek oznacza odczyt wszystkich danych. Opisz docelowy model "
                 "zarządzania kluczami i etapy dojścia do niego."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["magazyn", "sejf", "vault", "kms", "hsm", "usługa zarządzan", "usluga zarzadzan", "klucz główn", "klucz glown"],
                 ["rotacj", "wymian", "okres", "cykliczn", "harmonogram", "wersjonowan", "wersjonowanie"],
                 ["kopert", "owijan", "opakowan", "wrapped", "klucz danych", "data key", "dew"],
                 ["uprawnie", "rol", "dostęp", "dostep", "najmniejsz", "least", "rozdziel", "separacj"],
                 ["ponowne szyfrowanie", "przeszyfrow", "migracj", "stare klucze", "starych klucz", "zgodn", "kompatybiln"],
             ]),
             solution=(
                 "Cel: klucze nie leżą w konfiguracji, a ich życie ma plan. Model: (1) KLUCZ "
                 "GŁÓWNY (master) trzymany w SEJFIE/HSM/KMS i nigdy nie opuszcza usługi — do "
                 "szyfrowania danych używa się kluczy DANYCH, które są OPAKOWANE (koperta) "
                 "kluczem głównym; (2) ROTACJA według HARMONOGRAMU i po zdarzeniu, z "
                 "WERSJONOWANIEM, żeby stare dane dało się odczytać; (3) udostępnianie przez "
                 "UPRAWNIENIA według NAJMNIEJSZEGO dostępu, z ROZDZIELENIEM ról (kto może "
                 "szyfrować, kto odszyfrowywać); (4) ślad AUDYTOWY każdego użycia klucza. Etapy "
                 "dojścia: najpierw wynieść sekrety z plików do sejfu (bez zmiany algorytmu), "
                 "potem wprowadzić klucze danych i kopertę, następnie rotację z "
                 "WERSJONOWANIEM (nowe dane nowym kluczem, stare odczytywane starym), a na końcu "
                 "PRZESZYFROWANIE starych danych w tle i wygaszenie starych kluczy. Uwaga: "
                 "rotacja bez możliwości odczytu starych danych to katastrofa, więc wygaszanie "
                 "idzie ostatnie i po weryfikacji; kopie zapasowe trzeba traktować jak dane "
                 "zaszyfrowane tym samym kluczem."
             ),
             expect="Klucz główny w KMS/HSM, kopertowe klucze danych, rotacja z wersjonowaniem, uprawnienia; etapy migracji."),

        Task(key="crypto-u-porownanie-stale", domain="kryptografia", difficulty=5,
             title="Kryptografia: weryfikacja znacznika pozwala go zgadnąć bajt po bajcie",
             prompt=(
                 "Kod sprawdza znacznik uwierzytelniający zwykłym porównaniem i przerywa przy "
                 "pierwszej różnicy; atakujący potrafi odtworzyć poprawny znacznik. Opisz "
                 "mechanizm i pełny zestaw warunków bezpiecznej weryfikacji."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["czas", "czasu", "timing", "opóźnien", "opoznien", "ile trwa", "długośc", "dlugosc"],
                 ["bajt", "znak", "po kolei", "element po elemencie", "pierwsz", "zatrzym", "przerwa"],
                 ["stały czas", "staly czas", "constant time", "porównuj całośc", "porownuj calosc", "bez przerwania"],
                 ["statystyk", "wielu prób", "wielu prob", "uśrednien", "usrednien", "szum", "powtórzen", "powtorzen"],
                 ["najpierw uwierzytelnij", "przed odszyfrowaniem", "przed przetworzeniem", "kolejnośc", "kolejnosc"],
             ]),
             solution=(
                 "Porównanie z PRZERWANIEM przy pierwszej różnicy zdradza pozycję pierwszej "
                 "niezgodności: im więcej pasujących BAJTÓW na początku, tym dłużej trwa "
                 "sprawdzenie. Atakujący wysyła WIELU PRÓB, UŚREDNIA czasy (szum pokonuje się "
                 "liczbą POWTÓRZEŃ), ustala pierwszy bajt, potem drugi — i odtwarza znacznik bez "
                 "znajomości klucza. Rozwiązanie: porównanie w STAŁYM CZASIE, które przechodzi "
                 "całą długość i nie wychodzi wcześniej (różnice kumuluje w zmiennej). Warunki "
                 "bezpiecznej weryfikacji: (1) stały czas porównania; (2) porównanie CAŁEJ "
                 "długości zamiast prefiksu; (3) UWIERZYTELNIANIE PRZED odszyfrowaniem i "
                 "przetwarzaniem, żeby nie zdradzać struktury danych; (4) jednakowy komunikat "
                 "błędu i czas odpowiedzi dla wszystkich przyczyn niepowodzenia, bo inaczej "
                 "różnica zachowania sama w sobie jest wyciekiem."
             ),
             expect="Czas zdradza pozycję różnicy; porównanie w stałym czasie, pełna długość, weryfikacja przed odszyfrowaniem."),

        Task(key="crypto-u-para-kluczy-aplikacji", domain="kryptografia", difficulty=5,
             title="Kryptografia: jeden klucz do wszystkiego w całej aplikacji",
             prompt=(
                 "Wszystkie dane w systemie są szyfrowane tym samym kluczem, także kopie "
                 "zapasowe i logi. Zaproponuj podział kluczy według celu i wskaż, co się psuje "
                 "przy ich współdzieleniu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["cel", "przeznaczen", "kontekst", "domena", "użycie", "uzycie", "funkcj"],
                 ["oddzieln", "osobn", "rozdziel", "separacj", "dedykowan", "per"],
                 ["kopia", "backup", "archiwum", "log", "inny klucz", "inne klucze"],
                 ["odczyt", "uprawnie", "dostęp", "dostep", "krąg", "krag", "kompromitacj", "wyciek"],
                 ["wersj", "identyfikator klucza", "który klucz", "ktory klucz", "nagłówek", "naglowek", "metadan"],
             ]),
             solution=(
                 "Podział idzie według CELU i KRĘGU DOSTĘPU: osobne klucze dla danych w spoczynku, "
                 "dla KOPII i archiwum, dla LOGÓW, dla transmisji i dla danych wyeksportowanych. "
                 "Przyczyny: (1) kompromitacja jednego klucza ogranicza skutki do jednego "
                 "zastosowania; (2) UPRAWNIENIA można rozdzielić — zespół od kopii nie musi "
                 "czytać danych produkcyjnych; (3) ROTACJA jednego celu nie wymusza "
                 "przeszyfrowania wszystkiego; (4) różne okresy życia — logi i kopie żyją dłużej "
                 "niż dane bieżące, więc wymagają innych horyzontów. Co się psuje przy "
                 "współdzieleniu: jeden WYCIEK kładzie cały system, nie da się zawęzić "
                 "UPRAWNIEŃ, każda rotacja to migracja wszystkiego, a kopia zapasowa staje się "
                 "pełnym dostępem do danych. Wdrożenie wymaga oznaczania, KTÓRYM kluczem "
                 "zaszyfrowano dany obiekt (IDENTYFIKATOR/WERSJA w NAGŁÓWKU albo METADANYCH), "
                 "inaczej odczyt po rotacji nie znajdzie właściwego klucza."
             ),
             expect="Osobne klucze per cel i krąg dostępu; jeden klucz kładzie wszystko przy wycieku, utrudnia rotację i uprawnienia."),

        Task(key="crypto-v-hash-do-hasel", domain="kryptografia", difficulty=4,
             tags=["statyczna"],
             title="Kryptografia: szybka funkcja skrótu zamiast funkcji dla haseł",
             prompt=(
                 "System przechowuje skróty haseł policzone funkcją projektowaną do "
                 "weryfikacji integralności plików. Wyjaśnij, dlaczego to zły wybór, i czym "
                 "różnią się oba zastosowania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["szybk", "przepustowoś", "przepustowosc", "milion", "kart", "obliczen na sekund", "gpu"],
                 ["zgadywan", "słownik", "slownik", "odgadn", "prób", "prob", "atak", "łam"],
                 ["iteracj", "powtórz", "powtorz", "wolniejsz", "spowoln", "koszt", "pamięci", "pamieci"],
                 ["integralnośc", "integralnos", "pliku", "porównan", "porownan", "wykrycie zmian", "przypadkow"],
             ]),
             solution=(
                 "Funkcja do integralności ma być SZYBKA: liczy się PREFIKSEM PRZEPUSTOWOŚCI, a "
                 "szybkość nie jest wadą. Przy hasłach szybkość jest wadą, bo napastnik ZGADUJE "
                 "kandydatów — przy milionie prób na sekundę (a na kartach graficznych znacznie "
                 "więcej) SŁOWNIK i warianty łamane są w godziny. Dlatego hasła przetwarza się "
                 "funkcją celowo WOLNĄ i KOSZTOWNĄ: wiele ITERACJI, duża PAMIĘĆ, regulowany "
                 "KOSZT, żeby jedno sprawdzenie trwało zauważalny ułamek sekundy i mnożyło pracę "
                 "napastnika. Integralność natomiast potrzebuje szybkiego liczenia wielu plików i "
                 "odporności na KOLIZJE — to inny cel, inne parametry."
             ),
             expect="Funkcja integralności ma być szybka; przy hasłach szybkość pomaga napastnikowi, więc potrzebne iteracje."),

        Task(key="crypto-u-bezpieczne-losowanie-protokolu", domain="kryptografia", difficulty=5,
             title="Kryptografia: protokół zbudowany z poprawnych elementów nadal jest łamany",
             prompt=(
                 "Protokół używa sprawdzonych szyfrów, podpisów i losowych wartości, a mimo to "
                 "poddaje się atakowi powtórzenia. Opisz, czego brakuje w projekcie, i jak "
                 "projektować wymianę komunikatów odporną na odtwarzanie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["świeżoś", "swiezos", "powtórzen", "powtorzen", "replay", "odtworzen", "ponowne wysłanie"],
                 ["nonce", "licznik", "numer sekwencyjny", "znacznik czasu", "unikaln", "jednoraz"],
                 ["sesj", "identyfikator sesji", "kontekst", "związan", "zwiazan", "przypisan"],
                 ["okno", "ważnoś", "waznos", "termin", "odrzuc", "odrzucenie", "już widzian", "juz widzian", "historia"],
                 ["kolejnoś", "kolejnos", "numer", "sekwencj", "wykryj powtórzen", "wykryj powtorzen"],
             ]),
             solution=(
                 "Poprawne elementy nie składają się same w bezpieczny protokół — brakuje "
                 "ŚWIEŻOŚCI. Bez niej poprawnie podpisany komunikat można przechwycić i wysłać "
                 "POWTÓRNIE (replay), a serwer wykona operację drugi raz, bo podpis i szyfr są "
                 "nadal ważne. Środki: (1) NONCE albo LICZNIK jednorazowy w każdym komunikacie, "
                 "powiązany z SESJĄ; (2) wykrywanie POWTÓRZEŃ przez historię widzianych "
                 "wartości albo monotoniczny NUMER SEKWENCYJNY, a w rozproszeniu — współdzielony "
                 "licznik; (3) znacznik czasu z wąskim OKNEM WAŻNOŚCI, jako uzupełnienie, nie "
                 "zamiast licznika, bo zegary się rozjeżdżają; (4) związanie komunikatu z "
                 "KONTEKSTEM sesji (identyfikator, role), żeby nie dało się przenieść go do "
                 "innej sesji. Zasada nadrzędna: nie wymyślać protokołu — używać gotowych "
                 "(TLS, mechanizmów standardowych), a jeśli już, to z dowodem i przeglądem."
             ),
             expect="Brak świeżości; nonce/licznik, wykrywanie powtórzeń, okno ważności i związanie z sesją."),
    ]
    register(zadania)
