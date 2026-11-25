"""Etap 28 — partia 2: AWS, Docker, YAML, Terraform (dziedziny z 0/0/0).

Ten sam wzorzec trudności co w partii 1: H = 4 grupy, V = 5 grup (z pułapką),
U = 6 grup (wieloetapowe, wymaga przeprowadzenia rozumowania).

Zasada doboru treści: zadania dotyczą RZECZYWISTYCH pułapek, na których ludzie
się przewracają w praktyce (uprawnienia IAM, warstwy Dockera, kotwice YAML,
stan Terraform), a nie definicji do wyrecytowania.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [

        # ══════════════════════════════════════════════════════════ AWS ══
        Task(key="aws-h-iam-polityka", domain="aws", difficulty=3, tags=["edge", "statyczna"],
             title="AWS: jawna odmowa i kolejność oceny IAM (hard)",
             prompt=(
                 "Tożsamość ma politykę zezwalającą na `s3:*`. Dołączono do niej drugi "
                 "mechanizm, który dopuszcza wyłącznie `s3:GetObject`, a na poziomie "
                 "całej organizacji obowiązuje zakaz usuwania obiektów.\n"
                 "Czy `s3:DeleteObject` się powiedzie? Uzasadnij, wymieniając warstwy "
                 "i nazywając je po imieniu."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["nie powiedzie", "nie uda", "odmow", "zabronion", "blok"],
                 ["permissions boundar", "granica uprawnie", "granica uprawnien"],
                 ["scp", "service control polic", "polityka organizacji", "organizacji"],
                 ["jawna odmowa", "explicit deny", "deny ma priorytet", "deny wygrywa"],
             ]),
             solution=(
                 'NIE. Działają trzy warstwy: (1) polityka tożsamości zezwala, ale '
                 '(2) permissions boundary dopuszcza TYLKO `s3:GetObject`, więc Delete '
                 'wypada poza granicę — a (3) SCP dodatkowo daje jawną odmowę, która ma '
                 'najwyższy priorytet. Wynik: dostęp zabroniony (jawna odmowa wygrywa '
                 'z każdym zezwoleniem).'
             ),
             expect="Nie — boundary nie dopuszcza Delete, a jawna odmowa SCP ma pierwszeństwo."),

        Task(key="aws-v-s3-spójność", domain="aws", difficulty=4, tags=["statyczna"],
             title="AWS: spójność listowania S3 (very hard)",
             prompt=(
                 "Po `PUT` obiektu do S3 aplikacja od razu robi `LIST` i nie widzi "
                 "nowego obiektu. Właściciel mówi: „S3 jest strongly consistent, więc "
                 "to niemożliwe”.\n"
                 "a) Co jest prawdą o spójności S3?\n"
                 "b) Podaj dwie przyczyny, które NIE są spójnością.\n"
                 "c) Jak sprawdzić obiekt bez listowania?"
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["strongly consistent", "silna spójność", "silna spojnosc", "od 2020", "read-after-write"],
                 ["uprawnien", "polityk", "iam", "permission"],
                 ["prefiks", "katalog", "właściw", "wlasciw", "klucz", "s3://"],
                 ["replication", "replikacj", "inny region"],
                 ["head", "getobject", "head_object", "headobject"],
             ]),
             solution=(
                 'a) Od grudnia 2020 S3 ma strong read-after-write consistency dla '
                 'nowych PUT i LIST — właściciel ma rację co do modelu.\n'
                 'b) Najczęstsze przyczyny: (1) `LIST` patrzy na inny prefiks/klucz '
                 'niż `PUT` (literówka, brakujący ukośnik), (2) brak uprawnienia '
                 '`s3:ListBucket` (lista zwraca pusty wynik bez błędu — częsta pułapka), '
                 '(3) `PUT` poszedł do innego bucketu/regionu albo przez replikację.\n'
                 'c) `HeadObject` / `GetObject` na dokładny klucz — oba są strongly '
                 'consistent i nie wymagają ListBucket.'
             ),
             expect="S3 jest strongly consistent; sprawdź prefiks, ListBucket, region; użyj HeadObject."),

        Task(key="aws-u-lambda-cold-start", domain="aws", difficulty=5, tags=["statyczna"],
             title="AWS: Lambda w VPC i cold start (ultra hard)",
             prompt=(
                 "Funkcja Lambda w prywatnych podsieciach VPC ma czasy odpowiedzi: "
                 "pierwsze wywołanie 9 s, kolejne 60 ms. Funkcja łączy się z bazą RDS "
                 "w tej samej VPC przez nazwę DNS.\n"
                 "a) Dlaczego pierwsze wywołanie jest tak wolne — podaj mechanizm.\n"
                 "b) Co się dzieje przy każdym nowym „zimnym” środowisku?\n"
                 "c) Jakie dwie zmiany to naprawiają?\n"
                 "d) Dlaczego zwiększenie pamięci pomaga?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["elastic network interface", "interfejs sieciow", "eni w vpc"],
                 ["hyperplane", "zarządzan", "zarzadzan", "przydział", "atach", "przyłącz", "przylacz"],
                 ["provisioned concurrency", "wstępnie", "wstepnie", "gotow"],
                 ["rds proxy", "proxy", "pula", "pool", "połączeni", "polaczeni"],
                 ["warm", "ciepł", "ciepl", "utrzymuj", "reuse"],
                 ["pamięć proporcjonalnie", "pamiec proporcjonalnie", "cpu", "vCPU", "więcej cpu", "wiecej cpu"],
             ]),
             solution=(
                 'a) Historycznie ENI (interfejs sieciowy w VPC) był tworzony przy '
                 'każdym zimnym środowisku — to trwało sekundy. Dziś AWS używa Hyperplane, '
                 'ale nadal pierwsze wywołanie płaci za inicjalizację środowiska i '
                 'połączenia (TLS do RDS).\n'
                 'b) Każde nowe „zimne” środowisko powtarza ten koszt — stąd skoki 9 s '
                 'przy skalowaniu, bo równoległe wywołania tworzą nowe instancje.\n'
                 'c) (1) Provisioned Concurrency / utrzymywanie ciepłych środowisk, '
                 '(2) RDS Proxy — pula połączeń, żeby Lambda nie otwierała nowego '
                 'połączenia do bazy przy każdym zimnym starcie.\n'
                 'd) W Lambdzie pamięć jest sprzężona z CPU proporcjonalnie — więcej '
                 'pamięci = więcej vCPU = szybsza inicjalizacja i szybsze połączenie.'
             ),
             expect="ENI/Hyperplane + inicjalizacja połączeń; Provisioned Concurrency + RDS Proxy; pamięć=CPU."),

        # ══════════════════════════════════════════════════════════ DOCKER ══
        Task(key="docker-h-warstwy-cache", domain="docker", difficulty=3, tags=["edge", "statyczna"],
             title="Docker: unieważnianie cache warstw (hard)",
             prompt=(
                 "W Dockerfile skopiowanie całego kontekstu następuje wcześniej niż "
                 "instalacja pakietów. Efekt: każda, nawet drobna, zmiana w kodzie "
                 "powoduje ponowną instalację pakietów. Wyjaśnij mechanizm i podaj, "
                 "co zrobić inaczej."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["warstwa", "warstwie", "layer"],
                 ["unieważni", "uniewazni", "invalidat", "przestaje pasować", "przestaje pasowac", "przebudow"],
                 ["requirements.txt", "requirements"],
                 ["najpierw", "przed", "kolejność", "kolejnosc", "na końcu", "na koncu"],
             ]),
             solution=(
                 'Każda instrukcja tworzy warstwę, a zmiana zawartości unieważnia TĘ '
                 'warstwę i wszystkie po niej. `COPY . .` zmienia się przy każdej edycji '
                 'źródeł, więc warstwa `RUN pip install` po nim też jest przebudowywana. '
                 'Poprawna kolejność: najpierw `COPY requirements.txt .`, potem '
                 '`RUN pip install -r requirements.txt`, a `COPY . .` NA KOŃCU.'
             ),
             expect="COPY źródeł unieważnia kolejne warstwy; requirements przed COPY . ."),

        Task(key="docker-v-user-root", domain="docker", difficulty=4, tags=["statyczna"],
             title="Docker: proces jako root i jego skutki (very hard)",
             prompt=(
                 "Kontener działa domyślnie jako root. Zespół dodaje `USER app` na końcu "
                 "Dockerfile'a. Aplikacja przestaje działać, bo nie może zapisać do "
                 "`/app/cache`.\n"
                 "a) Dlaczego katalog nie jest zapisywalny?\n"
                 "b) Co trzeba zmienić — w jakiej kolejności?\n"
                 "c) Czy `USER app` sam w sobie zwiększa bezpieczeństwo? Uzasadnij."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["właściciel", "wlasciciel", "owner", "chown"],
                 ["root", "uid 0", "uprawnien"],
                 ["chown", "przed", "przed user", "wcześniej", "wczesniej"],
                 ["tak", "zmniejsza", "ogranicza", "least privilege", "mniejsze szkody"],
                 ["capabilities", "cap_add", "uprawnienia jądra", "uprawnienia jadra", "root w kontenerze"],
             ]),
             solution=(
                 'a) Katalog `/app/cache` należy do roota (utworzony przez COPY/RUN jako '
                 'root), a `USER app` zmienia użytkownika procesu — app nie ma prawa zapisu.\n'
                 'b) Trzeba `chown -R app /app/cache` (albo `COPY --chown=app`) PRZED '
                 'instrukcją `USER app`, bo po przełączeniu użytkownika nie masz już praw '
                 'do zmiany właściciela.\n'
                 'c) Tak, ale nie jest to pełne bezpieczeństwo: ogranicza szkody (least '
                 'privilege) — proces bez roota nie może np. zamontować ani zmienić '
                 'plików systemowych. Nadal jednak kontener dzieli jądro z hostem, a '
                 'uprawnienia jądra (capabilities) mogą być szerokie — dlatego stosuje '
                 'się też `--cap-drop`, `read-only` i user namespaces.'
             ),
             expect="Katalog roota; chown przed USER; USER zmniejsza szkody, ale nie izoluje od jądra."),

        Task(key="docker-u-multiarch", domain="docker", difficulty=5, tags=["statyczna"],
             title="Docker: obraz multi-arch i emulacja (ultra hard)",
             prompt=(
                 "Obraz zbudowany na Macu M3 (arm64) działa lokalnie, ale na serwerze "
                 "x86_64 kończy się `exec format error`. Zespół dodaje `--platform=linux/amd64` "
                 "przy budowaniu i obraz działa, ale jest 3× wolniejszy.\n"
                 "a) Skąd `exec format error`?\n"
                 "b) Dlaczego obraz z `--platform` jest wolny na serwerze?\n"
                 "c) Jak zbudować obraz natywny dla obu architektur?\n"
                 "d) Jak sprawdzić architekturę obrazu bez uruchamiania?"
             ),
             max_tokens=1300,
             evaluator=must_have([
                 ["architektur", "arch", "arm64", "aarch64", "x86"],
                 ["emulacj", "qemu", "binfmt", "tłumacz", "tlumacz"],
                 ["buildx", "manifest", "multi-arch", "multiarch"],
                 ["buildx build", "manifest list", "manifest", "osobny build", "dla każdej architektur"],
                 ["inspect", "manifest inspect", "docker inspect", "skopeo"],
                 ["format", "elf", "binar", "nie pasuje", "zły format", "zly format"],
             ]),
             solution=(
                 'a) `exec format error` = binarny format pliku (ELF) nie pasuje do '
                 'architektury jądra — obraz arm64 na maszynie x86_64.\n'
                 'b) Bo `--platform=linux/amd64` na Macu M3 buduje przez EMULACJĘ (QEMU/'
                 'binfmt) — tak zbudowany obraz zawiera binaria amd64, ale zbudowane '
                 'wolniej i czasem z innym runtime; wolne jest budowanie, a nie '
                 'uruchomienie… chyba że obraz odpala emulację także w runtime.\n'
                 'c) `docker buildx build --platform linux/amd64,linux/arm64 -t ... --push` '
                 '— powstaje manifest list (multi-arch), a klient pobiera właściwą wersję.\n'
                 'd) `docker manifest inspect obraz | grep architecture` albo '
                 '`docker image inspect --format "{{.Architecture}}"`, albo `skopeo inspect`.'
             ),
             expect="Różna architektura binariów; buildx multi-arch z manifest list; inspect/skopeo."),

        # ══════════════════════════════════════════════════════════ YAML ══
        Task(key="yaml-h-norweski", domain="yaml", difficulty=3, tags=["edge", "statyczna"],
             title="YAML: pułapka `no` i skalarów logicznych (hard)",
             prompt=(
                 "Plik YAML ma wpis `kraj: NO` (kod Norwegii). Po wczytaniu w Pythonie "
                 "`yaml.safe_load` pole ma wartość `False`, a nie `\"NO\"`.\n"
                 "Wyjaśnij, dlaczego, i podaj dwa sposoby zapisania, żeby zostało napisem."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["boolean", "bool", "logicz", "prawda/fałsz", "prawda/falsz"],
                 ["1.1", "yaml 1.1", "specyfikacj", "starsz"],
                 ["cudzysłów", "cudzyslow", "quote"],
                 # "on" USUNIĘTE: angielski przyimek obecny w niemal każdym
                 # zdaniu („zależy od kontekstu i od wymagań” — 3/8 próbek).
                 # "on" USUNIĘTE w B.2n. "no"/"off"/"yes" USUNIĘTE w B.2q:
                 # to 2-3-literowe tokeny, a dopasowanie nie ma granic wyrazu —
                 # "no" trafiało w „norm**alnie**”, „**no**tacja”, „tech**no**logia”.
                 # Zostaje to, co zadanie NAPRAWDĘ bada: że `NO` jest czytane
                 # jako wartość logiczna, a nie napis.
                 ["wartość false", "wartosc false", "false", "boolean", "logicz", "!!str"],
             ]),
             solution=(
                 'W YAML 1.1 (którego używa m.in. PyYAML) `no`, `yes`, `on`, `off`, `y`, '
                 '`n` są interpretowane jako BOOLEAN — `NO` to `False`. Żeby zachować '
                 'napis: (1) ująć w cudzysłowy — `kraj: "NO"` (albo `\'NO\'`), (2) użyć '
                 'jawnego tagu `!!str NO`. Uwaga: parser zgodny z YAML 1.2 (np. nowszy '
                 'Ruamel) traktuje `NO` jako napis — to źródło niezgodności między '
                 'narzędziami.'
             ),
             expect="YAML 1.1 traktuje NO jako boolean; cudzysłowy albo !!str."),

        Task(key="yaml-v-kotwice-merge", domain="yaml", difficulty=4, tags=["statyczna"],
             title="YAML: kotwice, aliasy i merge key (very hard)",
             prompt=(
                 "Dokument:\n"
                 "`defaults: &d {timeout: 30, retries: 3}`\n"
                 "`prod: {<<: *d, timeout: 60}`\n"
                 "a) Ile wynosi liczba ponowień w `prod`?\n"
                 "b) Ile wynosi limit czasu w `prod` i dlaczego właśnie tyle?\n"
                 "c) Czym różni się `&` od `*` w tym dokumencie?\n"
                 "d) Co się dzieje, gdy scalasz dwie mapy z tym samym kluczem?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["retries: 3", "retries = 3", "retries 3", "trzy próby", "trzy proby"],
                 ["timeout: 60", "timeout 60", "sześćdziesiąt", "szescdziesiat"],
                 ["nadpis", "wygrywa", "ma priorytet", "przesłania", "przeslania"],
                 ["kotwic", "kotwica", "definiuje", "definiuj"],
                 ["alias", "referencj", "odwołuj", "odwoluj"],
             ]),
             solution=(
                 'a) `retries: 3` — pochodzi z mapy `defaults` przez `<<: *d`.\n'
                 'b) `timeout: 60` — klucz podany wprost w `prod` wygrywa z wartością '
                 'ze scalanej mapy (merge nie nadpisuje istniejących kluczy).\n'
                 'c) Kotwica (`&d`) DEFINIUJE wartość i nadaje jej nazwę; alias (`*d`) '
                 'to odwołanie do tej definicji (referencja, nie kopia w tekście).\n'
                 'd) Przy scalaniu klucz z mapy WYRAŹNEJ ma priorytet nad kluczem '
                 'ze scalanej. Przy `<<: [*a, *b]` pierwsza mapa ma pierwszeństwo nad późniejszą. '
                 'Powtarzane klucze `<<` są nieprzenośne: mapy YAML wymagają unikalnych kluczy, '
                 'a zachowanie zależy od parsera.'
             ),
             expect="retries=3, timeout=60 (jawny wygrywa); kotwica definiuje, alias referuje."),

        Task(key="yaml-u-kotwica-nie-kopiuje", domain="yaml", difficulty=5, tags=["statyczna"],
             title="YAML: alias to referencja, nie kopia (ultra hard)",
             prompt=(
                 "Wczytujesz YAML:\n"
                 "`a: &x {lista: [1, 2]}`\n"
                 "`b: *x`\n"
                 "Potem w Pythonie robisz `data['b']['lista'].append(3)`.\n"
                 "a) Co pokaże `data['a']['lista']`? Wyjaśnij mechanizm.\n"
                 "b) Dlaczego YAML nazywa to „aliasem”, a nie „kopią”?\n"
                 "c) Jak uzyskać niezależną kopię?\n"
                 "d) Jaki to problem przy serializacji z powrotem do YAML i jak go wykryć?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["ta sam", "ten sam obiekt", "współdzielon", "wspoldzielon", "referencj"],
                 ["[1, 2, 3]", "1, 2, 3", "trójk", "trojka", "zmutowan", "się zmieni", "sie zmieni"],
                 ["alias", "odwołani", "odwolani", "referencj", "wskazuj"],
                 ["deepcopy", "deep copy", "głębok", "glebok", "kopiuj"],
                 ["anchor", "kotwic", "&id", "ponownie użyje", "ponownie uzyje"],
                 ["id(", "sprawdź tożsamość", "sprawdz tozsamosc", "ten sam id", "ten sam obiekt",
                 "ta sama referencja", "operator is", "funkcja id"],
             ]),
             solution=(
                 'a) `data["a"]["lista"]` pokaże `[1, 2, 3]` — alias `*x` NIE kopiuje '
                 'obiektu, tylko wstawia referencję do tego samego obiektu w pamięci, '
                 'więc mutacja przez `b` jest widoczna przez `a`.\n'
                 'b) Bo `*x` to odwołanie do węzła zdefiniowanego przez kotwicę — model '
                 'grafu, nie kopiowanie tekstu (wyjątek: parsery z opcją „merge” kopiują).\n'
                 'c) `copy.deepcopy(data["b"])` albo wczytać z `yaml.load(..., )` z '
                 'parametrem wyłączającym aliasy — najprościej deepcopy.\n'
                 'd) Serializacja z powrotem użyje tej samej kotwicy (`&id001`) dla obu '
                 'wystąpień — wynikowy plik będzie miał alias tam, gdzie myślałeś, że są '
                 'dwie niezależne mapy. Wykryć: porównać `id(a["lista"]) == id(b["lista"])` '
                 'albo sprawdzić, czy w wyniku jest `*id`.'
             ),
             expect="Alias = referencja (mutacja widoczna w obu); deepcopy; serializacja doda kotwicę."),

        # ═════════════════════════════════════════════════════════ TERRAFORM ══
        Task(key="terraform-h-stan", domain="terraform", difficulty=3, tags=["edge", "statyczna"],
             title="Terraform: rola pliku stanu (hard)",
             prompt=(
                 "Dwa zespoły pracują na tym samym kodzie Terraform, każdy trzyma stan "
                 "lokalnie. Zespół A utworzył instancję, zespół B jej nie widzi i tworzy "
                 "drugą. Wyjaśnij rolę stanu i podaj rozwiązanie."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["stan", "state", "terraform.tfstate"],
                 ["mapowanie", "odwzorow", "wiąże", "wiaze", "przypisuje", "zasób do"],
                 ["zdaln", "remote", "backend", "s3", "lock"],
                 ["blokad", "lock", "konflikt", "wyścig", "wyscig"],
             ]),
             solution=(
                 'Stan (`terraform.tfstate`) to MAPOWANIE zasobów z kodu na rzeczywiste '
                 'obiekty w chmurze + ich atrybuty. Bez wspólnego stanu każdy zespół ma '
                 'własne mapowanie, więc B nie wie o instancji A i tworzy duplikat. '
                 'Rozwiązanie: zdalny backend (S3 + DynamoDB do blokad albo Terraform Cloud) '
                 '— wspólny stan i blokada, która zapobiega równoczesnym zmianom.'
             ),
             expect="Stan = mapowanie kod→rzeczywistość; zdalny backend z blokadą."),

        Task(key="terraform-v-import-drift", domain="terraform", difficulty=4, tags=["statyczna"],
             title="Terraform: import a drift (very hard)",
             prompt=(
                 "Zasób powstał ręcznie w konsoli AWS. Chcesz go objąć Terraformem.\n"
                 "a) Jak to zrobić (nazwa komendy)?\n"
                 "b) Co stanie się przy `apply` zaraz po imporcie, jeśli konfiguracja "
                 "różni się od rzeczywistości?\n"
                 "c) Czym jest drift i jak go wykryć?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["import", "terraform import"],
                 ["plan", "zaplanuj", "różnic", "roznic", "zmian"],
                 ["odtworzy", "zmieni", "przywróci", "przywroci", "nadpisze", "usunie"],
                 ["drift", "rozjazd", "odchyleni"],
                 ["plan", "-detailed-exitcode", "refresh", "wykry"],
             ]),
             solution=(
                 'a) `terraform import <adres> <id>` (albo blok `import` w kodzie).\n'
                 'b) Import tylko DODAJE zasób do stanu — nie tworzy konfiguracji. Jeśli '
                 'kod nie odpowiada rzeczywistości, `terraform plan` pokaże różnice, a '
                 '`apply` je WYRÓWNA: zmieni lub ODTWORZY zasób zgodnie z kodem '
                 '(potencjalnie niszcząc ręczne ustawienia).\n'
                 'c) Drift to rozjazd między stanem a rzeczywistością (ktoś zmienił coś '
                 'poza Terraformem). Wykrycie: `terraform plan` (odświeża stan), '
                 '`-detailed-exitcode` w CI (kod 2 = są zmiany), regularny `refresh`.'
             ),
             expect="terraform import; plan pokaże różnice, apply wyrówna; drift wykrywa plan/refresh."),

        Task(key="terraform-u-for-each-pulapka", domain="terraform", difficulty=5, tags=["statyczna"],
             title="Terraform: for_each vs count przy usuwaniu (ultra hard)",
             prompt=(
                 "Masz trzy instancje utworzone pętlą po pozycji na liście nazw. "
                 "Usuwasz środkową nazwę z listy.\n"
                 "a) Co narzędzie zrobi i dlaczego to groźne?\n"
                 "b) Jak pętla po KLUCZU rozwiązuje problem?\n"
                 "c) Co się dzieje, gdy klucz zmieni wartość?\n"
                 "d) Kiedy pętla po pozycji jest mimo to lepsza?"
             ),
             max_tokens=800,
             # F0400: adresy [0],[1] ZOSTAJĄ (dostają nowe atrybuty), slot [2] znika;
             # aktualizacja czy wymiana zależy od atrybutu (ForceNew) — instancje
             # nie 'wędrują' między adresami ani nie przebudowują się automatycznie.
             evaluator=must_have([
                 ["przebuduj", "odtworzy", "zrekonstruuje", "usuwa i tworzy", "indeks", "wymian"],
                 ["przesunięci", "przesunieci", "przenumerow", "zmiana indeksu", "przesuwa",
                  "zostają", "zostaja", "nowe atrybuty", "slot znika", "[2] znika",
                  "ostatni slot", "zachowane adresy"],
                 ["for_each", "mapy", "mapę", "mape"],
                 ["usuń", "usun", "nowy zasób", "tworzy now", "destroy i create", "zniszcz"],
                 ["tożsamoś", "tozsamosc", "identyfikatorem", "zmiana klucza"],
                 ["kolekcj", "nieuporządkowan", "nieuporzadkowan", "set", "warunkow", "0 lub 1", "włącz/wyłącz"],
                 ["ForceNew", "zależy od atrybutu", "zalezy od atrybutu", "zależnie od atrybutu",
                  "zaleznie od atrybutu", "wymusza wymianę", "wymusza wymiane",
                  "aktualizacja w miejscu", "update in place"],
             ]),
             solution=(
                 'a) `count` wiąże zasoby z INDEKSEM. Po usunięciu środkowej nazwy adresy '
                 '[0] i [1] ZOSTAJĄ zadeklarowane, a slot [2] ZNIKA (jego zasób jest '
                 'usuwany); obiekt pod [1] dostaje NOWE ATRYBUTY (wartości dawnego [2]), '
                 'a czy to będzie aktualizacja w miejscu czy WYMIANA (destroy+create) '
                 'zależy od ATRYBUTU (np. ForceNew) — groźne dla danych i ruchu, bo '
                 'usuwany jest zły zasób.\n'
                 'b) `for_each` wiąże zasób z KLUCZEM (np. nazwą), nie z pozycją — '
                 'usunięcie jednego elementu usuwa tylko jego, reszta zostaje nietknięta.\n'
                 'c) Zmiana klucza = usunięcie starego zasobu i utworzenie nowego '
                 '(klucz JEST tożsamością).\n'
                 'd) `count` jest lepszy dla zasobów „0 albo 1” (warunkowe włączanie) '
                 'i dla nieuporządkowanych zbiorów o równej konfiguracji, gdzie kolejność '
                 'nie ma znaczenia.'
             ),
             expect="count: zachowane adresy dostają nowe atrybuty, ostatni slot znika (wymiana zależy od atrybutu); for_each wiąże klucz; count dla 0/1."),
    ]

    register(zadania)
