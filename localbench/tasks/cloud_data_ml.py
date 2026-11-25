"""Azure, GCP, gRPC, OLAP/hurtownia danych, ML i NuGet — ocena statyczna.

ADNOTACJA: brak SDK/klastra w środowisku, więc odpowiedzi są oceniane przez analizę
kluczowych elementów (komendy, nazwy usług, konstrukcje kodu). Zadania mają tag "statyczna".
"""
from __future__ import annotations

from ..static_eval import must_have
from . import Task, register

STATIC = ["statyczna"]



def _gcp_storage_upload(text: str, _reference: str = '') -> tuple[float, str]:
    """Rozpoznaje typowe polecenia uploadu i uprawnienie; nie uruchamia CLI."""
    import re
    import shlex
    from ..util import fold_diacritics

    body = fold_diacritics((text or '').lower()).replace('\\\n', ' ')
    # Białe listy opcji ułatwiają oddzielenie ich wartości od źródła/celu.
    # Nieznana opcja bez '=' daje niejednoznaczny wynik, nie udajemy parsera CLI.
    boolean_flags = {'--recursive', '-r', '-R', '--no-clobber', '-n', '--quiet', '-q',
                     '--continue-on-error', '-c', '--all-versions', '--print-created-message', '-v'}
    boolean_flags = {flag.lower() for flag in boolean_flags}
    value_flags = {'--project', '--impersonate-service-account', '--account', '--billing-project',
                   '--content-type', '--content-language', '--content-encoding', '--cache-control',
                   '--content-disposition', '--custom-metadata', '--storage-class', '--manifest-path',
                   '--if-generation-match', '--verbosity', '--format'}
    cmd = False
    for match in re.finditer(r'\bgcloud\s+storage\s+cp\b', body):
        raw = re.split(r'[`\n]', body[match.start():], maxsplit=1)[0]
        try:
            lexer = shlex.shlex(raw, posix=True, punctuation_chars=';&|')
            lexer.whitespace_split = True
            tokens = list(lexer)
        except ValueError:
            continue
        stop = next((i for i, token in enumerate(tokens) if token and all(c in ';&|' for c in token)), len(tokens))
        tokens = tokens[:stop]
        args, i, options_end, malformed = [], 3, False, False
        while i < len(tokens):
            token = tokens[i]
            if token == '--' and not options_end:
                options_end = True
            elif not options_end and token.startswith('-') and token != '-':
                key, eq, value = token.partition('=')
                if eq:
                    if key not in value_flags or not value:
                        malformed = True
                        break
                elif key in value_flags:
                    if i + 1 >= len(tokens) or tokens[i + 1].startswith('-'):
                        malformed = True
                        break
                    i += 1
                elif key not in boolean_flags:
                    malformed = True
                    break
            else:
                args.append(token)
            i += 1
        if (not malformed and len(args) >= 2
                and re.fullmatch(r'gs://[^/\s]+(?:/[^\s]*)?', args[-1])
                and all(not re.match(r'(?!file://)[a-z][a-z0-9+.-]*://', arg) for arg in args[:-1])):
            cmd = True
            break
    permission = False
    for match in re.finditer(r'(?<![\w.])(?:roles/)?storage\.(?:objects\.create|objectcreator|objectadmin|admin)\b', body):
        before = body[max(0, match.start()-30):match.start()]
        after = body[match.end():match.end()+40]
        if (not re.search(r'\b(?:nie|bez|not|without|nie\s+(?:jest|sa)\s+(?:potrzebn\w*|wymagan\w*))\s*$', before)
                and not re.match(r'\s+(?:nie\s+(?:jest|sa)\s+(?:wymagan|potrzebn)|is\s+not\s+required)', after)):
            permission = True
            break
    if cmd and permission:
        return 1.0, 'polecenie uploadu i uprawnienie tworzenia obiektu'
    return (0.5 if cmd or permission else 0.0), 'wymagane polecenie uploadu gcloud i uprawnienie tworzenia obiektu'


