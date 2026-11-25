"""Etap 28 — partia 5: H/V/U do 4/4/4 w dziedzinach partii 2.

Dziedziny: aws, docker, yaml, terraform. Po 3 nowe zadania na poziom.

Zasady (wyuczone na partiach 1–4):
  * grupa `must_have` to FRAZA-KONKLUZJA, nigdy słowo z promptu — inaczej
    powtórzenie promptu daje punkty,
  * H = 4 grupy, V = 5, U = 6,
  * `solution` musi trafiać we WSZYSTKIE grupy dosłownie.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [

        # ══════════════════════════════════════════════════════════════ AWS ══
        Task(key="aws-h-budzet-vs-blokada", domain="aws", difficulty=3, tags=["edge", "statyczna"],
             title="AWS: budżet (budget) a blokada konta (hard)",
             prompt=(
                 "Wdrożyłeś alert budżetowy na 100 USD i przy 120 USD nic się nie stało — nikt "
                 "nie dostał nawet maila. Wyjaśnij, jak działa AWS Budgets i czego się po nim "
                 "spodziewać."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["budżet nie zatrzymuje", "nie zatrzymuje zasobów", "budżet tylko alarmuje",
                  "sam nie blokuje", "nie wyłącza"],
                 ["sns", "powiadomien", "e-mail", "maila", "subskrypcj"],
                 ["opóźnien", "opoznien", "do 24 godzin", "raz na dobę", "nie w czasie rzeczywistym",
                  "co kilka godzin"],
                 ["budget action", "budget actions", "akcj", "zatrzymanie instancji", "action"],
             ]),
             solution=(
                 "AWS Budgets sam nie zatrzymuje zasobów — budżet tylko alarmuje, i to dopiero po "
                 "wysłaniu powiadomienia przez SNS (trzeba mieć subskrypcję, inaczej mail nie "
                 "przyjdzie). Dane o kosztach są opóźnione o dobę, więc alert nie jest w czasie "
                 "rzeczywistym. Realną blokadę dają dopiero Budget Actions (akcja na próg), ale i "
                 "one działają z opóźnieniem."
             ),
             expect="Budgets alarmuje przez SNS, dane dobowe; blokuje dopiero Budget Action."),

        Task(key="aws-h-region-vs-az", domain="aws", difficulty=3, tags=["edge", "statyczna"],
             title="AWS: region a strefa dostępności (hard)",
             prompt=(
                 "Architekt proponuje „replikację między strefami dostępności, żeby przetrwać "
                 "awarię regionu”. Co jest w tym rozumowaniu błędne?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["region", "regionie", "regionu"],
                 ["strefa dostępności", "strefy dostępności", "strefach dostępności", "az", "availability zone"],
                 ["awaria regionu", "awarii regionu", "cały region", "caly region", "region pada"],
                 ["inny region", "drugi region", "cross-region", "między regionami", "replikacja do innego"],
             ]),
             solution=(
                 "Strefy dostępności leżą w JEDNYM regionie, więc replikacja między nimi chroni "
                 "tylko przed awarią pojedynczej strefy (AZ), a nie przed awarią regionu. Żeby "
                 "przetrwać awarię regionu, trzeba replikować do innego regionu (cross-region) — "
                 "strefy dostępności to izolowane centra danych, ale w tym samym regionie."
             ),
             expect="AZ są w jednym regionie; awaria regionu wymaga replikacji cross-region."),

        Task(key="aws-h-s3-vs-ebs", domain="aws", difficulty=3, tags=["edge", "statyczna"],
             title="AWS: S3 a EBS — co do czego (hard)",
             prompt=(
                 "Trzy instancje EC2 w różnych strefach mają czytać te same pliki aplikacji. Kolega radzi "
                 "„podłącz ten sam wolumen EBS do wszystkich”. Wyjaśnij, dlaczego to nie zadziała, "
                 "i co zrobić."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["przywiązany", "przywiaza", "jednej stref", "jednej instancji", "ebs nie jest współdziel"],
                 ["stref", "az", "strefy dostępności", "strefie"],
                 ["s3", "efs", "fsx", "system plików", "system plikow"],
                 ["współdzielon", "wspoldzielon", "wspólny", "wspolny", "wiele instancji"],
             ]),
             solution=(
                 "Wolumen EBS jest przywiązany do JEDNEJ strefy dostępności i w praktyce do jednej "
                 "instancji (io1/io2 z Multi-Attach to wyjątek w obrębie jednej strefy, nie w "
                 "trzech). Nie da się go „podłączyć do wszystkich”. Dla współdzielonych plików "
                 "między wieloma instancjami i strefami używa się S3 (obiektowy, najlepszy) albo "
                 "EFS/FSx (współdzielony system plików)."
             ),
             expect="EBS przypięty do jednej AZ/instancji; współdzielone pliki → S3 lub EFS/FSx."),

        Task(key="aws-v-iam-policy-arn", domain="aws", difficulty=4, tags=["statyczna"],
             title="AWS: dlaczego polityka nie działa (very hard)",
             prompt=(
                 "Polityka IAM wygląda poprawnie i przyznaje `s3:GetObject`, ale rola wciąż dostaje "
                 "AccessDenied. Podaj możliwe przyczyny i jak je rozstrzygnąć."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["bucket policy", "polityka bucketu", "polityka kubełka", "kubelka", "resource policy",
                  "polityka zasobu"],
                 ["deny", "odmow", "wyraźna odmowa", "wyrazna odmowa", "explicit deny"],
                 ["arn", "zły arn", "zly arn", "bucket/", "kubełk", "kubelk", "gwiazdk"],
                 ["zaufania", "trust", "assume role", "przejęcie roli", "przejecie roli", "trust policy"],
                 ["cloudtrail", "symulator", "simulate", "access analyzer", "log"],
             ]),
             solution=(
                 "Najczęstsze przyczyny: DENY w polityce zasobu (bucket policy) — jawna odmowa "
                 "wygrywa z każdym Allow; zły ARN w `Resource` (brak `/*`, zła nazwa kubełka, inny "
                 "account); polityka zaufania roli (trust policy) nie pozwala na AssumeRole; albo "
                 "jest SCP/organization policy blokująca akcję. Rozstrzygnięcie: IAM Policy "
                 "Simulator, CloudTrail z powodem odmowy i Access Analyzer."
             ),
             expect="Jawny Deny w bucket policy, zły ARN, trust policy lub SCP; diagnoza w CloudTrail."),

        Task(key="aws-v-lambda-zimny-start", domain="aws", difficulty=4, tags=["statyczna"],
             title="AWS: Lambda wolna tylko czasem (very hard)",
             prompt=(
                 "Funkcja Lambda działa szybko w testach, ale użytkownicy skarżą się na 3-sekundowe "
                 "opóźnienia. Co odpowiada za te skoki i jak je ograniczyć?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["zimny start", "zimnego startu", "cold start"],
                 ["inicjalizacj", "inicjalizacji", "konstruktor", "import", "laduje", "ładowanie"],
                 ["provisioned concurrency", "provisioned", "rezerwowa współbieżność", "warm", "podgrzew"],
                 ["vpc", "eni", "sieci", "podsiec", "podsiec"],
                 ["pamięć", "pamiec", "cpu", "dłuższy", "dluższy", "więcej mocy"],
             ]),
             solution=(
                 "To ZIMNY START: nowa instancja środowiska musi zainicjalizować runtime, więc "
                 "koszt to import modułów, tworzenie klientów i — jeśli funkcja jest w VPC — "
                 "podłączenie ENI. Skoki pojawiają się przy skalowaniu i po bezczynności, nie w "
                 "teście. Łagodzenie: provisioned concurrency (utrzymuje podgrzane środowiska), "
                 "inicjalizacja poza handlerem, więcej pamięci (proporcjonalnie więcej CPU) i "
                 "unikanie VPC, gdy nie jest potrzebne."
             ),
             expect="Zimny start (init + ENI w VPC); leczy provisioned concurrency i init poza handlerem."),

        Task(key="aws-v-s3-wersjonowanie-usuwanie", domain="aws", difficulty=4, tags=["statyczna"],
             title="AWS: usunięte obiekty wciąż kosztują (very hard)",
             prompt=(
                 "Po „wyczyszczeniu” kubełka S3 rachunek się nie zmniejszył. Wyjaśnij, co się "
                 "stało i jak faktycznie usunąć dane."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wersjonowanie", "wersj", "versioning"],
                 ["marker", "delete marker", "znacznik usunięcia", "znacznik usuniecia"],
                 ["poprzednie wersje", "starsze wersje", "wszystkie wersje", "historyczn"],
                 ["lifecycle", "cykl życia", "cykl zycia", "reguła", "regula"],
                 ["koszt", "place", "płacisz", "placi", "nadal"],
             ]),
             solution=(
                 "Kubełek ma włączone WERSJONOWANIE, więc „usunięcie” obiektu dopisało tylko "
                 "DELETE MARKER, a POPRZEDNIE WERSJE nadal leżą i są rozliczane. Trzeba usunąć "
                 "wszystkie wersje (i znaczniki) albo skonfigurować regułę LIFECYCLE, która "
                 "wyczyści stare wersje po N dniach. Dopiero wtedy KOSZT spadnie."
             ),
             expect="Delete marker + stare wersje nadal płatne; usunąć wersje lub lifecycle."),

        Task(key="aws-u-multiaccount-strategia", domain="aws", difficulty=5, tags=["statyczna"],
             title="AWS: podział na wiele kont (ultra hard)",
             prompt=(
                 "Firma ma jedno konto AWS i rośnie. Zaprojektuj podział na wiele kont: strukturę, "
                 "sieć, dostęp i rozliczanie."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["organizacj", "organizations", "jednostk", "jednostka organizacyjn", "struktura kont"],
                 ["konto", "kont", "oddzielne konto", "separacj"],
                 ["service control policy", "scp", "polityka organizacji", "guardrail"],
                 ["transit gateway", "tgw", "vpc peering", "shared vpc", "wspólna sieć", "wspolna siec"],
                 ["assume role", "cross-account", "międzykontow", "miedzykontow", "rola"],
                 ["konsolidowane rozliczanie", "consolidated billing", "rabat", "combined usage",
                  "wolumenow"],
             ]),
             solution=(
                 "Struktura: AWS Organizations z jednostkami organizacyjnymi (OU) dzielącymi konta "
                 "po środowisku i funkcji (prod/non-prod, security, log archive, sandbox) — "
                 "osobne KONTO na środowisko, bo to twarda granica izolacji bezpieczeństwa i kwot. "
                 "Guardrails: Service Control Policy (SCP) blokujące np. wyłączanie CloudTrail albo "
                 "tworzenie zasobów poza dozwolonymi regionami. Sieć: Transit Gateway albo shared "
                 "VPC zamiast pajęczyny peeringów. Dostęp: AssumeRole cross-account, nigdy "
                 "klucze w kodzie. Rozliczanie: konsolidowane rozliczanie z Management Account "
                 "daje wspólne rabaty wolumenowe i sumę użycia."
             ),
             expect="Organizations + OU + osobne konta + SCP + TGW + cross-account AssumeRole + consolidated billing."),

        Task(key="aws-u-odpornosc-na-awarie", domain="aws", difficulty=5, tags=["statyczna"],
             title="AWS: RTO i RPO w praktyce (ultra hard)",
             prompt=(
                 "Właściciel mówi: „mamy backup S3, więc jesteśmy bezpieczni”. Zaprojektuj "
                 "odporność na awarię z określonym RTO/RPO i wskaż, gdzie backup nie wystarcza."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["rto", "rpo", "czas odtworzenia", "utrata danych", "punkt odtworzenia"],
                 ["region", "cross-region", "inny region", "drugi region"],
                 ["dr", "disaster recovery", "pilot light", "warm standby", "active-active",
                  "odtworzenie", "przełączenie", "przelaczenie"],
                 ["infrastruktura jako kod", "iac", "terraform", "cloudformation", "odtwarzaln"],
                 ["ćwiczen", "cwiczen", "test", "dryl", "game day", "sprawdz"],
                 ["backup nie wystarcza", "backup to nie", "sam backup", "nie odtworzy", "nie wystarczy"],
             ]),
             solution=(
                 "Trzeba zacząć od RTO (jak długo może trwać odtworzenie) i RPO (ile danych można "
                 "utracić) — one wyznaczają architekturę. Backup sam nie wystarcza: nie odtworzy "
                 "konfiguracji, sieci ani sekretów, a przy RTO liczonym w minutach odtwarzanie z "
                 "kopii trwa godziny. Wzorce DR: pilot light, warm standby, active-active — "
                 "wymagają drugiego regionu i infrastruktury jako kod (Terraform/CloudFormation), "
                 "żeby środowisko dało się odtworzyć powtarzalnie. Bez ćwiczeń (game day/dryl) plan "
                 "jest teorią — RTO trzeba zmierzyć, nie założyć."
             ),
             expect="RTO/RPO → wzorzec DR w drugim regionie + IaC; backup nie odtworzy całości, ćwiczyć."),

        Task(key="aws-u-koszty-nat-gateway", domain="aws", difficulty=5, tags=["statyczna"],
             title="AWS: rachunek za NAT Gateway (ultra hard)",
             prompt=(
                 "Trzy strefy, translator adresów w każdej, a ruch z VPC do S3 kosztuje więcej niż cała "
                 "reszta infrastruktury. Przeanalizuj rachunek i zaproponuj tańszą architekturę."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["bajt", "gb", "przetworzon", "przetworzone dane", "data processing", "za transfer"],
                 ["gateway endpoint", "gateway vpc endpoint", "endpoint s3", "darmow"],
                 ["nat", "nat gateway", "opłat", "oplat", "godzin"],
                 ["vpc endpoint", "privatelink", "interface endpoint", "endpoint"],
                 ["stref", "jedna strefa", "na strefę", "na strefe", "liczba stref"],
                 ["flow log", "cost explorer", "analiz", "monitoruj", "mierz"],
             ]),
             solution=(
                 "NAT Gateway liczy się podwójnie: opłata godzinowa za każdą instancję i — co "
                 "zwykle dominuje — opłata za każdy GB przetworzonych danych. Ruch z VPC do S3 nie "
                 "musi iść przez NAT: wystarczy endpoint typu gateway dla S3, który jest darmowy "
                 "(podłącza się do tabel tras, bez kosztu za GB). Dalej: ograniczyć liczbę stref z "
                 "NAT (NAT nie musi być w każdej AZ, jeśli nie wymagasz odporności) i mierzyć ruch "
                 "przez Flow Logs / Cost Explorer, żeby znaleźć źródło transferu."
             ),
             expect="NAT płatny za GB + godziny; Gateway VPC Endpoint do S3 darmowy; mniej stref + Flow Logs."),

        # ═══════════════════════════════════════════════════════════ DOCKER ══
        Task(key="docker-h-env-arg", domain="docker", difficulty=3, tags=["edge", "statyczna"],
             title="Docker: ARG a ENV (hard)",
             prompt=(
                 "Chcesz przekazać wersję aplikacji do budowania obrazu i mieć ją dostępną "
                 "w uruchomionym kontenerze. Wyjaśnij różnicę między `ARG` i `ENV` oraz co zostaje "
                 "w obrazie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["tylko w czasie budowania", "czas budowania", "build-time", "nie jest dostępny w", "nie trafia do kontenera"],
                 ["runtime", "uruchomieni", "w kontenerze", "w czasie działania"],
                 ["histori", "warstw", "dokumentacj", "docker history", "inspekcj"],
                 ["przedefiniow", "nadpisz", "nadpisuje", "można zmienić", "moze zmienic", "podczas docker run"],
             ]),
             solution=(
                 "`ARG` istnieje TYLKO w czasie budowania i nie trafia do uruchomionego kontenera; "
                 "`ENV` jest zapisany w obrazie i widoczny w runtime. Wartości ARG zostają w "
                 "HISTORII obrazu (`docker history`), więc nie nadają się na sekrety. ENV można "
                 "PRZEDEFINIOWAĆ przy `docker run -e`, ARG — nie po zbudowaniu."
             ),
             expect="ARG tylko build-time (i w historii!), ENV w runtime i nadpisywalny przy run."),

        Task(key="docker-h-kopiowanie-a-uprawnienia", domain="docker", difficulty=3, tags=["edge", "statyczna"],
             title="Docker: kolejność USER i COPY (hard)",
             prompt=(
                 "W Dockerfile masz `USER appuser` przed `COPY --chown=appuser:appuser . .`, ale "
                 "aplikacja nie potrafi utworzyć pliku w katalogu roboczym. Co jest nie tak?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['właściciela plików', 'wlasciciela plikow', 'ustawia właściciela', 'owner'],
                 ['prawa zapisu', 'prawo zapisu', 'uprawnień do tego katalogu', 'uprawnien do tego katalogu'],
                 ['katalogu nadrzędnego', 'katalogu nadrzednego', 'katalog nadrzędny', 'parent'],
                 ['własnością roota', 'wlasnoscia roota', 'jako root', 'root'],
             ]),
             solution=(
                 "`USER` zmienia tylko kontekst wykonywania kolejnych instrukcji, ale sam katalog "
                 "(np. `/app` utworzony przez `WORKDIR`) pozostaje własnością roota. `COPY` z "
                 "`--chown` ustawia właściciela plików, ale nie daje prawa zapisu do samego katalogu "
                 "nadrzędnego — a zapis wymaga uprawnień do tego katalogu. Rozwiązanie: `RUN mkdir -p` "
                 "+ `chown` na katalogu (przed zmianą USER) albo kopiowanie z `--chown` i "
                 "dodatkowym `chown` katalogu."
             ),
             expect="USER nie zmienia właściciela katalogu; trzeba chown na katalogu nadrzędnym."),

        Task(key="docker-h-zdrowie-kontenera", domain="docker", difficulty=3, tags=["edge", "statyczna"],
             title="Docker: HEALTHCHECK a start aplikacji (hard)",
             prompt=(
                 "Kontener jest oznaczony jako `unhealthy`, choć aplikacja odpowiada. Co zwykle jest "
                 "przyczyną i jak to poprawić?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["interval", "timeout", "retries", "start-period", "start period", "okres"],
                 ["start-period", "startup", "rozruch", "startuje", "wolno startuje", "długi start"],
                 ["curl", "wget", "brak w obrazie", "nie ma w obrazie", "sprawdza", "probe"],
                 ["healthcheck", "health check", "sonda", "probe"],
             ]),
             solution=(
                 "Najczęściej za krótki `start-period` albo zbyt mały `retries`/`interval` — "
                 "aplikacja startuje dłużej niż sonda czeka, więc HEALTHCHECK zgłasza porażkę, "
                 "zanim serwer wstanie. Druga częsta przyczyna: polecenie sondy (`curl`, `wget`) "
                 "nie istnieje w obrazie (np. distroless/slim) i zawsze zwraca błąd. Poprawka: "
                 "ustawić `start-period` na czas rozruchu, zwiększyć `retries`, użyć sondy dostępnej "
                 "w obrazie."
             ),
             expect="Za krótki start-period/retries albo brak curl/wget w obrazie."),

        Task(key="docker-v-laczenie-warstw", domain="docker", difficulty=4, tags=["statyczna"],
             title="Docker: każda instrukcja to warstwa (very hard)",
             prompt=(
                 "Obraz ma 1,2 GB, choć aplikacja waży 40 MB. W Dockerfile jest 20 osobnych "
                 "`RUN`-ów, z których jeden pobiera i usuwa archiwum w dwóch krokach. Wyjaśnij "
                 "mechanizm i podaj poprawki."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["warstw", "layer"],
                 ["każda instrukcj", "kazda instrukcj", "osobn", "jedna instrukcja"],
                 ["usuwa w kolejnej", "usunięcie w kolejnej", "nie zmniejsza", "nadal jest", "zostaje w poprzedniej"],
                 ["&&", "jednym run", "jedna instrukcj", "połączy", "polaczy"],
                 ["multistage", "wieloetapow", "wieloetap"],
             ]),
             solution=(
                 "Obraz jest sumą WARSTW: każda instrukcja `RUN` dopisuje warstwę, a pliki usunięte "
                 "w KOLEJNEJ warstwie nadal siedzą w poprzedniej — usunięcie nie zmniejsza obrazu. "
                 "Poprawka: łączyć kroki w jednym `RUN` przez `&&` (pobierz i usuń w tej samej "
                 "warstwie), a zależności budowania wynieść do osobnego etapu MULTISTAGE, żeby do "
                 "finalnego obrazu trafiły tylko artefakty."
             ),
             expect="Warstwy się sumują; rm w kolejnej warstwie nie pomaga — łączyć && i multistage."),

        Task(key="docker-v-volume-vs-bind", domain="docker", difficulty=4, tags=["statyczna"],
             title="Docker: volume czy bind mount (very hard)",
             prompt=(
                 "Dane bazy w kontenerze znikają po `docker compose down`. Jak dobrać sposób "
                 "trwałości danych i czym różnią się dostępne mechanizmy?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["volume", "wolumen", "named volume"],
                 ["bind", "bind mount", "katalog hosta", "katalogu hosta", "montowanie katalogu"],
                 ["zarządz", "zarzadza", "docker zarządza", "docker zarzadza", "przenośn", "przenosn"],
                 ["host", "ścieżk", "sciezk", "zależ od systemu", "zalezy od systemu"],
                 ["uprawnie", "uprawnienia", "uid", "właściciel", "wlasciciel", "wolumen"],
             ]),
             solution=(
                 "Dane znikają, bo zapisują się w warstwie zapisywalnej kontenera, która żyje tyle "
                 "co kontener. Trwałość: VOLUME (nazwany wolumen) — Docker ZARZĄDZA nim sam, jest "
                 "prZENOŚNY i nie zależy od ścieżki na HOŚCIE; bind mount — wskazujesz ścieżkę na "
                 "hoście, wygodny w rozwoju, ale zależny od systemu i zwykle sprawia problemy z "
                 "UPRAWNIENIAMI (uid w kontenerze vs host). Do danych produkcyjnych: nazwany "
                 "wolumen albo wolumen sterownika (np. EBS); bind mount raczej do kodu w dev."
             ),
             expect="Named volume zarządzany przez Dockera; bind mount zależny od hosta i uprawnień."),

        Task(key="docker-v-siec-kontenerow", domain="docker", difficulty=4, tags=["statyczna"],
             title="Docker: dlaczego `localhost` nie działa (very hard)",
             prompt=(
                 "Dwie usługi w compose nie mogą się połączyć: w konfiguracji jest "
                 "`DB_HOST=localhost`. Jaka jest przyczyna i jakie są poprawne adresy?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["własn", "wlasn", "izolowan", "sieć własn", "network namespace", "osobn"],
                 ["nazwa usługi", "nazwa uslugi", "nazw usług", "nazw uslug", "service name",
                  "nazwie usługi", "po nazwie usługi", "host = nazwa"],
                 ["dns", "rozwiąz", "rozwiaz", "rozwiązywanie nazw"],
                 ["sieć", "network", "ta sama sieć", "ta sama siec", "wspólna"],
                 ["host.docker.internal", "host.docker", "gateway", "brama", "ip hosta"],
             ]),
             solution=(
                 "Każdy kontener ma WŁASNĄ sieć (network namespace), więc `localhost` wskazuje na "
                 "sam kontener, a nie na bazę w innym. W compose poprawne adresy to NAZWA USŁUGI "
                 "(np. `DB_HOST=db`), którą rozwiązuje wbudowany DNS Dockera — o ile kontenery są w "
                 "TEJ SAMEJ sieci. Aby dobić się do usługi na hoście, używa się "
                 "`host.docker.internal` lub adresu bramy sieci."
             ),
             expect="localhost to własny kontener; używaj nazwy usługi (DNS) w tej samej sieci."),

        Task(key="docker-u-rozmiar-i-bezpieczenstwo", domain="docker", difficulty=5, tags=["statyczna"],
             title="Docker: obraz produkcyjny 30 MB i nie-root (ultra hard)",
             prompt=(
                 "Zbuduj strategię obrazu produkcyjnego: minimalny rozmiar, brak roota, powtarzalne "
                 "buildy. Opisz etapy i pułapki."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["multistage", "wieloetapow", "wieloetap", "kilka etap"],
                 ["slim", "alpine", "distroless", "scratch", "minimalny obraz"],
                 ["non-root", "nie-root", "useradd", "uid", "numeryczn", "user "],
                 ["pin", "przypięt", "przypiet", "digest", "@sha256", "konkretna wersj", "konkretnej wersj"],
                 ["cache", "builkit", "buildkit", "warstw", "kesz"],
                 ["pułapk", "pulapk", "musl", "glibc", "brak powłoki", "shell", "cve", "aktualizacj"],
             ]),
             solution=(
                 "Strategia: MULTISTAGE — etap budowania z kompilatorem i zależnościami, a do "
                 "finalnego obrazu kopiujemy tylko artefakt (`COPY --from=build`). Bazę wybieramy "
                 "minimalną (SLIM/ALPINE/DISTROLESS/SCRATCH), co mocno zmniejsza ataki powierzchni. "
                 "Uruchamiamy jako NON-ROOT z numerycznym UID (distroless nie ma `/etc/passwd`). "
                 "Wersje PINujemy do konkretnego tagu lub DIGEST `@sha256`, żeby build był "
                 "powtarzalny. Wykorzystujemy CACHE warstw (BuildKit, kolejność od najrzadziej "
                 "zmienianych). Pułapki: ALPINE używa MUSL zamiast GLIBC (inne binarki), DISTROLESS "
                 "nie ma powłoki (trudny debug), a każde `apt-get upgrade` w Dockerfile psuje cache "
                 "i utrudnia aktualizacje CVE."
             ),
             expect="Multistage + slim/distroless + non-root UID + pin digest + cache; pułapki musl/brak shella."),

        Task(key="docker-u-sekrety-w-obrazie", domain="docker", difficulty=5, tags=["statyczna"],
             title="Docker: sekrety w obrazie (ultra hard)",
             prompt=(
                 "W obrazie wyciekł klucz API. Ktoś „naprawił” to, dopisując `RUN rm` na pliku z "
                 "kluczem. Wyjaśnij, dlaczego to nie naprawia problemu, i jak budować z sekretami."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["warstw", "layer", "histori", "docker history", "w poprzedniej warstwie"],
                 ["nadpisanie tagu", "nowy tag", "wypchni", "registry", "stary obraz", "wyciekł", "wyciekl"],
                 ["obróć", "obroc", "unieważnij", "uniewaznij", "rotacj", "zmień klucz", "zmien klucz"],
                 ["buildkit", "mount=secret", "secrets", "secret mount", "docker secret"],
                 ["zmienna", "env", "argument", "arg", "runtime", "wstrzykiw"],
                 ["nie commituj", "nigdy w repo", "git", "secrets manager", "vault", "ssm"],
             ]),
             solution=(
                 "`RUN rm` dodaje NOWĄ warstwę — plik z kluczem nadal jest w POPRZEDNIEJ WARSTWIE "
                 "i da się go wyciągnąć z historii (`docker history`, rozpakowanie warstw). Co "
                 "gorsza, obraz mógł już zostać wypchnięty do REGISTRY, a pod starym tagiem leży w "
                 "cache — więc trzeba OBRÓCIĆ (unieważnić) klucz, a nie tylko zbudować nowy obraz. "
                 "Budowanie z sekretami: BuildKit `RUN --mount=type=secret`, sekrety wstrzykiwane "
                 "w RUNTIME (zmienne środowiskowe z secrets managera) lub Vault/SSM. Nigdy nie "
                 "commitujemy sekretów do GIT-a ani nie wkładamy ich w ARG/ENV."
             ),
             expect="rm nie usuwa z poprzedniej warstwy; obrócić klucz; BuildKit secret mount + runtime."),

        # ══════════════════════════════════════════════════════════════ YAML ══
        Task(key="yaml-h-wielolinijkowy-tekst", domain="yaml", difficulty=3, tags=["edge", "statyczna"],
             title="YAML: `|` a `>` (hard)",
             prompt=(
                 "W konfiguracji jest blok tekstu opisowego i skrypt wielolinijkowy. Czym różni się "
                 "zapis z pionową kreską od zapisu ze znakiem `>` i który wybrać gdzie?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['nowe linie', 'nowych linii', 'zachowuje podział', 'każda linia osobno', 'zachowuje znaki końca wiersza'],
                 ['złożenie', 'zlozenie', 'skleja spacjami', 'zamienia na spacje', 'jedną linię', 'zastępuje pojedyncze przejścia', 'zastepuje pojedyncze przejscia'],
                 ['skryptów i poleceń', 'skryptow i polecen', 'polecenia do wykonania', 'uruchomienie', 'shebang', 'skrypt powłoki', 'skrypt powloki'],
                 ['akapit', 'akapicie', 'proza', 'prozy', 'ciągły tekst', 'ciagly tekst'],
             ]),
             solution=(
                 "Pionowa kreska (`|`) zachowuje NOWE LINIE — każda linia zostaje osobną linią, "
                 "więc nadaje się do SKRYPTÓW i poleceń. Nawias kątowy (`>`) ZŁOŻENIE (folded): "
                 "pojedyncze nowe linie zamienia na SPACJE, więc daje ciągły akapit — dobry do "
                 "OPISÓW/prozy. Dodatkowo `|-` ucina końcowy znak nowej linii, a `>+` go zachowuje."
             ),
             expect="| zachowuje nowe linie (skrypty), > skleja spacjami (akapity)."),

        Task(key="yaml-h-klucz-liczbowy", domain="yaml", difficulty=3, tags=["edge", "statyczna"],
             title="YAML: klucze, które nie są stringami (hard)",
             prompt=(
                 "W YAML jest `on: [deploy]` i `1.0: wartosc`. Potem w kodzie `config['on']` rzuca "
                 "błąd. Wyjaśnij, co się dzieje."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["true", "boolean", "bool", "logicz"],
                 ["klucz", "klucze", "map"],
                 ["1", "float", "liczba", "number", "1.0"],
                 ["cudzysłow", "cudzyslow", "quote", "string"],
             ]),
             solution=(
                 "YAML 1.1 parsuje `on` jako BOOLEAN `true` (podobnie `yes`, `off`), więc klucz w "
                 "mapie to `True`, a nie `\"on\"`. Analogicznie `1.0` staje się kluczem LICZBOWY "
                 "(float 1.0), nie stringiem — to typowy problem w wersjach zadań/numerach. "
                 "Rozwiązanie: cytować klucze (`\"on\":`, `\"1.0\":`), żeby wymusić STRING."
             ),
             expect="on → True (bool), 1.0 → float; trzeba cytować klucze."),

        Task(key="yaml-h-kotwica-zakres", domain="yaml", difficulty=3, tags=["edge", "statyczna"],
             title="YAML: zasięg kotwicy (hard)",
             prompt=(
                 "Zdefiniowałeś kotwicę w jednym pliku i chcesz jej użyć w drugim, wczytywanym "
                 "osobno. Dlaczego to nie działa?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["ten sam dokument", "tego samego dokumentu", "tym samym dokumencie", "w obrębie dokumentu", "jednego dokumentu"],
                 ["nie przenosi", "nie przechodzi", "nie działa między", "nie dzialaja", "lokaln"],
                 ["osobny", "oddzieln", "osobnymi", "niezależn"],
                 ["dokument", "stream", "plik", "wczyt"],
             ]),
             solution=(
                 "Kotwica i alias działają TYLKO w obrębie TEGO SAMEGO DOKUMENTU. "
                 "Jeden plik lub strumień może zawierać wiele dokumentów, a granica dokumentu kończy zasięg kotwicy. "
                 "Przy wczytaniu dwóch plików osobno to są dwa niezależne dokumenty, więc alias nie "
                 "ma się do czego odwołać — kotwica NIE PRZENOSI się między nimi. Trzeba wczytać oba "
                 "jako jeden składniowo poprawny DOKUMENT albo powtórzyć definicję w drugim pliku; "
                 "samo połączenie plików w strumień wielu dokumentów nie wystarczy."
             ),
             expect="Kotwica jest lokalna dla dokumentu; nie działa między osobnymi plikami."),

        Task(key="yaml-v-tag-niestandardowy", domain="yaml", difficulty=4, tags=["statyczna"],
             title="YAML: własne tagi typów (very hard)",
             prompt=(
                 "Plik zawiera `!include` i `!!binary` obok zwykłych wartości. Wyjaśnij, jak to "
                 "czytać i na co uważać przy bezpieczeństwie."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["tag", "tagi", "typ", "konstruktor"],
                 ["bezpieczn", "safe_load", "unsafe", "wykonania kodu", "kod"],
                 ["nieznan", "nieznany tag", "nieobsługiw", "nieobslugiw", "błąd", "blad"],
                 ["rozszerz", "rozszerzenia", "niestandard", "własn", "wlasn", "include"],
                 ["binary", "base64", "zdekodowan", "dekodowan", "bajt"],
             ]),
             solution=(
                 "`!!binary` to standardowy TAG typu — wartość jest w base64 i należy ją "
                 "ZDEKODOWAĆ. `!include` to tag NIESTANDARDOWY (rozszerzenie konkretnego narzędzia, "
                 "np. Ansible), a nie część specyfikacji YAML — zwykły parser zgłosi BŁĄD "
                 "nieznanego tagu. Bezpieczeństwo: wczytuj przez `safe_load`, bo parsery "
                 "obsługujące dowolne TAGI potrafią skonstruować obiekt i doprowadzić do WYKONANIA "
                 "KODU; nieznane tagi trzeba jawnie zarejestrować, a nie wyłączać walidację."
             ),
             expect="!!binary = base64 do dekodowania, !include jest niestandardowy; safe_load, nie wykonuj tagów."),

        Task(key="yaml-v-listy-wcięcia", domain="yaml", difficulty=4, tags=["statyczna"],
             title="YAML: lista w mapie i mapa w liście (very hard)",
             prompt=(
                 "Konfiguracja ma listę obiektów, z których każdy ma własną listę. Plik się "
                 "wczytuje, ale struktura jest inna niż oczekiwano. Jak czytać i pisać takie "
                 "zagnieżdżenia, żeby nie było pomyłek?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["myślnik", "myslnik", "kresk", "- ", "dash"],
                 ["dwukrop", "klucz", "map"],
                 ["wcięcie", "wciecie", "indent", "spacj", "kolumn"],
                 ["ten sam poziom", "tej samej kolumnie", "równo", "rowno", "wyrównan"],
                 ["spacje", "spacji", "nie tabulator", "bez tabulator"],
             ]),
             solution=(
                 "Reguła: MYŚLNIK otwiera element listy, a DWUKROPEK — klucz mapy. Elementy tej "
                 "samej listy muszą zaczynać się w TEJ SAMEJ KOLUMNIE (to samo WCIĘCIE). Klucz "
                 "zagnieżdżonej listy piszemy na tym samym poziomie co inne klucze obiektu, a jej "
                 "elementy wchodzą o dodatkowe WCIĘCIE. Wcięcie robią wyłącznie SPACJE — tabulator "
                 "jest błędem składni."
             ),
             expect="Myślnik = element listy, dwukropek = klucz; równa kolumna, tylko spacje."),

        Task(key="yaml-v-wartosc-null", domain="yaml", difficulty=4, tags=["statyczna"],
             title="YAML: pusto, null i tylda (very hard)",
             prompt=(
                 "W pliku widzisz `klucz:` bez wartości, gdzie indziej `klucz: null` i `klucz: ~`. "
                 "Czy te trzy przypadki znaczą to samo? Jak odróżnić nieobecność od wartości "
                 "zerowej długości?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['równoważne', 'rownowazne', 'równoważn', 'rownowazn', 'identyczne znaczenie', 'wszystkie trzy zapisy'],
                 ['wartość pusta', 'wartosc pusta', 'none', 'nil', 'nullem'],
                 ['nieobecny w mapie', 'nie ma go w mapie', 'klucza nie ma', 'nie istnieje w mapie', 'nie należy', 'nie nalezy'],
                 ['pusty napis', 'pustym napisem', 'zerowej długości', 'zerowej dlugosci', 'pusty łańcuch'],
                 ['składnia `in`', 'operator in', 'klucz in ', 'get(', 'sprawdzać obecność', 'sprawdzac obecnosc', '" in mapa', "' in mapa", 'obecność badaj', 'obecnosc badaj'],
             ]),
             solution=(
                 "`klucz:` (bez wartości), `klucz: null` i `klucz: ~` są równoważne — to wartość pusta "
                 "(w Pythonie `None`). Natomiast nieobecny w mapie klucz to inna sytuacja niż klucz z "
                 "wartością pustą: pierwsza oznacza, że klucza nie ma w mapie, druga, że jest, ale pusty. "
                 "Trzecia możliwość to pusty napis (`''` albo `\"\"`), czyli inaczej pusty łańcuch, który nie jest "
                 "nullem. Dlatego w kodzie sprawdzaj `klucz in mapa` (albo `get` z sensownym "
                 "domyślnym), a nie samo `if wartosc`."
             ),
             expect="klucz:, null i ~ to None; brak klucza ≠ null ≠ pusty string."),

        Task(key="yaml-u-bezpieczne-wczytywanie", domain="yaml", difficulty=5, tags=["statyczna"],
             title="YAML: uruchomienie kodu przy wczytaniu (ultra hard)",
             prompt=(
                 "Aplikacja wczytuje YAML od użytkownika. Ktoś przysłał plik, po którym serwer "
                 "wykonał polecenie systemowe. Wyjaśnij mechanizm i zabezpiecz wczytywanie."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["safe_load", "bezpieczn", "safe"],
                 ["python/object", "!!python", "konstruktor", "obiekt", "object"],
                 ["wykonan", "wykonania", "uruchomien", "kod", "polecenie"],
                 ["full_load", "unsafe_load", "load(", "nie używaj load", "nie uzywaj load"],
                 ["walidacj", "schemat", "schema", "jsonschema", "whitelist", "dozwolon"],
                 ["rozmiar", "limit", "bomb", "bombardowanie", "rekurencj", "zasob"],
             ]),
             solution=("Niebezpieczny `yaml.load(data, Loader=yaml.UnsafeLoader)` lub "
                       "`yaml.unsafe_load` może konstruować obiekty z tagów !!python/object "
                       "i wykonać kod. We współczesnym PyYAML 6 wywołanie yaml.load bez "
                       "argumentu Loader kończy się TypeError, a nie wykonaniem obiektu. "
                       "Dla niezaufanych danych używaj safe_load, walidacji względem schematu "
                       "i limitów rozmiaru, głębokości oraz zasobów; safe_load nie zastępuje "
                       "kontroli zasobów ani walidacji danych."),
             expect="UnsafeLoader/unsafe_load może konstruować obiekty i wykonać kod; PyYAML 6 wymaga Loader. safe_load, schemat i limit zasobów."),

        Task(key="yaml-u-merge-wielopoziomowy", domain="yaml", difficulty=5, tags=["statyczna"],
             title="YAML: merge key w kilku poziomach (ultra hard)",
             prompt=(
                 "Masz trzy definicje: bazową, środowiskową i produkcyjną, gdzie każda dziedziczy "
                 "z poprzedniej. Zaprojektuj to w YAML i omów, co wygrywa przy konflikcie."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["kotwic", "kotwice", "anchor", "&"],
                 ["alias", "*"],
                 ["merge", "<<", "merge key", "klucz merge"],
                 ["własn", "wlasn", "jawn", "explicit", "lokaln", "nadpisuje"],
                 ["kolejno", "kolejność", "kolejnosci", "pierwszy", "wcześniejsz", "wczesniejsz"],
                 ["płytk", "plytk", "shallow", "nie rekurencyj", "nie zagnieżdż", "tylko pierwszy poziom"],
             ]),
             solution=(
                 "Definiuje się KOTWICĘ (`&baza`) na poziomie bazowym, a kolejne poziomy łączą ją "
                 "przez MERGE KEY `<<: *baza` i dopisują własne klucze. Przy konflikcie wygrywa "
                 "wartość JAWNA zapisana w mapie, a nie ta z merge — własny klucz NADPISUJE "
                 "odziedziczony. Przy kilku `<<` (lista aliasów) znaczenie ma KOLEJNOŚĆ: "
                 "wcześniejszy alias ma priorytet nad późniejszym. Uwaga: merge jest PŁYTKI "
                 "(shallow) — nie scala rekurencyjnie zagnieżdżonych map, więc cała sekcja pod "
                 "kluczem jest podmieniana, a nie łączona."
             ),
             expect="Kotwica + << merge; jawny klucz wygrywa, wcześniejszy alias ma priorytet, merge płytki."),

        Task(key="yaml-u-porownanie-json", domain="yaml", difficulty=5, tags=["statyczna"],
             title="YAML: zamiana na JSON i utrata informacji (ultra hard)",
             prompt=(
                 "Konwersja YAML → JSON → YAML gubi część rzeczy w konfiguracji. Wymień, co "
                 "przepada i dlaczego, oraz jak temu zaradzić."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["kotwic", "alias", "anchor", "&", "*"],
                 ["komentarz", "komentarze", "#", "comment"],
                 ["kolejno", "kolejność kluczy", "kolejnosci kluczy", "ordering", "zachowan"],
                 ["tag", "tagi", "typ niestandardow", "typ"],
                 ["wielolinijk", "styl", "blok", "|", "formatowan", "formatowanie"],
                 ["dokument", "wielu dokument", "---", "wielodokument"],
             ]),
             solution=(
                 "Przepada: KOTWICE i ALIASY (rozwiązują się do kopii — tracisz dziedziczenie), "
                 "KOMENTARZE (JSON ich nie ma), informacja o TAGACH i typach niestandardowych, "
                 "STYL zapisu (blok `|` vs złożony, wielolinijkowość) oraz podział na WIELE "
                 "DOKUMENTÓW (`---`), bo jeden plik JSON to jedna struktura. Zostaje KOLEJNOŚĆ "
                 "kluczy, ale tylko jeśli parser jej nie posortuje — w wielu narzędziach ginie i "
                 "to. Zaradzić można generując konfigurację z jednego źródła prawdy "
                 "(szablon/render) zamiast konwertować tam i z powrotem."
             ),
             expect="Giną kotwice, komentarze, tagi, styl i podział na dokumenty; renderuj z jednego źródła."),

        # ═════════════════════════════════════════════════════════ TERRAFORM ══
        Task(key="terraform-h-plan-nie-zmienia", domain="terraform", difficulty=3, tags=["edge", "statyczna"],
             title="Terraform: plan pusty, a zasobów nie ma (hard)",
             prompt=(
                 "`terraform plan` mówi „No changes”, ale w konsoli nie ma zasobów. Co się stało "
                 "i jak to sprawdzić?"
             ),
             max_tokens=900,
             # F0398: plan najpierw ODŚWIEŻA stan (czyta obiekty znane ze stanu),
             # a pusty stan przy deklarującej konfiguracji dałby '+ create', nie
             # 'No changes' — stąd grupy: mechanizm, zakres, refresh/drift oraz
             # odrzucenie tezy 'pusty stan tłumaczy objaw'.
             evaluator=must_have([
                 ["stan", "state", "tfstate", "plik stanu"],
                 ["workspace", "backend", "katalog", "zakres", "scope", "poświadczen",
                  "poswiadczen", "credentials", "profil", "konto", "zły stan", "zly stan",
                  "inny stan"],
                 ["refresh", "odśwież", "odswiez", "refresh-only", "drift", "import",
                  "state list"],
                 ["+ create", "create", "tworzenie", "nie tłumaczy", "nie tlumaczy",
                  "nie wyjaśnia", "nie wyjasnia"],
             ]),
             solution=(
                 "Plan najpierw ODŚWIEŻA stan (refresh czyta obiekty znane ze stanu) "
                 "i porównuje konfigurację z ODŚWIEŻONYM stanem. „No changes” przy "
                 "pustej konsoli to zwykle: (1) zły ZAKRES — plan w złym KATALOGU "
                 "(pusta efektywna konfiguracja), zły WORKSPACE albo BACKEND lub "
                 "poświadczenia wskazujące inny stan; sprawdź katalog, "
                 "`terraform workspace show` i konfigurację backendu; (2) wyłączony "
                 "refresh (`-refresh=false`) przy zasobach usuniętych poza "
                 "Terraformem — wtedy `terraform refresh` albo `plan -refresh-only` "
                 "pokaże DRIFT; (3) naprawdę nic nie zadeklarowano. Sam PUSTY stan "
                 "przy konfiguracji deklarującej zasoby dałby `+ create`, nie "
                 "„No changes” — więc „pusty stan” nie tłumaczy objawu."
             ),
             expect="Plan porównuje z odświeżonym stanem; sprawdź zakres (katalog/workspace backend) i drift; pusty stan sam nie tłumaczy."),

        Task(key="terraform-h-licznik-indeks", domain="terraform", difficulty=3, tags=["edge", "statyczna"],
             title="Terraform: usunięcie elementu z listy (hard)",
             prompt=(
                 "Masz `count` nad listą trzech wartości. Po usunięciu środkowej plan chce "
                 "przebudować dwa ostatnie zasoby. Wyjaśnij dlaczego i co zrobić."
             ),
             max_tokens=500,
             # F0400: zachowane [0],[1] dostają nowe atrybuty, slot [2] znika;
             # przebudowa w tym scenariuszu wynika z ForceNew, nie z 'wędrówki'.
             evaluator=must_have([
                 ["indeks", "index", "pozycj", "indeksow"],
                 ["przesun", "przesuwa", "przenumer", "zmienia numer", "nowy indeks",
                  "zostają", "zostaja", "nowe atrybuty", "zmiana atrybutów",
                  "zmiana atrybutow", "slot znika", "zachowane adresy"],
                 ["for_each", "map", "po nazwie", "po kluczu"],
                 ["identyfikacj", "tożsamo", "tozsamo", "adres w stanie", "address"],
                 ["ForceNew", "wymusza wymianę", "wymusza wymiane", "zależy od atrybutu",
                  "zalezy od atrybutu", "zależnie od atrybutu", "zaleznie od atrybutu",
                  "aktualizacja w miejscu"],
             ]),
             solution=(
                 "`count` identyfikuje zasoby INDEKSEM (0, 1, 2) — po usunięciu środkowego elementu "
                 "adresy [0] i [1] ZOSTAJĄ, ale obiekt pod [1] dostaje NOWE ATRYBUTY (wartości "
                 "dawnego [2]); skoro zmieniony atrybut wymusza WYMIANĘ (ForceNew), Terraform "
                 "planuje przebudowę, a nieistniejący już slot [2] jest po prostu usuwany. Dwa "
                 "ostatnie zasoby w planie to więc wymiana [1] i usunięcie [2]. Rozwiązanie: użyć "
                 "`for_each` z MAPĄ (klucz nazwowy), bo wtedy IDENTYFIKACJA idzie po nazwie, "
                 "a usunięcie jednego elementu nie rusza pozostałych."
             ),
             expect="Zachowane [0],[1] dostają nowe atrybuty (wymiana, bo ForceNew), slot [2] znika; for_each identyfikuje po nazwie."),

        Task(key="terraform-h-zaleznosc-cykliczna", domain="terraform", difficulty=3, tags=["edge", "statyczna"],
             title="Terraform: zależność cykliczna (hard)",
             prompt=(
                 "`terraform plan` kończy się błędem o zależności cyklicznej między dwoma zasobami. "
                 "Skąd się to bierze i jak przerwać cykl?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["cykl", "cycle", "cykliczn", "pętl", "petl"],
                 ["referencj", "odwołani", "odwolan", "atrybut", "wartość z"],
                 ["rozdziel", "rozbij", "pośredni", "posredni", "oddzieln", "osobny zasob"],
                 ["depends_on", "jawn", "jawna zależność", "jawna zaleznosc", "output", "data"],
             ]),
             solution=(
                 "Cykl powstaje, gdy dwa zasoby ODWOŁUJĄ się do siebie nawzajem (atrybut jednego "
                 "jest potrzebny do utworzenia drugiego i odwrotnie) — graf zależności nie ma "
                 "wtedy porządku. Przerwanie: ROZDZIELIĆ zależność przez dodatkowy, POŚREDNI "
                 "zasób (np. osobny security group rule, osobny zasób łączący) albo wynieść "
                 "wspólną wartość do `data`/`locals` i użyć `depends_on` tylko tam, gdzie naprawdę "
                 "trzeba jawnej kolejności."
             ),
             expect="Zasoby wskazują na siebie; rozbić na pośredni zasób zamiast cyklu."),

        Task(key="terraform-v-licznik-a-for-each", domain="terraform", difficulty=4, tags=["statyczna"],
             title="Terraform: kiedy `count`, a kiedy `for_each` (very hard)",
             prompt=(
                 "Zespół używa wszędzie `count`. Wskaż sytuacje, w których to błąd, i podaj regułę "
                 "wyboru."
             ),
             max_tokens=1050,
             # F0400: zachowane adresy dostają nowe atrybuty, ostatni slot znika;
             # przebudowa sąsiadów zależy od atrybutu (ForceNew), nie jest automatyczna.
             evaluator=must_have([
                 ["for_each", "map", "zbior", "zbiór", "set"],
                 ["indeks", "index", "numer", "pozycj"],
                 ["usuni", "usuwa", "usunięcie", "reindeks", "przesun",
                  "nowe atrybuty", "zachowane adresy", "slot znika", "ostatni slot",
                  "wymian", "ForceNew"],
                 ["klucz", "nazw", "identyfik", "tożsamo", "tozsamo"],
                 ["stabiln", "niezmienn", "powtarzaln", "determinist"],
                 ["warunek", "conditional", "if", "opcjonaln", "warunkow"],
                 ["ForceNew", "zależy od atrybutu", "zalezy od atrybutu",
                  "zależnie od atrybutu", "zaleznie od atrybutu", "wymusza wymianę",
                  "wymusza wymiane", "aktualizacja w miejscu"],
             ]),
             solution=(
                 "`count` jest dobry, gdy liczba jest pochodną WARUNKU (włącz/wyłącz zasób: "
                 "`count = var.enabled ? 1 : 0`) — to warunkowe tworzenie 0 albo 1 sztuki. "
                 "Używanie `count` nad listą "
                 "jest błędem, bo tożsamość opiera się na INDEKSIE: po USUNIĘCIU elementu "
                 "zachowane adresy dostają NOWE ATRYBUTY (wartości sąsiada), ostatni slot "
                 "znika, a każda zmiana atrybutu grozi WYMIANĄ zasobu — czy będzie to "
                 "aktualizacja w miejscu czy przebudowa zależy od ATRYBUTU (np. ForceNew). "
                 "Reguła: dla kolekcji identyfikowanych po KLUCZU (nazwie) używaj `for_each` "
                 "z mapą lub zbiorem — tożsamość jest wtedy STABILNA i niezmiennicza "
                 "względem kolejności."
             ),
             expect="count do warunkowego włączania; nad listą zachowane adresy dostają nowe atrybuty (wymiana zależy od atrybutu); for_each do kolekcji o stabilnym kluczu."),

        Task(key="terraform-v-stan-zdalny-blokada", domain="terraform", difficulty=4, tags=["statyczna"],
             title="Terraform: dwie osoby, jeden stan (very hard)",
             prompt=(
                 "Dwóch inżynierów uruchamia `apply` w tej samej chwili i jeden nadpisuje zmiany "
                 "drugiego. Jak temu zapobiec w praktyce?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zdalny", "remote backend", "backend", "s3", "chmura"],
                 ["blokad", "lock", "blokada", "dynamodb", "lease"],
                 ["stan lokaln", "lokalny stan", "lokalnym pliku", "nie lokalnie", "nie trzymaj lokalnie"],
                 ["współdziel", "wspoldziel", "jeden stan", "jedno źródło", "jedno zrodlo"],
                 ["potwierdzen", "zatwierdzen", "review", "pipeline", "ci", "automat"],
             ]),
             solution=(
                 "Problem to brak współdzielonego stanu: każdy ma swój STAN LOKALNY i ostatni "
                 "zapis wygrywa. Rozwiązanie: ZDALNY backend (np. S3 + DynamoDB, Terraform Cloud) "
                 "jako JEDNO ŹRÓDŁO stanu, z BLOKADĄ (lock/lease) — drugi `apply` czeka lub "
                 "odmawia. Dodatkowo zmiany idą przez PIPELINE z REVIEW, więc `apply` nie jest "
                 "uruchamiane z laptopa."
             ),
             expect="Zdalny backend + blokada + apply w CI z review."),

        Task(key="terraform-v-sekret-w-stanie", domain="terraform", difficulty=4, tags=["statyczna"],
             title="Terraform: hasło widoczne w stanie (very hard)",
             prompt=(
                 "Hasło do bazy wygenerowane w Terraform leży jawnym tekstem w pliku stanu. "
                 "Wyjaśnij dlaczego i jak ograniczyć ekspozycję."
             ),
             max_tokens=600,
             # F0402: referencja ID/ARN (bezpieczna) to nie to samo co pobranie
             # PLAINTEXTU do zwykłego atrybutu (nadal ląduje w stanie) — stąd g6.
             evaluator=must_have([
                 ["stan", "state", "tfstate"],
                 ["jawn", "plain", "niezaszyfrowan", "niezaszyfrow", "czysty tekst", "plaintext"],
                 ["sensitive", "wrażliw", "wrazliw", "maskuje", "ukrywa", "redakcj"],
                 ["secrets manager", "vault", "ssm", "zewnętrzn", "zewnetrzn", "generuj poza",
                  "arn", "identyfikator"],
                 ["szyfrowan", "szyfrowanie", "kms", "dostęp", "dostep"],
                 ["secret_string", "secret string", "nadal w stanie", "ląduje w stanie",
                  "laduje w stanie", "zapisuje wartość w stanie", "do zwykłego atrybutu",
                  "do zwyklego atrybutu", "pobranie plaintextu", "pobranie wartości",
                  "pobranie wartosci"],
             ]),
             solution=(
                 "Plik STANU przechowuje wartości atrybutów JAWNIE — `sensitive = true` tylko "
                 "MASKUJE je w wyjściu, nie szyfruje stanu. Ograniczenie ekspozycji: generować "
                 "hasła POZA Terraformem (SECRETS MANAGER/Vault/SSM) i referencjonować tylko "
                 "IDENTYFIKATOR (ARN/nazwę) — natomiast pobranie PLAINTEXTU (`secret_string` "
                 "z data source) do zwykłego atrybutu `password` nadal ZAPISUJE wartość W STANIE; "
                 "SZYFROWAĆ backend (KMS, SSE) i ograniczać DOSTĘP do stanu jak do sekretu."
             ),
             expect="Stan trzyma jawnie; sensitive maskuje — referencjonuj ID/ARN, nie pobieraj plaintextu do atrybutu; Vault/SSM + KMS."),

        Task(key="terraform-u-migracja-stanu", domain="terraform", difficulty=5, tags=["statyczna"],
             title="Terraform: przeniesienie zasobu do modułu (ultra hard)",
             prompt=(
                 "Przenosisz zasoby do modułu. Terraform chce je zniszczyć i utworzyć od nowa. "
                 "Opisz bezpieczny proces."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["moved", "block moved", "state mv", "przenieś", "przenies"],
                 ["adres", "address", "ścieżk", "sciezk", "module."],
                 ["zaimportuj", "import", "adoptuj", "przyjmij do stanu"],
                 ["plan", "sprawdź", "sprawdz", "dry", "porównaj", "porownaj"],
                 ["backup", "kopia", "kopię stanu", "kopie stanu", "pull", "zapasow"],
                 ["zniszcz", "zniszczenia", "destroy", "uniknij", "bez przebudowy"],
             ]),
             solution=(
                 "Najpierw KOPIA stanu (backup / `terraform state pull`). Potem przenosimy adresy "
                 "bez niszczenia: blok `moved` (Terraform ≥1.1) albo `terraform state mv` ze "
                 "starego ADRESU na nowy (np. `module.x.aws_s3_bucket.b`). Gdy zasób istnieje, a "
                 "nie ma go w stanie — `terraform import`. Następnie `plan` ma pokazać ZERO zmian; "
                 "każda propozycja ZNISZCZENIA oznacza zły adres i trzeba się cofnąć, a nie "
                 "zatwierdzać. Dopiero po czystym planie robimy `apply`."
             ),
             expect="Backup → moved/state mv → import → plan bez destroy → apply."),

        Task(key="terraform-u-srodowiska-jeden-kod", domain="terraform", difficulty=5, tags=["statyczna"],
             title="Terraform: dev/prod z jednego kodu (ultra hard)",
             prompt=(
                 "Trzeba utrzymać trzy środowiska z tego samego kodu, bez rozjeżdżania się "
                 "konfiguracji. Zaprojektuj strukturę i wskaż ryzyka."
             ),
             max_tokens=700,
             # F0401: workspaces = nazwane stany W JEDNEJ konfiguracji backendu
             # (wspólne poświadczenia); osobny backend/katalog to izolacja uprawnień.
             evaluator=must_have([
                 ["moduł", "modul", "module", "wspólny kod", "wspolny kod"],
                 ["workspace", "katalog", "osobny stan", "oddzielny stan", "per środowisko", "per srodowisko"],
                 ["tfvars", "zmienn", "parametr", "wejści", "wejsci"],
                 ["stan", "state", "backendu", "backend"],
                 ["różnic", "roznic", "jeśli", "jesli", "warunk", "count", "for_each"],
                 ["dryf", "drift", "rozjazd", "plan", "niezmienn", "test"],
                 ["w ramach jednej", "w ramach jednego", "dzielą backend", "dziela backend",
                  "ten sam backend", "wspólne poświadczenia", "wspolne poswiadczenia",
                  "izolacj"],
             ]),
             solution=(
                 "Wspólny MODUŁ z parametrami (zmienne/`tfvars`) i osobne wywołanie na każde "
                 "środowisko — dzięki temu kod jest jeden, a różnice są danymi. Każde środowisko "
                 "musi mieć OSOBNY STAN: workspaces to nazwane stany W RAMACH JEDNEJ konfiguracji "
                 "backendu (wspólne poświadczenia i polityki dostępu), a osobne katalogi z własnym "
                 "backendem dają dodatkowo IZOLACJĘ uprawnień — bo wspólny stan miesza środowiska. "
                 "Różnice między środowiskami wyrażaj ZMIENNYMI, a nie kopiowaniem modułu; unikaj "
                 "rozgałęzień `if` w środku modułu. Ryzyka: DRYF między środowiskami (dev bywa "
                 "„ręcznie poprawiany”), więc `plan` w CI na każdym środowisku i okresowa kontrola "
                 "NIEZMIENNOŚCI."
             ),
             expect="Jeden moduł + tfvars; osobny STAN per środowisko (workspaces w jednym backendzie albo katalogi z izolacją); kontroluj drift."),

        Task(key="terraform-u-import-vs-generate", domain="terraform", difficulty=5, tags=["statyczna"],
             title="Terraform: istniejąca infrastruktura do kodu (ultra hard)",
             prompt=(
                 "Masz 200 ręcznie utworzonych zasobów. Trzeba je objąć Terraformem. Opisz "
                 "podejście, kolejność i pułapki."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["import", "zaimportuj", "importowanie", "import block"],
                 ["config generation", "wygeneruj konfiguracj", "generate-config-out", "ściażka", "sciezka"],
                 ["jeden zasób", "po jednym", "partiami", "inkrementaln", "stopniowo"],
                 ["plan", "dry", "porównaj", "porownaj", "zero zmian", "bez zmian"],
                 ["kopia", "backup", "stan", "pull"],
                 ["ręczn", "reczn", "atrybut", "domyśln", "domysln", "tag"],
             ]),
             solution=(
                 "Podejście INKREMENTALNE, PO JEDNYM zasobie (albo małą PARTIĄ): `import` do stanu "
                 "plus wygenerowanie konfiguracji (`-generate-config-out` w Terraform ≥1.5 albo "
                 "ręcznie). Po każdym kroku `plan` ma pokazać ZERO ZMIAN — każda różnica to "
                 "atrybut, którego konfiguracja nie odwzorowuje (domyślne wartości, TAG-i, "
                 "normalizacje), i trzeba go dopisać, zanim pójdziesz dalej. Obowiązkowa KOPIA "
                 "stanu przed startem. Pułapka: import nie tworzy kodu, tylko wpis w stanie — "
                 "zostawienie tego na później daje stan bez konfiguracji, który przy następnym "
                 "`apply` zniknie."
             ),
             expect="Import partiami + generacja konfiguracji + plan bez zmian po każdym kroku; kopia stanu."),
        Task(key="docker-u-aktualizacje-cve", domain="docker", difficulty=5, tags=["statyczna"],
             title="Docker: łatanie CVE w obrazie bazowym (ultra hard)",
             prompt=(
                 "Skaner zgłasza 40 podatności w obrazie, wszystkie w bibliotekach systemowych. "
                 "Zaprojektuj proces, który je ograniczy i utrzyma w czasie."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["obraz bazow", "bazow", "base image", "nadrzędn", "nadrzedn", "zaktualizuj baz"],
                 ["przebud", "rebuild", "na nowo zbudow", "harmonogram", "regularnie"],
                 ["pin", "digest", "sha256", "konkretn", "przypię", "przypie"],
                 ["ska", "trivy", "grype", "grype", "skaner", "pipeline", "ci"],
                 ["mniej pakietow", "minimaln", "slim", "distroless", "usuń niepotrzebn", "usun niepotrzebn"],
                 ["wyjątk", "wyjatk", "akceptacj", "ryzyk", "świadom", "swiadom", "udokument"],
             ]),
             solution=(
                 "Podatności są w BIBLIOTEKACH systemowych obrazu bazowego, więc nie naprawia ich "
                 "zmiana własnego kodu. Proces: regularnie PRZEBUDOWYWAĆ obraz na świeżym obrazie "
                 "BAZOWYM (harmonogram, nie „raz na rok”) i PIN-ować bazę do DIGEST, żeby wiedzieć, "
                 "co jest w środku. Skany (TRIVY/Grype) wbudowane w CI mają blokować merge przy "
                 "krytycznych CVE. Trzeci filar: MNIEJ PAKIETÓW — SLIM/distroless i usuwanie "
                 "niepotrzebnych zależności zmniejsza powierzchnię ataku. Nie da się zejść do zera: "
                 "dla pozostałych robi się świadomą AKCEPTACJĘ RYZYKA z udokumentowanym terminem."
             ),
             expect="Świeża baza + digest + skan w CI + mniej pakietów + świadoma akceptacja ryzyka."),
    ]

    register(zadania)
