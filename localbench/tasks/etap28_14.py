"""Etap 28 — partia 9c: dopełnienie V/U do 4/4/4 (linux, git, narzedzia, regex)."""
from __future__ import annotations

from ._partial_review import partial_review
from . import Task, register
from ..static_eval import must_have
from ..util import fold_diacritics


def _compose_service_connection(text: str, reference: str = '') -> tuple[float, str]:
    import re

    body = fold_diacritics((text or '').casefold()).replace('`', '')
    shared = bool(re.search(
        r'\b(?:wspoln\w*|tej samej|ta sama|domysln\w*|default)\s+(?:\w+\s+){0,2}(?:siec\w*|network)\b', body,
    ))
    names = bool(re.search(r'\b(?:dns|nazw\w*\s+uslug\w*|alias\w*|hostname)\b', body))
    lookup = bool(re.search(r'\b(?:getent\s+ahosts|(?:getent\s+hosts|nslookup|dig|host)\s+\S+)', body)
                  or re.search(r'\b(?:zapyt\w*|sprawdz\w*|przetestuj\w*)[^.;\n]{0,75}\b(?:dns|resolver)\b', body)
                  or re.search(r'\brozwiaz\w*\s+nazw\w*[^.;\n]{0,60}\b(?:adres|ip)\b', body))
    port = bool(re.search(r'\b(?:nc|netcat|curl|telnet|wget|ss)\s+\S+', body)
                or re.search(r'\b(?:nasluch\w*|tcp|0\.0\.0\.0)\b[^.;\n]{0,65}\b(?:port\w*|aplikacj\w*|adres\w*|uslug\w*)\b', body)
                or re.search(r'\b(?:port\w*|adres\w*)[^.;\n]{0,45}\b(?:nasluch\w*|tcp)\b', body))
    publication_required = bool(re.search(
        r'\b(?:dns|nazw\w*|kontener\w*|uslug\w*)[^.!?;\n]{0,60}'
        r'(?<!nie )\b(?:trzeba|musisz|musza|wymaga\w*)\b[^.!?;\n]{0,35}'
        r'\b(?:opublikow\w*|wystaw\w*|mapow\w*|przekierow\w*)\s+port\w*', body,
    ))
    score = 0.5 * (shared and names) + 0.25 * (lookup + port)
    return (min(score, 0.5) if publication_required else score), (
        f'sieć i nazwa={shared and names} | sprawdzenie nazwy={lookup} | sprawdzenie portu={port}'
    )


