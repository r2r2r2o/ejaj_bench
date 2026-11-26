"""Etap 28 — partia 9b: H/V/U do 4/4/4 (narzedzia, regex)."""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have
from ..util import fold_diacritics


def _shared_group_directory(text: str, reference: str = '') -> tuple[float, str]:
    import re

    body = fold_diacritics((text or '').casefold()).replace('`', '')
    group = bool(re.search(r'\b(?:grup\w*|group|chgrp)\b', body))
    inheritance = bool(re.search(
        r'(?<!nie )\b(?:setgid|sgid|grpid|bsdgroups)\b|\bchmod\s+(?:g\+s|[2367][0-7]{3})\b', body,
    ))
    masks = re.findall(r'\bumask\s*(?:=\s*|(?:z\s+)?[0-7]{3,4}\s+na\s+)?([0-7]{3,4})\b', body)
    process_access = bool(masks) and all(int(mask, 8) & 0o060 == 0 for mask in masks)
    if not masks:
        process_access = bool(re.search(r'\bumask\s+[^;\n.]{0,25}\bg=[rwx]*rw[rwx]*', body)
                              or re.search(r'\bmask\w*[^;\n.]{0,40}\bnie\s+usuwa\w*[^;\n.]{0,40}\bodczyt\w*\s+i\s+zapis\w*', body))
    default_acl = bool(re.search(
        r'\b(?:domysln\w*\s+acl|default acl|setfacl\s+[^;\n.]{0,32}(?:-d\b|\bdefault:|\bd:))', body,
    ) and re.search(r'\b(?:rw[x-]?|odczyt\w*\s+i\s+zapis\w*)\b', body))
    acl_masks = re.findall(r'\b(?:m|mask)::([r-][w-][x-])(?=$|[^\w-])', body)
    if any(not mask.startswith('rw') for mask in acl_masks):
        default_acl = False
    group_access = process_access or default_acl
    score = 0.5 * (group and inheritance) + 0.5 * group_access
    return score, f'grupa i dziedziczenie={group and inheritance} | odczyt i zapis={group_access}'


