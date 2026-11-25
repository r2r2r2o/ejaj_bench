"""Etap 28 — partia 9a: H/V/U do 4/4/4 (linux, git).

Zasady (partie 1–8):
  * grupa `must_have` to FRAZA-KONKLUZJA, nigdy słowo z promptu,
  * H = 4 grupy, V = 5, U = 6,
  * rdzeń grupy >= 5 znaków i nieobecny w promptcie (inaczej prompt daje punkty
    za przepisanie zadania — patrz docs/przewodnik.md 28.5a),
  * `solution` musi trafiać we WSZYSTKIE grupy dosłownie (uwaga na odmianę!).
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have, reject_specific_claim
from ._shard07_review import redirection


def fill() -> None:
    zadania = [

        # ══════════════════════════════════════════════════════════════ LINUX ══
        Task(key="linux-h-null-separator", domain="linux", difficulty=3, tags=["edge", "statyczna"],
             title="Linux: nazwy plików z białymi znakami w potoku",
             prompt=(
                 "Skrypt przetwarza listę plików przez potok i gubi część z nich, gdy w nazwie jest "
                 "spacja albo znak nowej linii. Wyjaśnij przyczynę i podaj poprawkę."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zero", "-0", "-z", "null"],
                 ["rozdziela", "separator", "ogranicznik"],
                 ["spacj", "nowej linii", "biale znaki", "białych znaków"],
                 ["xargs", "read", "while"],
             ]),
             solution=(
                 "Domyślnie narzędzia rozdzielają rekordy znakiem nowej linii, więc nazwa ze spacją "
                 "przechodzi w całości, ale nazwa z nową linią rozpada się na kawałki — a `xargs` "
                 "dodatkowo sam dzieli argumenty po spacjach. Poprawka: użyć separatora ZERO "
                 "(`find -print0`, `grep -Z`, `sort -z`) i czytać go przez `xargs -0` albo pętlę "
                 "`while IFS= read -r -d '' plik`. Wtedy separatorem jest bajt zerowy, którego w "
                 "nazwie pliku być nie może, więc każda nazwa zostaje jednym rekordem."
             ),
             expect="Separator NUL: find -print0, xargs -0, read -d ''."),

        Task(key="linux-h-rozwiniecie-cudzyslow", domain="linux", difficulty=3, tags=["edge", "statyczna"],
             title="Linux: cudzysłowy a rozwijanie wzorca",
             prompt=(
                 "Zmienna zawiera wzorzec z gwiazdką. Po podstawieniu raz gwiazdka działa, a raz nie. "
                 "Wyjaśnij, od czego to zależy, i jak wymusić jedno zachowanie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["podwójn", "double quote"],
                 ["nie rozwija", "dosłown", "literaln", "bez rozwijania"],
                 ["glob", "rozwijani", "wzorc", "gwiazdk"],
                 ["eval", "bash -c", "bez cudzysłowu", "poza cudzysłowem"],
             ]),
             solution=(
                 "W PODWÓJNYCH cudzysłowach podstawiona zmienna jest traktowana DOSŁOWNIE — gwiazdka "
                 "zostaje znakiem gwiazdki i nie działa jako GLOB, bo rozwijanie wzorca nie obejmuje "
                 "wyniku podstawienia. Bez cudzysłowów albo przez `eval` / `bash -c` wynik "
                 "podstawienia jest ponownie analizowany i gwiazdka zaczyna pasować do nazw plików. "
                 "Stąd reguła: cytuj zmienne zawsze, a gdy naprawdę chcesz rozwinąć wzorzec — "
                 "przekaż go osobnym argumentem i pozwól powłoce rozwinąć go przed wywołaniem."
             ),
             expect="W cudzysłowach brak globu; bez nich (albo przez eval) wzorzec się rozwija."),

        Task(key="linux-h-priorytet-przekierowan", domain="linux", difficulty=3, tags=["edge", "statyczna"],
             title="Linux: kolejność przekierowań i deskryptorów",
             prompt=(
                 "Polecenie ma zapisać jednocześnie komunikaty zwykłe i błędy do jednego pliku. "
                 "Dwie wersje wyglądają podobnie, ale dają różne efekty. Wyjaśnij różnicę."
             ),
             max_tokens=650,
             evaluator=redirection(must_have([
                 ["kolejność", "kolejnoś", "od lewej", "najpierw"],
                 ["2>&1", "duplikuje", "kopiuje deskryptor", "wskazuje na"],
                 ["&>", "oba strumienie", "wszystko do pliku"],
                 ["ekran", "terminale", "stdout", "stderr"],
             ])),
             solution=(
                 "Znaczenie ma KOLEJNOŚĆ i to, co dokładnie robi `2>&1`: to nie „sklejenie treści”, "
                 "a skopiowanie bieżącego celu deskryptora 1 na miejsce deskryptora 2. W zapisie "
                 "`cmd >plik 2>&1` najpierw 1 wskazuje plik, potem 2 przejmuje ten sam cel — oba "
                 "strumienie idą do pliku. W odwrotnej kolejności `cmd 2>&1 >plik` deskryptor 2 "
                 "zostaje przy EKRANIE (bo 1 jeszcze celował w terminal), a do pliku trafia tylko "
                 "stdout. Skrót `&>` robi oba przekierowania naraz i jest bezpieczniejszy."
             ),
             expect="2>&1 kopiuje cel deskryptora; kolejność decyduje, gdzie trafia stderr."),

        Task(key="linux-v-systemd-zaleznosci", domain="linux", difficulty=4,
             title="Linux: zależności i restart usługi systemd",
             prompt=(
                 "Usługa wstaje przed bazą danych i kończy się błędem. Opisz, jak wymusić poprawną "
                 "kolejność startu i co zrobić, gdy baza padnie już po starcie."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["after", "before"],
                 ["requires", "wants", "binds to"],
                 ["nie gwarantuje", "kolejność", "kolejność startu"],
                 ["restart", "on-failure", "restartsec"],
                 ["ready", "gotowości", "nasłuchuje", "port"],
                 ["execstartpre", "wait", "healthcheck", "sprawdz"],
             ]),
             solution=(
                 "Kolejność startu ustalają `After=` / `Before=`, ale to tylko porządek, a nie "
                 "warunek gotowości — `After=` NIE GWARANTUJE, że usługa obok już przyjmuje "
                 "połączenia. Do twardej zależności służą `Requires=` albo `Wants=` (słabsze) i "
                 "`BindsTo=`. Gdy baza padnie po starcie, ratunkiem jest sekcja `Restart=on-failure` "
                 "z `RestartSec=` i ponawianie. Najpewniejsze rozwiązanie: własny `ExecStartPre` "
                 "czekający na gotowość (nasłuchujący PORT albo healthcheck) i typ jednostki "
                 "odzwierciedlający gotowość."
             ),
             expect="After=/Requires= to nie gotowość; Restart=on-failure + czekanie na port."),

        Task(key="linux-v-inode-wyczerpanie", domain="linux", difficulty=4,
             title="Linux: brak miejsca mimo wolnego dysku",
             prompt=(
                 "Zapis pliku kończy się komunikatem o braku miejsca, choć narzędzie do zajętości "
                 "pokazuje dużo wolnego. Wyjaśnij możliwe przyczyny i sposób diagnozy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["inode", "i-węzł", "i-węzł"],
                 ["milion", "dużo małych", "wiele małych plików"],
                 ["df -i", "df -i"],
                 ["usunięt", "otwart", "trzymany przez proces", "lsof"],
                 ["zarezerwowan", "5%", "root", "tune2fs"],
                 ["przydział", "quota", "limit", "cgroup"],
             ]),
             solution=(
                 "Najczęstsza przyczyna to wyczerpanie I-WĘZŁÓW: jeśli powstało bardzo dużo MAŁYCH "
                 "plików, skończyły się numery, choć bajty są wolne. Diagnoza: `df -i` obok zwykłego "
                 "`df -h`. Druga przyczyna to pliki USUNIĘTE, ale nadal TRZYMANE PRZEZ PROCES — "
                 "miejsce wraca dopiero po zamknięciu deskryptora, co pokazuje `lsof +L1`. Trzecia: "
                 "zajęta przestrzeń ZAREZERWOWANA dla roota (domyślnie 5%) albo PRZYDZIAŁ z quoty "
                 "lub limitu cgroup, których zwykłe liczenie nie pokazuje."
             ),
             expect="Inody (df -i), usunięte ale otwarte pliki (lsof), rezerwa roota, quota."),

        Task(key="linux-u-ulimit-proces", domain="linux", difficulty=5,
             title="Linux: limit deskryptorów a działający proces",
             prompt=(
                 "Serwer odrzuca nowe połączenia, gdy liczba otwartych plików przekroczy tysiąc. "
                 "Podniesienie limitu w konfiguracji nie pomogło. Wyjaśnij dlaczego i co zrobić."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["ulimit", "rlimit", "limit"],
                 ["proces", "uruchomion", "restart", "nowy"],
                 ["soft", "hard", "miękk", "tward"],
                 ["limits.conf", "systemd", "limitnofile", "limits.d"],
                 ["dziedzicz", "przejmuje", "od rodzica", "przy starcie"],
                 ["getrlimit", "proc/", "sprawdz", "weryfikacj"],
             ]),
             solution=(
                 "Limit `ULIMIT` jest przypisany do PROCESU w chwili jego startu i DZIEDZICZONY po "
                 "rodzicu — zmiana pliku konfiguracyjnego nie działa wstecz. Trzeba ZRESTARTOWAĆ "
                 "proces (albo całą usługę), żeby nowy limit został PRZYJĘTY. Drugi warunek: "
                 "wartość musi mieścić się w twardym limicie (`HARD`), bo miękkiego nie podniesiesz "
                 "ponad twardy bez uprawnień. Miejsce ustawienia zależy od drogi startu: "
                 "`/etc/security/limits.conf` i `limits.d` działają dla logowania PAM, a usługa "
                 "systemd potrzebuje `LimitNOFILE=` w jednostce. Weryfikacja: odczytać bieżącą "
                 "wartość z `proc` albo przez `getrlimit`, nie z pliku."
             ),
             expect="Limit dziedziczony przy starcie — trzeba restartu; LimitNOFILE dla systemd."),

        Task(key="linux-u-przestrzen-nazw", domain="linux", difficulty=5,
             title="Linux: proces widzi inny system plików",
             prompt=(
                 "Dwa procesy na tej samej maszynie widzą inne wersje tego samego pliku, a trzeci nie "
                 "widzi go wcale. Opisz mechanizmy, które to tłumaczą, i jak to sprawdzić."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["mount namespace", "przestrzeń nazw", "namespace"],
                 ["chroot", "pivot_root", "unshare"],
                 ["montowan", "bind", "nakładk", "overlay"],
                 ["symlink", "dowiązani", "ścieżk"],
                 ["proc/pid", "ns/", "readlink", "inspekcj"],
                 ["kontener", "docker", "cgroup"],
             ]),
             solution=(
                 "Różne widoki systemu plików dają PRZESTRZENIE NAZW (mount namespace): każda ma "
                 "własną tablicę montowań, więc ten sam plik może być w jednej wersji z "
                 "MONTOWANIA bind albo warstwy OVERLAY, a w innej z oryginału. Drugi mechanizm to "
                 "CHROOT (albo `pivot_root`/`unshare`), który zmienia katalog główny procesu — "
                 "wtedy ścieżka prowadzi zupełnie gdzie indziej. Trzeci: proces może mieć inny "
                 "bieżący katalog albo widzieć inny SYMLINK. Sprawdzenie: porównać `readlink` na "
                 "wpisach w `proc` / `ns` obu procesów i obejrzeć ich tablice montowań. To "
                 "standardowe zachowanie KONTENERÓW, nie usterka."
             ),
             expect="Mount namespace, chroot, bind/overlay; diagnoza przez proc/PID/ns i mountinfo."),

        Task(key="linux-u-ogon-potoku", domain="linux", difficulty=5,
             title="Linux: potok kończy się przedwcześnie",
             prompt=(
                 "W długim potoku z narzędziem do stronicowania proces producenta kończy się "
                 "kodem błędu, choć dane są poprawne. Wyjaśnij i podaj rozwiązania."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["sigpipe", "13", "sygnał"],
                 ["zamkn", "nie czyta", "skończył czytanie"],
                 ["pipefail", "kod wyjścia", "status"],
                 ["head", "stronicowanie", "pager", "less"],
                 ["ignoruj", "trap", "obsłuż", "zignoruj"],
                 ["buforowan", "flush", "bufor"],
             ]),
             solution=(
                 "To SIGPIPE (sygnał numer 13): druga strona potoku — `head`, `less` albo inny "
                 "PAGER — ZAMKNĄŁ wejście, bo przeczytał tyle, ile chciał, a producent dalej pisze. "
                 "Zapis do zamkniętego potoku kończy proces, a kod wyjścia wygląda jak awaria. "
                 "Dodatkowo `pipefail` sprawia, że status całego potoku bierze pod uwagę każdy "
                 "element, więc „błąd” się uwidacznia. Rozwiązania: IGNOROWAĆ SIGPIPE w producencie "
                 "przez `trap` albo zrezygnować z `pipefail` dla tej konkretnej linii; w skryptach "
                 "używać `head -n` zamiast czytania całości. Osobna sprawa to BUFOROWANIE — bez "
                 "`unbuffer`/`stdbuf` dane i tak lecą porcjami, więc przerwanie widać później."
             ),
             expect="SIGPIPE gdy pager zamyka wejście; pipefail to uwidacznia; trap/stdbuf."),

        # ════════════════════════════════════════════════════════════════ GIT ══
        Task(key="git-h-drzewo-niezmienione", domain="git", difficulty=3, tags=["edge", "statyczna"],
             title="Git: dwa commity o tej samej treści",
             prompt=(
                 "Dwa commity w historii mają identyczne drzewo plików, a mimo to są osobnymi "
                 "wpisami. Wyjaśnij, co je różni, i kiedy to się zdarza."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["rodzic", "parent", "poprzedni commit"],
                 ["metadan", "autor", "data", "wiadomość"],
                 ["hash", "skrót", "sha"],
                 ["amend", "rebase", "ponown", "pusty commit"],
             ]),
             solution=(
                 "Commit ustala tożsamość przez skrót z całej zawartości: DRZEWA plików, wskaźnika "
                 "na RODZICA i METADANYCH (autor, data, wiadomość). Ta sama treść plików, ale inny "
                 "rodzic albo inna data, daje inny HASH — stąd dwa osobne commity. Zdarza się to po "
                 "`amend` (nowa data, ten sam efekt plikowy), po `rebase` (nowy rodzic), przy "
                 "świadomym pustym commicie i przy ponownym zastosowaniu tego samego zestawu zmian "
                 "na innej podstawie."
             ),
             expect="Różni rodzic i metadane; hash liczy całość, nie tylko drzewo."),

        Task(key="git-h-blokada-indeksu", domain="git", difficulty=3, tags=["edge", "statyczna"],
             title="Git: plik blokady i przerwana operacja",
             prompt=(
                 "Polecenie odmawia pracy komunikatem o istniejącym pliku blokady. Pokaż, jak "
                 "ustalić przyczynę i jak bezpiecznie wyjść z sytuacji."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["index.lock", "lock"],
                 ["proces", "działa", "równoległ", "inna sesja"],
                 ["edytor", "merge", "rebase", "przerwan"],
                 ["stash", "nie usuwaj", "sprawdź status", "backup"],
             ]),
             solution=(
                 "Plik `index.lock` tworzy każda operacja, która zmienia indeks — jeśli proces się "
                 "przerwał (albo EDYTOR został otwarty w trakcie `rebase`/`merge`), blokada "
                 "zostaje. Najpierw sprawdź, czy nie działa RÓWNOLEGŁY proces lub INNA SESJA: "
                 "dwa gity naraz to najczęstsza przyczyna, a skasowanie blokady psuje indeks. "
                 "Dopiero gdy masz pewność, że nic nie pracuje, usuń plik. Zanim to zrobisz, "
                 "obejrzyjstan i zrób `stash`/kopię, bo przerwana operacja mogła zostawić "
                 "niedokończone zmiany — NIE usuwaj ich bez sprawdzenia."
             ),
             expect="index.lock po przerwanej operacji; sprawdzić procesy, stash przed usunięciem."),

        Task(key="git-h-obsluga-duzych-plikow", domain="git", difficulty=3, tags=["edge", "statyczna"],
             title="Git: duże pliki binarne w repozytorium",
             prompt=(
                 "Repozytorium puchnie po każdym commicie z plikami binarnymi. Wyjaśnij, dlaczego "
                 "same commity tego nie rozwiązują, i co zrobić."
             ),
             max_tokens=650,
             evaluator=reject_specific_claim(must_have([
                 ["każd", "nowa wersja", "cały plik", "całkowicie"],
                 ["histori", "nie znika", "zostaje w historii"],
                 ["lfs", "large file storage"],
                 ["filter-repo", "bfg", "przepisz historię", "przepisanie"],
                 ["force", "wymus", "wszyscy klon"],
             ]), [r"binar\w*[^.!?\n]{0,35}nie potrafi[^.!?\n]{0,40}delt"]),
             solution=(
                 "Git zachowuje w historii KAŻDĄ różną wersję pliku jako obiekt. Pliki binarne "
                 "mogą być pakowane deltami, lecz zmienione lub już skompresowane dane często "
                 "nie dają dobrych delt, więc repozytorium może rosnąć. Skasowanie pliku w "
                 "kolejnym commicie nic nie daje, bo "
                 "stara zawartość ZOSTAJE W HISTORII. Rozwiązanie: LFS dla nowych plików, a dla "
                 "istniejących przepisanie historii (`filter-repo` albo BFG), co wymaga "
                 "WYMUSZONEGO wypchnięcia i przegenerowania klonów u wszystkich."
             ),
             expect="Każda wersja w historii; LFS + filter-repo i force push."),

        Task(key="git-v-trzy-drzewa", domain="git", difficulty=4,
             title="Git: trzy obszary i co robi reset",
             prompt=(
                 "Opisz, czym różnią się trzy miejsca, w których może znajdować się zmiana, i jak "
                 "poszczególne warianty cofania wpływają na każde z nich."
             ),
             max_tokens=700,
             evaluator=reject_specific_claim(must_have([
                 ["katalog robocz", "working tree", "pliki na dysku"],
                 ["indeks", "staging", "przygotowan"],
                 ["head", "ostatni commit", "wskaźnik gałęzi"],
                 ["soft", "miękk"],
                 ["mixed", "domyśln"],
                 ["hard", "nieodwracaln", "kasuje zmiany"],
             ]), [
                 r'\bsoft\b[^.\n]{0,80}\b(?:nadpisuj|czysci|usuwa|kasuje)\w*[^.\n]{0,50}\b(?:indeks|katalog|pliki)',
                 r'\bmixed\b[^.\n]{0,80}\b(?:zmienia|przestawia)\s+tylko\s+head',
                 r'\bhard\b[^.\n]{0,80}\b(?:pozostawia|zachowuje)\w*[^.\n]{0,50}\bbez\s+zmian',
             ]),
             solution=(
                 "Trzy obszary to KATALOG ROBOCZY (pliki na dysku), INDEKS (staging, czyli "
                 "przygotowane do commita) i HEAD (wskaźnik gałęzi na ostatni commit). `reset "
                 "--soft` przestawia tylko HEAD — zmiany zostają w indeksie i w plikach. `reset "
                 "--mixed` (DOMYŚLNY) przestawia HEAD i czyści indeks, ale pliki zostają. `reset "
                 "--hard` przestawia HEAD, czyści indeks ORAZ nadpisuje pliki, więc jest "
                 "NIEODWRACALNY dla niezacommitowanej pracy. Zmiana, która nie weszła do indeksu, "
                 "przeżyje `--soft` i `--mixed`, a nie przeżyje `--hard`."
             ),
             expect="Working tree / index / HEAD; soft, mixed, hard kasuje pliki."),

        Task(key="git-v-rebase-czy-merge", domain="git", difficulty=4,
             title="Git: scalanie czy przenoszenie na nową podstawę",
             prompt=(
                 "Dwie gałęzie rozjechały się, a zespół nie może się zdecydować, którą metodę "
                 "połączenia wybrać. Opisz konsekwencje obu i kiedy która jest właściwa."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["nowy commit", "commit scalaj", "merge commit", "dwa rodzic"],
                 ["histori", "liniow", "rozgałęzion"],
                 ["przepis", "nowe skróty", "zmienia hash", "hash"],
                 ["wypchnięt", "współdzielon", "publiczn", "inni"],
                 ["konflikt", "rozwiązan", "konflikt"],
             ]),
             solution=(
                 "Scalanie tworzy NOWY COMMIT SCALAJĄCY z DWOMA RODZICAMI — historia pokazuje "
                 "faktyczne rozgałęzienie, nic nie jest przepisywane. Przenoszenie na nową podstawę "
                 "PRZEPISUJE commity: powstają nowe o zmienionych SKRÓTACH, a historia staje się "
                 "LINIOWA. Kluczowa różnica praktyczna: rebase na gałęzi już WYPCHNIĘTEJ i "
                 "WSPÓŁDZIELONEJ psuje pracę INNYM, bo ich historia rozjeżdża się z nową. Dlatego "
                 "rebase stosuje się do gałęzi lokalnych i przed wypchnięciem, a merge — do gałęzi "
                 "publicznych. W obu metodach KONFLIKTY rozwiązuje się tak samo, ręcznie."
             ),
             expect="Merge = commit z dwoma rodzicami; rebase przepisuje skróty, tylko lokalnie."),

        Task(key="git-v-cherry-pick", domain="git", difficulty=4,
             title="Git: przenoszenie pojedynczych commitów",
             prompt=(
                 "Chcesz przenieść jedną poprawkę z gałęzi wydania na gałąź główną, bez reszty zmian. "
                 "Opisz operację i problemy, które się z tym wiążą."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["nowy commit", "kopi", "nowy skrót", "duplikat"],
                 ["konflikt", "rozwiązan"],
                 ["kontynu", "continue", "abort", "przerwij"],
                 ["-x", "źródł", "skąd", "referencj"],
                 ["zależ", "zależy od", "inny commit", "kolejność"],
             ]),
             solution=(
                 "Operacja tworzy NOWY COMMIT o tej samej treści, ale innym skrócie — to KOPIA, nie "
                 "przeniesienie, więc w historii pojawia się DUPLIKAT zmiany. Jeśli zmiana zależała "
                 "od innych commitów, trzeba je przenieść też, inaczej KONFLIKT albo błąd. Przy "
                 "konflikcie operację wstrzymuje się, a potem wznawia `--continue` albo odwołuje "
                 "`--abort`. Warto użyć `-x`, żeby w wiadomości zapisała się REFERENCJA do "
                 "oryginału — bez tego po miesiącach nie wiadomo, skąd zmiana przyszła."
             ),
             expect="Nowy commit, kopia i duplikat; konflikty, continue/abort, -x."),

        Task(key="git-u-haki-lokalne", domain="git", difficulty=5,
             title="Git: egzekwowanie reguł przed commitem",
             prompt=(
                 "Zespół chce, by żadna zmiana nie weszła bez sprawdzeń i formatowania. Opisz "
                 "warstwy, które to zapewniają, i ich słabe punkty."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["hook", "haczyk"],
                 ["pre-commit", "pre push"],
                 ["lokaln", "po stronie klienta", "można obejść", "pomin"],
                 ["serwer", "zdaln", "ci"],
                 ["no-verify", "pomiń", "obejś"],
                 ["wersjonowan", "core.hookspath", "udostępni"],
             ]),
             solution=(
                 "Haki lokalne (`pre-commit`, `pre-push`) działają PO STRONIE KLIENTA, więc każdy "
                 "może je OBEJŚĆ przez `--no-verify` — nie są zabezpieczeniem, tylko wygodą. "
                 "Dlatego reguły muszą być też na SERWERZE albo w CI, które sprawdza to samo, ale "
                 "już nieusuwalnie. Problem praktyczny: katalog haków nie jest WERSJONOWANY "
                 "domyślnie, więc trzeba ustawić `core.hooksPath` na katalog w repozytorium albo "
                 "używać narzędzia, które instaluje haki przy starcie. Wniosek: hak lokalny = "
                 "szybka informacja, CI = faktyczna bramka."
             ),
             expect="Haki lokalne można ominąć --no-verify; bramką jest CI/serwer, hookspath."),

        Task(key="git-u-odzyskiwanie-usunietych", domain="git", difficulty=5,
             title="Git: praca zniknęła po operacji przepisującej historię",
             prompt=(
                 "Po przeniesieniu na nową podstawę i czyszczeniu część gałęzi zniknęła. Opisz, "
                 "gdzie szukać i jak ocenić, czy praca jest jeszcze do uratowania."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["reflog", "log referencji"],
                 ["osiągaln", "unreachable", "nieosiągal"],
                 ["gc", "prune", "garbage", "wyczyszcz"],
                 ["fsck", "dangling", "wisząc"],
                 ["sha", "skrót", "hash"],
                 ["checkout", "branch", "przywróć"],
             ]),
             solution=(
                 "Ratunek zaczyna się od REFLOG, który przez kilkadziesiąt dni trzyma każdy ruch "
                 "wskaźnika — także commity, które wypadły z gałęzi. Znajdujesz tam SKRÓT i "
                 "odtwarzasz gałąź (`checkout`/`branch`). Drugie miejsce to commity OSIĄGALNE "
                 "jeszcze przez inne referencje, a trzecie — obiekty NIEOsiągalne, które widać przez "
                 "`fsck` jako DANGLING. One jednak są usuwane przez `gc`/`prune` (domyślnie po "
                 "dwóch tygodniach), więc im szybciej działasz, tym większa szansa. Gdy obiekt "
                 "zniknął z reflog i został wyczyszczony, nie ma czego odzyskiwać."
             ),
             expect="Reflog trzyma ruchy; potem fsck/dangling; gc może już wyczyścić."),
    ]

    register(zadania)