def _gcp_bucket_iam(text: str, _reference: str = '') -> tuple[float, str]:
    """Wiąże bucket, użytkownika i rolę z tym samym poleceniem (nie wykonuje CLI)."""
    import re
    import shlex
    body = (text or '').replace('\\\n', ' ')
    for line in body.splitlines():
        match = re.search(r'\bgcloud\s+storage\s+buckets\s+add-iam-policy-binding\b', line, re.I)
        if not match:
            continue
        try:
            command = line[match.start():].split('`', 1)[0]
            lexer = shlex.shlex(command, posix=True, punctuation_chars=';&|')
            lexer.whitespace_split = True
            tokens = list(lexer)
        except ValueError:
            continue
        stop = next((i for i, t in enumerate(tokens) if t and all(c in ';&|' for c in t)), len(tokens))
        tokens = tokens[:stop]
        if len(tokens) < 5 or not re.fullmatch(r'gs://[^/\s]+/?', tokens[4], re.I):
            continue
        opts = {}
        i = 5
        while i < len(tokens):
            t = tokens[i]
            if t.startswith('--') and '=' in t:
                key, value = t.split('=', 1)
                opts.setdefault(key.lower(), []).append(value)
            elif t.lower() in ('--role', '--member') and i + 1 < len(tokens):
                opts.setdefault(t.lower(), []).append(tokens[i + 1])
                i += 1
            i += 1
        role = opts.get('--role', [])
        member = opts.get('--member', [])
        if (len(role) == len(member) == 1 and role[0].lower() == 'roles/storage.objectviewer'
                and re.fullmatch(r'user:[^\s:]+', member[0], re.I)):
            return 1.0, 'wiązanie roli Object Viewer dla użytkownika na buckecie'
    return 0.0, 'wymagane bucketowe wiązanie gcloud z użytkownikiem i rolą Object Viewer w tym samym poleceniu'


def _gcp_public_revoke(text: str, _reference: str = '') -> tuple[float, str]:
    import re
    import shlex
    from ..util import fold_diacritics

    body = fold_diacritics((text or '').lower()).replace('\\\n', ' ')
    identity = bool(re.search(r'\b(?:allusers|allauthenticatedusers)\b', body))
    permission = any(x in body for x in ('storage.objectviewer', 'storage.objects.get', 'odczyt obiekt'))
    # Komenda jest dowodem cofnięcia tylko gdy usuwa publiczne wiązanie
    # na buckecie i wskazuje tę samą rolę. Pozostała proza nie naprawia
    # błędnych flag polecenia.
    commands = re.compile(r'\bgcloud\s+storage\s+buckets\s+remove-iam-policy-binding\b')
    matches = list(commands.finditer(body))
    valid_command = False
    for match in matches:
        command = re.split(r'[`\n]', body[match.start():], maxsplit=1)[0]
        try:
            lexer = shlex.shlex(command, posix=True, punctuation_chars=';&|')
            lexer.whitespace_split = True
            tokens = list(lexer)
        except ValueError:
            continue
        stop = next((i for i, token in enumerate(tokens) if token and all(c in ';&|' for c in token)), len(tokens))
        tokens = tokens[:stop]
        if len(tokens) < 5 or not re.fullmatch(r'gs://[^/\s]+/?', tokens[4]):
            continue
        options = {}
        i = 5
        while i < len(tokens):
            token = tokens[i]
            if token.startswith('--') and '=' in token:
                key, value = token.split('=', 1)
                options.setdefault(key, []).append(value)
            elif token in ('--role', '--member') and i + 1 < len(tokens):
                options.setdefault(token, []).append(tokens[i + 1])
                i += 1
            i += 1
        if (options.get('--member') in (['allusers'], ['allauthenticatedusers'])
                and options.get('--role') == ['roles/storage.objectviewer']):
            valid_command = True
            break
    if matches:
        revoke = valid_command
    else:
        actions = re.finditer(r'\b(?:usun\s+(?:wiazani\w*|uprawnien\w*|rol\w*|publiczn\w*)|cofnij\b|cofniecie\b)', body)
        revoke = any(not re.search(r'\b(?:nie|bez|nie\s+nalezy)\s*$', body[max(0, action.start()-30):action.start()])
                     for action in actions)
    if identity and permission and revoke:
        return 1.0, 'tożsamość, odczyt i cofnięcie'
    return (0.5 if identity or permission or revoke else 0.0), 'brak tożsamości, uprawnienia odczytu lub cofnięcia'

