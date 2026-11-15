"""Azure, GCP, gRPC, OLAP/hurtownia danych, ML i NuGet — ocena statyczna.

ADNOTACJA: brak SDK/klastra w środowisku, więc odpowiedzi są oceniane przez analizę
kluczowych elementów (komendy, nazwy usług, konstrukcje kodu). Zadania mają tag "statyczna".
"""
from __future__ import annotations

from ..static_eval import must_have
from . import Task, register

STATIC = ["statyczna"]


def _azure_upload_eval() -> "callable":
    """Bramka dla `azure-blob-upload`: polecenie musi BYĆ poleceniem Azure CLI.

    Zmierzone: grupy oparte o podciągi przechodziły odpowiedź, która podaje
    `az storage blob-upload` (myślnik — taka komenda nie istnieje, poprawna ma
    spację), a do tego używa `--source` i `--destination`, których to polecenie
    nie ma. Taka odpowiedź dostawała 0,67, czyli DOKŁADNIE próg zaliczenia.

    Podciągi tego nie odróżnią, bo `az storage blob upload` trafia też
    w `blob-upload`. Dlatego parsujemy pierwszą linię polecenia: bierzemy stertę
    flag `--x` i sprawdzamy, czy należą do zestawu realnych flag tej komendy.
    """
    import re as _re

    from ..static_eval import _norm

    # Flagi, ktore `az storage blob upload` NAPRAWDE ma (--help).
    FLAGI = {
        "--account-name", "--account-key", "--container-name", "--name", "--file",
        "--connection-string", "--sas-token", "--auth-mode", "--overwrite",
        "--content-type", "--metadata", "--no-progress", "--blob-type",
        "--tier", "--timeout", "--tags", "--validate-content-md5",
    }
    # Flagi czesto mylone z prawdziwymi — ich obecnosc nie jest bledem samym
    # w sobie, ale NIE MOGA liczyc sie jako poprawna flaga.
    # `--container` NIE jest tu błędem: Azure CLI akceptuje je jako prefiks
    # `--container-name`. Błędem są skróty, których parser nie zna.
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

        # 2) flagi. Porównujemy NAZWĘ bez `--`, bo odpowiedzi podają też
        # `--container <container-name>` — przy dopasowaniu całego tokenu
        # `--container-name` z metatekstu udawało prawdziwą flagę.
        nazwy = {f.lstrip("-") for f in _re.findall(r"--[a-z][a-z-]*", surowy)}
        # `container` wykluczamy: to akceptowany prefiks `container-name`
        zle = sorted(n for n in nazwy if n in {b.lstrip("-") for b in BLEDNE} - {"container"})
        nieznane = sorted(n for n in nazwy if n not in {f.lstrip("-") for f in FLAGI}
                          and n not in {"container", "help", "output", "query", "verbose",
                                        "debug", "only-show-errors", "subscription",
                                        "resource-group"})
        zle = sorted(set(zle) | set(nieznane))
        flagi = {"--" + n for n in nazwy}
        # 3) minimalny zestaw, ktory czyni polecenie wykonywalnym
        # `--container` jest akceptowane przez Azure CLI jako prefiks `--container-name`
        ma_cel = ("--container-name" in flagi) or ("--container" in flagi)
        ma_nazwe = "--name" in flagi
        ma_plik = "--file" in flagi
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
                    "--name <blob> --file <plik>` — poświadczenia z `--connection-string`, "
                    "`--sas-token` albo po `az login` (uwierzytelnianie Entra ID)."),
        Task(key="azure-funkcja-trigger", domain="azure", difficulty=3, tags=STATIC,
             title="Azure Functions: trigger HTTP",
             prompt=("Napisz funkcję Azure Functions (Python) z triggerem HTTP, która zwraca "
                     "`{'status': 'ok'}`. Pokaż dekorator `@app.route` albo `function.json` "
                     "i wyjaśnij model hostingu."),
             max_tokens=550,
             evaluator=must_have([["http", "route", "trigger"], ["def ", "function"],
                                  ["req", "request", "httprequest"]]),
             expect="Model v2 (Python): `@app.route(route=\"ping\")` + `def ping(req: "
                    "func.HttpRequest) -> func.HttpResponse`, zwrot `func.HttpResponse(json.dumps(...))`. "
                    "Model v1: `function.json` z \"type\": \"httpTrigger\", \"direction\": \"in\"."),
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
             evaluator=must_have([["gsutil", "gcloud storage"], ["cp", "copy"],
                                  ["bucket", "gs://"]]),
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
             evaluator=must_have([["storage.objectviewer", "objectviewer"],
                                  ["add-iam-policy-binding", "iam"]]),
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
             evaluator=must_have([["allusers", "allauthenticatedusers"],
                                  ["remove-iam-policy-binding", "storage.objectviewer", "iam"]]),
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
             expect="gRPC wymaga HTTP/2 (strumieniowania). Nginx domyślnie proxuje HTTP/1.1 — "
                    "trzeba ustawić `listen 443 ssl http2` / `grpc_pass` i zadbać o TLS (albo h2c). "
                    "Przeglądarki wymagają TLS do HTTP/2 dla gRPC-web."),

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
             evaluator=must_have([["etl"], ["elt"], ["transform", "transformacj", "przeksztalc"]]),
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