def fill() -> None:
    zadania = [

        # ══════════════════════════════════════════════════════════════ LINUX V ══
        Task(key="linux-v-ograniczenia-cgroup", domain="linux", difficulty=4,
             title="Linux: proces zjadający całą pamięć",
             prompt=(
                 "Jeden proces potrafi doprowadzić maszynę do stanu, w którym system przestaje "
                 "odpowiadać. Opisz mechanizmy ograniczania i ich różnice."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["cgroup", "grupa kontroln"],
                 ["limit", "memory.max", "memory.limit"],
                 ["swap", "pamięć wymienn"],
                 ["oom", "killer", "zabij"],
                 ["rss", "rezydentn", "zużycie pamięci"],
             ]),
             solution=(
                 "Skuteczne ograniczenie daje CGROUP, nie limit procesu: `memory.max` w grupie "
                 "obejmuje wszystkie procesy w niej razem i blokuje wzrost po przekroczeniu progu. "
                 "Samo `ulimit` jest bezużyteczne dla pamięci, bo dotyczy adresowania, a nie "
                 "faktycznego zużycia. Trzeba też świadomie ustawić SWAP — dokładanie pamięci "
                 "wymiennej odsuwa w czasie awarię, ale potrafi zamrozić maszynę na minutach. Po "
                 "przekroczeniu limitu jądro uruchamia OOM KILLER i zabija proces w grupie, co "
                 "przynajmniej kończy się przewidywalnie. Diagnoza: śledzić RSS procesów w grupie."
             ),
             expect="Cgroup memory.max, świadomy swap; OOM killer zabija w grupie."),

        Task(key="linux-v-liczba-otwartych-plikow", domain="linux", difficulty=4,
             title="Linux: już otwarte pliki znikają z widoku",
             prompt=(
                 "Aplikacja działa, ale zapisane pliki nie pojawiają się na dysku, a narzędzia "
                 "pokazują niezgodne rozmiary. Opisz podejrzane mechanizmy i kolejność sprawdzeń."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["zamontowan", "mount", "nakładk", "overlay"],
                 ["bufor", "page cache", "write-back", "nie zsynchroniz"],
                 ["usunięt", "open file", "trzymany", "deskryptor"],
                 ["sync", "fsync", "fsfreeze"],
                 ["`df`", "`du`", "df -h", "df -i", "du -sh", "du -sb", "rozmiar", "statystyk"],
             ]),
             solution=(
                 "Pierwsze podejrzenie: plik trafia do innego ZAMONTOWANIA — np. do warstwy "
                 "OVERLAY albo do katalogu, który został przesłonięty późniejszym montowaniem, "
                 "więc zapis idzie w miejsce, którego nie widać. Drugie: dane siedzą w BUFORZE "
                 "stron i czekają na synchronizację, więc `sync`/`fsync` zmienia obraz. Trzecie: "
                 "plik został USUNIĘTY, ale proces nadal trzyma DESKRYPTOR, więc zapis kontynuuje do "
                 "nieistniejącego wpisu. Czwarte: różne narzędzia liczą inaczej — `du` pokazuje "
                 "zużycie bloków, a `df` zajętość systemu plików, stąd rozbieżność."
             ),
             expect="Inne zamontowanie/overlay, bufor zapisu, usunięty trzymany plik, df vs du."),

        # ══════════════════════════════════════════════════════════════ LINUX U ══
        Task(key="linux-u-jadro-pamiec-swap", domain="linux", difficulty=5,
             title="Linux: maszyna zwalnia zamiast odpowiadać",
             prompt=(
                 "Maszyna ma dużo pamięci, ale przy pewnym obciążeniu wpada w stan, w którym wszystko "
                 "zwalnia i procesy czekają. Wyjaśnij mechanizm i sposoby złagodzenia."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["stronicowan", "paging", "wymian", "swap"],
                 ["prog", "swapiness", "swappiness"],
                 ["przydział", "numa", "strefa", "stref"],
                 ["nałożeni", "thrashing", "dławien", "przemielan"],
                 ["pamięć jądra", "slab", "cache", "odzyskiwan"],
                 ["przezroczyst", "transparent huge", "thp", "kompaktowan"],
             ]),
             solution=(
                 "To nie brak pamięci, a jej nadmierne rozdrobnienie i wymiana: procesy stale "
                 "stronicują, a jądro odzyskuje strony kosztem ciągłego PRZEMIELANIA (thrashing). "
                 "Parametr SWAPPINESS decyduje, jak chętnie jądro zrzuca strony do wymiany — zbyt "
                 "wysoki przy dużym obciążeniu daje efekt kuli śnieżnej. Drugi mechanizm to "
                 "PROGOWANIE stref: pamięć dzieli się na strefy i nawet przy wolnych bajtach w "
                 "jednej, inna może być wyczerpana. Trzeci: pamięć jądra (SLAB) i pamięci podręczne, "
                 "które nie są odzyskiwane wystarczająco szybko. Czwarty: przezroczyste wielkie "
                 "strony (TRANSPARENT HUGE) powodują kompaktowanie, widoczne jako chwilowe "
                 "zamrożenie. Łagodzenie: niższy swappiness, limity w cgroup, wyłączenie THP."
             ),
             expect="Stronicowanie/thrashing, swappiness, strefy, slab, THP."),

        # ════════════════════════════════════════════════════════════════ GIT V ══
        Task(key="git-v-praca-rownolegla", domain="git", difficulty=4,
             title="Git: dwie gałęzie zmieniają ten sam plik",
             prompt=(
                 "Dwie osoby równolegle zmieniają ten sam plik i obie wypychają zmiany. Opisz, co "
                 "się stanie, jak rozwiązać sytuację i jak jej unikać."
             ),
             max_tokens=700,
             evaluator=partial_review(must_have([
                 ["odrzucon", "rejected", "non-fast-forward", "nie można wypchn"],
                 ["pobierz", "fetch", "pull", "zaktualiz"],
                 ["konflikt", "rozwiązan", "ręczn"],
                 ["przepis", "rebase", "force", "nadpis"],
                 ["małe commity", "częste", "małe zmian", "komunikacj"],
             ]), 'git_push'),
             solution=(
                 "Wynik zależy od gałęzi docelowej i historii. Gdy wypychają osobne gałęzie, "
                 "oba push mogą się udać: sam wspólny plik nie powoduje konfliktu przy push. "
                 "Jeśli niezależne commity rozchodzą się względem tej samej zdalnej gałęzi, "
                 "drugi push jest odrzucony jako non-fast-forward. Zrób fetch, następnie "
                 "merge lub rebase i rozwiąż ewentualny konflikt, po czym wypchnij ponownie. "
                 "Nie używaj force na wspólnej gałęzi bez uzgodnienia: może nadpisać cudzą "
                 "pracę. Pomagają komunikacja i częste małe zmiany; konflikt nie jest pewny "
                 "tylko dlatego, że zmieniono ten sam plik."
             ),
             expect="Osobne gałęzie mogą przyjąć oba push; dla rozbieżnych historii tej samej gałęzi możliwy non-fast-forward, fetch i merge/rebase, ewentualny konflikt."),

        # ════════════════════════════════════════════════════════════════ GIT U ══
        Task(key="git-u-repozytorium-czesciowe", domain="git", difficulty=5,
             title="Git: praca tylko na fragmencie dużego repozytorium",
             prompt=(
                 "Projekt ma ogromny zbiór wersji i setki tysięcy ścieżek, a zespołowi wystarczy "
                 "jeden katalog. Opisz, jak zmniejszyć ilość ściąganych danych, i jakie to ma skutki."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["sparse", "wybiórcze", "częściow"],
                 ["partial clone", "filtr", "blob:none", "tree"],
                 ["na żądanie", "dociąg", "leniw", "przy pierwszym użyciu"],
                 ["niepełn", "brakuje", "niepełny klon", "dostęp"],
                 ["histor", "skrócon", "shallow", "głębokoś"],
                 ["narzędzi", "nie działa", "kompatybiln", "niekompatybiln"],
             ]),
             solution=(
                 "Dwa niezależne mechanizmy. SPARSE CHECKOUT ogranicza katalog roboczy do wybranych "
                 "ścieżek — reszta nie pojawia się na dysku, choć historia jest cała. PARTIAL CLONE "
                 "z filtrem (`--filter=blob:none`) nie pobiera treści plików od razu, tylko "
                 "DOCIĄGA je NA ŻĄDANIE przy pierwszym użyciu, co radykalnie zmniejsza transfer. "
                 "Trzecia opcja to SKRÓCONA historia (shallow), ale ona ogranicza dostęp do "
                 "przeszłości i psuje operacje, które jej potrzebują. Konsekwencje: narzędzia "
                 "przyzwyczajone do pełnego klonu mogą NIE DZIAŁAĆ albo działać wolno, a część "
                 "operacji wymaga połączenia z siecią."
             ),
             expect="Sparse checkout + partial clone z filtrem; shallow ogranicza historię."),

        Task(key="git-u-strategia-scalania", domain="git", difficulty=5,
             title="Git: konflikt w pliku generowanym",
             prompt=(
                 "Przy każdym scaleniu wybucha konflikt w plikach generowanych automatycznie, choć "
                 "nikt ich nie edytuje ręcznie. Opisz strategię postępowania."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["generowan", "wytwarz", "artefakt", "build"],
                 ["wyklucz", "ignoruj", "nie śledź", "gitignore"],
                 ["przegenerow", "odtwórz", "zbuduj ponown", "wytworz"],
                 ["merge", "sterownik", "union", "strategia"],
                 ["atrybut", "gitattributes", "właściwości"],
                 ["blokad", "porozumien", "uzgodni", "jeden właściciel"],
             ]),
             solution=(
                 "Plików GENEROWANYCH nie powinno się w ogóle śledzić — pierwszy krok to WYKLUCZYĆ "
                 "je i dodawać do repozytorium tylko źródło, z którego da się je PRZEGENEROWAĆ. "
                 "Jeśli muszą zostać (np. wymóg wdrożenia), ratunkiem jest wpis w pliku ATRYBUTÓW, "
                 "który wskazuje STEROWNIK scalania — np. traktujący plik jako binarny albo "
                 "wybierający jedną stronę — zamiast domyślnego porównywania linii. Drugie "
                 "rozwiązanie organizacyjne to BLOKADA: jedna osoba albo jeden proces odświeża "
                 "artefakt, reszta go nie dotyka. Konflikt w pliku generowanym to zawsze sygnał, że "
                 "granica między źródłem a wynikiem jest źle postawiona."
             ),
             expect="Nie śledzić artefaktów; gitattributes/sterownik scalania; blokada właściciela."),

        # ══════════════════════════════════════════════════════════ NARZEDZIA V ══
        Task(key="tool-v-kompozycja-uslug", domain="narzedzia", difficulty=4,
             title="Narzędzia: usługi widzą się nawzajem albo nie",
             prompt=(
                 "W Docker Compose klient łączy się z inną usługą po jej nazwie w jednej "
                 "konfiguracji, a w drugiej połączenie nie działa. Wyjaśnij, od czego zależy "
                 "dostępność nazwy usługi z kontenera klienta. Jak sprawdzisz osobno rozwiązywanie "
                 "nazwy i połączenie z docelowym portem usługi?"
             ),
             max_tokens=1250,
             evaluator=_compose_service_connection,
             solution=(
                 "Compose domyślnie tworzy sieć projektu i rejestruje w jej DNS nazwy usług. "
                 "Własna wspólna sieć też działa, ale usługi podłączone wyłącznie do oddzielnych "
                 "sieci nie uzyskają w ten sposób dostępu po nazwie. Z kontenera klienta sprawdź "
                 "nazwę, np. `getent hosts backend`, a jeśli zwraca adres, sprawdź połączenie na "
                 "porcie kontenera, np. `nc -vz backend 8080`. Sprawdź też adres nasłuchu aplikacji: "
                 "pętla zwrotna w kontenerze nie jest osiągalna z sąsiedniego kontenera. "
                 "Publikowanie portu na hoście nie jest wymagane przy takim połączeniu."
             ),
             expect="Wspólna sieć Compose i DNS usług; z klienta osobno sprawdź nazwę i port kontenera."),

        Task(key="tool-v-klucze-agent", domain="narzedzia", difficulty=4,
             title="Narzędzia: klucz działa raz, potem przestaje",
             prompt=(
                 "Połączenie bez hasła działa przez chwilę, a potem wraca do pytania o hasło. "
                 "Opisz przyczyny i sposób diagnozy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["agent", "keys", "ssh-add"],
                 ["przekazywan", "forward", "agent-forwarding"],
                 ["sesj", "wylogowan", "środowisk", "zmienna"],
                 ["uprawnieni", "chmod", "właściciel"],
                 ["-vvv", "verbose", "log"],
                 ["plik", "config", "identityfile", "which"],
             ]),
             solution=(
                 "Najczęściej to AGENT: klucz został dodany do agenta, który żyje tylko w obrębie "
                 "jednej SESJI — po wylogowaniu lub w nowym oknie agent jest inny i klucza nie ma. "
                 "Drugi wariant to PRZEKAZYWANIE agenta: działa tylko przy połączeniach z włączoną "
                 "opcją, a przy łańcuchu skoków po drodze gubi się. Trzeci: środowisko wskazuje "
                 "inny plik klucza, niż myślisz (zmienna wskaże plik, który nie istnieje). Czwarty: "
                 "UPRAWNIENIA pliku zmienione przez kopiowanie. Diagnoza: tryb `-vvv`, sprawdzenie "
                 "listy kluczy w agencie oraz tego, który plik jest faktycznie brany pod uwagę."
             ),
             expect="Agent per sesja, forward, zmienne środowiska, uprawnienia; -vvv."),

        # ══════════════════════════════════════════════════════════ NARZEDZIA U ══
        Task(key="tool-u-obrazy-architektura", domain="narzedzia", difficulty=5,
             title="Narzędzia: obraz działa lokalnie, a nie na serwerze",
             prompt=(
                 "Ten sam obraz uruchomiony na laptopie działa, a na maszynie produkcyjnej kończy "
                 "się natychmiastowym błędem. Opisz prawdopodobne przyczyny i plan weryfikacji."
             ),
             max_tokens=1300,
             evaluator=must_have([
                 ["architektur", "platform", "x86", "arm"],
                 ["tag", "latest", "niedeterministycz", "inny obraz"],
                 ["zależn", "bibliotek", "natywn", "glibc"],
                 ["użytkownik", "root", "uid", "uprawnieni"],
                 ["konfiguracj", "sekret", "zmienna", "wolumen"],
                 ["log", "dziennik", "zdarzeni", "inspekcj"],
             ]),
             solution=(
                 "Trzy klasy przyczyn. Pierwsza: ARCHITEKTURA — obraz zbudowany pod jedną platformę "
                 "nie uruchomi się pod inną, a objawem bywa natychmiastowy błąd formatu. Druga: "
                 "NIEDETERMINISTYCZNY tag (np. `latest`) sprawia, że na serwerze leży zupełnie inny "
                 "obraz niż lokalnie, więc różnią się wersje BIBLIOTEK i zależności NATYWNYCH. "
                 "Trzecia: środowisko uruchomienia — inny UŻYTKOWNIK i UID, brakujące UPRAWNIENIA do "
                 "wolumenów, inna KONFIGURACJA i brakujące sekrety lub zmienne. Plan: porównać "
                 "identyfikator obrazu po obu stronach, sprawdzić architekturę i LOGI startu — "
                 "natychmiastowy błąd zwykle pada jeszcze przed aplikacją."
             ),
             expect="Architektura, tag niedeterministyczny, użytkownik/konfiguracja; porównać ID."),

        Task(key="tool-u-cykl-zycia-kontenera", domain="narzedzia", difficulty=5,
             title="Narzędzia: kontener kończy pracę zaraz po starcie",
             prompt=(
                 "Kontener z aplikacją zatrzymuje się po sekundzie z kodem zero, choć na maszynie "
                 "ten sam program działa dalej. Wyjaśnij i popraw."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["pid 1", "proces główn", "entrypoint", "cmd"],
                 ["tło", "daemon", "w tle", "fork"],
                 ["pierwszym planie", "foreground", "nie odłącza"],
                 ["sygnał", "sigterm", "przekazywan", "obsług"],
                 ["log", "dziennik", "śledź", "śledzeni"],
             ]),
             solution=(
                 "Kontener żyje tak długo, jak jego PROCES GŁÓWNY (PID 1). Jeśli polecenie startowe "
                 "uruchamia program W TLE (daemon) albo skrypt kończy się po starcie usługi, "
                 "proces główny wychodzi i kontener gaśnie. Poprawka: uruchamiać proces PIERWSZYM "
                 "PLANIE, bez odłączania, albo użyć NADZORCY/init-a, który zostaje na czele. Druga "
                 "sprawa to SYGNAŁY: proces główny musi je PRZEJMOWAĆ i przekazywać, inaczej "
                 "zatrzymanie kończy się twardym ubicem bez porządnego zamknięcia. Trzecia: LOGI "
                 "muszą iść na wyjście standardowe, bo inaczej ich nie widać; przy wielu procesach "
                 "potrzebny jest wspólny strumień."
             ),
             expect="PID 1 = proces główny w foreground; sygnały i logi na stdout."),

        # ═══════════════════════════════════════════════════════════════ REGEX V ══
        Task(key="rx-v-granice-slow", domain="regex", difficulty=4,
             title="Regex: dopasowanie całego słowa",
             prompt=(
                 "Wzorzec łapie fragment dłuższego słowa, choć miał łapać tylko samodzielne wyrazy. "
                 "Opisz mechanizm i różnice między podejściami."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["granic", "boundary", "\\b"],
                 ["liter", "znak słow", "\\w"],
                 ["podkreśleni", "underscore", "_"],
                 ["unicode", "polski", "diakrytyk", "alfabet"],
                 ["alternatyw", "lookaround", "zerowej", "szerokości"],
             ]),
             solution=(
                 "Granica słowa to miejsce między znakiem SŁOWA a jego brakiem, przy czym do znaków "
                 "słowa należą LITERY, cyfry i PODKREŚLENIE — dlatego wzorzec bez granic łapie "
                 "fragment dłuższego wyrazu. Użycie `\\b` rozwiązuje większość przypadków, ale ma "
                 "dwie pułapki: po pierwsze w wielu silnikach domyślnie działa na zbiorze ASCII, "
                 "więc polskie DIAKRYTYKI traktuje jak znaki spoza słowa; po drugie podkreślenie "
                 "jest znakiem słowa, więc `foo_bar` to jedno słowo. Dokładniejsza alternatywa to "
                 "asercje zerowej SZEROKOŚCI (lookaround), które jawnie mówią, co ma być przed i po."
             ),
             expect="\\b = granica znaków słowa (litery, cyfry, _); Unicode i lookaround."),

        # ═══════════════════════════════════════════════════════════════ REGEX U ══
        Task(key="rx-u-równoważność-automatow", domain="regex", difficulty=5,
             title="Regex: dlaczego dwa silniki dają różne wyniki",
             prompt=(
                 "Ten sam wzorzec i ten sam tekst dają różne dopasowania w dwóch bibliotekach. "
                 "Opisz przyczyny wynikające z budowy silników."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["cofani", "backtracking", "zachłann"],
                 ["automat", "deterministyczn", "nfa", "dfa"],
                 ["lewa", "najdłuższ", "pierwsz", "zachłann"],
                 ["dialekt", "składni", "rozszerzen", "wariant"],
                 ["uni", "unicode", "ascii", "kodowan"],
                 ["kotwic", "flag", "tryb", "opcj"],
             ]),
             solution=(
                 "Pierwsza różnica to budowa silnika: jedne używają COFANIA (backtracking) i "
                 "zwracają pierwsze dopasowanie w kolejności prób, inne przetwarzają tekst "
                 "AUTOMATEM w czasie liniowym i mogą zwrócić inny, równoważnie poprawny fragment. "
                 "Druga: kierunek przeglądania — od LEWEJ strony pada inna decyzja o tym, co jest "
                 "NAJDŁUŻSZYM dopasowaniem. Trzecia: DIALEKT i dostępne ROZSZERZENIA składni "
                 "(grup atomowych, lookbehind) — biblioteka, która ich nie zna, potraktuje je "
                 "dosłownie. Czwarta: obsługa UNICODE i klasy znaków — ASCII kontra pełny zbiór "
                 "zmienia wynik dla liter spoza podstawowego zakresu. Piąta: KOTWICE, flagi i tryby "
                 "mają różne nazwy i różne domyślne wartości."
             ),
             expect="Backtracking vs automat, kierunek, dialekt, Unicode, flagi."),
        Task(key="rx-u-podmiana-zlozona", domain="regex", difficulty=5,
             title="Regex: wieloetapowa normalizacja tekstu",
             prompt=(
                 "Trzeba ujednolicić zapis numerów telefonów z wielu źródeł: myślniki, spacje, "
                 "nawiasy, prefiks kraju w różnych formach. Opisz architekturę rozwiązania i pułapki."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["etap", "krok", "wieloetapow", "łańcuch"],
                 ["jedn", "normalizacj", "ujednolic"],
                 ["cyfr", "same znaki", "usuń", "wyciąg"],
                 ["prefiks", "kraj", "kierunkow"],
                 ["walidacj", "długoś", "sprawdź", "reguł"],
                 ["test", "przypadk", "zbiór", "weryfikacj"],
             ]),
             solution=(
                 "Zamiast jednego wielkiego wzorca robi się ŁAŃCUCH ETAPÓW, z których każdy ma "
                 "jedno zadanie: wyciągnięcie samych CYFR, potem JEDNOLITA normalizacja prefiksu "
                 "KRAJU, potem WALIDACJA długości i reguł operatora. Taki podział daje się "
                 "testować po kolei i pokazuje, na którym ETAPIE dane się psują. Pułapki: numer "
                 "krajowy i międzynarodowy mają różną długość, więc obcięcie prefiksu musi być "
                 "warunkowe; część źródeł podaje numer wewnętrzny. Każdy etap trzeba pokryć "
                 "ZBIOREM PRZYPADKÓW, bo inaczej poprawka dla jednego formatu psuje inny."
             ),
             expect="Łańcuch etapów: cyfry, prefiks, walidacja; testy na zbiorze przypadków."),

        Task(key="rx-u-wydajnosc-wzorcow", domain="regex", difficulty=5,
             title="Regex: przyspieszenie walidacji w pętli",
             prompt=(
                 "Ten sam wzorzec jest używany do sprawdzenia milionów krótkich napisów i staje się "
                 "wąskim gardłem. Opisz, gdzie traci się czas i co zmienić."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["kompilacj", "compile", "skompiluj", "raz"],
                 ["keš", "cache", "wielokrotn", "przy każdym"],
                 ["klasa", "znaków", "zakres", "zakresow"],
                 ["alternatyw", "gałęzi", "drzew", "prefiks"],
                 ["zakotwic", "od początku", "bez skanowania"],
                 ["mniej", "wcześniejsz", "odrzuc", "tanio"],
             ]),
             solution=(
                 "Pierwsza strata: wzorzec jest KOMPILOWANY od nowa PRZY KAŻDYM wywołaniu zamiast "
                 "RAZ — trzeba go SKOMPILOWAĆ na zewnątrz pętli albo trzymać w KEŠU. Druga: zbyt "
                 "ogólne KLASY ZNAKÓW i kropka; zawężenie ZAKRESÓW zmniejsza liczbę ścieżek. "
                 "Trzecia: ALTERNATYWY sprawdzane po kolei — warto uporządkować GAŁĘZIE tak, by "
                 "najczęstsza była pierwsza, albo zamienić je na klasę znaków. Czwarta: brak "
                 "ZAKOTWICZENIA każe silnikowi SKANOWAĆ każdą pozycję, a przy walidacji całości "
                 "wystarczy sprawdzić początek. Piąta, najskuteczniejsza: ODRZUCAĆ tanio i "
                 "WCZEŚNIEJ — długość, dozwolone znaki — zanim w ogóle uruchomi się wzorzec."
             ),
             expect="Kompilacja raz, zawężone klasy, zakotwiczenie, wczesne odrzucanie."),
    ]

    register(zadania)