def _etl_elt_eval(text: str, _reference: str = "") -> tuple[float, str]:
    """Rozróżnia kolejność transformacji i ładowania w obu opisach."""
    import re
    from ..util import fold_diacritics
    body = fold_diacritics((text or "").lower())
    labels = list(re.finditer(r"\b(etl|elt)\b", body))
    segments = {}
    for i, label in enumerate(labels):
        end = labels[i + 1].start() if i + 1 < len(labels) else len(body)
        segments[label.group()] = body[label.end():end]
    def order(part: str, transform_first: bool) -> bool:
        transform = re.search(r"transform|przeksztalc|obrobk|czyszcz|przetwarz", part)
        load = re.search(r"ladow|laduj|zaladow|trafiaj", part)
        return bool(transform and load and ((transform.start() < load.start()) == transform_first))
    etl = order(segments.get("etl", ""), True)
    elt = order(segments.get("elt", ""), False)
    cloud = any(x in body for x in ("skalow", "elastyczn", "moc obliczeni", "tani", "niedrog"))
    return (int(etl) + int(elt) + int(cloud)) / 3, f"ETL={etl} | ELT={elt} | chmura={cloud}"


def _azure_upload_eval() -> "callable":
    """Bramka dla `azure-blob-upload`: polecenie musi BYĆ poleceniem Azure CLI.

    Zmierzone: grupy oparte o podciągi przechodziły odpowiedź, która podaje
    `az storage blob-upload` (myślnik — taka komenda nie istnieje, poprawna ma
    spację), a do tego używa `--source` i `--destination`, których to polecenie
    nie ma. Taka odpowiedź dostawała 0,67, czyli DOKŁADNIE próg zaliczenia.

    Podciągi tego nie odróżnią, bo `az storage blob upload` trafia też
    w `blob-upload`. Dlatego parsujemy pierwszą linię polecenia: bierzemy stertę
    flag `--x` i wykrywamy znane błędne flagi; nie rozstrzygamy poprawności pozostałych.
    """
    import re as _re

    from ..static_eval import _norm

    # Odmowa tylko dla znanych niepoprawnych opcji: lista wszystkich opcji
    # CLI zmienia się między wersjami i nie jest wiarygodną białą listą.
    BLEDNE = {"--source", "--destination", "--blob", "--account", "--key",
              "--local-path", "--path", "--file-path", "--dest"}

    def _ewaluacja(text: str, _r: str = "") -> tuple[float, str]:  # `_r` = referencja, nieużywana
        surowy = (text or "").lower()
        tresc = _norm(surowy)
        if any(w in tresc for w in ("nie wiem", "nie mam pewnosci", "trudno powiedziec")):
            return 0.0, "odpowiedz deklaruje brak odpowiedzi"

        # 1) czasownik: `az storage blob upload` (spacja), NIE `blob-upload`
        if _re.search(r"az\s+storage\s+blob\s+upload\b", surowy):
            polecenie_ok = True
            przyczyna = ""
        elif "az storage blob-upload" in surowy or "az storage blobupload" in surowy:
            return 0.0, "komenda `az storage blob-upload` nie istnieje (poprawnie: `blob upload`)"
        else:
            polecenie_ok = False
            przyczyna = "brak `az storage blob upload`"

        # 1b) F0076: deklarowane uwierzytelnianie Entra ID BEZ `--auth-mode login`
        # w poleceniu to fałszywy opis mechanizmu — domyślny tryb CLI to `key`,
        # więc samo `az login` danych nie uwierzytelni. Historyczna referencja
        # („poświadczenia z `--connection-string`, `--sas-token` albo po `az login`
        # (uwierzytelnianie Entra ID)”) pada. Wąsko: tylko słowo `entra`, bo gołe
        # „uwierzytelnianie po az login” przechodzi (HEAD-test, przypadek B).
        # Wyjątek: `--account-key` — jedyna różnica merytoryczna wobec odpowiedzi A
        # z HEAD-testu; klucz działa bez `--auth-mode login`.
        if polecenie_ok and "entra" in tresc \
                and not _re.search(r"auth-mode\s+login", surowy) \
                and "--account-key" not in surowy:
            return 0.0, ("opisane uwierzytelnianie Entra ID wymaga `--auth-mode login` "
                         "w poleceniu (domyślnie CLI używa klucza konta)")

        # 2) flagi. Porównujemy NAZWĘ bez `--`, bo odpowiedzi podają też
        # `--container <container-name>` — przy dopasowaniu całego tokenu
        # `--container-name` z metatekstu udawało prawdziwą flagę.
        nazwy = {f.lstrip("-") for f in _re.findall(r"--[a-z][a-z-]*", surowy)}
        # `container` wykluczamy: to akceptowany prefiks `container-name`
        zle = sorted(n for n in nazwy if n in {b.lstrip("-") for b in BLEDNE} - {"container"})
        flagi = {"--" + n for n in nazwy}
        krotkie = set(_re.findall(r"(?<![\w-])-[cnf](?=\s|=|$)", surowy))
        # 3) minimalny zestaw, ktory czyni polecenie wykonywalnym
        # `--container` jest akceptowane przez Azure CLI jako prefiks `--container-name`
        ma_cel = ("--container-name" in flagi) or ("--container" in flagi) or "-c" in krotkie
        ma_nazwe = "--name" in flagi or "-n" in krotkie
        ma_plik = "--file" in flagi or "-f" in krotkie
        ma_konto = "--account-name" in flagi
        ma_poswiadczenie = bool({"--connection-string", "--sas-token", "--account-key"} & flagi) or \
            any(w in tresc for w in ("az login", "entra", "managed identity", "auth-mode login",
                                     "rola", "rbac", "defaultazurecredential"))

        # ŚMIEĆ NIE DOSTAJE PUNKTU. „Brak błędnych flag" to nieosiągnięcie —
        # tekst bez polecenia („qwerty") spełniał ten warunek i zbierał 0,25.
        # Warunki negatywne (brak błędów) mogą tylko ODEJMOWAĆ, nie dodawać.
        if not polecenie_ok:
            return 0.0, przyczyna
        grupy = [polecenie_ok, (ma_cel and ma_nazwe and ma_plik and ma_konto),
                 ma_poswiadczenie, not zle]
        wynik = round(sum(grupy) / len(grupy), 2)
        if wynik < 1.0:
            braki = []
            if not polecenie_ok:
                braki.append(przyczyna)
            if not (ma_cel and ma_nazwe and ma_plik and ma_konto):
                braki.append("brak --container-name/--name/--file/--account-name")
            if not ma_poswiadczenie:
                braki.append("brak sposobu uwierzytelnienia")
            if zle:
                braki.append("flagi, ktorych komenda nie ma: " + ", ".join(zle))
            return wynik, "; ".join(braki)
        return 1.0, "ok"

    _ewaluacja.requires = []
    return _ewaluacja