def fill() -> None:
    zadania = [

        # ══════════════════════════════════════════════════════════ NARZEDZIA ══
        Task(key="tool-h-docker-warstwy", domain="narzedzia", difficulty=3, tags=["edge", "statyczna"],
             title="Narzędzia: kolejność warstw obrazu",
             prompt=(
                 "Obraz buduje się wolno przy każdym commicie, choć zmienia się tylko kod "
                 "aplikacji. Wyjaśnij przyczynę i podaj poprawkę."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["warstw", "layer"],
                 ["uniewaznia", "unieważnia", "invalidate", "przestaje pasować", "cache"],
                 ["kopiowan", "copy", "skopiuj"],
                 ["najpierw", "kolejność", "przenieś na koniec"],
             ]),
             solution=(
                 "Każda instrukcja tworzy WARSTWĘ i dopóki jej wejście się nie zmieni, wyniki idą "
                 "z pamięci podręcznej. Skopiowanie całego katalogu z kodem jako jedna z pierwszych "
                 "instrukcji UNIEWAŻNIA tę warstwę i wszystko po niej za każdym razem, gdy zmieni "
                 "się choć jeden plik. Poprawka: KOPIUJ najpierw tylko plik z zależnościami i "
                 "wykonaj instalację, a resztę przenieś NA KONIEC — wtedy instalacja zależności "
                 "zostaje w pamięci i powtarza się jedynie tania końcówka."
             ),
             expect="Warstwy unieważniane po kolei; manifest przed kodem źródłowym."),

        Task(key="tool-h-ssh-klucz-uprawnienia", domain="narzedzia", difficulty=3, tags=["edge", "statyczna"],
             title="Narzędzia: odmowa klucza SSH",
             prompt=(
                 "Połączenie z kluczem kończy się odmową, choć klucz publiczny jest u celu. "
                 "Wskaż najczęstsze przyczyny po stronie uprawnień i konfiguracji."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["0600", "600", "400"],
                 ["0700", "700"],
                 ["uprawnieni", "chmod", "tryb"],
                 ["verbose", "-vvv", "log", "diag"],
             ]),
             solution=(
                 "Najczęstsza przyczyna: plik klucza prywatnego ma zbyt szerokie UPRAWNIENIA — "
                 "musi być `0600` (albo `0400`), a katalog `~/.ssh` w trybie `0700`. Druga: zły "
                 "właściciel pliku. Trzecia: agent podstawia inny klucz niż myślisz, więc serwer "
                 "odrzuca ofertę. Czwarta: `~/.ssh/authorized_keys` ma zły tryb albo zły właściciel "
                 "po stronie docelowej. Diagnostyka zawsze przez tryb `-vvv`, który pokazuje, "
                 "które klucze były oferowane i na jakim etapie uwierzytelnianie padło."
             ),
             expect="0600 na kluczu, 0700 na katalogu; -vvv pokazuje oferowane klucze."),

        Task(key="tool-h-kubectl-rollout", domain="narzedzia", difficulty=3, tags=["edge", "statyczna"],
             title="Narzędzia: wdrożenie utknęło",
             prompt=(
                 "Po zmianie obrazu nowe pody nie wstają, a stare dalej działają. Opisz kolejność "
                 "diagnostyki i rolę sond."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["describe", "opis zasobu", "zdarzeni"],
                 ["log", "logi"],
                 ["probe", "sond", "readiness", "liveness"],
                 ["imagepull", "pull", "rejestr", "obraz"],
                 ["status", "rollout", "get"],
             ]),
             solution=(
                 "Kolejność: `rollout status` pokazuje, czy wdrożenie utknęło i na którym etapie; "
                 "`describe` poda ZDARZENIA z sekcji eventów (najczęściej błąd ciągnięcia obrazu "
                 "albo nieudane sondy); dopiero potem `log` nowego poda. Najczęstsza przyczyna po "
                 "stronie aplikacji to sonda gotowości — pod żyje, ale nigdy nie jest READY, więc "
                 "wdrożenie wstrzymuje się, a stare repliki zostają. Druga to brak dostępu do "
                 "REJESTRU lub zły tag OBRAZU. Trzecia: limit zasobów, przez który pod nie startuje."
             ),
             expect="rollout status, describe (events), log; sonda gotowości blokuje."),

        Task(key="tool-v-docker-kontekst-budowania", domain="narzedzia", difficulty=4,
             title="Narzędzia: kontekst budowania i jego rozmiar",
             prompt=(
                 "Budowanie obrazu trwa długo jeszcze przed wykonaniem pierwszej instrukcji, a ilość "
                 "danych przekazywanych do budowania idzie w setki megabajtów. Wyjaśnij i popraw."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["kontekst", "context", "wysyłan"],
                 ["wielk", "rozmiar", "megabajt", "mb"],
                 ["ignore", "pomiń", "wyklucz"],
                 ["daemon", "klient", "zdaln", "wysyła"],
                 ["tylko potrzebn", "ogranicz", "zawęzi"],
             ]),
             solution=(
                 "Klient wysyła do demona CAŁY KONTEKST budowania, czyli katalog wraz z "
                 "podkatalogami, jeszcze zanim cokolwiek się wykona — przy dużym katalogu z danymi "
                 "i artefaktami to setki megabajtów i realny czas. Do tego ROZMIAR kontekstu "
                 "powoduje, że każda zmiana unieważnia pamięć podręczną. Poprawka: plik ignorujący "
                 "wyklucza zbędne katalogi (dane, artefakty, repozytorium), a sam kontekst "
                 "OGRANICZA się do katalogu z potrzebnymi plikami — im mniejszy, tym szybciej i "
                 "stabilniej. Warto też jawnie wskazać kontekst zamiast budować z katalogu "
                 "nadrzędnego."
             ),
             expect="Kontekst wysyłany w całości; ignorowanie i zawężenie katalogu."),

        Task(key="tool-v-curl-diagnostyka", domain="narzedzia", difficulty=4,
             title="Narzędzia: żądanie HTTP kończy się tajemniczo",
             prompt=(
                 "Żądanie zwraca pustą odpowiedź albo dziwny kod, a narzędzie nie mówi nic więcej. "
                 "Opisz, jak zebrać pełną diagnostykę jednym poleceniem."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["-v", "verbose", "szczegół"],
                 ["nagłówk", "header"],
                 ["tls", "ssl", "certyfikat", "handshake"],
                 ["przekierowan", "redirect", "-l"],
                 ["kod", "status", "http_code"],
                 ["czas", "time", "łączeni", "connect"],
             ]),
             solution=(
                 "Tryb `-v` (albo `--trace`) pokazuje pełną wymianę: NA-GŁÓWKI żądania i "
                 "odpowiedzi, etap połączenia i ewentualny błąd TLS. Do tego `--include` dokłada "
                 "nagłówki do treści, a `-L` ujawnia PRZEKIEROWANIA — bez niego widzisz tylko 3xx i "
                 "puste ciało. Diagnostykę zamyka `--write-out` z KODEM statusu oraz CZASAMI "
                 "(łączenie, pierwszy bajt, całość), co od razu mówi, czy problem jest w sieci, w "
                 "TLS, czy w aplikacji. Dopiero te trzy warstwy razem dają pełny obraz."
             ),
             expect="-v pokazuje nagłówki i TLS; -L przekierowania; --write-out z kodami i czasami."),

        Task(key="tool-u-tar-przyrostowy", domain="narzedzia", difficulty=5,
             title="Narzędzia: archiwizacja przyrostowa",
             prompt=(
                 "Korzystasz z GNU tar i --listed-incremental. Potrzebujesz kopii katalogu robionej cyklicznie, tak by druga kopia zawierała tylko "
                 "zmiany. Opisz mechanizm i pułapki."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["poziom", "level", "przyrost"],
                 ["snapshot", "plik stanu", "lista", "-g"],
                 ["pełn", "pełna", "baseline", "bazow"],
                 ["usunięt", "skasowan", "znikn", "nie odtwarza"],
                 ["ścieżk", "bezwzględn", "względn", "powtarzaln"],
                 ["uprawnieni", "właściciel", "root", "atrybut"],
             ]),
             solution=("GNU tar --listed-incremental używa pliku snapshot do ustalania zmian od pełnej kopii. "
                       "Odtwarzaj pełną kopię i kolejne przyrosty w odpowiedniej kolejności, w osobnym katalogu. "
                       "Podczas przyrostowego odtwarzania metadane katalogu mogą spowodować usunięcie plików, "
                       "które zniknęły ze źródła, także innych plików w katalogu docelowym — zachowaj ostrożność. "
                       "Utrzymuj spójne ścieżki, uprawnienia i właścicieli; regularnie testuj odtwarzanie."),
             expect="GNU tar: pełna kopia, snapshot i przyrosty; odtwarzanie w kolejności może usuwać pliki; ścieżki i uprawnienia."),

        Task(key="tool-u-umask-wspoldzielenie", domain="narzedzia", difficulty=5,
             title="Narzędzia: katalog współdzielony przez grupę",
             prompt=(
                 "W systemie Linux członkowie jednej grupy pracują we wspólnym katalogu. Zwykłe pliki "
                 "tworzone w nim przez aplikacje bez dodatkowych ograniczeń mają od razu należeć "
                 "do grupy zespołu i dawać jej odczyt oraz zapis. Opisz jedną konfigurację, która "
                 "zapewnia oba warunki przy tworzeniu pliku, bez późniejszej ręcznej zmiany uprawnień."
             ),
             max_tokens=750,
             evaluator=_shared_group_directory,
             solution=(
                 "Ustaw grupę zespołu jako grupę katalogu i włącz setgid, np. `chmod 2770 katalog`, "
                 "żeby nowe pliki dziedziczyły grupę katalogu. Ustaw `umask 007` w procesach "
                 "tworzących pliki: żądany tryb 0666 da wtedy 0660. Zamiast zmieniać umask można "
                 "użyć domyślnej ACL katalogu z prawami rw dla grupy i odpowiednią maską ACL. "
                 "Żaden z tych mechanizmów nie doda praw, których aplikacja jawnie nie zażądała."
             ),
             expect="Grupa zespołu i setgid na katalogu; umask zachowujący rw grupy albo odpowiednia domyślna ACL."),

        # ═══════════════════════════════════════════════════════════════ REGEX ══
        Task(key="rx-h-lacznosc-kwantfikatorow", domain="regex", difficulty=3, tags=["edge", "statyczna"],
             title="Regex: zachłanność i oszczędność",
             prompt=(
                 "Wzorzec dopasowuje więcej, niż powinien, gdy w tekście jest kilka znaczników tego "
                 "samego rodzaju. Wyjaśnij mechanizm i podaj dwa sposoby naprawy."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zachłann", "greedy"],
                 ["cofanie", "backtrack", "wycofyw"],
                 # Sam znak „?” jest w treści zadania i trafiał w dowolną odpowiedź typu „?x?”
                 # (punkt za śmieć). Liczy się NAZWA trybu albo pełna postać kwantyfikatora.
                 ["leniw", "lazy", "*?", "+?", "??", "minimaln"],
                 ["zakazany", "negowana klasa", "nie może zawierać", "[^"],
             ]),
             solution=(
                 "Domyślnie kwantyfikator jest ZACHŁANNY: bierze jak najwięcej, a dopiero potem, "
                 "przez COFANIE (backtracking), oddaje znaki, żeby dopasować resztę wzorca — "
                 "dlatego para znaczników łapie wszystko między pierwszym i ostatnim. Poprawka "
                 "pierwsza: wersja LENIWA z `?` po kwantyfikatorze, która bierze minimum. Poprawka "
                 "druga, zwykle lepsza: ZAKAZANA KLASA znaków, czyli `[^>]` zamiast `.` — wtedy "
                 "dopasowanie w ogóle nie może przeskoczyć znacznika i cofanie nie jest potrzebne."
             ),
             expect="Zachłanność + backtracking; wersja leniwa albo negowana klasa."),

        Task(key="rx-h-kotwica-wielolinijkowa", domain="regex", difficulty=3, tags=["edge", "statyczna"],
             title="Regex: kotwice w tekście wielolinijkowym",
             prompt=(
                 "Wzorzec z kotwicą początku działa na jednej linii, a na całym pliku dopasowuje "
                 "tylko pierwszy fragment. Wyjaśnij, co trzeba włączyć."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["flagi", "tryb", "opcj"],
                 ["multiline", "wielolinijkow", "m."],
                 ["nowej linii", "\\n", "koniec linii"],
             ]),
             solution=(
                 "Kotwica początku i końca odnosi się domyślnie do CAŁEGO tekstu, nie do każdej "
                 "linii — dlatego dopasowanie wypada raz. Trzeba włączyć tryb WIELOLINIJKOWY "
                 "(flaga `m`), wtedy kotwice działają przy każdym znaku NOWEJ LINII. Osobna flaga "
                 "`s` (dotall/singleline) zmienia znaczenie kropki, żeby obejmowała również "
                 "przejścia do nowej linii — to druga, często mylona opcja. Nazwy flag bywają "
                 "odwrócone między językami, więc warto sprawdzić dokumentację konkretnej "
                 "biblioteki."
             ),
             expect="Flaga m rozciąga kotwice na linie; flaga s zmienia kropkę."),

        Task(key="rx-h-katastrofalny-backtracking", domain="regex", difficulty=3, tags=["edge", "statyczna"],
             title="Regex: wzorzec, który się zawiesza",
             prompt=(
                 "Prosty z pozoru wzorzec zagnieżdżonych kwantyfikatorów zawiesza walidację na "
                 "długim napisie bez dopasowania. Wyjaśnij, i popraw."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["eksponencjaln", "wykładnicz", "katastrofaln"],
                 ["zagnieżdżon", "nested", "kwantyfikator w kwantyfikatorze"],
                 ["atomow", "possessive", "grupa bez cofania", "bez cofania", "negowana klasa", "[^", "usuń zagnieżdż", "usun zagniezdz", "bez zagnieżdż", "bez zagniezdz", "re2", "^a+$"],
             ]),
             solution=(
                 "To KATASTROFALNY backtracking: zagnieżdżone kwantyfikatory dają EKSPONENCJALNĄ "
                 "liczbę ścieżek, a przy braku dopasowania silnik próbuje ich wszystkie. Im dłuższy "
                 "napis, tym gorzej — zależność nie jest liniowa. Poprawki: zamienić wzorzec tak, by "
                 "nie było ZAGNIEŻDŻENIA (np. negowana klasa znaków zamiast `.*` w środku), użyć "
                 "grup ATOMOWYCH albo kwantyfikatorów POSESSIVE, które nie oddają znaków, a w "
                 "językach, gdzie to dostępne, włączyć limit czasu dopasowania jako siatkę "
                 "bezpieczeństwa."
             ),
             expect="Eksponencjalny backtracking; usunąć zagnieżdżenie lub użyć grup atomowych."),

        Task(key="rx-v-nazwane-grupy-zamiana", domain="regex", difficulty=4,
             title="Regex: podmiana z nazwanymi grupami",
             prompt=(
                 "Trzeba zamienić kolejność dwóch fragmentów w każdym dopasowaniu, zachowując resztę "
                 "tekstu. Opisz mechanizm i różnice między językami."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["nazwan", "named", "imienn"],
                 ["odwołani", "backreference", "\\1", "$1"],
                 ["funkcj", "callback", "lambda", "closure"],
                 ["escapowan", "znaki specjaln", "dolar", "backslash"],
                 ["wszystkie", "globaln", "g ", "każde dopasowanie"],
             ]),
             solution=(
                 "Wzorzec obejmuje oba fragmenty, a w zamianie odwołujesz się do GRUP w odwrotnej "
                 "kolejności — numerami (`\\1`, `$1`) albo NAZWAMI, jeśli grupy są nazwane "
                 "(czytelniejsze i odporne na przestawienie). Wiele języków pozwala podać FUNKCJĘ "
                 "zamiast napisu, co daje pełną kontrolę nad wynikiem. Uwaga na różnice: część "
                 "dialektów używa `\\1`, a inne `$1`; znak dolara w tekście wynikowym bywa znakiem "
                 "specjalnym i wymaga ESCAPOWANIA. Jeśli podmiana ma objąć WSZYSTKIE dopasowania, "
                 "trzeba to włączyć jawnie — domyślnie często robi się tylko pierwsze."
             ),
             expect="Nazwane grupy + odwołania; escapowanie $ i backslash; flaga globalna."),

        Task(key="rx-v-unicode-klasy", domain="regex", difficulty=4,
             title="Regex: litery spoza alfabetu łacińskiego",
             prompt=(
                 "Wzorzec `[a-z]` nie łapie polskich znaków ani cyrylicy. Opisz, jak pisać klasy "
                 "znaków niezależne od alfabetu i czego pilnować."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["unicode", "\\p{", "właściwość", "property"],
                 ["p{l}", "p{L}", "litera", "letter"],
                 ["flag", "tryb", "opcj"],
                 ["diakrytyk", "ogonk", "znaki narodow", "łacińs"],
                 ["normalizacj", "nfc", "nfd", "złożon"],
             ]),
             solution=(
                 "Zakres `[a-z]` obejmuje wyłącznie małe litery łacińskie bez DIAKRYTYKÓW, więc "
                 "polskie znaki i CYRYLICA wypadają. Trzeba użyć klas UNICODE opartych na "
                 "właściwościach, czyli `\\p{L}` (dowolna LITERA) albo `\\p{Script=Latin}`, i "
                 "włączyć odpowiedni TRYB/flaggę Unicode w silniku — bez niej klasy działają "
                 "bajtowo. Osobna pułapka: te same znaki mogą być zapisane jako znak złożony albo "
                 "para znaków, więc przed porównaniem warto ujednolicić NORMALIZACJĘ (NFC/NFD)."
             ),
             expect="\\p{L} z flagą Unicode; normalizacja NFC/NFD."),

        Task(key="rx-u-catastrophe-ograniczenia", domain="regex", difficulty=5,
             title="Regex: bezpieczne walidowanie tekstu użytkownika",
             prompt=(
                 "Walidator działa na danych od użytkownika, a serwer nie może pozwolić sobie na "
                 "zawieszenie. Opisz, jak zaprojektować sprawdzenie odporne na złośliwe wejście."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["długoś", "limit", "maksymaln", "obetnij"],
                 ["czas", "timeout", "limit czasu", "przerwij"],
                 ["złożonoś", "liniow", "linear"],
                 ["zakazany", "negowana klasa", "bez zagnieżdż"],
                 ["przestrzeń", "backtrack", "cofania"],
                 ["bibliotek", "silnik", "re2", "bez backtracingu"],
             ]),
             solution=(
                 "Pierwsza warstwa to DŁUGOŚĆ: obcięcie wejścia do sensownego maksimum od razu "
                 "ogranicza przestrzeń poszukiwań. Druga to CZAS — limit wykonania dopasowania, "
                 "który przerywa pracę zamiast wieszać wątek. Trzecia, najważniejsza, to sam "
                 "wzorzec: bez ZAGNIEŻDŻONYCH kwantyfikatorów, z NEGOWANYMI klasami zamiast "
                 "kropki, o ZŁOŻONOŚCI liniowej. Czwarta: użyć silnika BEZ cofania (RE2-owe), gdzie "
                 "katastrofalny BACKTRACKING jest niemożliwy z definicji. Regex nie jest też "
                 "właściwym narzędziem do parsowania struktur — dla nich lepszy parsowany format."
             ),
             expect="Limit długości i czasu, wzorzec liniowy, silnik bez backtrackingu."),
    ]

    register(zadania)