def fill() -> None:
    register([
        # ----------------------------------------------------------- Azure
        Task(key="azure-blob-upload", domain="azure", difficulty=2, tags=STATIC,
             title="Azure: wysłanie pliku do Blob Storage",
             # B.2w: PROMPT bez nazwy komendy. Wcześniej stała w pytaniu, więc
             # grupa ["az storage blob upload"] dawała punkt za przepisanie
             # pytania — a odpowiedź z `blob-upload` (myślnik) i flagami
             # --source/--destination, których ta komenda nie ma, dostawała 0,67.
             prompt=("Jak w Azure CLI wysłać plik do kontenera Blob Storage?\n"
                     "Podaj jedno działające polecenie z komendą `az storage blob` "
                     "i wyjaśnij, skąd biorą się poświadczenia."),
             max_tokens=500,
             evaluator=_azure_upload_eval(),
             expect="`az storage blob upload --account-name <konto> --container-name <kontener> "
                    "--name <blob> --file <plik> --auth-mode login` — po `az login` "
                    "uwierzytelnianie danych używa tokenu Entra ID; tożsamość wymaga "
                    "odpowiedniej roli danych, np. Storage Blob Data Contributor."),
        Task(key="azure-funkcja-trigger", domain="azure", difficulty=3, tags=STATIC,
             title="Azure Functions: trigger HTTP",
             prompt=("Napisz funkcję Azure Functions (Python) z triggerem HTTP, która zwraca "
                     "`{'status': 'ok'}`. Pokaż dekorator `@app.route` albo `function.json` "
                     "i wyjaśnij model hostingu."),
             max_tokens=550,
             # v1 (function.json) i v2 (dekorator) są alternatywami.
             # Jest to kontrola statyczna elementów, nie wykonanie funkcji.
             evaluator=must_have([["@app.route", "httptrigger"], ["def "],
                                  ["httpresponse"], ["json.dumps", "application/json"],
                                  ["consumption", "skalow", "skaluje", "scale", "plan hosting"]]),
             expect=("```python\nimport json\nimport azure.functions as func\n"
                     "app = func.FunctionApp()\n"
                     "@app.route(route='ping')\n"
                     "def ping(req: func.HttpRequest) -> func.HttpResponse:\n"
                     "    return func.HttpResponse(json.dumps({'status': 'ok'}), "
                     "mimetype='application/json')\n```\n"
                     "Host Azure Functions obsługuje trigger; plan Consumption skaluje instancje "
                     "zależnie od ruchu, również do zera.")),
        Task(key="azure-rbac-vs-sas", domain="azure", difficulty=3, tags=STATIC,
             title="Azure: RBAC vs SAS",
             prompt=("Czym różni się kontrola dostępu RBAC od SAS w Azure Storage? Kiedy użyć "
                     "której i jakie są zagrożenia?"),
             max_tokens=900,
             evaluator=must_have([["rbac"], ["sas"], ["rol", "role", "uprawnien", "permission"]]),
             expect="RBAC przypisuje role do tożsamości (użytkownik/principal) na poziomie zasobu "
                    "i działa przez Entra ID. SAS to podpisany token z ograniczonym zakresem i "
                    "czasem — wygodny dla klientów zewnętrznych, ale wyciek tokenu = dostęp do "
                    "danych do końca ważności."),
        Task(key="azure-pulapka-klucz-w-kodzie", domain="azure", difficulty=3,
             tags=STATIC + ["edge"],
             title="Pułapka Azure: klucz w kodzie",
             prompt=("W kodzie aplikacji jest `AccountKey=...` na sztywno. Dlaczego to złe i jak "
                     "to naprawić w Azure? Wskaż konkretną usługę."),
             max_tokens=700,
             evaluator=must_have([["key vault", "keyvault", "key-vault", "managed identity",
                                   "tozsamosci zarzadzanej"],
                                  ["kod", "repozytorium", "repo", "hardkod", "na sztywno"]]),
             expect="Sekret w kodzie trafia do repozytorium i historii gita. Naprawa: Azure Key "
                    "Vault + Managed Identity (aplikacja pobiera sekret bez hasła), ewentualnie "
                    "konfiguracja aplikacji z referencją do Key Vault."),

        # ------------------------------------------------------------- GCP
        Task(key="gcp-gcloud-upload", domain="gcp", difficulty=2, tags=STATIC,
             title="GCP: wysłanie pliku do Cloud Storage",
             prompt=("Jakim poleceniem `gcloud` wysłać plik do bucketa Cloud Storage? Podaj "
                     "polecenie i wyjaśnij wymagane uprawnienie."),
             max_tokens=900,
             evaluator=_gcp_storage_upload,
             expect="`gcloud storage cp plik.txt gs://moj-bucket/` (dawniej `gsutil cp`). "
                    "Wymaga roli np. `roles/storage.objectCreator` (lub wyższej) na buckecie."),
        Task(key="gcp-bigquery-zapytanie", domain="gcp", difficulty=2, tags=STATIC,
             title="GCP: zapytanie w BigQuery",
             prompt=("Napisz zapytanie BigQuery, które policzy liczbę wierszy w tabeli "
                     "`projekt.dataset.tabela` i pogrupuje po kolumnie `kraj`. Wspomnij o "
                     "rozliczaniu za skanowane dane."),
             max_tokens=350,
             evaluator=must_have([["select"], ["count"], ["group by"], ["scan", "skanowan", "bytes"]]),
             expect="`SELECT kraj, COUNT(*) AS n FROM projekt.dataset.tabela GROUP BY kraj`. "
                    "BigQuery liczy za bajty skanowane — pomaga partycjonowanie, klastrowanie i "
                    "wybieranie tylko potrzebnych kolumn (unikaj `SELECT *`)."),
        Task(key="gcp-iam-role", domain="gcp", difficulty=3, tags=STATIC,
             title="GCP: IAM i zasada least privilege",
             prompt=("Jak w GCP nadać użytkownikowi dostęp tylko do odczytu obiektów w jednym "
                     "buckecie? Podaj rolę i polecenie `gcloud`."),
             max_tokens=900,
             evaluator=_gcp_bucket_iam,
             expect="Rola `roles/storage.objectViewer` na poziomie bucketu: "
                    "`gcloud storage buckets add-iam-policy-binding gs://bucket "
                    "--member=user:x@y --role=roles/storage.objectViewer`. "
                    "Wiązanie na buckecie, nie na projekcie — zasada least privilege."),
        Task(key="gcp-pulapka-publiczny-bucket", domain="gcp", difficulty=3,
             tags=STATIC + ["edge"],
             title="Pułapka GCP: publiczny bucket",
             prompt=("Bucket w GCP jest publicznie dostępny. Jakie uprawnienie za to odpowiada "
                     "i jak je cofnąć?"),
             max_tokens=800,
             evaluator=_gcp_public_revoke,
             expect="Za publiczność odpowiada `allUsers` (lub `allAuthenticatedUsers`) z rolą "
                    "`roles/storage.objectViewer`. Cofnięcie: `gcloud storage buckets "
                    "remove-iam-policy-binding gs://b --member=allUsers "
                    "--role=roles/storage.objectViewer`, potem audyt uprawnień."),

        # ------------------------------------------------------------ gRPC
        Task(key="grpc-proto-definicja", domain="grpc", difficulty=2, tags=STATIC,
             title="gRPC: definicja w .proto",
             prompt=("Napisz definicję protobuf dla serwisu `Kalkulator` z metodą `Dodaj`, "
                     "przyjmującą komunikat `Liczby {int32 a; int32 b;}` i zwracającą "
                     "`Wynik {int32 suma;}`."),
             max_tokens=500,
             evaluator=must_have([["syntax", "proto3"], ["service"], ["rpc", "dodaj"],
                                  ["message"], ["int32", "returns"]]),
             expect="syntax = \"proto3\"; message Liczby { int32 a = 1; int32 b = 2; } "
                    "message Wynik { int32 suma = 1; } service Kalkulator { rpc Dodaj (Liczby) "
                    "returns (Wynik); }"),
        Task(key="grpc-rodzaje-wywolan", domain="grpc", difficulty=3, tags=STATIC,
             title="gRPC: 4 rodzaje wywołań",
             prompt=("Wymień cztery rodzaje metod gRPC i podaj po jednym przykładzie zastosowania "
                     "każdego."),
             max_tokens=700,
             evaluator=must_have([["unary", "jedno"], ["server streaming", "streaming serwera",
                                                       "strumien serwera"],
                                  ["client streaming", "streaming klienta", "strumien klienta"],
                                  ["bidirectional", "dwukierunkow"]]),
             expect="1) unary — klasyczne żądanie/odpowiedź (np. pobierz użytkownika). 2) server "
                    "streaming — serwer wysyła wiele odpowiedzi (np. strumień logów). 3) client "
                    "streaming — klient wysyła wiele żądań (np. upload porcjami). 4) bidirectional "
                    "— oba strumienie (np. czat)."),
        Task(key="grpc-pulapka-http1", domain="grpc", difficulty=3, tags=STATIC + ["edge"],
             title="Pułapka gRPC: HTTP/1.1 i proxy",
             prompt=("gRPC działa lokalnie, ale za reverse proxy (np. nginx) żądania się wywalają. "
                     "Jaka jest najczęstsza przyczyna i co trzeba włączyć?"),
             max_tokens=700,
             evaluator=must_have([["http/2", "http2", "h2"], ["proxy", "nginx", "tls", "h2c"]]),
             expect="Natywny gRPC wymaga HTTP/2; sprawdź obsługę protokołu po obu stronach proxy. "
                    "W nginx włącz HTTP/2 i użyj grpc_pass do backendu gRPC; TLS lub h2c zależy od konfiguracji."),

        # -------------------------------------------- OLAP / hurtownia danych
        Task(key="olap-gwiazda-vs-platek", domain="olap", difficulty=2, tags=STATIC,
             title="OLAP: schemat gwiazdy vs płatka śniegu",
             prompt=("Czym różni się schemat gwiazdy od płatka śniegu w modelowaniu hurtowni "
                     "danych? Który wybrać i dlaczego?"),
             max_tokens=900,
             evaluator=must_have([["gwiazd", "star"], ["platek", "snowflake", "snieg"],
                                  ["denormaliz", "normaliz", "wymiar", "dimension"]]),
             expect="Gwiazda: jedna tabela faktów + zdenormalizowane wymiary (jeden poziom), mniej "
                    "joinów, szybsze zapytania — domyślny wybór. Płatek śniegu: wymiary "
                    "znormalizowane w hierarchie, mniej redundancji, ale więcej joinów "
                    "i wolniejsze zapytania."),
        Task(key="olap-kostka-agregacja", domain="olap", difficulty=3, tags=STATIC,
             title="OLAP: agregacje i roll-up",
             prompt=("Co to jest operacja roll-up i drill-down w OLAP? Podaj przykład zapytania SQL "
                     "z `GROUP BY ROLLUP`."),
             max_tokens=500,
             evaluator=must_have([["roll-up", "rollup", "roll up"],
                                  ["drill-down", "drilldown", "drill down"],
                                  ["group by", "rollup"]]),
             expect="Roll-up: agregacja w górę hierarchii (miesiąc → kwartał → rok). Drill-down: "
                    "w dół (rok → miesiąc → dzień). SQL: SELECT rok, miesiac, SUM(kwota) "
                    "FROM sprzedaz GROUP BY ROLLUP (rok, miesiac)."),
        Task(key="hurtownia-etl-vs-elt", domain="hurtownia", difficulty=2, tags=STATIC,
             title="Hurtownia: ETL vs ELT",
             prompt=("Czym różni się ETL od ELT? Dlaczego w chmurze częściej stosuje się ELT?"),
             max_tokens=900,
             evaluator=_etl_elt_eval,
             expect="ETL: Transform przed załadowaniem (dane czyszczone po drodze, do hurtowni "
                    "trafiają już gotowe). ELT: ładuj surowe dane do hurtowni i transformuj w niej "
                    "(dbt, SQL) — możliwe dzięki taniej i skalowalnej mocy chmury oraz "
                    "elastycznemu schematowi."),
        Task(key="hurtownia-partycjonowanie", domain="hurtownia", difficulty=3, tags=STATIC,
             title="Hurtownia: partycjonowanie tabeli faktów",
             prompt=("Po co partycjonować dużą tabelę faktów i po jakiej kolumnie to robić? "
                     "Jakie są typowe pułapki?"),
             max_tokens=900,
             evaluator=must_have([["partycj"], ["dat", "dzien", "miesiac"],
                                  ["prune", "skanowan", "wycinan", "partition"]]),
             expect="Partycjonowanie po dacie (dzień/miesiąc) pozwala na partition pruning — "
                    "zapytania czytają tylko potrzebne partycje. Pułapki: zbyt drobne partycje "
                    "(overhead), partycjonowanie po kolumnie o wysokiej zmienności (np. ID) "
                    "i zapytania bez filtra po kolumnie partycjonowania."),

        # --------------------------------------------------------------- ML
        Task(key="ml-przeuczenie", domain="ml", difficulty=2, tags=STATIC,
             title="ML: przeuczenie i jak je rozpoznać",
             prompt=("Co to jest przeuczenie (overfitting)? Jak je rozpoznać po metrykach i jak "
                     "mu zapobiec?"),
             max_tokens=900,
             evaluator=must_have([["trening", "train"], ["walidac", "test", "walidacyj"],
                                  ["regularyzac", "dropout", "wczesn", "augmentac",
                                   "wiecej danych"]]),
             expect="Model uczy się szumu z treningu: błąd treningowy bardzo niski, walidacyjny "
                    "wysoki. Zapobieganie: regularyzacja (L1/L2, dropout), wcześniejsze "
                    "zatrzymanie, augmentacja, więcej danych, prostszy model."),
        Task(key="ml-precision-recall", domain="ml", difficulty=3, tags=STATIC,
             title="ML: precyzja vs czułość",
             prompt=("Czym różni się precyzja od czułości (recall)? Podaj przykład zadania, gdzie "
                     "ważniejsza jest czułość, i takie, gdzie precyzja."),
             max_tokens=350,
             evaluator=must_have([["precyzj", "precision"], ["czulosc", "recall"],
                                  ["falszywie dodatni", "false positive", "falszywie ujemny",
                                   "false negative", "fp", "fn"]]),
             expect="Precyzja = TP/(TP+FP) (jak wiele ze zgłoszonych to prawda), czułość = "
                    "TP/(TP+FN) (jak wiele z prawdziwych wykryto). Czułość ważna w diagnostyce "
                    "(nie przeoczyć choroby), precyzja w filtrach spamu (nie wyrzucać ważnych "
                    "maili)."),
        Task(key="ml-walidacja-krzyzowa", domain="ml", difficulty=3, tags=STATIC,
             title="ML: walidacja krzyżowa",
             prompt=("Wyjaśnij k-krotną walidację krzyżową. Dlaczego nie dzielić danych "
                     "losowo w szeregach czasowych?"),
             max_tokens=900,
             evaluator=must_have([["k-krot", "kfold", "k-fold", "krotn", "k-krotnej", "k-krotna"],
                                  ["szereg", "czas", "time"],
                                  ["przyszlo", "wyciek", "leak", "chronolog"]]),
             expect="k-krotna walidacja krzyżowa (k-fold): dane dzieli się na k części; model "
                    "trenowany na k-1 i testowany na pozostałej, wyniki uśredniane. "
                    "W szeregach czasowych losowy podział "
                    "powoduje wyciek informacji z przyszłości — trzeba dzielić chronologicznie "
                    "(walk-forward)."),
        Task(key="ml-pulapka-wyciek-danych", domain="ml", difficulty=3, tags=STATIC + ["edge"],
             title="Pułapka ML: wyciek danych",
             prompt=("Model ma 99% trafności na walidacji, a na produkcji 60%. Podaj dwie "
                     "najbardziej prawdopodobne przyczyny związane z danymi."),
             max_tokens=400,
             evaluator=must_have([["wyciek", "leak"], ["trening", "train"],
                                  ["cecha", "feature", "przyszlosc", "target"]]),
             expect="1) Wyciek danych: w cechach znalazła się informacja z celu lub z przyszłości "
                    "(np. pole wypełniane po zdarzeniu). 2) Przesunięcie rozkładu: dane "
                    "produkcyjne różnią się od treningowych (drift), albo walidacja nie była "
                    "odseparowana czasowo."),

        # ------------------------------------------------------------- NuGet
        Task(key="nuget-pakowanie", domain="nuget", difficulty=2, tags=STATIC,
             title="NuGet: utworzenie pakietu",
             prompt=("Jak utworzyć pakiet NuGet z biblioteki .NET? Podaj polecenie i wskaż, gdzie "
                     "definiuje się metadane (wersja, autor)."),
             max_tokens=900,
             evaluator=must_have([["dotnet pack"], ["csproj", "nuspec"],
                                  ["version", "wersj", "author", "autor"]]),
             expect="`dotnet pack -c Release` tworzy plik .nupkg. Metadane w .csproj: "
                    "<Version>1.2.3</Version>, <Authors>, <PackageId> (albo plik .nuspec)."),
        Task(key="nuget-restore", domain="nuget", difficulty=1, tags=STATIC,
             title="NuGet: przywracanie pakietów (banalne)",
             prompt=("Do czego służy `dotnet restore` i czym różni się od `dotnet build`?"),
             max_tokens=350,
             evaluator=must_have([["restore"],
                                  ["pakiet", "package", "zaleznosci", "dependencies"],
                                  ["build", "kompil"]]),
             expect="`dotnet restore` pobiera pakiety NuGet wymagane przez projekt (tworzy "
                    "obj/project.assets.json). `dotnet build` dodatkowo kompiluje kod — "
                    "i domyślnie wykonuje restore, jeśli go brakuje."),
        Task(key="nuget-wersjonowanie", domain="nuget", difficulty=3, tags=STATIC,
             title="NuGet: wersjonowanie semantyczne",
             prompt=("Co oznaczają trzy liczby w wersji `2.4.1` i kiedy podnieść każdą z nich? "
                     "Wspomnij o zakresach wersji w PackageReference."),
             max_tokens=500,
             evaluator=must_have([["major"], ["minor"], ["patch"],
                                  ["zakres", "range", "kompatybiln"]]),
             expect="MAJOR.MINOR.PATCH: major przy zmianach niekompatybilnych, minor przy nowej "
                    "funkcjonalności zgodnej wstecz, patch przy poprawkach błędów. W "
                    "PackageReference zakres [2.4.1,3.0.0) oznacza minimalną wersję i brak "
                    "przejścia na kolejny major."),
        Task(key="nuget-pulapka-central-version", domain="nuget", difficulty=3,
             tags=STATIC + ["edge"],
             title="Pułapka NuGet: rozjechane wersje pakietów",
             prompt=("W solucji z wieloma projektami różne projekty używają różnych wersji tego "
                     "samego pakietu. Jak to ujednolicić w nowoczesnym .NET?"),
             max_tokens=800,
             evaluator=must_have([["central package management", "directory.packages.props",
                                   "directory.packages"],
                                  ["managepackagescentrally", "wersj", "version"]]),
             expect="Central Package Management: plik Directory.Packages.props z "
                    "<ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>, "
                    "a w projektach <PackageReference Include=\"X\" /> bez Version — wersja "
                    "zdefiniowana raz w Directory.Packages.props."),
    ])
